# Behind the scenes: the throne set from fg2/30 as what it is, a painted flat in a dark studio, with the lamps, the camera and its monitor in front, and him in the chair with a beer (dl/a4)
import sys; sys.path[:0]=[__import__('os').environ['WORK']+'/mand']
from man import *
from mathutils import Matrix
F=-4.18; HERE=__import__('os').environ['WORK']+'/mand/'
def carved(n,N):
    # old stone with scales and scrolls cut in it, dark down in the cuts, as either side of the painted wall
    c=N('ShaderNodeTexCoord').outputs['Object']; r=N('ShaderNodeTexWave',Vector=c,Scale=.55,Distortion=16.,Detail=2.5,_wave_type='RINGS',**{'Detail__Scale':1.3}); e=N('ShaderNodeTexWave',Vector=c,Scale=1.1,Distortion=12.,Detail=2.); f=N('ShaderNodeTexNoise',Vector=c,Scale=7.,Detail=9.,Roughness=.65); d=N('ShaderNodeMapRange',Value=r.outputs[1],**{'i1':.05,'i2':.55}); m=N('ShaderNodeMath',_operation='MULTIPLY',i0=d.outputs[0],i1=f.outputs[0])
    k=N('ShaderNodeMix',_data_type='RGBA',**{'i0':f.outputs[0],'i6':(.022,.020,.016,1),'i7':(.20,.18,.145,1)}); b=N('ShaderNodeBump',Strength=.8,Distance=.13,Height=d.outputs[0]); b1=N('ShaderNodeBump',Strength=.5,Distance=.08,Height=e.outputs[1],Normal=b.outputs[0]); b2=N('ShaderNodeBump',Strength=.8,Distance=.07,Height=f.outputs[0],Normal=b1.outputs[0]); return N('ShaderNodeBsdfPrincipled',**{'Base__Color':k.outputs[2],'Roughness':.85,'Normal':b2.outputs[0]}).outputs[0]
def img(path,rep=(1,1),rough=.8,bump=.3,metal=0.,emit=0.,spec=.3):
    def f(n,N):
        c=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping',Vector=c.outputs['UV'],Scale=(*rep,1)); t=N('ShaderNodeTexImage',_image=bpy.data.images.load(path,check_existing=True),Vector=mp.outputs[0])
        if emit: return N('ShaderNodeEmission',Color=t.outputs['Color'],Strength=emit).outputs[0]
        nz=N('ShaderNodeTexNoise',Vector=c.outputs['Object'],Scale=6.,Detail=5.); b=N('ShaderNodeBump',Strength=bump,Distance=.05,Height=nz.outputs[0]); return N('ShaderNodeBsdfPrincipled',**{'Base__Color':t.outputs['Color'],'Roughness':rough,'Metallic':metal,'Specular__IOR__Level':spec,'Normal':b.outputs[0]}).outputs[0]
    return f
plain=lambda c,r=.6,m=0.,b=0.,bs=4.:(lambda n,N:N('ShaderNodeBsdfPrincipled',**{'Base__Color':(*c,1),'Roughness':r,'Metallic':m,**({'Normal':N('ShaderNodeBump',Strength=b,Distance=.08,Height=N('ShaderNodeTexNoise',Scale=bs,Detail=6.,Vector=N('ShaderNodeTexCoord').outputs['Object']).outputs[0]).outputs[0]} if b else {})}).outputs[0])
glow=lambda c,k:(lambda n,N:N('ShaderNodeEmission',Color=(*c,1),Strength=k).outputs[0])
def setmats():
    M.update(flat=mat('flat',img(HERE+'t_wall.png',bump=.25)),rug=mat('rug',img(HERE+'t_rug.png',rough=.95)),camo=mat('camo',img(HERE+'t_camo_d.png',(5,5),.9)),can=mat('can',img(HERE+'t_can.png',rough=.28,bump=0,spec=.6)),ply=mat('ply',plain((.42,.28,.15),.8,0,.3)),black=mat('black',plain((.012,.012,.013),.5)),rubber=mat('rubber',plain((.02,.02,.022),.75)),steel=mat('steel',plain((.35,.36,.37),.32,1.)),
        wood=mat('wood',plain((.045,.02,.011),.38,0,.35,7)),stoneP=mat('stoneP',carved),brass=mat('brass',plain((.55,.38,.15),.3,1.)),boot=mat('boot',plain((.022,.018,.014),.5,0,.4,8)),floor=mat('floor',plain((.030,.030,.032),.55,0,.3,2)),sand=mat('sand',plain((.055,.05,.045),.9,0,.6,8)),lamp=mat('lamp',glow((1,.95,.86),26)),soft=mat('soft',glow((.9,.95,1),5.)),un=mat('un',plain((.10,.30,.42),.45,0,.15)),tape=mat('tape',plain((.8,.35,.02),.6)),phone=mat('phone',plain((.5,.44,.33),.35)))
