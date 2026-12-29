# The Earth number of every file that had none (the ones written since November, and this check's), into network/rel/uni/earth/earths.json. Safe to run again: starts from the
# list as committed at BASE. Run after merge.py. A file's Earth is its titles' Earth; where a title mixes several, WHO or the id's ending says which.
# (Marvel Database, 29 December 2026: "Season 7 1" to "Season 7 13" of Agents of S.H.I.E.L.D. for the people of S7; "Name (Earth-N)" pages for the What If...? ones)
import json, os, re, subprocess, collections
H = os.path.dirname(os.path.abspath(__file__)) + '/'; R = H + '../../../'; P = 'mockup-data/network/rel/uni/earth/earths.json'
E = json.loads(subprocess.run(['git', 'show', '33c1f7b:' + P], cwd=R, capture_output=True, check=True).stdout.decode('utf8')); had = len(E)
D = json.load(open(os.environ['DUMP']) if os.environ.get('DUMP') else __import__('gzip').open(os.path.dirname(os.path.abspath(__file__)) + '/kit/dump_base.json.gz', 'rt', encoding='utf8'))
ALL = [(f['k'], f['id'], bool(f['grp']), [s[0] for s in f['steps']]) for f in D['files']]
for q, L in json.load(open(H + '../../answers_fix.json')).items():
    if q in 'TAC': ALL += [(q, o['add']['id'], bool(o['add'].get('grp')), [s[1] for s in o['add']['st']]) for o in L if o.get('q') == 'gaps1229' and 'add' in o]
T = {}
for n, ts in {'92131': "X-Men: The Animated Series|X-Men '97|Spider-Man (1994)", '6799': 'Spider-Man (1967)', '26496': 'The Spectacular Spider-Man', '751263': 'Spider-Man Unlimited', '86445': 'Your Friendly Neighborhood Spider-Man',
    '96283': 'Spider-Man (2002)|Spider-Man 2|Spider-Man 3', '120703': 'The Amazing Spider-Man|The Amazing Spider-Man 2', '688B': 'Venom|Venom: Let There Be Carnage|Venom: The Last Dance|Morbius|Madame Web|Kraven the Hunter', '1610B': 'Spider-Man: Into the Spider-Verse',
    '62533': 'Spider-Noir', '26320': 'Blade|Blade II|Blade: Trinity|Blade: The Series', '701306': 'Daredevil (2003)|Elektra', '58732': 'The Punisher (2004)', '121698': 'Fantastic Four (2005)|Fantastic Four: Rise of the Silver Surfer',
    '199999': 'Cloak & Dagger|Runaways|Inhumans|Agents of S.H.I.E.L.D.|Agents of S.H.I.E.L.D.: Slingshot', '16828': 'Team Thor, Team Thor: Part 2 & Team Darryl', '89521': 'Marvel Zombies', '41578': 'X-Men (2000)|X2|X-Men: The Last Stand|X-Men Origins: Wolverine|The Wolverine|X-Men: First Class|The New Mutants',
    '10005': 'X-Men: Apocalypse|Dark Phoenix|Deadpool|Deadpool 2', '17315': 'Logan'}.items():
    for t in ts.split('|'): T[t] = n
END = {'mightiest': '51825', 'killmonger': '32938', 'casino': '625', 'nova': '625', 'emergence': 'TRN1494', 'mech': 'TRN1491', '1991': 'TRN1493', '1872': 'TRN1495', 'christmas': 'TRN1090', 'conquistador': '43166', 'chronicom': '199999', 'trn': '10005', 'hollywood': 'TRN1492', 'carter': '82111'}
WHO = {'by-atahraks': '43166', 'by-jiayi': 'TRN1092', 'by-zombie-khonshu': '89521', 'by-st-brandon-gamble': '19859', 'by-st-ford': '19859', 'by-st-li': '19859', 'by-st-roxy-glass': '19859', 'by-st-durant': '19859', 'by-st-kimball': '19859',
    'sv-c-weber': '1610B', 'sv-calleros': '1610B', 'sv-vanessa-fisk-itsv': '1610B', 'sv-atsv-hobie-guitar': '138B', 'sv-atsv-jess-motorcycle': '332', **json.load(open(H + 'earth_who.json'))}
GUEST = re.compile(r'Avengers: Doomsday|Deadpool & Wolverine|No Way Home|Multiverse of Madness|Secret Wars')   # titles people visit from their own world
base = lambda t: re.sub(r' S\d.*$', '', re.sub(r'#.*', '', t or ''))
# Sacred Timeline files (no sv-, fox-, pr- or by- in front) are on Earth-199999 unless WHO says otherwise: Doom, the Four and their things are Earth-828's, and "null" is a world never numbered
for i, w in WHO.items():
    if not re.match(r'(sv|fox|pr|by)-', i) and w != 'none': E[i] = {'earth': None if w == 'null' else 'Earth-' + w, 'source': 'gaps1229/earths.py: ' + ('none: its world is never numbered' if w == 'null' else 'its world, by the Marvel Database')}
left = []; n = collections.Counter()
for k, i, grp, ts in ALL:
    if i in E or grp or not re.match(r'(sv|fox|pr|by)-', i): continue
    w = WHO.get(i) or next((v for s, v in END.items() if i.startswith('by-') and i.endswith('-' + s)), None); L = {base(t) for t in ts}
    if not w: S = {T.get(t) for t in L if not GUEST.search(t)}; w = S.pop() if len(S) == 1 else None
    if w == 'none': continue
    if not w: left.append((k, i, sorted(L))); continue
    E[i] = {'earth': 'Earth-' + w, 'source': 'gaps1229/earths.py: ' + ('its world, by the Marvel Database' if i in WHO or i.startswith('by-') else "its titles' Earth")}; n[k] += 1
json.dump(E, open(R + P, 'w'), ensure_ascii=False, indent=1); print(had, 'had one;', dict(n), 'filled in;', len(left), 'left'); [print(' ', *x) for x in left]
