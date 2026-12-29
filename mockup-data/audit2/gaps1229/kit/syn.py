# syn.py "TITLE" SxE "regex" : sentences of the Marvel Database synopsis that mention something (with neighbours)
import json,re,sys
md=json.load(open('mdall.json'))
def syn(t):
    out=''
    for m in re.finditer(r'\| *Synopsis\d*\s*=\s*(.*?)(?=\n\| *[A-Z][A-Za-z0-9]+\s*=)',t,re.S): out+=' '+m[1]
    s=re.sub(r'<ref.*?(</ref>|/>)','',out,flags=re.S); s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s); s=re.sub(r'\{\{[^{}]*\}\}|\'\'+','',s); return re.sub(r'\s+',' ',s)
def title(t):
    m=re.search(r'\| *(?:EpisodeTitle|StoryTitle1?|Title)\s*=\s*(.*)',t); return m[1].strip() if m else '?'
if __name__=='__main__':
    T,E,R=sys.argv[1:4]
    for p,t in md[T].items():
        q=re.search(r'(\d+) (\d+)$',p); e=f'{q[1]}x{q[2]}' if q else '1'
        if E!='*' and e not in E.split(','): continue
        s=syn(t); S=re.split(r'(?<=[.!?]) ',s); keep=set()
        for i,x in enumerate(S):
            if re.search(R,x): keep|={i,i+1}
        print(f'== {e} {title(t)} ({len(s)}):',' '.join(S[i] for i in sorted(keep) if i<len(S))[:1100])
