import sys,re,glob,os
D='/tmp/claude-0/s/012384828940/scratchpad/acc/tr/'
def say(show,name,ctx=0,mx=6):
    out=[]
    for f in sorted(glob.glob(D+show+'_*.txt')):
        t=open(f).read(); e=re.search(r's(\d+)e(\d+)',f); ms=list(re.finditer(r'(?<![A-Za-z])'+name+r'(?![A-Za-z])',t,re.I))
        if ms: out.append((f'{int(e[1])}x{int(e[2])}',len(ms),[re.sub(r'\s+',' ',t[max(0,m.start()-ctx):m.end()+ctx]) for m in ms[:mx]] if ctx else []))
    return out
if __name__=='__main__':
    show=sys.argv[1]; ctx=int(sys.argv[2])
    for n in sys.argv[3:]:
        r=say(show,n,ctx); print(f'# {n}:',' '.join(f'{e}({c})' for e,c,_ in r) or '-')
        if ctx: [print('   ',e,' | '.join(x)) for e,c,x in r[:4]]