def box(c,s,m,rot=(0,0,0),bev=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=[math.radians(a) for a in rot]); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(M[m])
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2
    return o
def cyl(a,b,r,m,r2=None,n=24):
    a,b=Vector(a),Vector(b); d=b-a; bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=d.length,location=(a+b)/2); o=bpy.context.object; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.data.materials.append(M[m]); o.data.polygons.foreach_set('use_smooth',[len(p.vertices)==4 for p in o.data.polygons]); return o
def lathe(P,c,m,n=40): return sub(sheet('lathe',lambda a,b:(c[0]+float(np.interp(b,np.linspace(0,1,len(P)),[p[0] for p in P]))*math.cos(a*6.2832),c[1]+float(np.interp(b,np.linspace(0,1,len(P)),[p[0] for p in P]))*math.sin(a*6.2832),c[2]+float(np.interp(b,np.linspace(0,1,len(P)),[p[1] for p in P]))),n,len(P)*3,M[m]),1)
def group(objs,mtx): [setattr(o,'matrix_world',mtx@o.matrix_world) for o in objs]
def stand(x,y,h,ang=0):
    cyl((x,y,F+.9),(x,y,h),.09,'steel'); cyl((x,y,F+1),(x,y,F+(h-F)*.55),.14,'black')
    for k in range(3): a=math.radians(ang+120*k); cyl((x,y,F+2.6),(x+2.3*math.cos(a),y+2.3*math.sin(a),F+.08),.06,'steel'); 
    a=math.radians(ang); g=box((x+1.5*math.cos(a),y+1.5*math.sin(a),F+.55),(1.5,.75,.5),'sand',(0,8,ang),.2)
def fresnel(x,y,h,to,power=0):
    # a studio lamp: its housing, the lens burning, four barn doors, on a yoke
    stand(x,y,h-1.1,20); p=Vector((x,y,h)); q=(Vector(to)-p).to_track_quat('-Z','Y').to_matrix().to_4x4(); T=Matrix.Translation(p)@q; s=[]; bpy.context.view_layer.update()
    for o in (cyl((0,0,-.75),(0,0,.75),.86,'black'),cyl((0,0,.75),(0,0,1.0),.7,'black',.45),cyl((0,0,-.80),(0,0,-.77),.74,'lamp')): s.append(o)
    for k in range(4): a=math.pi/2*k; o=box((0,1.28,-1.25),(1.5 if k%2==0 else 1.5,.03,1.15),'black',(38,0,0),0); bpy.context.view_layer.update(); o.matrix_world=Matrix.Rotation(a,4,'Z')@o.matrix_world; s.append(o)
    for g in (-1,1): s.append(box((g*1.0,0,-.0),(.06,.22,.5),'steel',(0,0,0),0))
    bpy.context.view_layer.update(); group(s,T); tube('yoke',[(x-1,y,h),(x-1,y,h-.9),(x,y,h-1.15),(x+1,y,h-.9),(x+1,y,h)],.06,M['steel'])
