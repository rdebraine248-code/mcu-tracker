# What the app already has. Usage:
#   python3 app.py who "TITLE" [...]     everyone with a file who is in that title: id = name [Compound A / Raft T] {group}
#   python3 app.py show id [...]         full existing file(s), as the app shows them (steps with their exact title strings, episodes)
#   python3 app.py find "regex" [...]    names (any staged name or alias) that match, with ids and titles
#   python3 app.py item "regex" [...]    Collection items that match, with their steps
#   python3 app.py titles "regex"        exact title strings
import json, re, sys
D = json.load(open('/tmp/claude-0/s/012384828940/scratchpad/acc/dump.json')); MD = '/home/user/mcu-tracker/mockup-data/'
ET = json.load(open(MD + 'ep_tags.json'))['st']; F = D['files']
def base(t): t = t or ''; t = re.sub(r'#\d+$', '', t); t = re.sub(r' S\d+(?:[–-]S?\d+)?$', '', t); return re.sub(r' \((Post|Mid)-Credits Scene\)$', '', t)
def grp(f):
    t = f.get('tm') or ''; return t if isinstance(t, str) else ' > '.join(x[0] for x in t) if t else ''
c, *a = sys.argv[1:]
if c == 'who':
    for t in a:
        L = [f for f in F if f['k'] in 'AT' and any(base(s[4]) == t or base(s[0]) == t or s[0] == t for s in f['steps'])]
        print(f'## {t}: {len(L)} files\n' + '\n'.join(f"{f['id']} = {f['n']} [{f['k']}] {{{grp(f)}}}" for f in L))
if c == 'show':
    for i in a:
        for f in F:
            if f['id'] == i:
                print(json.dumps({'tg': f['k'], 'id': i, 'n': f.get('names'), 'k': f.get('kl'), 'tm': f.get('tm'), 'alias': f.get('al'), 'st': [[s[1], s[4], s[2]] + ([s[3]] if s[3] else []) for s in f['steps']], 'ep': ET.get(f['k'] + ':' + i)}, ensure_ascii=False, indent=1))
if c in ('find', 'item'):
    for q in a:
        r = re.compile(q, re.I); print('##', q)
        for f in F:
            if (f['k'] == 'C') != (c == 'item'): continue
            if any(r.search(str(x)) for x in [f['n'], f['id'], *(f.get('names') or []), *[y for y in f.get('al') or [] if y]]) or c == 'item' and any(r.search(s[1]) for s in f['steps']):
                print(' ', f['id'], '=', f['n'], f"[{f['k']}]", '|', f.get('kl'), '|', [(s[4], s[1], s[2], s[3]) for s in f['steps']] if c == 'item' else sorted({s[4] for s in f['steps']}))
if c == 'titles':
    for t in json.load(open(MD + 'alltitles.json')):
        if re.search(a[0], t, re.I): print(t)
