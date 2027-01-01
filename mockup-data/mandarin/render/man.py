# He's sculpted from the open human model, with hair grown strand by strand, his glasses, and the coat with the hood collar. Units: decimetres; x to his left (our right), y away from us, z up. From the frames in ../md: dl/a5, bd/IronMan3-5, bd/Iron-Man-3-Official-Mandarin, fg2/09
import sys; sys.path[:0]=[__import__('os').environ['WORK']+'/mand',__import__('os').environ['WORK']+'/bl',__import__('os').environ['WORK']+'/py']
import bpy,numpy as np,mh,math,rig
from mathutils import Vector,kdtree
R=np.random.default_rng(3)
MIX={'macrodetails/caucasian-male-old':.85,'macrodetails/caucasian-male-young':.15,'macrodetails/universal-male-old-averagemuscle-averageweight':.85,'macrodetails/universal-male-young-averagemuscle-averageweight':.15,
 'head/head-age-more':.65,'head/head-square':.25,'head/head-scale-horiz-more':.55,'head/head-scale-vert-less':.35,'head/head-fat':.22,'nose/nose-hump-morehump':.55,'nose/nose-scale-vert-incr':.35,'nose/nose-scale-depth-incr':.35,'nose/nose-point-down':.35,'nose/nose-width2-max':.1,
 'ears/l-ear-size-big':.9,'ears/r-ear-size-big':.9,'ears/l-ear-wing-out':.45,'ears/r-ear-wing-out':.45,'cheek/l-cheek-bones-out':.4,'cheek/r-cheek-bones-out':.4,'cheek/l-cheek-volume-deflate':.45,'cheek/r-cheek-volume-deflate':.45,
 'eyes/l-eye-bag-max':.5,'eyes/r-eye-bag-max':.5,'mouth/mouth-laugh-lines-out':.9,'chin/chin-prominent-more':.2,'forehead/forehead-trans-depth-backward':.2}
SCOWL={'expression/units/caucasian/eyebrows-left-down':.55,'expression/units/caucasian/eyebrows-right-down':.55}
P=lambda v:np.stack([v[:,0],-v[:,2],v[:,1]],1)
def raw(expr={}): return mh.body({**MIX,**SCOWL,**expr})
def shape(expr={}): return P(raw(expr))
BW=[rig.N.index(n+'____head') for n in rig.N if not n.endswith('____head')]
def mesh(name,v,f,mat=None,smooth=True,uv=None):
    m=bpy.data.meshes.new(name); m.from_pydata(np.asarray(v).tolist(),[],[list(map(int,q)) for q in f]); 
    if uv is not None: l=m.uv_layers.new(name='uv'); l.data.foreach_set('uv',np.asarray(uv,float).ravel())
    if smooth: m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    m.update(); o=bpy.data.objects.new(name,m); bpy.context.scene.collection.objects.link(o)
    if mat: m.materials.append(mat)
    return o
def mat(name,build):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); out=n.nodes.new('ShaderNodeOutputMaterial'); s=build(n,lambda t,**k:node(n,t,**k)); n.links.new(s,out.inputs['Surface']); return m
def node(n,t,**k):
    x=n.nodes.new(t)
    for a,b in k.items():
        if a.startswith('_'): setattr(x,a[1:],b)
        else:
            i=x.inputs[int(a[1:])] if a[0]=='i' and a[1:].isdigit() else x.inputs[a.replace('__',' ')]
            if isinstance(b,bpy.types.NodeSocket): n.links.new(b,i)
            else: i.default_value=b
    return x
def sub(o,n=2): m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=n; return o
def solid(o,t,off=0): m=o.modifiers.new('t','SOLIDIFY'); m.thickness=t; m.offset=off; return o
# ---- materials
SKIN=mh.P+'public/data/skins/old_caucasian_male/textures/old_lightskinned_male_diffuse.png'
def skin(n,N):
    im=bpy.data.images.load(SKIN,check_existing=True); t=N('ShaderNodeTexImage',_image=im); g=N('ShaderNodeObjectInfo'); c=N('ShaderNodeTexCoord'); hs=N('ShaderNodeHueSaturation',Saturation=1.0,Value=.60,Color=t.outputs['Color'])
    fine=N('ShaderNodeTexNoise',Vector=c.outputs['Object'],Scale=38.,Detail=6.,Roughness=.7); pore=N('ShaderNodeTexVoronoi',Vector=c.outputs['Object'],Scale=70.)
    b1=N('ShaderNodeBump',Strength=1.,Distance=.085,Height=t.outputs['Color']); b2=N('ShaderNodeBump',Strength=.5,Distance=.03,Height=fine.outputs[0],Normal=b1.outputs[0]); b3=N('ShaderNodeBump',Strength=.25,Distance=.008,Height=pore.outputs[0],Normal=b2.outputs[0])
    return N('ShaderNodeBsdfPrincipled',**{'Base__Color':hs.outputs[0],'Roughness':.36,'Subsurface__Weight':.12,'Subsurface__Radius':(.1,.035,.015),'Subsurface__Scale':.6,'Specular__IOR__Level':.55,'Normal':b3.outputs[0]}).outputs[0]