def softbox(x,y,h,to):
    stand(x,y,h-1.2,70); p=Vector((x,y,h)); T=Matrix.Translation(p)@(Vector(to)-p).to_track_quat('-Z','Y').to_matrix().to_4x4(); a=[(-2.2,-1.6,-1.4),(2.2,-1.6,-1.4),(2.2,1.6,-1.4),(-2.2,1.6,-1.4)]; b=[(-.4,-.4,.3),(.4,-.4,.3),(.4,.4,.3),(-.4,.4,.3)]; s=[mesh('sb',a+b,[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]+[(4,5,6,7)],M['rubber'],False),mesh('sf',[(x*.985,y*.98,z-.01) for x,y,z in a],[(0,1,2,3)],M['soft'],False)]; bpy.context.view_layer.update(); group(s,T)
def monitor(x,y,z,yaw):
    # the field monitor everyone watches the picture on: hooded, on its own low stand, a strip of tape across the top
    for k in range(3): a=math.radians(30+120*k); cyl((x,y,z-2.0),(x+1.3*math.cos(a),y+1.3*math.sin(a),F+.06),.06,'steel')
    cyl((x,y,z-2.2),(x,y,z-.8),.08,'steel'); s=[box((0,.14,0),(2.7,.34,1.95),'black',(0,0,0),.07),box((0,-.22,1.02),(2.74,.72,.05),'rubber',(-4,0,0),0),box((-1.37,-.2,.35),(.05,.68,1.35),'rubber',(0,0,0),0),box((1.37,-.2,.35),(.05,.68,1.35),'rubber',(0,0,0),0),box((-.62,-.045,-.90),(.95,.012,.15),'tape',(0,0,0),0)]
    s.append(mesh('mon',[(-1.24,-.036,-.79),(1.24,-.036,-.79),(1.24,-.036,.88),(-1.24,-.036,.88)],[(0,1,2,3)],M['screen'],False,uv=[(0,0),(1,0),(1,1),(0,1)])); bpy.ops.mesh.primitive_uv_sphere_add(radius=.05,location=(1.1,-.05,-.89)); o=bpy.context.object; M['tally']=mat('tally',glow((1,.03,.02),9)); o.data.materials.append(M['tally']); s.append(o); bpy.context.view_layer.update(); group(s,Matrix.Translation(Vector((x,y,z)))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(-14),4,'X')); tube('cab',[(x,y+.3,z-.9),(x-.3,y+.9,z-1.8),(x-1.2,y+1.2,F+.1),(x-4,y+2.5,F+.1),(x-5,y+5,F+.1)],.05,M['rubber'])
def dim(k):
    # the painted wall and the stone left in the dark, as they are on the air
    for n in ('flat','stoneP','wood'):
        t=M[n].node_tree; b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED'); i=b.inputs['Base Color']; h=t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Value'].default_value=k
        if i.links: t.links.new(i.links[0].from_socket,h.inputs['Color'])
        else: h.inputs['Color'].default_value=i.default_value
        t.links.new(h.outputs[0],i)
