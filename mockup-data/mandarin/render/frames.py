# the whole thing, frame by frame at 12 a second: frames.py OUTDIR W H SPP HAIR PART/OF [ONLY like close:3,set:12]
import sys,os,time,json,math; sys.path.insert(0,__import__('os').environ['WORK']+'/mand')
FPS=12; CL,ST=3.95,3.05; s1=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
bump=lambda t,c,w:math.exp(-((t-c)/w)**2)
def say(t,beats): return min(1,sum(a*bump(t,c,.060) for c,a in beats))
L1=[(.20,.6),(.38,.9),(.58,1),(.76,.8),(.95,.7)]; L2=[(1.35,.6),(1.52,1),(1.70,.9),(1.90,1),(2.07,.7),(2.24,.8)]; L3=[(2.58,.7),(2.70,.6),(2.83,1),(2.95,.5),(3.07,.8),(3.18,.6),(3.30,1),(3.42,.5)]
def close_at(t):
    o=say(t,L1+L2+L3); hit=bump(t,.58,.13)+bump(t,1.90,.14)+1.3*bump(t,2.86,.15); a=dict(open=o,nod=3.2+3.4*hit+.5*math.sin(t*2.1),turn=18-8*s1(0,3.3,t)+1.2*math.sin(t*1.7),tilt=5.5-4*s1(1.1,2.7,t)+.8*math.sin(t*1.3+1),hx=.05*math.sin(t*1.9)+.10*s1(2.4,2.8,t),hz=.16*bump(t,.58,.16)+.14*bump(t,1.9,.17)+.34*s1(2.45,2.8,t)-.10*s1(3.0,3.4,t)+.03*math.sin(t*2.6),tw=-6*s1(2.4,2.8,t))
    if t>3.34: u=s1(3.34,3.58,t); cl=s1(3.72,3.82,t); a['slate']=[25*(1-cl)*(1+.06*math.sin(t*40)),.22-.02*cl,1.75+2.95*u-.07*bump(t,3.84,.05),-13+9*u]
    return a
F1=[(.96,1),(1.14,.9),(1.30,.5),(1.46,1)]; F2=[(2.02,1),(2.18,.6),(2.34,1),(2.52,.7)]
def set_at(t):
    up=s1(.66,.96,t); gd=s1(.70,.92,t)*(1-.92*s1(1.62,1.96,t)); return dict(can=1-.35*s1(.30,.6,t),look=s1(.26,.60,t),up=up,guard=gd,lean=s1(.62,.98,t)*(1-.55*s1(1.65,2.1,t))+.05*math.sin(t*9)*up,open=max(.15*s1(.35,.6,t),.9*say(t,F1+F2)))
def jobs(): return [('close',i,close_at(i/FPS)) for i in range(round(CL*FPS))]+[('set',i,set_at(i/FPS)) for i in range(round(ST*FPS))]
if __name__=='__main__':
    import shots; d,w,h,spp,q,pt=sys.argv[1:7]; os.makedirs(d,exist_ok=True); k,n=map(int,pt.split('/')); J=jobs(); 
    if len(sys.argv)>7: w0={tuple(x.split(':')) for x in sys.argv[7].split(',')}; J=[j for j in J if (j[0],str(j[1])) in w0]
    # spread out, so a look at any time shows the whole of it thinly and not only its start
    for j,(s,i,a) in enumerate(J):
        if j%n!=k: continue
        o=f'{d}/{s}{i:03d}.png'
        if os.path.exists(o): continue
        t=time.time(); (shots.close if s=='close' else shots.sets)(o,int(w),int(h),int(spp),float(q),a); print(s,i,'%.1f'%(time.time()-t),flush=True)
