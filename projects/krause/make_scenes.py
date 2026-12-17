"""Familie Krause fährt zu Oma - Folge 1, Szene 1 (first draft, silent stills). DE comedy serial, own look (not Nori)."""
import json, os, sys
PEOPLE = {
    'jens':   {'skin': '#eab796', 'hair_style': 'short', 'hair': '#6b4f3a', 'stubble': '#5a4636', 'coat': '#3f5b46', 'pants': '#2d3340', 'scarf': '#b23a48', 'shoes': '#2a2420'},
    'sabine': {'skin': '#f2c9a9', 'hair_style': 'bun', 'hair': '#c99a5b', 'coat': '#7a2e3a', 'pants': '#2b2b33', 'scarf': '#e9c46a', 'blush': True},
    'lea':    {'skin': '#f0c4a3', 'hair_style': 'long', 'hair': '#2f2219', 'top': '#5b5f97', 'pants': '#1f2433', 'shoes': '#e8e8e8'},
}
def P(who, x, y, h, **kw): return {'type': 'person', 'who': who, 'x': x, 'y': y, 'h': h, 'anim': 'none', 'sfx': False, 'float': False, **kw}
def SUB(text, t, out): return {'type': 'text', 'text': text, 'x': 0.5, 'y': 0.72, 'size': 0.056, 'color': '#ffffff', 'outline': '#111111', 'at': t, 'out': out, 'anim': 'fade', 'float': False}
def E(e, x, y, s, **kw): return {'type': 'emoji', 'e': e, 'x': x, 'y': y, 's': s, 'anim': 'none', 'sfx': False, 'float': False, **kw}
def BG(**opts): return {'type': 'bgart', 'kind': 'bahnhof', 'opts': opts, 'anim': 'none', 'sfx': False, 'float': False}
def sc(dur, items, zoom=0.03): return {'dur': dur, 'transition': 'cut', 'bg': '#000000', 'pattern': 'none', 'sparkles': False, 'floor': False, 'zoom': zoom, 'items': items}
board = [[0, 'ca. 10 Min. später', '#ffffff'], [3.6, 'ca. 40 Min. später', '#ffffff'], [6.6, 'Zug fällt aus', '#f4a261', True]]
fam = lambda: [E('🧳', 0.14, 0.9, 0.11), E('🎁', 0.43, 0.93, 0.08), E('🎁', 0.66, 0.94, 0.07)]
scenes = [
    # 1. wide: the family on the platform, 20 minutes early, Jens proud
    sc(3.4, [BG(board=board), *fam(),
             P('jens', 0.3, 0.97, 0.5, pose='hero', expr='proud', look=0.2),
             P('sabine', 0.56, 0.97, 0.46, pose='stand', expr='happy', look=-0.3),
             P('lea', 0.8, 0.97, 0.42, pose='phone', expr='neutral', look=0.0),
             SUB('„Diesmal sind wir pünktlich.“', 0.2, 3.4)]),
    # 2. board jumps to +40; Sabine turns to Jens
    sc(3.0, [BG(board=[[0, 'ca. 40 Min. später', '#ffffff']], board_y=0.2), *fam(),
             P('jens', 0.3, 0.97, 0.5, pose='stand', expr='neutral', look=0.3),
             P('sabine', 0.56, 0.97, 0.46, pose='talk', expr='serious', look=-0.6),
             P('lea', 0.8, 0.97, 0.42, pose='phone', expr='neutral'),
             SUB('„Jens. Vierzig Minuten.“', 0.1, 3.0)]),
    # 3. close-up: 'Zug fällt aus' blinks, snow lands on Jens, deadpan
    sc(3.6, [BG(board=[[0, 'Zug fällt aus', '#f4a261', True]], board_y=0.16),
             P('jens', 0.5, 1.42, 1.0, pose='stand', expr='deadpan', look=0.0), E('❄️', 0.52, 0.5, 0.05),
             SUB('„Wir sind im Geiste da.“', 0.4, 3.6)], zoom=0.06),
]
out = {'format': 'short', 'silent': True, 'captions': False, 'people': PEOPLE, 'scenes': scenes}
d = sys.argv[1] if len(sys.argv) > 1 else '../../engine/videos/krause'
os.makedirs(d, exist_ok=True); json.dump(out, open(os.path.join(d, 'scenes.json'), 'w'), ensure_ascii=False, indent=1); print('ok', d)
