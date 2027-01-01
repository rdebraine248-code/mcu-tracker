# The film set behind "I'm the Mandarin" (1 January 2027): a lit stage with a green cloth, the gear, the monitor the picture's on, and an actor's chair. Modelled and rendered here, so nothing in it is anybody's photo and there's nobody in it.
# It comes out in layers, so the app can walk back from the screen through it: back.png (opaque), boom.png, mon.png, chair.png (see-through round the thing), all square with the screen's middle in the middle; and slate.png, stick.png, the clapperboard, face on.
# python3 set.py OUT LAYERS [SIZE] [SAMPLES]    needs bpy (BLPATH: where it was installed to)
import os,sys; sys.path.insert(0,os.environ.get('BLPATH',''))
import bpy,math,random
from mathutils import Vector
OUT,LAY=sys.argv[1],sys.argv[2].split(','); SIZE=int(sys.argv[3]) if len(sys.argv)>3 else 1700; SPP=int(sys.argv[4]) if len(sys.argv)>4 else 96
D1=2.2; HALF=.91; EYE=1.30   # the eye is D1 back from the screen, and the picture takes in HALF either side of its middle there
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C={}
def coll(n):
    if n not in C: C[n]=bpy.data.collections.new(n); S.collection.children.link(C[n])
    return C[n]
cur='back'
def put(o,m=None,bev=0,smooth=False):
    for c in list(o.users_collection): c.objects.unlink(o)
    coll(cur).objects.link(o)
    if m: o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    return o
def mat(n,rgb,rough=.5,metal=0,em=None,es=0,bump=0,bs=200,sheen=0,spec=.5,var=0,vs=6):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*rgb,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec
    if em: b.inputs['Emission Color'].default_value=(*em,1); b.inputs['Emission Strength'].default_value=es
    if sheen: b.inputs['Sheen Weight'].default_value=sheen
    tc=t.nodes.new('ShaderNodeTexCoord')
    if bump: n1=t.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=bs; n1.inputs['Detail'].default_value=6; bp=t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.01; t.links.new(tc.outputs['Object'],n1.inputs['Vector']); t.links.new(n1.outputs['Fac'],bp.inputs['Height']); t.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    if var: n2=t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=vs; n2.inputs['Detail'].default_value=5; mx=t.nodes.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs['Fac'].default_value=var; mx.inputs['Color1'].default_value=(*rgb,1); t.links.new(tc.outputs['Object'],n2.inputs['Vector']); t.links.new(n2.outputs['Fac'],mx.inputs['Color2']); t.links.new(mx.outputs['Color'],b.inputs['Base Color'])
    return m
def box(x,y,z,w,d,h,m,bev=.004,rot=(0,0,0)): bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot); o=bpy.context.object; o.scale=(w,d,h); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return put(o,m,bev)
def rod(a,b,r,m,v=20):
    a,b=Vector(a),Vector(b); d=b-a; bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=d.length,location=(a+b)/2); o=bpy.context.object; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return put(o,m,0,True) if v>8 else put(o,m)
