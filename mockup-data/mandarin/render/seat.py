# him in the chair: seat.man({'can':0..1 up at his mouth, 'look':0..1 round to us, 'up':0..1 hands up, 'open':mouth, 'lean':...}, q=hair)
from studio import *
MIX2=lambda a,b,t:np.array(a)*(1-t)+np.array(b)*t
def inflate(V,f,amt,fn):
    N=np.zeros_like(V); Q=f; n=np.cross(V[Q[:,2]]-V[Q[:,0]],V[Q[:,3]]-V[Q[:,1]]); [np.add.at(N,Q[:,i],n) for i in range(4)]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9; return V+N*(amt+fn(V))[:,None]
def part(V,rest,names,m,amt,fn,name):
    w=np.zeros(len(V)); ids=[i for i,n in enumerate(rig.N) if any(n.startswith(a) for a in names)]
    for c in range(4): w+=mh.SKW[:,c]*np.isin(mh.SKI[:,c],ids)
    k=mh.MAT==0; Q=mh.QUADS[k]; f=w[Q].mean(1)>.5; W=inflate(P(V),Q[f],amt,lambda v:fn(P(rest))); return sub(mesh(name,W,Q[f],M[m],uv=mh.UV[mh.UVI[k][f]].reshape(-1,2)),2)
def boot(V2,J2,s):
    # an army boot round his foot: its sole flat on the floor, rounded at the toe, laced up over the ankle and the trouser leg in its top
    k=lambda n:P(np.array([J2[n+'____head']]))[0]; an=k('foot.'+s); ids=[i for i,n in enumerate(rig.N) if n.startswith(('foot.'+s,'toe')) and n.split('____')[0].endswith(s)]; w=np.zeros(len(V2))
    for c in range(4): w+=mh.SKW[:,c]*np.isin(mh.SKI[:,c],ids)
    f=P(V2)[w>.6]; toe=f[np.argmin(f[:,1])]; heel=f[np.argmax(f[:,1])]; d=toe-heel; d[2]=0; L=np.linalg.norm(d); d/=L; v=np.array([-d[1],d[0],0]); z0=f[:,2].min()-.12; L+=.5; O=heel-d*.22; O[2]=z0
    def g(a,b):
        # b: from the sole's edge up over the vamp to the top of the shaft; a: round it
        t=a*6.2832; x=math.cos(t); y=math.sin(t); h=[0,.18,.42,.75,1.15,1.7,2.5]; x0=[0,0,.02,.05,.06,.07,.08]; x1=[1,1.02,1.0,.80,.58,.50,.50]; ww=[.50,.54,.54,.50,.44,.46,.50]; u=b*6; q=np.arange(7.); H=float(np.interp(u,q,h)); a0=float(np.interp(u,q,x0))*L; a1=float(np.interp(u,q,x1))*L; W=float(np.interp(u,q,ww)); c=(a0+a1)/2; r=(a1-a0)/2; e=abs(x)**.8*(1 if x>0 else -1); return tuple(O+d*(c+r*e)+v*(W*abs(y)**.8*(1 if y>0 else -1)*(1+.10*x))+np.array([0,0,H+.03*math.sin(b*40)*(b>.5)*(x>0)]))
    sub(sheet('boot',g,36,16,M['boot']),1); o=sheet('sole',lambda a,b:tuple(np.array(g(a,0))*1+np.array([0,0,-.14+.16*b])+0*d),36,2,M['rubber'])
    for i in range(6): b=.50+.075*i; tube('lace',[np.array(g(t/6.2832,b))+d*.02 for t in np.linspace(-.55,.55,7)],.028,M['rubber'])
