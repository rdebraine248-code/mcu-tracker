import json,re,glob,collections,unicodedata,os
S='/tmp/claude-0/s/012384828940/scratchpad/acc/'
d=json.load(open(S+'dump.json')); ep=json.load(open(S+'episodes.json')); ex=json.load(open(S+'extra.json')) if os.path.exists(S+'extra.json') else {}
def nz(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower(); s=re.sub(r"\(.*?\)",' ',s); s=re.sub(r"'s\b|s'\b",' ',s); s=re.sub(r'[^a-z0-9]+',' ',s); return ' '.join(w for w in s.split() if w not in('the','of','a','an','and','s'))
SKIP=re.compile(r'mention|background|footage|flag|screen|drawing|logo|photo|picture|poster|map|statue|deleted|illusion|toy|imagin|dream|sticker|book|comic|patch|painting|video|recording|reflection|hologram|vision|archive|indirect|cover|newspaper|graffiti|tattoo|name|figur|mural|costume|depict|joke|sign|merch|billboard|costum|image|voice only|simulat|model|replica',re.I)
def secs(x):
    m=re.search(r'\n==\s*Appearances\s*==(.*?)(\n==[^=]|\Z)',x,re.S); out={}
    if not m: return out
    for n,b in re.findall(r'\n===\s*([^=]+?)\s*===(.*?)(?=\n===|\Z)',m[1],re.S):
        L=[]
        for l in b.split('\n'):
            q=re.match(r'(\*+)\s*(.*)',l)
            if not q: continue
            t=q[2]; t=re.sub(r'<ref.*?(</ref>|/>)','',t); sm=' '.join(re.findall(r'<small>(.*?)</small>',t)); a=re.search(r'\[\[(?::?Category:)?([^\]|]+)(?:\|([^\]]+))?\]\]',t); nm=(a[1] if a else re.sub(r'<.*?>|\[|\]','',t)).strip(); nm2=(a[2] or '') if a else ''
            if nm: L.append((len(q[1]),nm.split('#')[0],nm2,sm))
        out[n]=L
    return out
SRC={}
for f in glob.glob(S+'wiki/*.txt'):
    x=open(f).read(); SRC[os.path.basename(f)[:-4]]=x
if __name__=='__main__':
    T=[t['t'] for t in d['T']]
    for s,P in ep.items(): print(s,len(P),collections.Counter(k for x in P.values() for k in secs(x)).most_common(8))