def cyl(x,y,z,r,h,m,rot=(0,0,0),v=48,bev=.002,r2=None): bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z),rotation=rot); o=bpy.context.object; put(o,m,bev,True); return o
def wire(pts,r,m):
    c=bpy.data.curves.new('w','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=3; s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for p,q in zip(s.bezier_points,pts): p.co=q; p.handle_left_type=p.handle_right_type='AUTO'
    o=bpy.data.objects.new('w',c); coll(cur).objects.link(o); c.materials.append(m); return o
def text(s,x,y,z,size,m,rot=(math.pi/2,0,0),font=None,ext=.0004):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ext
    if font: c.font=bpy.data.fonts.load(font)
    o=bpy.data.objects.new('t',c); o.location=(x,y,z); o.rotation_euler=rot; coll(cur).objects.link(o); c.materials.append(m); return o
blk=mat('blk',(.012,.012,.013),.42,bump=.05,bs=400); mblk=mat('mblk',(.02,.02,.022),.34,.6); chrome=mat('chrome',(.62,.63,.65),.22,1); steel=mat('steel',(.35,.36,.38),.34,1); rub=mat('rub',(.008,.008,.008),.7)
FB=os.environ.get('FONT')
def stand(x,y,top,m=chrome,spread=.34):
    rod((x,y,.28),(x,y,top*.55),.0155,m); rod((x,y,top*.55),(x,y,top),.0115,m); cyl(x,y,top*.55,.024,.06,mblk)
    for k in range(3): a=k*2.094+.5; rod((x,y,.62),(x+spread*math.cos(a),y+spread*math.sin(a),.02),.011,m); cyl(x+spread*math.cos(a),y+spread*math.sin(a),.02,.016,.04,rub)
# ---- the stage
green=mat('green',(.018,.30,.055),.86,sheen=.25,bump=.12,bs=900); nx,nz=420,60; V=[];F=[]; rng=random.Random(4); ph=[(rng.uniform(5,19),rng.uniform(0,6.28),rng.uniform(.4,1)) for _ in range(7)]
x0,x1,zt=-.62,2.9,2.72
for j in range(nz+1):
    t=j/nz; z=zt*(1-t)+.02*t
    for i in range(nx+1):
        x=x0+(x1-x0)*i/nx; f=sum(a*math.sin(k*x+p+.35*math.sin(t*2.2+p)) for k,p,a in ph)/4; V.append((x+.012*f*t,3.3+.030*f*(.45+.8*t)-.05*math.exp(-t*30),z+.018*abs(math.sin((x-x0)*math.pi/.36))*math.exp(-t*9)*-1))
for j in range(nz):
    for i in range(nx): a=j*(nx+1)+i; F.append((a,a+1,a+nx+2,a+nx+1))
me=bpy.data.meshes.new('cloth'); me.from_pydata(V,[],F); o=bpy.data.objects.new('cloth',me); S.collection.objects.link(o); put(o,green,0,True)
rod((x0-.3,3.3,zt+.03),(x1,3.3,zt+.03),.02,chrome); stand(x0-.16,3.3,zt+.06)
for i in range(11): box(x0+.02+i*.36,3.29,zt+.015,.028,.05,.085,mat('clamp%d'%i,(.55,.10,.02) if i%3==0 else (.02,.02,.02),.4),.006)
floor=mat('floor',(.060,.060,.064),.34,bump=.05,bs=30,var=.6,vs=3); bpy.ops.mesh.primitive_plane_add(size=16,location=(0,2,0)); put(bpy.context.object,floor)
wall=mat('wall',(.035,.036,.042),.8,bump=.3,bs=14,var=.5,vs=2); box(0,6.2,2.5,14,.1,6,wall,0)
for i in range(34): box(-6.5+i*.38,6.1,2.5,.2,.08,6,mat('dr%d'%i,(.012,.012,.016),.95),.05) if i<17 else None
white=mat('white',(.7,.7,.68),.8); tape=mat('tape',(.75,.62,.05),.7)
for a in (.5,-1.07): box(.35,2.5,.002,.26,.035,.003,tape,0,(0,0,a))
# pipes overhead with lamps on them
for y in (2.2,3.9): rod((-4,y,3.35),(4,y,3.35),.024,mblk)
for x in (-1.5,.1,1.7): rod((x,1.2,3.42),(x,5,3.42),.024,mblk)
warm=mat('warm',(1,1,1),.4,em=(1,.80,.56),es=42); cool=mat('cool',(1,1,1),.5,em=(.95,.98,1),es=7.5)
def fresnel(x,y,z,tilt,turn,s=1.0):
    n=len(C[cur].objects) if cur in C else 0; e=bpy.data.objects.new('e',None); S.collection.objects.link(e); made=[]
    made.append(cyl(0,0,0,.095,.20,mblk,(math.pi/2,0,0))); made.append(cyl(0,-.115,0,.086,.012,warm,(math.pi/2,0,0)))
    for k in range(5): made.append(box(0,-.02+k*.028,.1,.10,.008,.02,mblk,.002))
    for k,(dx,dz,w,h,rx,rz) in enumerate([(0,.155,.18,.13,-.75,0),(0,-.155,.18,.13,.75,0),(.155,0,.13,.18,0,.75),(-.155,0,.13,.18,0,-.75)]): made.append(box(dx,-.165,dz,w,.004,h,mblk,0,(rx,0,rz)))
    for o in made: o.parent=e
    e.location=(x,y,z); e.rotation_euler=(tilt,0,turn); e.scale=(s,)*3
fresnel(.80,2.15,2.16,.30,-.40); stand(.80,2.23,2.04); fresnel(-1.45,2.2,3.1,.6,.5); fresnel(.55,3.9,3.12,.5,.1,.9); fresnel(1.9,2.2,3.1,.55,-.4)
# the big soft light: a glowing white front with black sides, turned towards the stage and us
e=bpy.data.objects.new('sb',None); S.collection.objects.link(e); m0=[box(0,0,0,.84,.01,.60,cool,0)]
for (x,z,w,h) in ((0,.305,.88,.02),(0,-.305,.88,.02),(.43,0,.02,.62),(-.43,0,.02,.62)): m0.append(box(x,.02,z,w,.10,h,rub,.004))
bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.50,radius2=.08,depth=.30,location=(0,.24,0),rotation=(-math.pi/2,0,0)); bpy.context.object.scale=(1,1,1); m0.append(put(bpy.context.object,rub))
for o in m0: o.parent=e
e.location=(-.93,2.45,2.30); e.rotation_euler=(.20,0,.42); stand(-1.02,2.66,2.10)
# the film camera on its legs, seen from behind
def camera(x,y,z):
    rod((x,y+.02,z-.30),(x,y+.02,z-.12),.035,mblk); cyl(x,y+.02,z-.10,.06,.05,mblk); box(x,y,z,.13,.25,.15,blk,.012); box(x,y-.17,z+.005,.10,.05,.14,mblk,.008); box(x+.085,y+.02,z+.02,.04,.14,.09,mblk,.006); cyl(x,y+.20,z+.01,.055,.18,blk,(math.pi/2,0,0)); cyl(x,y+.25,z+.01,.066,.03,steel,(math.pi/2,0,0)); box(x,y+.36,z+.01,.24,.09,.18,blk,.006); box(x,y+.38,z+.17,.25,.005,.14,blk,0,(-.45,0,0)); rod((x,y-.10,z+.15),(x,y+.12,z+.15),.013,blk); rod((x,y-.10,z+.07),(x,y-.10,z+.15),.009,blk); rod((x,y+.12,z+.07),(x,y+.12,z+.15),.009,blk)
    box(x-.15,y-.02,z+.14,.15,.025,.095,blk,.005,(0,0,.35)); rod((x-.06,y,z+.08),(x-.14,y-.01,z+.13),.007,mblk); box(x-.15,y-.036,z+.14,.13,.002,.076,mat('sm',(.01,.01,.01),.2,em=(.05,.5,.12),es=.5),0,(0,0,.35))
    box(x+.03,y-.199,z+.03,.010,.004,.010,mat('led',(1,0,0),.4,em=(1,.03,.01),es=30),0); rod((x+.05,y-.02,z-.14),(x+.16,y-.46,z-.24),.010,mblk); rod((x+.145,y-.40,z-.226),(x+.16,y-.46,z-.24),.015,rub)
    for k in range(3): a=k*2.094+math.pi/2+.25; rod((x+.05*math.cos(a),y+.05*math.sin(a),z-.27),(x+.52*math.cos(a),y+.52*math.sin(a),.02),.021,mblk); rod((x+.07*math.cos(a+.25),y+.07*math.sin(a+.25),z-.27),(x+.30*math.cos(a),y+.30*math.sin(a),z*.5),.012,mblk)
