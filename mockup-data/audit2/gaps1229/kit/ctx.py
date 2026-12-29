# ctx.py show ep name [width] : contexts around a name in an episode, merged windows
import sys,re
D='/tmp/claude-0/s/012384828940/scratchpad/acc/tr/'
def ctx(show,ep,name,w=350,mx=4):
    s,e=ep.split('x'); t=re.sub(r'\s+',' ',open(f'{D}{show}_s{int(s):02d}e{int(e):02d}.txt').read())
    sp=[]
    for m in re.finditer(r'(?<![A-Za-z])(?:'+name+r')(?![A-Za-z])',t,re.I):
        a,b=max(0,m.start()-w),m.end()+w
        if sp and a<=sp[-1][1]: sp[-1][1]=b
        else: sp.append([a,b])
    return [t[a:b] for a,b in sp[:mx]]
if __name__=='__main__':
    for q in sys.argv[1:]:
        show,ep,name,*r=q.split('/'); w=int(r[0]) if r else 350
        for x in ctx(show,ep,name,w): print(f'## {ep} {name}:',x,'\n')
