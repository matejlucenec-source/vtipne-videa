"""Príbehobox: 'Severný Batman' - animated report parody in the realistic-proportion flat style. Times = audio seconds."""
import json
HERO_S = [5, 6, 7, 9, 11, 15, 16, 21, 22]; REP_S = [4, 8, 10]
PEOPLE = {
    'hero': {'skin': '#e8b48f', 'hood': '#17171c', 'coat': '#202028', 'pants': '#24242c', 'shoes': '#141416', 'gloves': '#18181d', 'belt': '#3a2f25', 'stubble': '#4a3a2e'},
    'rep': {'skin': '#f3cfb4', 'hair_style': 'long', 'hair': '#efcd6a', 'top': '#2f3e63', 'pants': '#2b2b33', 'scarf': '#c0392b', 'blush': True},
    'gran': {'skin': '#efc6a6', 'hair_style': 'bun', 'hair': '#d9d9d9', 'top': '#8e5a9e', 'skirt': '#5d4a6b', 'tights': '#6d5a4b', 'glasses': True, 'wrinkles': True},
    'mayor': {'skin': '#eab796', 'hair_style': 'side', 'hair': '#6b5a4a', 'top': '#2b2d42', 'tie': '#c0392b', 'buttons': True, 'pants': '#2b2d42', 'red_nose': True}}

def rel(lst, t0): return [[None if a is None or a <= t0 else round(a - t0, 2), v] for a, v in lst]
def sc(t0, kind, items, opts=None, zoom=0.04):
    out = [{'type': 'bgart', 'kind': kind, 'opts': opts or {}, 'at': 0, 'anim': 'none', 'sfx': False, 'float': False}]
    for it in items:
        it.setdefault('anim', 'fade'); it.setdefault('sfx', False); it.setdefault('float', False)
        for k in ('xs', 'ys', 'rots', 'pose', 'expr'):
            if isinstance(it.get(k), list): it[k] = rel(it[k], t0)
        a = it.get('at', t0); it['at'] = max(0.0, round(a - t0, 2)) if isinstance(a, (int, float)) else a
        if isinstance(it.get('out'), (int, float)): it['out'] = round(it['out'] - t0, 2)
        out.append(it)
    return {'at': t0, 'transition': 'cut', 'bg': '#ffffff', 'pattern': 'none', 'sparkles': False, 'floor': False, 'zoom': zoom, 'items': out}
def P(who, x, y, h, **kw): return {'type': 'person', 'who': who, 'x': x, 'y': y, 'h': h, 'talk_sents': HERO_S if who == 'hero' else (REP_S if who == 'rep' else []), **kw}
def S(t, name): return {'type': 'burst', 'text': '', 'x': .5, 'y': .5, 's': .0001, 'at': t, 'sound': name, 'anim': 'none'}
def E(e, x, y, s, t, out=None, **kw):
    d = {'type': 'emoji', 'e': e, 'x': x, 'y': y, 's': s, 'at': t, 'anim': kw.pop('anim', 'pop'), 'sticker': kw.pop('sticker', False), **kw}
    if out is not None: d['out'] = out
    return d
def bubble(text, x, y, t, out): return {'type': 'text', 'text': text, 'x': x, 'y': y, 'size': 0.045, 'box': '#ffffff', 'color': '#1b1712', 'at': t, 'out': out, 'anim': 'pop'}

