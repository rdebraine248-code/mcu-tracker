# puts chosen emblems into index.html's EMBLEMS, their outlines written short.  python3 put.py ideas.json key=n key=n ...   (n: which idea, from 1)
import json,re,sys
R='/home/user/mcu-tracker/'
def num(v):
    s=('%.2f'%v).rstrip('0').rstrip('.')
    if s in('-0',''): s='0'
    return s.replace('0.','.',1) if s.startswith('0.') else s.replace('-0.','-.',1) if s.startswith('-0.') else s
def short(d):   # M stays absolute (the eggs split on it); everything after it is written from where the pen is
    tk=re.findall(r'[MLCAZHVQ]|-?\d*\.?\d+(?:e-?\d+)?',d); i=0; o=[]; x=y=sx=sy=0.; c=None
    if re.search(r'[a-z]',d.replace('e','')): return d
    def take(n):
        nonlocal i
        r=[float(t) for t in tk[i:i+n]]; i+=n; return r
    def out(k,v):
        s=k
        for j,a in enumerate(v): t=num(a); s+=('' if j==0 or t[0]=='-' else ' ')+t
        o.append(s)
    while i<len(tk):
        if tk[i] in 'MLCAZHVQ': c=tk[i]; i+=1
        if c=='Z': o.append('Z'); x,y=sx,sy; continue
        if c=='M': a=take(2); x,y=round(a[0],2),round(a[1],2); sx,sy=x,y; out('M',[x,y]); c='L'; continue
        if c=='L': a=take(2); dx,dy=round(a[0]-x,2),round(a[1]-y,2); x,y=round(x+dx,2),round(y+dy,2); (dx or dy) and out('l',[dx,dy])
        elif c=='H': a=take(1); dx=round(a[0]-x,2); x=round(x+dx,2); out('h',[dx])
        elif c=='V': a=take(1); dy=round(a[0]-y,2); y=round(y+dy,2); out('v',[dy])
        elif c in 'CQ':
            n=6 if c=='C' else 4; a=take(n); r=[round(a[j]-(y if j%2 else x),2) for j in range(n)]; x,y=round(x+r[-2],2),round(y+r[-1],2); out(c.lower(),r)
        elif c=='A': a=take(7); dx,dy=round(a[5]-x,2),round(a[6]-y,2); x,y=round(x+dx,2),round(y+dy,2); o.append('a%s %s %s %d %d %s %s'%(num(a[0]),num(a[1]),num(a[2]),a[3],a[4],num(dx),num(dy)))
    return ''.join(o)
def put(ideas,want):
    h=open(R+'index.html',encoding='utf-8').read(); L=h.split('\n'); n=next(i for i,l in enumerate(L) if l.startswith('const EMBLEMS = ')); s=L[n]; E,e=json.JSONDecoder().raw_decode(s[s.index('{'):]); tail=s[s.index('{')+e:]; a=len(s)
    for k,i in want.items():
        v=ideas[k][i-1]; E[k]={'g':v['g'],'l':[{**l,'d':short(l['d'])} for l in v['l']]}
    L[n]='const EMBLEMS = '+json.dumps(E,ensure_ascii=False)+tail; open(R+'index.html','w',encoding='utf-8').write('\n'.join(L)); print(len(want),'in;',a//1024,'->',len(L[n])//1024,'KB')
if __name__=='__main__':
    put(json.load(open(sys.argv[1])),{a.split('=')[0]:int(a.split('=')[1]) for a in sys.argv[2:]})
