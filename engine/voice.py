#!/usr/bin/env python3
"""Voiceover + word timings for a cartoon project.

    python3 voice.py <project> [--lang en|sk] [--voice NAME] [--speed 0.85] [--kspeed 1.08] [--align whisper|fast] [--no-studio] [--dry off|medium|strong]

Voices: Google Chirp 3 HD for Slovak (sk-SK-Chirp3-HD-<Name>, key in ~/.config/kreslene/google_tts_key; --grate speaking rate),
Kokoro for English (am_michael, af_heart, ...), Piper as an offline fallback (sk_SK-lili-medium).

Reads <project>/script.json (a list of sentences; a sentence may be {"text": "...", "voice": "name", "pause": 3.5}).
Writes <project>/audio/vo.wav, <project>/audio/vo.words.json ([{w, s, e, sent}]) and prints the pace.
Each sentence is spoken with Piper (voices in ~/piper-voices), then Whisper times its words.
"""
import json, os, re, subprocess, sys, difflib, wave
import numpy as np

VOICES = os.path.expanduser('~/piper-voices')
DEFAULT = {'en': 'en-US-Chirp3-HD-Charon', 'sk': 'sk-SK-Chirp3-HD-Puck'}
GKEY = os.path.expanduser('~/.config/kreslene/google_tts_key')
KOKORO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'models')
# studio chain: clean lows, cut the boxy 250-300 Hz, add presence and air, de-ess, gentle compression
STUDIO = 'highpass=f=75,afftdn=nf=-30,equalizer=f=280:t=q:w=1.2:g=-4,equalizer=f=3500:t=q:w=1.5:g=3,highshelf=f=9000:g=4,deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=4'
GAP = 0.18   # seconds of silence between sentences
RATE = 24000

def arg(name, default=None):
    a = sys.argv
    return a[a.index(name) + 1] if name in a else default

def norm(w): return re.sub(r"[^\w']", '', w.lower())

def read_wav(path):
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', str(RATE), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(pcm, dtype=np.int16)

