#!/usr/bin/env python3
"""Finish a video: append the channel end card; cut a Short out of the long video.

    python3 assemble.py long  <long_raw.mp4> <channel> <out.mp4>
    python3 assemble.py short <long_raw.mp4> <channel> <out.mp4> --from S --to E --title "Text on top"
A Short is the 16:9 picture centred over a blurred, zoomed copy of itself, a title bar on top, then the vertical end card.
"""
import os, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
def arg(n, d=None):
    a = sys.argv; return a[a.index(n) + 1] if n in a else d
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)

def concat(a, b, out, W, H):
    run('-i', a, '-i', b, '-filter_complex',
        f'[0:v]scale={W}:{H},setsar=1,fps=30[v0];[1:v]scale={W}:{H},setsar=1,fps=30[v1];[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];[1:a]aresample=48000,aformat=channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]',
        '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', out)

def main():
    mode, src, ch, out = sys.argv[1:5]
    end = os.path.join(HERE, 'assets', 'brand', 'endcards', f'{ch}_{mode}.mp4')
    if mode == 'long': concat(src, end, out, 1920, 1080); print(out); return
    t0, t1, title = float(arg('--from', 0)), float(arg('--to')), arg('--title', '')
    seg = out + '.seg.mp4'; tf = out + '.title.txt'
    open(tf, 'w', encoding='utf8').write(title)
    vf = ('[0:v]split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.08[bg];[b]scale=1080:-2[fg];'
          '[bg][fg]overlay=0:(H-h)/2-80,'
          f"drawbox=x=40:y=250:w=1000:h=230:color=white@0.95:t=fill,drawbox=x=40:y=250:w=1000:h=230:color=0x1b1712:t=8,"
          f"drawtext=fontfile={FONT}:textfile={tf}:fontsize=64:fontcolor=0x1b1712:x=(w-text_w)/2:y=250+(230-text_h)/2:line_spacing=10[v]")
    run('-ss', str(t0), '-to', str(t1), '-i', src, '-filter_complex', vf, '-map', '[v]', '-map', '0:a', '-af', 'afade=t=out:st=%.2f:d=0.4' % (t1 - t0 - 0.4),
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', seg)
    concat(seg, end, out, 1080, 1920); os.remove(seg); os.remove(tf); print(out)

if __name__ == '__main__':
    main()