def hairmat(mel,grey): 
    def f(n,N): h=N('ShaderNodeHairInfo'); r=N('ShaderNodeMapRange',Value=h.outputs['Random'],**{'i1':1-grey,'i2':1.,'i3':mel,'i4':.22}); return N('ShaderNodeBsdfHairPrincipled',_model='CHIANG',_parametrization='MELANIN',Melanin=r.outputs[0],Roughness=.17,**{'Melanin__Redness':.12,'Radial__Roughness':.42,'Random__Roughness':.2}).outputs[0]
    return f
def damask(path,n=512):
    # two leaves and a stem to a tile, mirrored and dropped by half: white is the raised thread
    from PIL import Image,ImageDraw,ImageFilter
    k=3; im=Image.new('L',(n*k,n*k),0); d=ImageDraw.Draw(im); T=n*k
    def leaf(x,y,a,L,w):
        P=[]; 
        for sd in (1,-1):
            for t in (np.linspace(0,1,40) if sd>0 else np.linspace(1,0,40)): b=w*math.sin(math.pi*t**.8)*(1+.18*math.sin(t*19)); u,v=t*L,sd*b+.10*L*math.sin(t*3.1); P.append((x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a)))
        for ox in (-T,0,T):
            for oy in (-T,0,T): d.polygon([(px+ox,py+oy) for px,py in P],fill=255); d.line([(x+ox,y+oy),(x+ox+.86*L*math.cos(a),y+oy+.86*L*math.sin(a))],fill=0,width=int(5*k))
    # a peony and a curling stem to each half tile, as woven brocade has them
    def dot(x,y,r,fill=255): [d.ellipse([x-r+ox,y-r+oy,x+r+ox,y+r+oy],fill=fill) for ox in (-T,0,T) for oy in (-T,0,T)]
    for q,(cx,cy) in enumerate(((.25,.25),(.75,.75))):
        cx*=T; cy*=T; g=1 if q else -1
        for ring,(m,R1,r1) in enumerate(((9,.115,.040),(7,.068,.034),(4,.026,.024))):
            for e in range(m): a=e*6.2832/m+ring*.4; x,y=cx+R1*T*math.cos(a),cy+R1*T*math.sin(a); dot(x,y,(r1+.007)*T,0); dot(x,y,r1*T)
        P=[(cx+g*(.14+.13*t+.05*math.sin(t*5))*T,cy+(.10-.34*t+.10*math.sin(t*4.4))*T) for t in np.linspace(0,1,60)]
        for ox in (-T,0,T):
            for oy in (-T,0,T): d.line([(x+ox,y+oy) for x,y in P],fill=255,width=int(.012*T),joint='curve')
        for t,a,L in ((.12,.9,.13),(.34,-2.4,.12),(.55,.3,.13),(.8,-2.2,.11),(.98,-.9,.10)): x,y=P[int(t*59)]; leaf(x,y,a if g>0 else math.pi-a,L*T,.030*T)
        P=[(cx-g*(.13+.10*t)*T-g*.05*T*(1-t)*math.sin(t*9),cy+(.05+.17*t)*T+.05*T*(1-t)*math.cos(t*9)) for t in np.linspace(0,1,60)]
        for ox in (-T,0,T):
            for oy in (-T,0,T): d.line([(x+ox,y+oy) for x,y in P],fill=255,width=int(.010*T),joint='curve')
        for t,a in ((.3,2.6),(.6,.4),(.95,1.7)): x,y=P[int(t*59)]; leaf(x,y,a if g<0 else math.pi-a,.10*T,.026*T)
    im.resize((n,n),Image.LANCZOS).save(path)