def man(a,q=.5):
    g=lambda k,d=0.:a.get(k,d); up,look,cn,op,lean=g('up'),g('look'),g('can'),g('open'),g('lean'); SH={'expression/units/caucasian/mouth-open':op*.9,'expression/units/caucasian/eyebrows-left-up':.9*look,'expression/units/caucasian/eyebrows-right-up':.9*look,'expression/units/caucasian/eyebrows-left-down':-.55,'expression/units/caucasian/eyebrows-right-down':-.55,'expression/units/caucasian/eye-left-opened-up':.6*look,'expression/units/caucasian/eye-right-opened-up':.6*look}
    m={**MIX,**SCOWL}; [m.__setitem__(k,m.get(k,0)+v) for k,v in SH.items()]; V=mh.body(m); J=rig.joints(V); sl=-9-5*lean
    R0={'upperleg01.R':(-86,0,-13),'upperleg01.L':(-86,0,13),'lowerleg01.R':(84,0,9),'lowerleg01.L':(80,0,-9),'spine03':(sl*.5,0,0),'spine02':(sl*.5,0,0),'neck01':(8-10*cn*.6,26*look,0),'head':(6-13*cn*.8,20*look,0)}
    # arms: the can at his mouth and the other on the chair's arm, or both hands up between him and us
    sh=lambda e,w:(np.array(e),np.array(w)); e0,w0=sh((-2.45,3.3,.6),(-1.35,5.05,1.65)); e1,w1=sh((-2.6,3.1,.9),(-2.15,5.2,1.9)); dn=sh((-2.5,2.9,.7),(-1.75,4.3,2.3)); gd=g('guard')
    eR=MIX2(MIX2(dn[0],e0,cn),e1,up); wR=MIX2(MIX2(dn[1],w0,cn),w1,up); eL=MIX2((2.55,2.9,-.15),MIX2((2.75,3.1,.8),(2.5,3.3,.9),gd),up); wL=MIX2((1.95,2.1,1.95),MIX2((3.1,5.0,1.7),(2.0,5.45,1.95),gd),up)
    back=np.array([0,0,sl*.045]); PR=rig.arm(J,'R',eR,wR,lerp(2,-12,up),(lerp(4,-6,up),0,0),(50,58,38),(16,20),1); PL=rig.arm(J,'L',eL,wL,lerp(-20,-95,up),(lerp(20,-18,up),0,0),(lerp(28,10,up),lerp(34,12,up),14),(6,8),lerp(1,5,up)); V2,J2,Rm=rig.pose(V,{**R0,**PR,**PL}); W=P(V2)
    wr=lambda v:.06*np.sin(v[:,2]*5+2*np.sin(v[:,0]*4))*.5+.055*np.sin(v[:,2]*9+v[:,0]*7+2*np.sin(v[:,1]*5))+.07*np.abs(np.sin(v[:,2]*7+3*np.sin(v[:,0]*3+v[:,1]*4)))
    part(V2,V,['upperleg','lowerleg','pelvis','spine05'],'camo',.17,wr,'trousers'); [boot(V2,J2,s) for s in 'LR'];
    for s in 'LR': arms(V2,J2,s,True,True); sleeve(J2,s,.55,1.05)
    # the can, in the ring of his right hand
    k=lambda n:P(np.array([J2[n+'____head']]))[0]; c=(k('finger2-2.R')+k('finger5-2.R')+k('finger1-3.R')+k('finger3-1.R'))/4; d=k('finger2-1.R')-k('finger5-1.R'); can(c,d)
    # head: everything that grows on it, and his glasses pushed up
    cz_=P(np.array([J2['spine01____head']]))[0]; tl=math.radians(-sl*.9); front=lambda X:cz_[1]-(1.16-.22*np.clip(np.abs(X[:,:,0])/.8,0,1)**2)-(cz_[2]-X[:,:,2])*math.tan(tl)*1.0+9*ss(5.3,6.0,X[:,:,2]); HD=head(W)+hair(W,q,front,'beard'); HR=hair(P(V),q,None,'rest'); G=glasses(P(V)); hi=rig.N.index('head____head'); H3=Rm['head____head']; C=np.array([[1,0,0],[0,0,-1],[0,1,0.]]); Rw=C@H3@C.T; j0=P(rig.joints(V)[hi:hi+1])[0]; j1=P(np.array([J2['head____head']]))[0]; E=np.eye(4); E[:3,:3]=Rw; E[:3,3]=j1-Rw@j0; ear=Vector((0,-.2,7.42)); upG=Matrix.Translation(Vector((0,-.06,.10)))@Matrix.Translation(ear)@Matrix.Rotation(math.radians(-50),4,'X')@Matrix.Translation(-ear); bpy.context.view_layer.update(); group(G,Matrix(E.tolist())@upG); group(HR,Matrix(E.tolist()))
    # the coat's front and hood go with his chest; the rest of it falls from his shoulders, out round his legs, to the floor
    n0=set(bpy.data.objects); coat(.35); n1=[o for o in bpy.data.objects if o not in n0]; si=rig.N.index('spine01____head'); E2=np.eye(4); Rc=C@Rm['spine01____head']@C.T; b0=P(rig.joints(V)[si:si+1])[0]; b1=P(np.array([J2['spine01____head']]))[0]; E2[:3,:3]=Rc; E2[:3,3]=b1-Rc@b0; bpy.context.view_layer.update(); group(n1,Matrix(E2.tolist())); sy=b1[1]-b0[1]
    def robe(u,b):
        th=math.radians(lerp(25,335,u)); rx,fy,by,z=prof(b,[(0,1.5,.9,1.0,5.3),(.14,2.1,1.0,1.15,5.0),(.35,2.35,1.3,1.25,2.6),(.52,2.55,2.0,1.35,.3),(.64,2.75,3.1,1.4,-.9),(1,3.9,4.3,1.9,F+.08)]); ct=math.cos(th); w=ss(.3,.95,b); k=1+.05*w*math.sin(th*10+2*math.sin(b*4))+.035*w*noise(th*2.3,b*6); y=-(fy*ct if ct>0 else by*ct); return (rx*math.sin(th)*k,y*k+sy*(1-b)*1.0-.05,z+.04*noise(th*2,b*3)*(b<.97))
    sub(solid(sheet('robe',robe,110,56,M['coat']),.06),1); [tube('hem',[robe(e,b) for b in np.linspace(.12,1,30)],.035,M['trim']) for e in (0,1)]
