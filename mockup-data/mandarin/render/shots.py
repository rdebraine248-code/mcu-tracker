# one frame of either shot: shots.py SHOT OUT W H SPP HAIR JSON   (SHOT: close | set)
import sys,time,json; sys.path.insert(0,__import__('os').environ['WORK']+'/mand')
from seat import *
def close(out,w,h,spp,q,a):
    g=lambda k,d=0.:a.get(k,d); start(w,h,spp); build(None); dim(.06); op=g('open')*.5; RV=raw({'expression/units/caucasian/mouth-open':op*.8,'expression/units/caucasian/mouth-retraction':op*.15}); V=P(RV); HEAD=head(V)+hair(V,q,lambda X:-1.30+.3*np.clip(np.abs(X[:,:,0])/.9,0,1)**2+9*ss(5.3,5.9,X[:,:,2]))+glasses(V); coat(); hx,hz=g('hx'),g('hz')
    AP,AJ,_=rig.pose(RV,rig.arm(rig.joints(RV),'R',(-2.5,3.5,1.0),(-1.50+hx,4.86+hz,2.35),-22+g('tw'),(8,0,0),((38,55,30),(44,60,34),(50,62,36),(54,64,36)),(14,20),3)); arms(AP,AJ,'R'); sleeve(AJ,'R')
    e=bpy.data.objects.new('neck',None); e.location=(0,.1,5.9); bpy.context.scene.collection.objects.link(e); bpy.context.view_layer.update()
    for o in HEAD: o.parent=e; o.matrix_parent_inverse=e.matrix_world.inverted()
    e.rotation_euler=[math.radians(g(k,d)) for k,d in (('nod',4),('tilt',4),('turn',14))]
    if 'slate' in a: slate(a['slate'][0],a['slate'][1],a['slate'][2],rot=a['slate'][3])
    lamp('key',(-3.4,-6.6,14.6),(0,-1.2,6.8),4400,.30,(1,.97,.94)); lamp('fill',(8,-9,4),(0,-1,6),26,3.,(.9,.85,.9)); lamp('rim',(6,5,10),(0,0,7),300,1.0,(.8,.9,1)); lamp('wallL',(-8,2.5,14),(1,7,6),260,1.,(.8,.95,1))
    wd=w>h; c=cam((.6,-30,4.9),(.02,0,6.62+.02*wd),36*30/a.get('wid',7.4 if wd else 5.0 if w==h else 3.0)); c.data.dof.use_dof=True; c.data.dof.focus_distance=28.6; c.data.dof.aperture_fstop=1.3; shoot(out)
def lights():
    fresnel(-1.3,-7.3,11.4,(0,-1,5)); softbox(10.4,-3.9,11.0,(0,-1,4)); camera(3.0,-12.8,-1.5,(0,-1,6.3),'screen'); monitor(7.1,-15.0,-.4,38); lamp('key',(-1.1,-8.0,11.2),(0,-1,4),3300,1.2,(1,.93,.84)); lamp('soft',(9.6,-4.8,10.6),(0,-1,3),2300,3.6,(.9,.95,1)); lamp('wash',(-3,-5,13),(1,7,5),2300,2.,(1,.95,.9)); lamp('room',(6,-30,20),(0,0,2),1700,14.,(.6,.75,1)); lamp('back',(-13,5,13),(-12,14,4),900,2.,(.55,.72,1))
def sets(out,w,h,spp,q,a):
    # first what the film camera sees, for its own monitor, then the room
    s=start(200,140,6); build(HERE+'screen.png'); man(a,q); lights(); hide=[o for o in bpy.data.objects if o.location.y<-9 or any(v[1]<-9 for v in [o.matrix_world.translation])]; [setattr(o,'hide_render',True) for o in hide if o.type!='LIGHT']
    cam((2.0,-16,1.6),(0,-1,5.9),36*15/7.4); fd=out.replace('.png','_f.png'); shoot(fd); [setattr(o,'hide_render',False) for o in hide]; im=bpy.data.images.load(fd); [setattr(n,'image',im) for n in M['screen'].node_tree.nodes if n.type=='TEX_IMAGE']
    s.render.resolution_x=w; s.render.resolution_y=h; s.cycles.samples=spp; wd=w>h; v=a.get('view',[-.5,0,1.95] if not wd else [-1.6,0,1.9]); c=cam((17.6,-28.6,5.6),tuple(v),36*33/a.get('wid',26 if wd else 20.6 if w==h else 11.6)); c.data.dof.use_dof=True; c.data.dof.focus_distance=33; c.data.dof.aperture_fstop=1.4; shoot(out)
if __name__=='__main__': t=time.time(); k,out,w,h,spp,q,a=sys.argv[1:8]; (close if k=='close' else sets)(out,int(w),int(h),int(spp),float(q),json.loads(a)); print('done %.1f'%(time.time()-t))