camera(-.66,1.45,1.36)
# a black flag on an arm, a ladder of cables, cases
rod((1.75,2.9,0.28),(1.75,2.9,2.3),.013,chrome); rod((1.85,2.9,2.28),(1.5,2.75,2.44),.010,chrome); box(1.62,2.7,2.20,.48,.012,.62,rub,.004,(0,.08,0)); stand(1.75,2.9,1.4)
case=mat('case',(.02,.021,.024),.5,bump=.1,bs=80); box(-1.05,3.55,.30,.75,.45,.56,case,.02); box(-1.0,3.5,.68,.55,.4,.2,case,.02)
for z in (.05,.55): box(-1.05,3.32,z,.77,.012,.03,steel,.002)
for k,pts in enumerate([[(-.66,1.5,.02),(-.2,1.2,.012),(.3,1.7,.012),(1.0,1.5,.012),(2.4,1.9,.012)],[(.86,2.2,.02),(.5,1.6,.012),(-.3,1.9,.012),(-1.2,2.5,.012)],[(-1.1,2.7,.02),(-.7,2.1,.012),(.1,2.3,.012),(.9,2.6,.012),(2.2,2.3,.012)]]): wire(pts,.009,mat('cab%d'%k,[(.01,.01,.01),(.35,.12,.01),(.01,.01,.01)][k],.5))
# ---- the microphone, hanging in from above
cur='boom'; foam=mat('foam',(.016,.016,.018),.97,bump=1,bs=520); cyl(-.245,.55,1.975,.034,.30,foam,(math.pi/2,0,.35),48,.03); rod((-.19,.56,2.015),(1.6,.75,3.1),.0125,mblk); cyl(-.20,.55,2.00,.02,.07,mblk,(0,.9,0)); wire([(-.12,.60,1.98),(.15,.62,2.13),(.5,.66,2.40),(1.5,.76,2.99)],.004,rub)
# ---- the monitor, on a cart
cur='mon'; sw,sh=.54,.405; z=EYE; grey=mat('grey',(.060,.062,.068),.46,bump=.10,bs=700); bz=mat('bz',(.010,.010,.011),.36); BW,BT,BB=.66,.052,.098   # a broadcast picture tube: a deep grey box, its controls along the bottom
H=sh+BT+BB; box(0,.27,z+(BT-BB)/2,BW-.03,.46,H-.03,grey,.018); ix,iz=sw/2+.016,sh/2+.014
for (x,dz,w,h) in ((0,(iz+sh/2+BT)/2,BW,sh/2+BT-iz),(0,-(iz+sh/2+BB)/2,BW,sh/2+BB-iz),((ix+BW/2)/2,0,BW/2-ix,2*iz+.002),(-(ix+BW/2)/2,0,BW/2-ix,2*iz+.002)): box(x,.012,z+dz,w,.06,h,grey,.005)
for (x,dz,w,h) in ((0,sh/2+.007,2*ix,.016),(0,-sh/2-.007,2*ix,.016),(sw/2+.008,0,.018,sh),(-sw/2-.008,0,.018,sh)): box(x,.010,z+dz,w,.04,h,bz,.004)
glass=mat('glass',(.004,.004,.005),.08); box(0,.016,z,sw+.01,.01,sh+.01,glass,0); zc=z-sh/2-.057
for k in range(4): cyl(.095+k*.052,-.026,zc,.0135,.020,bz,(math.pi/2,0,0),40,.002); box(.095+k*.052,-.0365,zc+.006,.0022,.001,.010,mat('tick%d'%k,(.8,.8,.8),.6),0,(0,(k-1)*.5,0))
for k in range(5): box(-.095+k*.030,-.021,zc,.020,.010,.013,bz,.002); box(-.095+k*.030,-.021,zc+.013,.004,.006,.003,mat('k%d'%k,(.02,.3,.05),.4,em=(.05,1,.2),es=3 if k in (0,3) else .05),0)
box(-.285,-.0195,zc,.016,.006,.016,mat('tally',(1,0,0),.3,em=(1,.04,.02),es=16),.001); mk=mat('mk',(.03,.03,.05),.7); tap=mat('tap',(.62,.61,.55),.85); box(-.19,-.0192,zc+.001,.12,.0015,.030,tap,.0004,(0,.016,0)); text('A CAM',-.19,-.0205,zc,.0225,mk,font=FB)
zs=z+(BT-BB)/2-H/2; top=mat('shelf',(.035,.036,.04),.45,bump=.1,bs=60); box(0,.25,zs-.012,.80,.56,.022,top,.004); box(0,.25,.40,.80,.56,.022,top,.004)
for x in (-.38,.38):
    for y in (0,.5): rod((x,y,.06),(x,y,zs+.05),.013,chrome); cyl(x,y,.045,.045,.03,rub,(0,math.pi/2,0))
    rod((x,0,zs+.05),(x,.5,zs+.05),.013,chrome)
