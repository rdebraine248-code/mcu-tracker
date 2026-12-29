# A second look at a reader's findings: does each quote in "problem" really stand in a transcript on disk? python3 quotes.py dc1 dc2 ... prints each wrong line with the share of its quotes found, lowest first
import json, re, glob, sys, os
norm = lambda t: re.sub(r'[^a-z0-9 ]', '', re.sub(r'\s+', ' ', re.sub(r'\([A-Z][A-Z \']+\)|\b[A-Z]{3,}:', ' ', t).lower().replace('-', ' '))).strip()
TR = ' '.join(norm(open(f, encoding='utf8', errors='replace').read()) for f in glob.glob('/tmp/claude-0/s/012384828940/scratchpad/acc/tr/*.txt')); TR = re.sub(r' +', ' ', TR)
import urllib.request, urllib.parse; from concurrent.futures import ThreadPoolExecutor
CF = 'wikiquotes.json'; C = json.load(open(CF)) if os.path.exists(CF) else {}   # a quote not in a transcript is looked up whole in the wikis' own search (kept, so a second run asks nothing twice)
def wiki(z):
    if z in C: return C[z]
    w = ' '.join(re.sub(r'["“”]', ' ', z).split()[:14])
    for site in ('marvelcinematicuniverse', 'marvel', 'marvel-movies', 'marvelanimated', 'marvel-90s-cartoons', 'spiderman'):
        try:
            r = json.load(urllib.request.urlopen(urllib.request.Request(f'https://{site}.fandom.com/api.php?' + urllib.parse.urlencode(dict(action='query', list='search', srsearch='"' + w + '"', srlimit=1, format='json')), headers={'User-Agent': 'research/1.0'}), timeout=12))
            if r['query']['searchinfo'].get('totalhits', len(r['query']['search'])) if 'searchinfo' in r['query'] else r['query']['search']: C[z] = site + ': ' + r['query']['search'][0]['title']; return C[z]
        except Exception: pass
    C[z] = ''; return ''
for k in sys.argv[1:]:
    if not os.path.exists(f'OUT_{k}.json'): continue
    S = {x['n']: x for x in json.load(open(f'SAMPLE_{k}.json'))}; L = []
    for y in json.load(open(f'OUT_{k}.json')):
        if y['verdict'] != 'wrong': continue
        P = y.get('problem', '') + ' ' + ' '.join(l.get('problem', '') for l in y.get('lines', []) if isinstance(l, dict)); q = [z for z in re.findall(r'"([^"]{12,})"', P) + re.findall(r"'((?:[^']|(?<=\w)'(?=\w)){12,})'", P)]
        parts = [p for z in q for p in re.split(r'\.\.\.|/|\[.*?\]', z) if len(norm(p)) > 11]; hit = [norm(p) in TR for p in parts]; miss = [p.strip() for p, h in zip(parts, hit) if not h and len(p.split()) > 4]; WK = list(ThreadPoolExecutor(4).map(wiki, miss)); found = {m for m, w in zip(miss, WK) if w}; hit = [h or p.strip() in found for p, h in zip(parts, hit)]; L.append((sum(hit), len(hit), y['n'], S[y['n']].get('id') or S[y['n']].get('ids') or S[y['n']].get('file'), [p[:70] for p, h in zip(parts, hit) if not h][:3]))
    print('##', k); [print(f'  {a}/{b}', n, i, m if a == 0 else '') for a, b, n, i, m in sorted(L)]

json.dump(C, open(CF, 'w'), ensure_ascii=False, indent=0)
