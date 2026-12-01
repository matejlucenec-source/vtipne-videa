# vtipne-videa (Príbehobox: funny animated TV-report parodies)

Made ONLY when the owner asks, exactly the way he asks. Never publish anything. Reply in Slovak.

## Style (owner's hit "Mydlenie barana")
Flat 2D vector cartoon with NORMAL human proportions (engine/people.py), detailed faces (stubble, wrinkles, glasses, hair styles),
detailed real-place backgrounds (people.bg: 'sidlisko' snowy housing estate, 'night', 'room'), cinematic framing (close-ups,
one character big in front), original audio of the report, yellow italic Instagram captions 2-3 words (caption_style 'ig').
Never the round-headed explainer look (Nori). Every sentence gets a visual gag; sound gags (boing, thud, record_scratch, choir...).

## How to make one
1. Original report audio -> `engine/videos/<name>/audio/vo.wav` (never commit audio/video: copyright).
2. Words: Whisper word timings, then correct the text by hand (Whisper mangles accents); leave unclear sentences without captions
   ("nocap": true) instead of guessing. Save as `projects/<name>/words.json` and copy to `audio/vo.words.json`.
3. Scenes: `projects/<name>/make_scenes.py` (see projects/batman) writes scenes.json; items 'bgart' + 'person' + emoji/props/sounds;
   any item takes xs/ys/rots keyframes, spin, wobble, out.
4. `cd engine && python3 render.py videos/<name> --still t1,t2,... --sheet sheet.jpg` (check), then `--out raw.mp4`.
Characters are defined once per project in PEOPLE (skin, hair_style bald/short/messy/long/bun/side, hood, coat, top, skirt, tie,
glasses, stubble, wrinkles, red_nose, scarf, belt, gloves). Poses: stand, talk, hero, wave, point, arms_up, sew, hold_up,
nunchaku, watch, shiver, climb, jump, flail, kick, splits, phone, sleep, march, walk. Expressions: neutral, happy, proud, wow,
scared, sad, angry, smug, pain, sleep, serious, deadpan.

## Setup
pip install pycairo cairosvg numpy scipy; ffmpeg; Twemoji SVGs in engine/assets/twemoji/assets/svg
(git clone --depth 1 --filter=blob:none --sparse https://github.com/jdecked/twemoji && git sparse-checkout set assets/svg);
fonts: Poppins (engine/fonts) installed to ~/.local/share/fonts. Audio synth in engine/audio is MIT (3D Video Studio).