def camera(x,y,h,to,screen):
    # the film camera on its tripod, from behind: body, lens with its matte box, top handle, the monitor on an arm showing what it's shooting
    for k in (0,1,2): a=math.radians(90+120*k); cyl((x,y,h-1.3),(x+2.2*math.cos(a),y+2.2*math.sin(a),F+.05),.11,'black'); cyl((x+1.0*math.cos(a),y+1.0*math.sin(a),h-1.3-(h-1.3-F)*.455),(x+2.2*math.cos(a),y+2.2*math.sin(a),F+.05),.08,'steel')
    cyl((x,y,h-1.5),(x,y,h-.8),.42,'black'); d=Vector(to)-Vector((x,y,h)); T=Matrix.Translation(Vector((x,y,h)))@Matrix.Rotation(math.atan2(d.y,d.x)-math.pi/2,4,'Z')@Matrix.Rotation(math.radians(-2),4,'X')
    s=[box((0,0,0),(1.05,2.3,1.35),'black'),box((0,-1.5,-.05),(.9,.75,1.1),'rubber'),cyl((0,1.1,.05),(0,2.3,.05),.48,'black'),cyl((0,1.5,.05),(0,1.7,.05),.56,'rubber'),box((0,2.75,.05),(1.75,.7,1.35),'black'),box((0,3.15,.95),(1.75,.5,.05),'black',(-18,0,0),0),box((.62,.2,.15),(.16,1.3,.9),'rubber'),cyl((0,-.9,1.15),(0,.9,1.15),.12,'rubber'),cyl((0,-.8,.6),(0,-.8,1.15),.08,'black'),cyl((0,.8,.6),(0,.8,1.15),.08,'black'),cyl((-.35,-.2,1.05),(-.35,1.8,1.05),.15,'rubber'),cyl((-.5,-2.9,-.9),(-.3,-.6,-.9),.07,'black')]
    bpy.context.view_layer.update(); group(s,T)
def helmet(c,rot,hole=True):
    o=sheet('helm',lambda a,b:((1.02+.16*ss(.86,1,b))*math.sin(b*1.72)*math.cos(a*6.2832),(1.2+.16*ss(.86,1,b))*math.sin(b*1.72)*math.sin(a*6.2832),.95*math.cos(b*1.72)),40,22,M['un']); solid(o,.06); o.location=c; o.rotation_euler=[math.radians(a) for a in rot]; return o
def chair():
    # the carved chair: posts, a rail with its ends rolled over, splat, arms that curl under his hands
    for g in (-1,1):
        cyl((g*1.75,1.45,F),(g*1.72,1.75,5.0),.15,'wood'); cyl((g*1.75,-1.75,F),(g*1.75,-1.75,1.55),.15,'wood'); tube('armr',[(g*1.75,1.6,1.9),(g*1.8,.2,1.85),(g*1.82,-1.3,1.7),(g*1.84,-2.1,1.62),(g*1.84,-2.35,1.35),(g*1.84,-2.1,1.15),(g*1.84,-1.9,1.3)],.17,M['wood'])
        tube('roll',[(g*1.0,1.78,4.95),(g*1.9,1.75,5.05),(g*2.35,1.7,5.2),(g*2.5,1.7,4.95),(g*2.3,1.7,4.78),(g*2.15,1.7,4.92)],.17,M['wood'])
        for z in (F+.9,F+2.0): cyl((g*1.75,-1.75,z),(g*1.75,1.45,z),.09,'wood')
    box((0,0,-.95),(3.75,3.6,.28),'wood'); box((0,1.78,5.0),(3.4,.26,.42),'wood'); box((0,1.72,2.7),(1.3,.14,4.4),'wood'); box((0,-1.75,-1.5),(3.4,.14,.7),'wood'); box((0,-1.75,F+.5),(3.4,.16,.2),'wood')
def pillar(x,y,h,sd):
    def f(a,b): t=a*6.2832; r=1.55+.05*noise(t*2+sd,b*14)+.035*math.sin(t*5-b*31); k=max(abs(math.cos(t)),abs(math.sin(t)))**.35; return (x+r*math.cos(t)/k,y+r*.85*math.sin(t)/k,F+b*h)
    o=sheet('pil',f,90,150,M['stoneP']); box((x,y,F+.7),(4.2,3.9,1.5),'stoneP',(0,0,3),.15); box((x-.1,y,F+1.9),(3.7,3.5,1.0),'stoneP',(0,0,-2),.15)