alu=mat('alu',(.75,.76,.78),.28,1); lager=mat('lager',(.015,.13,.04),.28,.55); gold=mat('gold',(.75,.55,.18),.28,1); pap=mat('pap',(.80,.79,.75),.85); zt2=z+(BT-BB)/2+H/2-.014
def can(x,y,zb,lie=None):
    e=bpy.data.objects.new('can',None); S.collection.objects.link(e); q=[cyl(0,0,.055,.033,.098,lager),cyl(0,0,.108,.033,.012,alu,r2=.027),cyl(0,0,.003,.027,.010,alu,r2=.033),cyl(0,0,.082,.0333,.005,gold),cyl(0,0,.030,.0333,.005,gold),cyl(0,0,.1145,.027,.002,alu)]
    for o in q: o.parent=e
    e.location=(x,y,zb+(.033 if lie else 0)); e.rotation_euler=(math.pi/2,0,lie) if lie else (0,0,0)
can(.235,.07,zt2); can(.155,.10,zt2); can(.02,.06,zt2,1.25)
wire([(.28,.47,z),(.34,.56,z-.3),(.30,.62,.7),(.5,.7,.3),(.8,.9,.012),(1.6,1.0,.012)],.006,rub); wire([(-.25,.47,z-.1),(-.30,.58,z-.4),(-.36,.66,.5),(-.55,.9,.02),(-.66,1.3,.012)],.005,mat('sdi',(.02,.05,.30),.5))
# ---- the actor's chair, from behind
cur='chair'; wood=mat('wood',(.22,.10,.035),.42,bump=.15,bs=40,var=.5,vs=30); canvas=mat('canvas',(.014,.014,.016),.92,bump=.35,bs=1400); cx,cy,cz=.03,-.52,.925; w=.235
nn=40; V=[];F=[]
for j in range(13):
    for i in range(nn+1): u=i/nn*2-1; zz=j/12; V.append((cx+u*w,cy+.030*(1-u*u)*(-1)+.0022*math.sin(u*21+zz*3)*(1-abs(u)),cz+(zz-.5)*.178-.007*(1-u*u)*(1 if zz>.5 else -.3)))