def cloth(col,gold,rep,rough=.6,metal=0.,gr=None,asp=1.):
    def f(n,N):
        fn=__import__('os').environ['WORK']+'/mand/damask.png'; import os; os.path.exists(fn) or damask(fn)
        c=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping',Vector=c.outputs['UV'],Scale=(rep*asp,rep,1)); im=bpy.data.images.load(fn,check_existing=True); im.colorspace_settings.name='Non-Color'; t=N('ShaderNodeTexImage',_image=im,Vector=mp.outputs[0]); th=N('ShaderNodeTexNoise',Vector=c.outputs['Object'],Scale=26.,Detail=5.); wear=N('ShaderNodeTexNoise',Vector=c.outputs['Object'],Scale=1.3,Detail=4.)
        w=N('ShaderNodeMapRange',Value=wear.outputs[0],**{'i1':.36,'i2':.62}); k=N('ShaderNodeMath',_operation='MULTIPLY',i0=t.outputs['Color'],i1=w.outputs[0]); mx=N('ShaderNodeMix',_data_type='RGBA',**{'i0':k.outputs[0],'i6':col,'i7':gold}); b=N('ShaderNodeBump',Strength=.35,Distance=.012,Height=t.outputs['Color']); b2=N('ShaderNodeBump',Strength=.45,Distance=.012,Height=th.outputs[0],Normal=b.outputs[0]); ro=N('ShaderNodeMapRange',Value=k.outputs[0],**{'i3':rough,'i4':gr or rough*.7}); me=N('ShaderNodeMath',_operation='MULTIPLY',i0=k.outputs[0],i1=metal)
        return N('ShaderNodeBsdfPrincipled',**{'Base__Color':mx.outputs[2],'Roughness':ro.outputs[0],'Metallic':me.outputs[0],'Sheen__Weight':.3,'Normal':b2.outputs[0]}).outputs[0]
    return f
def foil(n,N):
    c=N('ShaderNodeTexCoord').outputs['Object']; a=N('ShaderNodeTexNoise',Vector=c,Scale=9.,Detail=9.,Roughness=.72); v=N('ShaderNodeTexVoronoi',Vector=a.outputs['Color'],Scale=9.,_feature='DISTANCE_TO_EDGE'); k=N('ShaderNodeMapRange',Value=a.outputs[0],**{'i1':.49,'i2':.57}); mx=N('ShaderNodeMix',_data_type='RGBA',**{'i0':k.outputs[0],'i6':(.030,.019,.009,1),'i7':(.42,.255,.095,1)}); b=N('ShaderNodeBump',Strength=.9,Distance=.03,Height=v.outputs[0]); b2=N('ShaderNodeBump',Strength=.7,Distance=.03,Height=a.outputs[0],Normal=b.outputs[0]); ro=N('ShaderNodeMapRange',Value=k.outputs[0],**{'i3':.8,'i4':.30}); return N('ShaderNodeBsdfPrincipled',**{'Base__Color':mx.outputs[2],'Metallic':k.outputs[0],'Roughness':ro.outputs[0],'Normal':b2.outputs[0]}).outputs[0]
metal=lambda col,r:(lambda n,N:N('ShaderNodeBsdfPrincipled',**{'Base__Color':col,'Metallic':1.,'Roughness':r}).outputs[0])
def lens(n,N): g=N('ShaderNodeBsdfGlossy',Roughness=.04,Color=(.9,.9,.9,1)); t=N('ShaderNodeBsdfTransparent',Color=(.045,.036,.034,1)); f=N('ShaderNodeFresnel',IOR=1.9); return N('ShaderNodeMixShader',i0=f.outputs[0],i1=t.outputs[0],i2=g.outputs[0]).outputs[0]
M={}
def mats(): M.update(skin=mat('skin',skin),beard=mat('beard',hairmat(.992,.10)),hair=mat('hair',hairmat(.955,.30)),coat=mat('coat',cloth((.040,.066,.022,1),(.135,.17,.062,1),4.,.55,.25,.4,asp=2.)),flare=mat('flare',cloth((.040,.066,.022,1),(.135,.17,.062,1),2.5,.55,.25,.4)),lapel=mat('lapel',foil),lining=mat('lining',cloth((.012,.012,.010,1),(.02,.019,.014,1),3.,.8)),tunic=mat('tunic',cloth((.030,.026,.018,1),(.20,.14,.05,1),3.,.65,.3,.45)),gold=mat('gold',metal((.78,.55,.24,1),.27)),trim=mat('trim',metal((.55,.42,.2,1),.42)),lens=mat('lens',lens),stone=mat('stone',lambda n,N:N('ShaderNodeBsdfPrincipled',**{'Base__Color':(.01,.012,.011,1),'Roughness':.12}).outputs[0]),eye=mat('eye',lambda n,N:N('ShaderNodeBsdfPrincipled',**{'Base__Color':(.5,.47,.43,1),'Roughness':.1}).outputs[0]),iris=mat('iris',lambda n,N:N('ShaderNodeBsdfPrincipled',**{'Base__Color':(.02,.012,.008,1),'Roughness':.05}).outputs[0]))
# ---- hair: strands from roots, each with a length and a way to fall
def strands(name,pts,rad,m):
    n,k,_=pts.shape; h=bpy.data.hair_curves.new(name); h.add_curves([k]*n); h.attributes['position'].data.foreach_set('vector',pts.astype(np.float32).ravel()); a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); t=np.linspace(0,1,k); a.data.foreach_set('value',np.broadcast_to(rad*(1-.75*t**2),(n,k)).astype(np.float32).ravel()); h.materials.append(m); o=bpy.data.objects.new(name,h); bpy.context.scene.collection.objects.link(o); return o
