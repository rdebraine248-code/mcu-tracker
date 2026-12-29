# More of the spell book's pictures, for the pages past the first: python3 -I art2.py CACHE_DIR
# The lining is real: an 18th-century paste paper, the kind used inside book covers (Met 824539, public domain). The headpiece on the bookplate is printed from Met 422674, as a printer's block. The torn newsprint is made here
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from art import *; from art import ss,blur,noise,save,src
def lum(im): return np.asarray(im.convert('L')).astype(float)/255
# the inside of the cover: the paper's own combed pattern, laid down in deep teal
im=src(824539); w0,h0=im.size; w,h=864,1000; cw=w0*.62; ch=cw*h/w; im=im.crop((int(w0*.12),int(h0*.1),int(w0*.12+cw),int(h0*.1+ch))).resize((w,h),Image.LANCZOS)
g=lum(im); g=g-blur(g,60)+.5; a,b=np.percentile(g,[3,97]); t=np.clip((g-a)/(b-a),0,1); R=[[0,9,27,32],[.45,18,50,55],[.8,38,80,80],[1,86,118,104]]; R=np.array(R,float); o=np.dstack([np.interp(t,R[:,0],R[:,c]) for c in (1,2,3)])
y,x=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(x,w-1-x),y)/40.; o*=(1-.45*np.exp(-e))[...,None]; print('lining',save('lining',o,62))
# the headpiece: the engraving as it prints, brown-black ink on the plate's own ground
im=src(422674); w,h=720,150; g=np.asarray(im).astype(float)/255; W0,H0=im.size; cw=W0*.88; ch=cw*h/w; cy=H0*.5; c=im.crop((int(W0*.06),int(cy-ch/2),int(W0*.06+cw),int(cy+ch/2))).resize((w,h),Image.LANCZOS); g=lum(c); lo=blur(g,40); g=g-lo+lo.mean(); a,b=np.percentile(g,[8,92]); t=np.clip((g-a)/(b-a),0,1); t=ss(t,.18,.74); o=np.dstack([np.full((h,w),v) for v in (58.,30.,14.)]+[(1-t)*235]); print('headpiece',save('headpiece',o,60))
# a clipping: newsprint gone brown at its torn edges. A border picture, so it can be any length: 60 px of tear all round, the middle plain
n=360; r=np.random.default_rng(31); y,x=np.mgrid[0:n,0:n].astype(float)
def rag(seed,amp):   # a torn edge that meets itself where the picture repeats
    q=np.random.default_rng(seed); L=n-120.; u=(np.arange(n)-60)/L; v=np.zeros(n)
    for k in (1,2,3,5,8,13,21,34): v+=q.uniform(.3,1)*np.sin(2*np.pi*(k*u+q.random()))/k**.62
    return v/np.abs(v).max()*amp
T,B,Lf,Rt=[rag(s,3.6) for s in (1,2,3,4)]; m=16; d=np.minimum(np.minimum(y-m-T[None,:],n-1-m-B[None,:]-y),np.minimum(x-m-Lf[:,None],n-1-m-Rt[:,None]-x)); al=ss(d,-.6,.9)
f=noise(n,n,9,41,3); f2=noise(n,n,3,42,2); fade=ss(42-d,0,26); lite=.985+(.07*(f-.5)+.05*(f2-.5))*fade; core=np.array([232,222,196],float)*lite[...,None]; tear=np.exp(-np.clip(d-1.5,0,None)/2.2); brown=np.exp(-np.clip(d,0,None)/16.)*.2*fade; core=core*(1-brown)[...,None]; core=core+tear[...,None]*np.array([16,16,18])
sh=blur(np.roll((d>0).astype(float),(4,1),(0,1)),5)*.55; A=al+sh*(1-al); c=(core*al[...,None]+np.array([52,26,8])*(sh*(1-al))[...,None])/np.maximum(A,.001)[...,None]; print('clip',save('clip',np.dstack([c,A*255]),82))