def main():
    proj = sys.argv[1]; lang = arg('--lang', 'en'); speed = float(arg('--speed', '0.85'))
    voice = arg('--voice', DEFAULT[lang]); model_name = arg('--whisper', 'small' if lang == 'sk' else 'base')
    script = json.load(open(os.path.join(proj, 'script.json'), encoding='utf8'))
    os.makedirs(os.path.join(proj, 'audio', 'parts'), exist_ok=True)
    fast = arg('--align', 'whisper') == 'fast'   # whisper by default: captions must hit the spoken word (fast is only for drafts)
    if not fast:
        import whisper
        model = whisper.load_model(model_name)
    pieces, words, t = [], [], 0.0
    gap = np.zeros(int(GAP * RATE), dtype=np.int16)
    for i, s in enumerate(script):
        text = s['text'] if isinstance(s, dict) else s
        v = (s.get('voice') if isinstance(s, dict) else None) or voice
        part = os.path.join(proj, 'audio', 'parts', f'vo_{i + 1:02d}.wav')
        spoken = text.strip('"“”„')
        if 'Chirp3' in v or 'Wavenet' in v or 'Neural2' in v:   # Google Cloud TTS (studio voices, key in ~/.config/kreslene)
            import urllib.request, base64
            key = open(GKEY).read().strip()
            body = json.dumps({'input': {'text': spoken}, 'voice': {'languageCode': v[:5], 'name': v},
                               'audioConfig': {'audioEncoding': 'LINEAR16', 'sampleRateHertz': 48000, 'speakingRate': float(arg('--grate', '1.05'))}}).encode()
            req = urllib.request.Request(f'https://texttospeech.googleapis.com/v1/text:synthesize?key={key}', data=body, headers={'Content-Type': 'application/json'})
            open(part, 'wb').write(base64.b64decode(json.load(urllib.request.urlopen(req, timeout=120))['audioContent']))
            studio_ok = False
        elif '_' in v and not v.count('-'):   # a Kokoro voice name like am_michael
            global _kok
            if '_kok' not in globals():
                from kokoro_onnx import Kokoro; _kok = Kokoro(os.path.join(KOKORO, 'kokoro-v1.0.onnx'), os.path.join(KOKORO, 'voices-v1.0.bin'))
            import soundfile as sf
            a, sr = _kok.create(spoken, voice=v, speed=float(arg('--kspeed', '1.08')), lang='en-us' if v[0] == 'a' else 'en-gb'); sf.write(part, a, sr)
        else:
            subprocess.run(['python3', '-m', 'piper', '-m', os.path.join(VOICES, v + '.onnx'), '--length-scale', str(speed), '--noise-scale', '0.35', '--noise-w-scale', '0.5', '-f', part],
                           input=spoken.encode('utf8'), check=True, capture_output=True)
            dry = arg('--dry', 'medium')   # remove the room echo baked into the Piper voice
            if dry != 'off':
                rt, stg = {'medium': ('0.6', '1.0'), 'strong': ('0.8', '1.6')}[dry]
                subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dereverb.py'), part, part + '.dry.wav', '--rt60', rt, '--strength', stg], check=True)
                os.replace(part + '.dry.wav', part)
        pitch = float(s.get('pitch', 1.0)) if isinstance(s, dict) else 1.0
        if pitch != 1.0:   # cartoon voices: shift the pitch, keep the length
            sr0 = int(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=sample_rate', '-of', 'csv=p=0', part], capture_output=True, text=True).stdout.split()[0])
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', part, '-af', f'asetrate={int(sr0 * pitch)},aresample={sr0},atempo={1 / pitch:.4f}', part + '.p.wav'], check=True)
            os.replace(part + '.p.wav', part)
        pcm = read_wav(part); dur = len(pcm) / RATE
        # word times inside this sentence: Whisper, aligned to the script's own words
        if fast:   # spread the words over the voiced span by length (+ a pause after commas)
            env = np.abs(pcm.astype(np.float32)); hop = RATE // 100
            fr = np.array([env[k:k + hop].mean() for k in range(0, len(env), hop)]); on = np.where(fr > fr.max() * 0.06)[0]
            v0, v1 = (on[0] / 100, (on[-1] + 1) / 100) if len(on) else (0.0, dur)
            sw0 = text.split(); wts = [len(norm(x)) + 2 + (3 if re.search(r'[,;:]$', x) else 0) for x in sw0]; tot = sum(wts); c = v0; hw = []
            for x, wt in zip(sw0, wts):
                d = (v1 - v0) * wt / tot; hw.append((norm(x), c, c + d * (0.8 if re.search(r'[,;:]$', x) else 0.95))); c += d
        else:
            res = model.transcribe(part, language=lang, word_timestamps=True, fp16=False, condition_on_previous_text=False)
            hw = [(norm(w['word']), w['start'], w['end']) for seg in res['segments'] for w in seg.get('words', [])]
        sw = text.split()
        times = [None] * len(sw)
        sm = difflib.SequenceMatcher(a=[norm(x) for x in sw], b=[h[0] for h in hw], autojunk=False)
        for a0, b0, n in sm.get_matching_blocks():
            for k in range(n): times[a0 + k] = (hw[b0 + k][1], hw[b0 + k][2])
        # fill the gaps by spreading unmatched words between their neighbours, weighted by length
        k = 0
        while k < len(sw):
            if times[k] is not None: k += 1; continue
            j = k
            while j < len(sw) and times[j] is None: j += 1
            lo = times[k - 1][1] if k > 0 else 0.05
            hi = times[j][0] if j < len(sw) else dur - 0.05
            lens = [len(x) + 1 for x in sw[k:j]]; tot = sum(lens); c = lo
            for q in range(k, j):
                d = (hi - lo) * lens[q - k] / tot; times[q] = (c, c + d); c += d
            k = j
        for q, w in enumerate(sw):
            s0, e0 = times[q]; words.append({'w': w, 's': round(t + max(0, s0), 3), 'e': round(t + min(dur, max(e0, s0 + 0.05)), 3), 'sent': i})
        extra = float(s.get('pause', 0)) if isinstance(s, dict) else 0.0   # {"text": ..., "pause": 3.5}: silence after the line (quiz thinking time)
        pieces += [pcm, gap, np.zeros(int(extra * RATE), dtype=np.int16)]; t += dur + GAP + extra
    allpcm = np.concatenate(pieces)
    out = os.path.join(proj, 'audio', 'vo.wav'); raw = os.path.join(proj, 'audio', 'vo_raw.wav')
    with wave.open(raw, 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(RATE); f.writeframes(allpcm.tobytes())
    google = 'Chirp3' in voice or 'Wavenet' in voice or 'Neural2' in voice
    chain = 'highpass=f=60,acompressor=threshold=-18dB:ratio=2:attack=5:release=80:makeup=2' if google else (STUDIO if '--no-studio' not in sys.argv else 'anull')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', f'aresample=48000,{chain},loudnorm=I=-16:TP=-1.5', '-ar', '48000', out], check=True)
    json.dump(words, open(os.path.join(proj, 'audio', 'vo.words.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    span = words[-1]['e'] - words[0]['s']
    print(f'{len(script)} sentences, {len(words)} words, {t:.1f} s, {len(words) / span:.2f} words/s -> {out}')

if __name__ == '__main__':
    main()