def roots(V,dens,n,seed=1):
    r=np.random.default_rng(seed); Q=mh.QUADS[mh.MAT==0]; B=P(mh._V); c=B[Q].mean(1); k=dens(c)>0; Q=Q[k]; p=V[Q]; b0=B[Q]; A=np.linalg.norm(np.cross(b0[:,2]-b0[:,0],b0[:,3]-b0[:,1]),axis=1)/2; w=A*dens(c[k]); q=r.choice(len(Q),n,p=w/w.sum()); u,v=r.random((2,n,1)); pt=(p[q,0]*(1-u)+p[q,1]*u)*(1-v)+(p[q,3]*(1-u)+p[q,2]*u)*v; b=B[Q][q]; bp=(b[:,0]*(1-u)+b[:,1]*u)*(1-v)+(b[:,3]*(1-u)+b[:,2]*u)*v
    N=np.cross(p[q,2]-p[q,0],p[q,3]-p[q,1]); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9; return pt,N,bp
ss=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def norm(v): return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
def grow(pt,N,L,dirs,k,wav,clump=0,seed=2,narrow=0.):
    # dirs(s): the way each strand heads at s along it; wav: how wiry; clump: how far strands gather into locks
    r=np.random.default_rng(seed); n=len(pt); X=np.zeros((n,k,3)); X[:,0]=pt-N*.01; st=L/(k-1)
    for i in range(1,k): s=(i-.5)/(k-1); X[:,i]=X[:,i-1]+norm(dirs(s))*st[:,None]
    if clump:
        g=r.choice(n,max(8,n//60),replace=False); t=kdtree.KDTree(len(g)); [t.insert(pt[j],a) for a,j in enumerate(g)]; t.balance(); w=np.array([t.find(x)[1] for x in pt]); s=np.linspace(0,1,k)[None,:,None]; G=X[g][w]-X[g][w][:,:1]; X=X*(1-clump*s**1.3)+(pt[:,None]*.55+X[g][w][:,:1]*.45+G*(L/np.maximum(L[g][w],1e-6))[:,None,None])*clump*s**1.3
    s=np.linspace(0,1,k)[None,:,None]; ph=r.random((n,1,3))*6.28; f=r.uniform(5,13,(n,1,3)); X+=wav*(L[:,None,None]**.6)*s**.8*(np.sin(s*f+ph)-np.sin(ph))*.5+wav*.35*s*np.sin(s*f*2.7+ph*3)
    if narrow: cx=X[:,:,0]; X[:,:,0]=cx*(1-narrow*s[:,:,0]**1.2)
    return X
def beardmask(c):
    x,y,z=np.abs(c[:,0]),-c[:,1],c[:,2]; cheek=np.interp(x,[0,.3,.45,.6,.74,.85],[6.60,6.60,6.64,6.80,7.06,7.3]); d=ss(-.02,.34,cheek-z)*.9+.06*ss(-.14,.05,cheek-z)*(y>.5)*(z>6.05); lips=((x/.36)**2+((z-6.67)/.135)**2)<1; d=np.where(lips&(y>1.3),0,d); return d*ss(5.98,6.22,z)*(x<.80)*(y>.1)
def moust(c): x,y,z=np.abs(c[:,0]),-c[:,1],c[:,2]; return ((z>6.785-.10*np.clip((x-.2)/.2,0,1))&(z<6.875-.07*np.clip((x-.2)/.2,0,1))&(x<.43)&(y>1.1)).astype(float)*np.where((x<.03),.4,1)
def brow(c): x,y,z=np.abs(c[:,0]),-c[:,1],c[:,2]; a=7.40+.085*np.clip((x-.1)/.3,0,1)-.10*np.clip((x-.42)/.25,0,1); return ((np.abs(z-a)<.036)&(x>.10)&(x<.60)&(y>.9)).astype(float)
def scalp(c): x,y,z=np.abs(c[:,0]),-c[:,1],c[:,2]; line=np.interp(x,[0,.3,.5,.65,.75],[8.12,8.10,7.98,7.7,7.35]); front=ss(0,.16,z-line); ear=(x>.60)&(z<7.62)&(z>6.7)&(y>-.05)&(y<.62)&(x>.735); return np.where(y>.55,front*.75,(z>6.9).astype(float))*(z>6.9)*(~ear)
def scalp_(V,q):
    R=np.random.default_rng(11); made=[]
    n=int(42000*max(q,.45)); pt,N,b=roots(V,scalp,n,11); L=R.uniform(.028,.060,n); back=np.array([0,.55,.15]); made.append(strands('scalp',grow(pt,N,L,lambda s:N+back,4,.012,0,8),.0027,M['hair']))
    # the topknot: what's longer on the crown, drawn up and tied
    c=np.array([0,.34,0]); top=V[np.unique(mh.QUADS[mh.MAT==0])]; top=top[(np.abs(top[:,0])<.1)&(np.abs(top[:,1]-.34)<.14)]; c[2]=top[:,2].max(); n=int(1600*q); a=R.random(n)*6.283; rr=.34*np.sqrt(R.random(n)); p0=np.stack([c[0]+rr*np.cos(a),c[1]+rr*np.sin(a)*1.2,np.full(n,c[2]-.02)-rr**2*.35],1); s=np.linspace(0,1,14)[None,:,None]; tie=c+np.array([0,.07,.03]); a2=R.random(n)*6.283; h=R.uniform(.5,1,n); bun=np.stack([.17*np.cos(a2)*h,.14*np.sin(a2)*h,.01+.10*R.random(n)*(1.2-h)],1); X=p0[:,None]*(1-s)**2+2*s*(1-s)*tie+(tie+bun)[:,None]*s**2; X+=.012*np.sin(s*14+R.random((n,1,3))*6.28); made.append(strands('knot',X,.007,M['beard']))
    return made
def hair(V,q=1.,off=None,what='all'):
    global R; R=np.random.default_rng(3)
    dn=np.array([0,0,-1.]); fr=np.array([0,-1.,0]); made=[]
    if what in ('all','beard'):
        n=int(34000*q); pt,N,b=roots(V,beardmask,n,5); x=np.abs(b[:,0]); z=b[:,2]; chin=np.exp(-(x/.36)**2)*ss(6.85,6.38,z); L=(.07+.46*ss(6.95,6.35,z)+1.30*chin+.5*ss(6.35,6.1,z))*(.34+.82*R.random(n)**.75); side=np.sign(b[:,0])[:,None]*np.array([1.,0,0])
        _b=lambda X:X if off is None else (X.__setitem__((slice(None),slice(None),1),np.minimum(X[:,:,1],off(X)-.02-.10*np.abs(np.sin(np.arange(len(X))*12.9898))[:,None])) or X)
        made.append(strands('beard',_b(grow(pt,N,L,lambda s:N*(.55*(1-s)**1.5)+dn*(.6+1.25*s)+fr*(.42*(1-s))*chin[:,None]-side*(.30*s)*np.clip(x/.5,0,1)[:,None],30,.25,.30,3,.46)),.0038,M['beard']))
    if what=='beard': return made
    n=int(1500*q); pt,N,b=roots(V,moust,n,7); sg=np.where(b[:,0]>=0,1,-1)[:,None]*np.array([1.,0,0]); u=np.abs(b[:,0])[:,None]; L=(.075+.30*np.clip((np.abs(b[:,0])-.08)/.25,0,1))*R.uniform(.6,1.15,n); made.append(strands('moust',grow(pt,N,L,lambda s:N*.10*(1-s)+sg*(.55*(1-s)+.5*u*(1-s))+dn*(.45+1.9*s*u/.3+.3*s),12,.05,.15,4),.0036,M['beard']))
    if what=='all': return made+scalp_(V,q)
    n=int(520*q); pt,N,b=roots(V,brow,n,9); sg=np.where(b[:,0]>=0,1,-1)[:,None]*np.array([1.,0,0]); L=R.uniform(.05,.10,n); made.append(strands('brow',grow(pt,N,L,lambda s:N*.16+sg*(.9+.4*s)+np.array([0,0,.22-.5*s]),8,.03,0,6),.0030,M['hair']))
    return made+scalp_(V,q)
# ---- the coat
def sheet(name,f,nu,nv,m,close=False):
    u=np.linspace(0,1,nu); v=np.linspace(0,1,nv); G=np.array([[f(a,b) for b in v] for a in u]).reshape(-1,3); F=[(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]; return mesh(name,G,F,m,uv=[(u[a//nv],v[a%nv]) for q in F for a in q])
def tube(name,pts,r,m,cyc=False):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; s=c.splines.new('NURBS' if not cyc else 'NURBS'); s.points.add(len(pts)-1); [setattr(s.points[i],'co',(*map(float,p),1)) for i,p in enumerate(pts)]; s.use_cyclic_u=cyc; s.use_endpoint_u=not cyc; s.order_u=3; s.resolution_u=6; c.materials.append(m); o=bpy.data.objects.new(name,c); bpy.context.scene.collection.objects.link(o); return o
def noise(*a): return math.sin(a[0]*3.1+1.3*math.sin(a[1]*2.3))*.5+math.sin(a[0]*7.3+a[1]*5.1)*.25+math.sin(a[1]*9.7-a[0]*4.1)*.15
def lerp(a,b,t): return a+(b-a)*t
def prof(t,K): return [float(np.interp(t,[k[0] for k in K],[k[i] for k in K])) for i in range(1,len(K[0]))]
def coat(to=None):
    # down off the shoulders, open at the front. a: round from one front edge, behind him, to the other; b: from the neck down
    def body(a,b):
        th=math.radians(lerp(22+16*b,338-16*b,a)); rx,ry,z=prof(b,[(0,.95,.85,5.75),(.18,1.55,1.0,5.52),(.34,2.18,1.05,5.2),(.46,2.45,1.1,4.75),(.7,2.6,1.25,3.6),(1,2.85,1.5,1.4)]); w=ss(.2,.9,b); k=1+.045*w*math.sin(th*9+2*math.sin(b*5))+.03*w*noise(th*2,b*6); return (rx*math.sin(th)*k,-ry*math.cos(th)*k-.15,z+.05*noise(th*1.5,b*3))
    if to is None: sub(solid(sheet('coat',body,90,46,M['coat']),.05),1)
    # the hood, laid back: it stands up round the neck and rolls over onto the shoulders; dark inside
    def hood(a,b):
        th=math.radians(lerp(24,336,a)); back=.5-.5*math.cos(th); side=abs(math.sin(th))**1.5; K=[(0,.84,5.55),(.25,1.0,5.95),(.45,1.32,6.38),(.58,1.62,6.52),(.72,1.92,6.38),(.88,2.06,5.95),(1,1.98,5.5)]; r,z=prof(b,K); fr=ss(0,.20,a)*ss(1,.80,a); r0,z0=lerp(.66,.98,b),lerp(5.35,5.05,b); r=lerp(r0,r,fr**.8); z=lerp(z0,z+.10*side,fr**.8); k=1+.028*noise(th*2.2,b*4); return (r*1.0*math.sin(th)*k,-r*.86*math.cos(th)*k+.22*back-.42*(1-back),z+.045*noise(th*3,b*3))
    h=sub(solid(sheet('hood',hood,80,30,M['lining']),.045),1); h.data.materials.append(M['coat']); s=h.modifiers['t']; s.material_offset=1
    # the points off his shoulders, edged in gold
    for g in (-1,1):
        E=[(1.02,-1.02,5.62),(1.9,-1.0,5.95),(2.72,-.62,6.02),(2.62,-.72,5.45),(2.2,-1.06,4.6),(1.25,-1.3,4.3)]
        def flare(a,b,g=g): p=np.array([lerp(1.0,2.74,a),lerp(-1.02,-.60,a**1.5),lerp(5.66,6.02,a**.8)]); q=np.array([lerp(1.1,2.5,a),lerp(-1.34,-.92,a),lerp(4.1,5.05,a)]); r=p*(1-b)+q*b; r[2]+=.03*noise(a*6,b*5); r[1]-=.16*math.sin(b*3.14)+.03*noise(b*7,a*4); return (g*r[0],r[1],r[2])
        sub(solid(sheet('flare',flare,26,20,M['flare']),.05),1); tube('trim',[flare(a,-.0,g) for a in np.linspace(0,1,14)],.028,M['trim']); tube('trim',[flare(1,b,g) for b in np.linspace(0,1,12)],.028,M['trim'])
        # the lapel: gold cloth down the front
        def lap(a,b,g=g): x0,x1,y,z=prof(b,[(0,.60,1.18,1.02,5.86),(.2,.56,1.22,1.22,5.1),(.55,.58,1.24,1.36,3.6),(1,.62,1.3,1.5,1.3 if to is None else to)]); x=lerp(x0,x1,a); return (g*x,-y-.10*math.sin(a*3.14)-.02*noise(a*5,b*9),z+.12*a*(1-b))
        sub(solid(sheet('lapel',lap,16,60,M['lapel']),.05),1); [tube('edge',[lap(e,b,g) for b in np.linspace(0,1,30)],.022,M['trim']) for e in (0,1)]
    sub(solid(sheet('collar',lambda a,b:((.96+.10*b+.02*noise(a*19,b*3))*math.sin(a*6.283),-(.90+.14*b)*math.cos(a*6.283)+.10,lerp(6.22-.24*math.cos(a*6.283),5.3,b)),40,8,M['lining']),.05),1)
    sub(solid(sheet('band',lambda a,b:((.66+.34*b+.02*noise(a*13,b*3))*math.sin(a*6.283),-(.62+.42*b)*math.cos(a*6.283)+.02,lerp(6.02-.10*math.cos(a*6.283),5.45,b)),40,8,M['tunic']),.04),1)
    sub(sheet('tunic',lambda a,b:(lerp(-.95,.95,a),-(.86+.38*min(1,b*4))+.35*(2*a-1)**2-.03*noise(a*8,b*8),lerp(5.72,1.2 if to is None else to,b)-.0),30,40,M['tunic']),1)
def glasses(V):
    i=np.unique(mh.QUADS[mh.MAT==mh.GROUP.index('joint-l-eye')]); e=V[i].mean(0); dz=e[2]-7.284-.03; dy=e[1]+1.245; dx=abs(e[0])-.308; o=[]
    for g in (-1,1):
        # a squared-off pilot's lens, wrapped back a little at its outer end
        t=np.linspace(0,2*np.pi,40,endpoint=False); ex=3.4; cx,cz,hw,hh=.345+dx,7.275+dz,.285,.205; X=np.sign(np.cos(t))*np.abs(np.cos(t))**(2/ex)*hw; Z=np.sign(np.sin(t))*np.abs(np.sin(t))**(2/ex)*hh; X=X*(1+.10*(Z/hh))-(X<0)*(Z<0)*.05*np.abs(X/hw)*-1; Y=lambda x:-(1.60-.34*max(0,x-.12)**1.6)+dy; pts=[(g*(cx+a),Y(cx+a),cz+b) for a,b in zip(X,Z)]; o.append(tube('rim',pts,.0095,M['gold'],True))
        c=[(g*cx,Y(cx)-.02,cz)]; o.append(mesh('lens',pts+c,[(i,(i+1)%40,40) for i in range(40)],M['lens']))
        o.append(tube('arm',[(g*.61,Y(.60),7.35+dz),(g*.70,-1.36+dy,7.36+dz),(g*.84,-1.0+dy,7.36+dz),(g*.89,-.55,7.33+dz),(g*.89,-.2,7.24+dz)],.012,M['gold']))
    for z,w,d in ((7.445,.13,0),(7.34,.07,.01)): o.append(tube('bridge',[(-w,-1.60+dy,z-.02+dz),(-w*.5,-1.66-d+dy,z+.012+dz),(w*.5,-1.66-d+dy,z+.012+dz),(w,-1.60+dy,z-.02+dz)],.0125,M['gold']))
    return o
def head(V):
    k=mh.MAT==0; Q=mh.QUADS[k]; B0=mh._V[Q].mean(1); zc=B0[:,1]; xc=np.abs(B0[:,0]); k2=((zc>6.3)&(xc<1.3))|((zc>5.45)&(xc<.50)); o=sub(mesh('head',V,Q[k2],M['skin'],uv=mh.UV[mh.UVI[k][k2]].reshape(-1,2)),2); E=[]
    for s in ('joint-l-eye','joint-r-eye'):
        i=np.unique(mh.QUADS[mh.MAT==mh.GROUP.index(s)]); c=V[i].mean(0); bpy.ops.mesh.primitive_uv_sphere_add(radius=.136,location=c,segments=32,ring_count=20); e=bpy.context.object; e.data.materials.append(M['eye']); bpy.ops.object.shade_smooth(); E.append(e); bpy.ops.mesh.primitive_uv_sphere_add(radius=.062,location=(c[0],c[1]-.09,c[2]-.004),segments=24,ring_count=14); e=bpy.context.object; e.data.materials.append(M['iris']); bpy.ops.object.shade_smooth(); E.append(e)
    return [o]+E
# ---- arms and hands: V posed by rig (the model's axes), side by side with what he wears on them
def limb(V,names,m,lev=2,name='limb'):
    w=np.zeros(len(V)); ids=[i for i,n in enumerate(rig.N) if any(n.startswith(a) for a in names)]
    for c in range(4): w+=mh.SKW[:,c]*np.isin(mh.SKI[:,c],ids)
    k=mh.MAT==0; Q=mh.QUADS[k]; f=w[Q].mean(1)>.5; return sub(mesh(name,P(V),Q[f],m,uv=mh.UV[mh.UVI[k][f]].reshape(-1,2)),lev)
def arms(V,J,s,rings=True,beads=True):
    o=[limb(V,['lowerarm01.'+s,'lowerarm02.'+s,'wrist.'+s]+[f'metacarpal{i}.{s}' for i in range(1,5)]+[f'finger{i}-{j}.{s}' for i in range(1,6) for j in (1,2,3)],M['skin'],2,'arm')]; q=lambda n:P(np.array([J[n+'____head']]))[0]; w,k2,k3,k5=q('wrist.'+s),q('finger2-1.'+s),q('finger3-1.'+s),q('finger5-1.'+s); back=np.cross(k3-w,k5-k2)*(-1 if s=='R' else 1); back/=np.linalg.norm(back); back=-back
    def loop(c,d,up,r,rr,m,n=18,sq=1.): d=d/np.linalg.norm(d); u=up-d*(up@d); u/=np.linalg.norm(u); v=np.cross(d,u); return tube('ring',[c+r*(math.cos(t)*u*sq+math.sin(t)*v) for t in np.linspace(0,2*math.pi,n,endpoint=False)],rr,m,True),u
    if rings:
        for i in range(1,6):
            a,b=(q(f'finger{i}-1.{s}'),q(f'finger{i}-2.{s}')) if i>1 else (q(f'finger1-2.{s}'),q(f'finger1-3.{s}')); d=b-a; rad=.105 if i>1 else .125; c=a+d*.52+back*.0; l,u=loop(c,d,back,rad,.026,M['gold']); o.append(l); bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=20,ring_count=12); e=bpy.context.object; X=Vector(d/np.linalg.norm(d)); U=Vector(u); Y=U.cross(X); from mathutils import Matrix; e.matrix_world=Matrix.Translation(Vector(c+u*(rad+.012)))@Matrix((X,Y,U)).transposed().to_4x4()@Matrix.Diagonal((.088,.075,.045,1)); e.data.materials.append(M['stone'] if i%2 else M['gold']); bpy.ops.object.shade_smooth(); o.append(e)
    if beads:
        el=q('lowerarm01.'+s); d=w-el
        for t,m in ((.80,'lining'),(.85,'trim'),(.90,'lining')): o.append(loop(el+d*t,d,back,.235,.028,M[m])[0])
    return o
def sleeve(J,s,out=.42,wide=1.,m='coat'):
    q=lambda n:P(np.array([J[n+'____head']]))[0]; sh,el,w=q('upperarm01.'+s),q('lowerarm01.'+s),q('wrist.'+s); end=el+(w-el)*out; C=[sh+(el-sh)*.05,sh+(el-sh)*.5,el,end]
    def f(a,b):
        t=b*3; i=min(2,int(t)); u=t-i; p=C[i]*(1-u)+C[i+1]*u; d=norm((C[min(3,i+1)]-C[i])*(1-u)+(C[min(3,i+2)]-C[min(2,i+1)])*u if i<2 else C[3]-C[2]); up=np.array([0,0,1.])-d*d[2]; up=norm(up) if np.linalg.norm(up)>.2 else norm(np.array([0,1.,0])-d*d[1]); v=np.cross(d,up); th=a*6.283; rr=float(np.interp(b,[0,.33,.66,1],[.62,.66,.74,.98]))*wide; x=rr*math.cos(th); return tuple(p+up*(x*.9-.42*ss(.45,1,b)*(x<0)*abs(math.cos(th))*wide)+v*rr*math.sin(th)+d*(.10*noise(a*12,b*3))+up*.05*noise(a*9,b*7))
    o=sub(solid(sheet('sleeve',f,40,34,M[m]),.05),1); e=tube('hem',[f(a,1) for a in np.linspace(0,1,28,endpoint=False)],.045,M['trim'],True); return [o,e]
# ---- light, camera
def lamp(kind,loc,to,power,size,col=(1,1,1)):
    l=bpy.data.lights.new(kind,'AREA'); l.energy=power; l.size=size; l.color=col; o=bpy.data.objects.new(kind,l); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def cam(loc,to,lens_mm,sensor=36):
    c=bpy.data.cameras.new('c'); c.lens=lens_mm; c.sensor_width=sensor; c.sensor_fit='HORIZONTAL'; o=bpy.data.objects.new('c',c); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; return o
def start(w,h,spp,noise=True):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp; s.cycles.use_denoising=noise; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.04; s.render.resolution_x=w; s.render.resolution_y=h; s.render.threads_mode='FIXED'; s.render.threads=int(__import__('os').environ.get('TH','4')); s.cycles.max_bounces=5; s.cycles.transparent_max_bounces=12; s.view_settings.view_transform='Standard'; s.render.image_settings.file_format='PNG'; s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True; s.world.node_tree.nodes['Background'].inputs[1].default_value=0 if 'Background' in s.world.node_tree.nodes else 0; mats(); return s
def shoot(path): s=bpy.context.scene; s.render.filepath=path; bpy.ops.render.render(write_still=True)
