# the box vote's page: python3 build.py SHOTS OUT (SHOTS: THEME-BOX.png from shot.js; themes shield hydra mystic wakanda tva, ffold and ffnew) -> OUT/index.html and OUT/THEME.js, that theme's pictures in one file
import sys, os, io, json, base64
from PIL import Image
S, O = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)) + '/'; N = dict(json.load(open(H + 'names.json')))
HY, MY = "HYDRA's", "Mystic Arts'"
# box: (whose picture the old one was too close to, the old one, the new one)
F = {
 'cx-iron-man': (MY, "The arc reactor and the helmet, side by side.", "Looking out through the helmet's eyes while he flies over the city."),
 'cx-black-widow': (HY, "The hourglass as two cones.", "Her Widow's Bite as a dial. Both needles all the way over make the hourglass."),
 'cx-s-h-i-e-l-d': (HY, "The Helicarrier.", "Lola, Coulson's flying car, with her wheels folded flat."),
 'cx-wanda-vision': (HY, "Westview inside the Hex, with a TV beside it.", "The card a TV station puts up when the show stops, with her crown and his stone in the middle."),
 'cx-shang-chi-the-ten-rings': (MY, "The ten rings in a row with a strike going through them.", "The ten rings as a maze, with the way in marked in red."),
 'cx-the-champions': (MY, "Their C in the middle and the members' emblems around it.", "Their C built out of Ms. Marvel's hard light, with her steps leading up to it."),
 'cx-the-defenders': (MY, "Four linked rings, one for each of them.", "A radio dial with four stations: Hell's Kitchen, Alias, Harlem and K'un-Lun."),
 'cx-werewolf-by-night': (MY, "The wolf in the full moon between two heartbeats.", "The countdown before an old black and white movie. Only the Bloodstone has color."),
 'ch-3': (HY, "HYDRA's mark hidden inside a signal.", "Three S.H.I.E.L.D. badges going through a scanner that shows what they really are."),
 'ch-11': (MY, "Every world feeding into one patched-together world.", "A map of the one world that's left. Every piece of it came from somewhere else."),
 'ch-pruned-timelines': (MY, "The timeline with branches breaking off it.", "Branches climbing toward the red line, each one stopped where it touches."),
 'ch-incursions': (MY, "Two worlds overlapping.", "Another Earth filling the sky, seen from the street."),
 'ch-the-fox-men': (HY, "Cerebro's walkway. HYDRA has it on the FoX-Men's character box.", "An X-ray of a hand with three claws in it."),
 'cx-the-avengers': ('', "The A on a drawing board, from the front and from the side.", "The STARK sign after New York, with only the A still lit."),
 'cx-captain-america': ('', "One throw of the shield, bouncing off everything.", "What the search crew found: the shield, a long way down in the ice."),
 'cx-hawkeye': ('', "Three shots, three ways around, one bullseye.", "One arrow and the trick tips he can put on it."),
 'cx-nick-fury': ('', "His pager calling Captain Marvel.", "An eye chart that spells Trust No One, with one good eye and one patch."),
 'cx-ant-man-the-wasp': ('', "The helmet shrinking five times, down to an atom.", "Both of their helmets, made of ants, with more on the way."),
 'cx-spider-man': ('', "Swinging home across the city.", "The Staten Island Ferry split in two, held together with webs."),
 'cx-black-panther-wakanda': ('', "Noise on one side of the mask and silence on the other.", "The heart-shaped herb."),
 'cx-falcon-winter-soldier': ('', "The wings and the arm.", "Their dog tags on one chain."),
 'cx-the-thunderbolts': ('', "The asterisk being scanned.", "Their asterisk as streets still lit while the Void takes the rest of the city."),
 'cx-the-fantastic-four': ('', "Their ship going around a black hole.", "H.E.R.B.I.E."),
 'cx-daredevil': ('', "Him listening to the whole city.", "His name in braille."),
 'cx-the-punisher': ('', "The skull and his ammunition on a light board.", "A wall shot full of holes, except for one shape."),
 'cx-moon-knight': ('', "The moon tonight and for the rest of the month.", "The night turned back. Every star moves and the moon stays."),
 'cx-pruned-characters': ('', "The timeline with everyone it left behind.", "The Void: a giant helmet, a leaning tower and the cloud that's coming for them."),
}
TH = [['shield', 'S.H.I.E.L.D.'], ['hydra', 'HYDRA'], ['mystic', 'Mystic Arts'], ['wakanda', 'Wakanda'], ['tva', 'TVA'], ['ff', 'Fantastic Four']]
label = lambda k: N[k] + (' (chapter)' if k.startswith('ch-') else '')
FF = [dict(k=k, n=label(k), old=o, new=w, copy=1 if c else 0, why=f"The old one was too close to {c} picture." if c else '') for k, (c, o, w) in F.items()]
ALL = [dict(k=k, n=n) for k, n in N.items() if k.startswith('cx-')]
os.makedirs(O, exist_ok=True); SZ = {}; tot = 0; B = {}; want = [('ffold', d['k']) for d in FF] + [('ffnew', d['k']) for d in FF] + [(t, d['k']) for d in ALL for t in ('shield', 'hydra', 'mystic', 'wakanda', 'tva', 'ffold')]
for t, k in dict.fromkeys(want):
    i = Image.open(f'{S}/{t}-{k}.png').convert('RGB'); i = i.crop((0, 0, i.width - (20 if t == 'mystic' else 0), i.height)); z = io.BytesIO(); i.save(z, 'WEBP', quality=80, method=6); B.setdefault(t, {})[k] = base64.b64encode(z.getvalue()).decode(); SZ[f'{t}-{k}'] = i.size
for t, v in B.items():
    f = f'{O}/{t}.js'; open(f, 'w').write(f'gotPics("{t}",' + json.dumps(v, separators=(',', ':')) + ');\n'); tot += os.path.getsize(f)
h = open(H + 'page.src.html').read().replace('/*DATA*/', json.dumps(dict(FF=FF, ALL=ALL, TH=TH, SZ=SZ), separators=(',', ':'), ensure_ascii=False).replace('<', '\\u003c')); assert '\u2014' not in h and '\u2013' not in h; open(O + '/index.html', 'w').write(h); print(len(FF), 'and', len(ALL), len(SZ), 'pictures', tot // 1024, 'KB')