def build(screen=None):
    setmats(); sc=mat('screen',img(screen or HERE+'t_wall.png',emit=1.5)); M['screen']=sc
    Y=7.2; X0,X1,Z1=-9.0,9.6,13.2; mesh('flat',[(X0,Y,F),(X1,Y,F),(X1,Y,Z1),(X0,Y,Z1)],[(0,1,2,3)],M['flat'],False,uv=[(0,0),(1,0),(1,1),(0,1)])
    # what holds it up: a timber frame, its raw edge, braces back to the floor with a bag on each
    box((X0-.10,Y+.28,(F+Z1)/2),(.2,.75,Z1-F),'ply'); box(((X0+X1)/2,Y+.28,Z1+.1),(X1-X0+.4,.75,.2),'ply'); [cyl((x,Y+.6,Z1-4),(x-1.2,Y+7.5,F+.1),.14,'ply') for x in (X0+.1,X0+6)]; cyl((X0+.1,Y+.6,F+2),(X0-1.1,Y+7.5,F+.3),.12,'ply'); box((X0-1.1,Y+7,F+.45),(1.9,1,.7),'sand',(0,0,20),.25)
    pillar(-5.0,5.7,17.2,1.); pillar(8.2,5.6,17.2,4.); mesh('fl',[(-60,-60,F),(60,-60,F),(60,60,F),(-60,60,F)],[(0,1,2,3)],M['floor'],False); mesh('rug',[(-6.4,-7.0,F+.03),(6.4,-7.0,F+.03),(6.4,2.6,F+.03),(-6.4,2.6,F+.03)],[(0,1,2,3)],M['rug'],False,uv=[(0,0),(1,0),(1,1),(0,1)])
    r=np.random.default_rng(5)
    for i in range(46): x,y=r.uniform(-9,9),r.uniform(3.4,6.8); s=r.uniform(.15,.5); o=box((x,y,F+s*.3),(s*1.5,s,s*.8),'stoneP',tuple(r.uniform(-30,30,3)),.06)
    chair(); helmet((-4.9,.2,F+.46),(12,-8,30)); helmet((-3.3,-.7,F+.5),(-10,14,80)); helmet((6.6,-.2,F+.57),(8,20,140))
    # the brass table, and what's on it now: his empties and the telephone
    tx,ty=4.44,-2.04; lathe([(1.0,0),(1.02,.12),(.55,.3),(.2,.5),(.16,1.6),(.26,1.75),(.16,1.9),(.13,3.4),(.24,3.55),(.3,3.7),(.9,3.85),(1.5,3.9),(1.55,4.0),(1.5,4.1),(0,4.1)],(tx,ty,F),'brass'); tz=F+4.1
    for x,y,rt in ((-.75,-.5,0),(-.2,-.95,0),(.75,-.55,1)): can((tx+x,ty+y,tz+.62 if not rt else tz+.34),(0,0,1) if not rt else (.9,.5,0))
    px,py=tx+.15,ty+.5; lathe([(.66,0),(.66,.12),(.5,.2),(.3,.5),(.2,.85),(.2,1.0),(0,1.02)],(px,py,tz),'brass'); cyl((px-.1,py-.42,tz+.38),(px-.16,py-.56,tz+.52),.27,'phone')
    for g in (-1,1): tube('fork',[(px,py,tz+.95),(px+g*.3,py,tz+.98),(px+g*.42,py,tz+1.12),(px+g*.44,py,tz+1.3)],.05,M['brass'])
    tube('hs',[(px-.95,py,tz+1.22),(px-.8,py,tz+1.36),(px-.3,py,tz+1.42),(px+.3,py,tz+1.42),(px+.8,py,tz+1.36),(px+.95,py,tz+1.22)],.10,M['phone']); [lathe([(.10,.30),(.16,.18),(.27,.04),(.27,-.03),(0,-.02)],(px+g*.95,py,tz+.98),'phone',24) for g in (-1,1)]
    # past the end of the wall: the studio's own black drapes and a stepladder
    M['drape']=mat('drape',plain((.045,.050,.066),.9)); sheet('drape',lambda a,b:(lerp(-70,-7.5,a),17+.5*math.sin(a*350)+.25*math.sin(a*141),lerp(20,F,b)),980,3,M['drape'])
    lx,ly=-11.5,10.5
    for g in (-1,1): cyl((lx+g*1.1,ly,F),(lx+g*.75,ly+1.3,7.0),.10,'tape'); cyl((lx+g*1.1,ly+3.2,F),(lx+g*.75,ly+1.5,7.0),.08,'steel')
    for k in range(6): t=(k+1)/7; box((lx,ly+1.3*t,F+(7.0-F)*t),(2.2-.7*t,.5,.09),'steel')
    box((lx,ly+1.4,7.05),(1.9,1.1,.14),'tape')
    # cables across the floor, tape where the camera goes
    for P in ([(-6.5,-9,0),(-4,-6.8,0),(-1,-8.4,0),(3,-7.4,0),(8,-9,0),(14,-7,0)],[(-5,-12,0),(-1,-10.5,0),(2,-12,0),(7,-9.4,0),(12,-11,0)],[(7,-5,0),(9,-7,0),(8.5,-10,0),(12,-14,0)]): tube('cab',[(x,y,F+.1) for x,y,_ in P],.07,M['rubber'])
