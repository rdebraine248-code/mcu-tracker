# entries with no place that name one: the pin's own name (or a listed other name) stands in the entry, the pin has an entry for the same title
# (and, in a show, the same or an unknown episode). Prints candidates; the hand-picked ones go in pick2.txt -> tags.json
import json, re, os, subprocess, collections
H = os.path.dirname(os.path.abspath(__file__)) + '/'; MD = H + '../../'
js = r"""const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8').split('\n');const g=(h,e)=>{const a=s.findIndex(l=>l.startsWith(h));let b=a;while(!(s[b]===e))b++;return s.slice(a,b+1).join('\n')};
const A=new Function(g('const ATLAS = {',']};')+';return ATLAS')(),U=new Function(g('const ATLAS_UNI = {','};')+';return ATLAS_UNI')();const o=[];
for(const v of Object.keys(A)) (A[v]||[]).forEach(p=>{if(p.id)o.push([p.id+'|'+v+'|',p.n,p.r||'',p.e||[]])});
for(const k of Object.keys(U)) (U[k].places||[]).forEach(p=>o.push([p.id+'|uni|'+k,p.n,p.r||'',p.e||[]]));console.log(JSON.stringify(o))"""
P = json.loads(subprocess.run(['node', '-e', js, H + '../../../index.html'], capture_output=True, text=True, check=True).stdout)
D = json.load(open('/tmp/claude-0/s/012384828940/scratchpad/acc/dump.json')); at = json.load(open(MD + 'at_case.json')); ET = json.load(open(MD + 'ep_tags.json'))['st']
new = {o['add']['id'] for tg in 'AT' for o in json.load(open(MD + 'answers_fix.json'))[tg] if o.get('q') == 'unfiled' and 'add' in o}
base = lambda t: re.sub(r' S\d+(?:[–-]S?\d+)?$', '', re.sub(r'#\d+$', '', t)); ART = re.compile(r'^(the|a|an) ', re.I)
bt = collections.defaultdict(list)
for k, n, r, e in P:
    for x in e: bt[base(x[0])].append((k, n, r, x))
tot = un = 0; out = {}
for f in D['files']:
    if f['k'] not in 'AT': continue
    c = collections.Counter()
    for j, s in enumerate(f['steps']):
        t = s[4] or s[0]; i = c[t]; c[t] += 1; key = f"{f['k']}:{f['id']}:{j}"
        if at.get(key, {}).get('at'): continue
        un += 1; ep = ET.get(f"{f['k']}:{f['id']}", {}).get(f'{t}|{i}', 0) or 0
        for k, n, r, x in bt.get(base(t), []):
            names = {ART.sub('', n)} | {ART.sub('', q.strip()) for q in str(x[1] if len(x) > 1 else '').split(',')[:1] if q.strip()}
            hit = [q for q in names if len(q) > 3 and re.search(r'\b' + re.escape(q) + r'\b', s[1])]
            if not hit: continue
            q = re.search(r'#(\d+)$', x[0]); xe = int(q[1]) if q else 0
            out.setdefault((key, k), [s[1], f['n'], t, ep, hit[0], set(), f['id'] in new])[5].add(xe)
if __name__ == '__main__':
    L = [(kk, v) for kk, v in out.items()]
    good = [(kk, v) for kk, v in L if not v[3] or 0 in v[5] or v[3] in v[5]]
    print('no place:', un, '| candidates', len(L), '| with the episode agreeing', len(good), '| files', len({kk[0] for kk, _ in good}))
    json.dump([[*kk, *v[:5], sorted(v[5]), v[6]] for kk, v in good], open('/tmp/claude-0/s/012384828940/scratchpad/pl.json', 'w'), ensure_ascii=False)
    print(collections.Counter(v[4] for _, v in good).most_common(60))