scenes = [
    # 1. "Batman really lives" - thunder and lightning over the estate, our hero on the roof
    sc(0.0, 'night', [P('hero', 0.51, 0.292, 0.2, pose=[[None, 'hero'], [6.2, 'wave'], [7.6, 'hero']], expr=[[None, 'serious'], [6.2, 'proud']], look=0.3),
        S(0.3, 'thud'), S(1.0, 'thud'), S(2.6, 'thud'), S(1.05, 'whoosh')], {'flashes': [(0.3, 0.25), (1.0, 0.35), (2.6, 0.3)]}, zoom=0.08),
    # 2. He sewed it himself... and proudly holds up what he made: a knitted scarf
    sc(9.08, 'room', [P('hero', 0.45, 1.2, 0.82, pose=[[None, 'sew'], [14.1, 'hold_up']], expr=[[None, 'serious'], [14.1, 'proud'], [15.0, 'wow']], look=0.5),
        E('🪡', 0.6, 0.6, 0.1, 9.3, out=14.0, wobble=30, wobble_hz=9), E('🧵', 0.86, 0.66, 0.09, 9.5), E('🧶', 0.12, 0.68, 0.1, 9.6),
        E('🧣', 0.45, 0.3, 0.3, 14.1, anim='bounce'), S(14.1, 'boing'), S(15.0, 'record_scratch')]),
    # 3. Interview: nunchaku straight to his own head; the watch has a cuckoo that shouts in Hungarian
    sc(16.02, 'sidlisko', [P('rep', 0.2, 0.98, 0.5, pose=[[None, 'stand'], [16.02, 'talk'], [17.0, 'stand']], expr='neutral', look=0.6),
        {'type': 'newsmic', 'x': 0.38, 'y': 0.6, 's': 0.12, 'angle': 180, 'sleeve': '#2f3e63', 'hand': '#f3cfb4'},
        P('hero', 0.66, 0.99, 0.54, pose=[[None, 'talk'], [17.4, 'nunchaku'], [19.3, 'stand'], [20.34, 'talk'], [22.4, 'watch'], [24.6, 'talk']],
          expr=[[None, 'serious'], [19.3, 'pain'], [20.6, 'proud'], [23.4, 'wow'], [24.4, 'deadpan']], look=-0.4),
        E('🥢', 0.82, 0.42, 0.1, 17.4, out=19.3, spin=1300), S(17.4, 'whoosh'), S(18.3, 'whoosh'),
        E('💫', 0.66, 0.4, 0.12, 19.3, out=20.4, spin=260), S(19.3, 'thud'),
        E('⌚', 0.56, 0.6, 0.07, 22.4, out=25.4), E('🐦', 0.6, 0.53, 0.07, 23.4, out=24.8, anim='bounce', wobble=25), bubble('KAKUKK!', 0.74, 0.47, 23.4, 24.8), S(23.4, 'boing')], {'gy': 0.58}),
    # 4. "Who sews it for you?" "Me!" - halo, angels singing
    sc(25.4, 'sidlisko', [P('hero', 0.52, 1.38, 0.92, pose=[[None, 'talk'], [27.2, 'hero']], expr=[[None, 'neutral'], [27.2, 'proud']], look=-0.2),
        {'type': 'halo', 'x': 0.52, 'y': 0.42, 's': 0.22, 'at': 27.3, 'anim': 'pop'}, S(27.3, 'choir')], {'gy': 0.55}, zoom=0.1),
    # 5. "Aren't you cold?" "No!" - shivering, teeth chattering, an icicle on his nose
    sc(29.02, 'sidlisko', [P('hero', 0.52, 1.38, 0.92, pose='shiver', expr=[[None, 'pain'], [30.1, 'smug'], [32.0, 'pain']], look=-0.2),
        E('🌡️', 0.14, 0.32, 0.14, 29.3, wobble=8), E('🧊', 0.55, 0.62, 0.06, 31.6, anim='drop'), S(30.1, 'tick'), S(31.6, 'glass_tinkle'), S(33.2, 'tick'),
        E('❄️', 0.25, 0.05, 0.05, 29.2, ys=[[29.2, 0], [35.5, 0.7]]), E('❄️', 0.75, 0.02, 0.05, 29.6, ys=[[29.6, 0], [35.5, 0.75]]), E('❄️', 0.5, 0.0, 0.04, 30.4, ys=[[30.4, 0], [35.5, 0.8]])],
       {'gy': 0.55}, zoom=0.08),
    # 6. The abandoned block: climbs to the balcony, then the 'heroic' jump... head first into the snow
    sc(35.58, 'sidlisko', [
        {'type': 'tumbleweed', 'x': 0.5, 'y': 0.93, 's': 0.1, 'at': 35.8, 'out': 39.6, 'spin': -420, 'anim': 'none', 'xs': [[35.8, 1.15], [39.6, -0.15]]}, S(35.8, 'whoosh_soft'),
        P('hero', 0.5, 0.95, 0.2, pose=[[None, 'stand'], [40.16, 'climb'], [43.6, 'hero'], [45.2, 'jump'], [46.4, 'flail']], expr=[[None, 'serious'], [41.8, 'scared'], [42.6, 'serious'], [43.6, 'proud'], [46.4, 'scared']],
          ys=[[40.16, 0.0], [41.8, -0.3], [42.0, -0.25], [43.5, -0.36], [45.2, -0.36], [46.3, -0.42], [46.4, -0.42], [47.0, -0.17]], rots=[[46.4, 0], [47.0, 180]],
          wobble=3, wobble_hz=6),
        S(41.85, 'boing'), S(45.2, 'choir'), S(46.4, 'record_scratch'), S(47.0, 'thud'),
        {'type': 'steamburst', 'x': 0.5, 'y': 0.93, 's': 0.4, 'at': 47.0, 'out': 47.8, 'anim': 'none'},
        {'type': 'shape', 'shape': 'circle', 'x': 0.5, 'y': 0.985, 'w': 0.34, 'h': 0.34, 'color': '#f4f7fb', 'at': 47.0, 'anim': 'pop'},
        E('🐦', 0.5, 0.68, 0.05, 47.4, out=51.3, xs=[[47.4, 0.42], [48.4, 0.58], [49.4, 0.42], [50.4, 0.58]]),
        E('👍', 0.62, 0.74, 0.07, 50.4, anim='bounce'), S(50.4, 'ding')],
       {'gy': 0.92, 'blocks': [(0.05, 0.9, 0.85, 9)], 'boarded': {0: ((2, 1), (4, 3), (6, 0), (7, 4))}, 'bushes': (0.04, 0.96), 'lamp': False}),
    # 7. Guarding the cars: asleep on the bonnet, the alarm goes off, he rolls off
    sc(51.54, 'sidlisko', [{'type': 'car', 'x': 0.5, 'y': 0.95, 's': 0.78, 'color': '#e9ecef'},
        P('hero', 0.7, 0.775, 0.26, pose='sleep', expr=[[None, 'sleep'], [54.0, 'scared']], rots=[[None, -82], [54.0, -82], [54.4, -150], [54.9, -260]],
          ys=[[54.0, 0.0], [54.3, -0.12], [54.9, 0.3]], out=55.0),
        E('💤', 0.6, 0.48, 0.07, 51.8, out=54.0, wobble=12), E('🚨', 0.5, 0.6, 0.08, 54.0, out=56.6, wobble=25, wobble_hz=14),
        S(54.0, 'horn'), S(54.6, 'horn'), S(55.0, 'thud')], {'gy': 0.58}),
    # 8. "I check for drug activity": magnifier on granny's shopping bag; the bag strikes back
    sc(56.72, 'sidlisko', [P('gran', 0.74, 0.98, 0.42, pose=[[None, 'stand'], [60.3, 'wave']], expr=[[None, 'deadpan'], [60.3, 'angry']], look=-0.6, flip=True),
        E('👜', 0.62, 0.78, 0.08, 56.9, rots=[[60.3, 0], [60.6, -130]], xs=[[60.3, 0.62], [60.6, 0.47]], ys=[[60.3, 0], [60.6, -0.3]], out=61.5),
        P('hero', 0.34, 0.98, 0.5, pose=[[None, 'point'], [60.6, 'flail']], expr=[[None, 'serious'], [60.6, 'pain']], rots=[[60.6, 0], [61.2, -80]], look=0.6),
        E('🔍', 0.5, 0.62, 0.08, 57.1, out=60.5, wobble=12), S(60.6, 'thud'), E('💫', 0.26, 0.62, 0.1, 60.8, spin=250)], {'gy': 0.58}),
    # 9. Martial arts... and the splits
    sc(61.98, 'sidlisko', [P('hero', 0.5, 0.98, 0.52, pose=[[None, 'talk'], [65.4, 'kick'], [69.1, 'splits']], expr=[[None, 'serious'], [65.4, 'angry'], [69.1, 'pain']], look=0.0),
        S(65.6, 'whoosh'), S(66.6, 'whoosh'), S(67.6, 'whoosh'), S(69.1, 'record_scratch'), S(69.3, 'glass_tinkle'), E('😵', 0.72, 0.44, 0.08, 69.4)], {'gy': 0.58}),
    # 10. "I'd call the police, I just help them": toy phone, and the police car splashes him
    sc(71.08, 'sidlisko', [P('hero', 0.42, 0.98, 0.52, pose=[[None, 'stand'], [74.38, 'phone'], [78.6, 'stand']], expr=[[None, 'deadpan'], [74.38, 'serious'], [78.6, 'sad']], look=0.3),
        E('☎️', 0.5, 0.52, 0.07, 74.4, out=78.4), {'type': 'car', 'x': 0.5, 'y': 0.99, 's': 0.62, 'color': '#1d3557', 'at': 77.8, 'anim': 'none', 'kf': {'dx': [[77.8, 1.2], [79.3, -1.3]]}},
        E('🚨', 0.5, 0.74, 0.07, 77.8, out=79.3, xs=[[77.8, 1.7], [79.3, -0.8]]), S(77.8, 'engine_pass'), S(78.5, 'whoosh'),
        {'type': 'steamburst', 'x': 0.42, 'y': 0.72, 's': 0.5, 'at': 78.5, 'out': 79.4, 'anim': 'none'},
        E('💧', 0.34, 0.5, 0.05, 78.7, ys=[[78.7, 0], [80.5, 0.3]]), E('💧', 0.5, 0.46, 0.04, 79.0, ys=[[79.0, 0], [80.5, 0.3]])], {'gy': 0.58}),
    # 11. The mayor pins on a medal
    sc(80.58, 'sidlisko', [P('mayor', 0.72, 0.98, 0.5, pose=[[None, 'stand'], [81.5, 'point']], expr='happy', look=-0.5, flip=True),
        P('hero', 0.34, 0.98, 0.5, pose=[[None, 'stand'], [82.0, 'hero']], expr=[[None, 'deadpan'], [82.0, 'proud']], look=0.4),
        E('🏅', 0.36, 0.7, 0.06, 82.0, anim='bounce'), S(82.0, 'ding')], {'gy': 0.58}),
    # 12. Carnival season: he marches with the parade (and waves goodbye)
    sc(83.92, 'sidlisko', [P('hero', 0.5, 0.98, 0.5, pose=[[None, 'march'], [88.4, 'wave']], expr=[[None, 'happy'], [88.4, 'proud']], xs=[[83.92, 0.2], [88.3, 0.55]], look=0.2),
        E('🎭', 0.12, 0.2, 0.11, 84.2, wobble=15), E('🎉', 0.86, 0.18, 0.11, 84.6, wobble=15), {'type': 'confetti', 'at': 84.3}, S(84.3, 'pop')], {'gy': 0.58}),
]
json.dump({'format': 'short', 'captions': True, 'caption_style': 'ig', 'caption_y': 0.86, 'progress': False, 'music': False, 'sting': False, 'tail': 0.8,
           'people': PEOPLE, 'scenes': scenes}, open('scenes.json', 'w'), ensure_ascii=False)
print(len(scenes))