for j in range(12):
    for i in range(nn): a=j*(nn+1)+i; F.append((a,a+1,a+nn+2,a+nn+1))
me=bpy.data.meshes.new('cv'); me.from_pydata(V,[],F); o=bpy.data.objects.new('cv',me); S.collection.objects.link(o); put(o,canvas,0,True); sol=o.modifiers.new('s','SOLIDIFY'); sol.thickness=.004
for sx in (-1,1):
    X=cx+sx*(w+.006); cyl(X,cy,cz,.0165,.186,canvas); box(X,cy+.004,.86,.026,.034,.50,wood,.005); cyl(X,cy,cz+.108,.011,.03,wood,r2=.009); box(X,cy+.20,.715,.042,.46,.022,wood,.006); box(X,cy+.38,.60,.026,.034,.24,wood,.005); box(X,cy+.20,.05,.03,.46,.03,wood,.005)
box(cx,cy+.21,.565,2*w,.36,.006,canvas,.002); 
for s in (-1,1): rod((cx-s*(w),cy+.06,.08),(cx+s*(w),cy+.06,.56),.014,wood); rod((cx-s*(w),cy+.34,.08),(cx+s*(w),cy+.34,.56),.014,wood)
ink=mat('ink',(.80,.79,.74),.8,bump=.3,bs=900); tx=text('TREVOR',cx,cy-.0355,cz-.006,.098,ink,font=FB,ext=.0003)
# ---- the clapperboard, face on, far off to one side so it's lit but in nobody's way
cur='slate'; SX=40; bb=mat('bb',(.012,.013,.014),.55,bump=.12,bs=60,var=.5,vs=9); wp=mat('wp',(.74,.73,.68),.6); chalk=mat('chalk',(.80,.80,.76),.95,bump=.9,bs=700); W0=.30; H0=.215; sh0=.034
def stripes(zc,lean,y=-.0061):
    n=6; p=W0/n
    for i in range(-1,n+1):
        pts=[(i*p,0),(i*p+p/2,0),(i*p+p/2+lean*sh0,sh0),(i*p+lean*sh0,sh0)]; 
        def clip(ps,lo,hi):
            for side,lim in ((1,lo),(-1,hi)):
                o2=[]; 
                for a in range(len(ps)):
                    A,B=ps[a],ps[(a+1)%len(ps)]; ia,ib=side*A[0]>=side*lim,side*B[0]>=side*lim
                    if ia: o2.append(A)
                    if ia!=ib: k=(lim-A[0])/(B[0]-A[0]); o2.append((lim,A[1]+k*(B[1]-A[1])))
                ps=o2
                if not ps: return ps
            return ps
        q=clip(pts,0,W0)
        if len(q)<3: continue
        me=bpy.data.meshes.new('st'); me.from_pydata([(SX-W0/2+a,y,zc+b) for a,b in q],[],[tuple(range(len(q)))]); o=bpy.data.objects.new('st',me); S.collection.objects.link(o); put(o,wp)