def can(c,d,m='can'):
    d=Vector(d).normalized(); o=sheet('can',lambda a,b:(.33*math.cos(a*6.2832),.33*math.sin(a*6.2832),lerp(-.56,.50,b)),30,4,M['can']); t=lathe([(.33,.50),(.325,.54),(.27,.63),(.275,.65),(.255,.65),(.24,.60),(0,.60)],(0,0,0),'steel',30); u=lathe([(0,-.58),(.22,-.62),(.27,-.64),(.32,-.56)],(0,0,0),'steel',30); bpy.context.view_layer.update(); group([o,t,u],Matrix.Translation(Vector(c))@d.to_track_quat('Z','X').to_matrix().to_4x4()); return [o,t,u]
def slate(open_,x,z,y=-4.6,rot=0.,k=.55):
    # the clapper board: a white board lettered by hand, two striped sticks on a hinge, the top one up by open_ degrees
    M['slate']=mat('slate',img(HERE+'t_slate_d.png',rough=.45,bump=0)); M['stick']=mat('stick',img(HERE+'t_stick_d.png',rough=.45,bump=0)); w,h=4.0*k,3.0*k; o=[]
    o.append(mesh('sl',[(-w/2,-.03,-h/2),(w/2,-.03,-h/2),(w/2,-.03,h/2),(-w/2,-.03,h/2)],[(0,1,2,3)],M['slate'],False,uv=[(0,0),(1,0),(1,1),(0,1)])); o.append(box((0,.04,0),(w+.06,.10,h+.06),'black',(0,0,0),.02)); s=[]
    for top in (0,1):
        t=.40*k; z0=h/2+.02+top*(t+.02); b=box((0,.0,z0+t/2),(w+.06,.14,t),'ply',(0,0,0),.015); f=mesh('st',[(-w/2-.03,-.075,z0),(w/2+.03,-.075,z0),(w/2+.03,-.075,z0+t),(-w/2-.03,-.075,z0+t)],[(0,1,2,3)],M['stick'],False,uv=[(0,0),(1,0),(1,1),(0,1)] if top else [(0,1),(1,1),(1,0),(0,0)]); bpy.context.view_layer.update()
        if top: H=Vector((-w/2+.05,0,z0)); R_=Matrix.Translation(H)@Matrix.Rotation(math.radians(-open_),4,'Y')@Matrix.Translation(-H); group([b,f],R_)
        o+=[b,f]
    o.append(cyl((-w/2+.10,-.11,h/2+.02+.2*k),(-w/2+.10,.1,h/2+.02+.2*k),.06,'steel')); bpy.context.view_layer.update(); group(o,Matrix.Translation(Vector((x,y,z)))@Matrix.Rotation(math.radians(rot),4,'Y')@Matrix.Rotation(math.radians(-8),4,'X')); return o