box(SX,0,1,W0,.012,H0,bb,.002); stripes(1+H0/2-sh0,1)
ln=.0011; zT=1+H0/2-sh0-.008; zB=1-H0/2+.009
for (x,zc,ww,hh) in ((0,zT,W0-.018,ln),(0,zB,W0-.018,ln),(0,zT-.072,W0-.018,ln),(0,zT-.120,W0-.018,ln),(-W0/2+.009,(zT+zB)/2,ln,zT-zB),(W0/2-.009,(zT+zB)/2,ln,zT-zB),(-.047,zT-.036,ln,.072),(.047,zT-.036,ln,.072)): box(SX+x,-.0062,zc,ww,.0004,hh,wp,0)
for s0,v,x in (('ROLL','4',-.094),('SCENE','12',0),('TAKE','31',.094)): text(s0,SX+x,-.0063,zT-.011,.0105,wp,font=FB); text(v,SX+x,-.0063,zT-.043,.050,chalk,font=os.environ.get('CHALK',FB))
for s0,zc in (('DIRECTOR',zT-.084),('CAMERA',zT-.132)): t=text(s0,SX-W0/2+.014,-.0063,zc,.0105,wp,font=FB); t.data.align_x='LEFT'
cur='stick'; box(SX,0,2,W0,.012,sh0,bb,.002); stripes(2-sh0/2,-1); cyl(SX-W0/2+.014,-.008,2-sh0*.12,.0052,.005,steel,(math.pi/2,0,0),24,.001)
# ---- light: the stage's own soft light from up and to the left, a little from the right, the lamps' warmth from behind
def area(n,loc,at,size,en,col): l=bpy.data.lights.new(n,'AREA'); l.energy=en; l.size=size; l.color=col; o=bpy.data.objects.new(n,l); o.location=loc; o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o); return o
key=area('key',(-2.1,-1.5,3.3),(0,.4,1.1),1.6,88,(1,.97,.93)); area('fill',(2.6,-2.0,2.0),(0,.3,1.1),2.2,26,(.90,.95,1)); area('over',(.8,2.0,3.6),(1,3.3,1.2),2.2,120,(.97,.99,1)); area('rim',(1.5,1.9,2.4),(0,0,1.0),.7,46,(1,.84,.62)); area('rim2',(-1.3,1.7,2.3),(0,-.2,1.0),.8,40,(.93,.97,1))
area('sl',(SX-1.0,-1.3,2.9),(SX,0,1.4),1.0,42,(1,.97,.93)); area('sl2',(SX+1.3,-1.1,1.2),(SX,0,1.4),1.0,10,(.9,.95,1))
wd=bpy.data.worlds.new('w'); S.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(.50,.56,.62,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.10
# ---- the eye
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co; co.rotation_euler=(math.pi/2,0,0); S.render.engine='CYCLES'; S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.03; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.35; S.render.image_settings.file_format='PNG'; S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('TH','4'))
for l in LAY:
    for n,c in C.items(): c.hide_render=n!=l
    for o in S.objects: 
        if o.parent and o.parent.type=='EMPTY': pass
    S.render.film_transparent=l!='back'; S.render.image_settings.color_mode='RGB' if l=='back' else 'RGBA'
    if l in ('slate','stick'): cam.type='ORTHO'; cam.ortho_scale=.34; co.location=(SX,-3,1 if l=='slate' else 2); cam.dof.use_dof=False; S.render.resolution_x=900; S.render.resolution_y=700 if l=='slate' else 160
    else: cam.type='PERSP'; cam.angle=2*math.atan(HALF/D1); co.location=(0,-D1,EYE); cam.dof.use_dof=True; cam.dof.focus_distance=D1; cam.dof.aperture_fstop=1.5 if l=='back' else 4; S.render.resolution_x=S.render.resolution_y=SIZE
    S.render.resolution_percentage=100; S.render.filepath=OUT+'/'+l+'.png'; bpy.ops.render.render(write_still=True); print('done',l,flush=True)
