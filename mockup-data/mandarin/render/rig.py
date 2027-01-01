# posing him: rig.pose(V, {'upperarm01.R': (x,y,z degrees), ...}) turns each bone about its head, in the model's own axes (x to his left, y up, z forward), and everything after it goes along
import mh,numpy as np
from scipy.spatial import cKDTree
N=[b['name'] for b in mh.BONES]; PAR=[b['parent'] for b in mh.BONES]; L=np.array([b['pos'] for b in mh.BONES],float); J0=np.zeros_like(L)
for i,p in enumerate(PAR): J0[i]=L[i]+(J0[p] if p>=0 else 0)
J0+=np.array([0,.563,-.763])   # the file's skeleton is set off from the body by this much (checked against the shoulder, neck and head markers)
_b=np.unique(mh.QUADS[mh.MAT==0]); _t=cKDTree(mh._V[_b])
def rot(x,y,z):
    x,y,z=np.radians([x,y,z]); cx,sx,cy,sy,cz,sz=np.cos(x),np.sin(x),np.cos(y),np.sin(y),np.cos(z),np.sin(z)
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
def joints(V): d,k=_t.query(J0,24); w=1/(d+.15)**2; return J0+((V-mh._V)[_b][k]*(w/w.sum(1,keepdims=True))[:,:,None]).sum(1)
def pose(V,P,root=None):
    # V: the model's own axes (mh.body)
    J=joints(V); n=len(N); R=np.zeros((n,3,3)); T=np.zeros((n,3)); q={k+'____head':(v if isinstance(v,np.ndarray) else rot(*v)) for k,v in P.items()}
    for i in range(n):
        p=PAR[i]; A,t=(R[p],T[p]) if p>=0 else ((rot(*root[0]),np.array(root[1],float)) if root else (np.eye(3),np.zeros(3))); q0=q.get(N[i])
        if q0 is None: R[i],T[i]=A,t
        else: R[i]=A@q0; T[i]=A@J[i]+t-R[i]@J[i]
    W=mh.SKW; out=np.zeros_like(V)
    for c in range(4): k=mh.SKI[:,c]; out+=W[:,c:c+1]*(np.einsum('nij,nj->ni',R[k],V)+T[k])
    Jp=np.einsum('nij,nj->ni',R,J)+T; return out/W.sum(1,keepdims=True),dict(zip(N,Jp)),dict(zip(N,R))
# ---- aiming: turns given as matrices. ax(axis, degrees); aim(J, bone, child, direction, twist) lays a bone along a direction; hand(J, side, curls) closes the fingers
def ax(a,d): a=np.array(a,float); a/=np.linalg.norm(a); t=np.radians(d); K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]); return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
def turn(u,v):
    u=u/np.linalg.norm(u); v=np.array(v,float); v/=np.linalg.norm(v); c=np.cross(u,v); s=np.linalg.norm(c)
    return np.eye(3) if s<1e-6 else ax(c,np.degrees(np.arctan2(s,u@v)))
at=lambda J,n:J[N.index(n+'____head')]
def arm(J,s,elbow,wrist,twist=0,bend=(0,0,0),curl=(30,40,25),thumb=(10,15),spread=0,ring=None):
    # s: 'L'/'R'; where his elbow and wrist go (the model's axes). twist turns the forearm and hand about itself; bend: the wrist's own turn (up/down, side to side, about itself), in the hand's resting axes
    sh,el,wr=at(J,'upperarm01.'+s),at(J,'lowerarm01.'+s),at(J,'wrist.'+s); A=turn(el-sh,np.array(elbow)-sh); e2=sh+A@(el-sh); f=wr-el; B=turn(A@f,np.array(wrist)-e2)@A; d=B@f; B=ax(d,twist)@B; P={'upperarm01.'+s:A,'lowerarm01.'+s:A.T@B}
    k2,k3,k5=at(J,'finger2-1.'+s),at(J,'finger3-1.'+s),at(J,'finger5-1.'+s); across=k5-k2; along=k3-wr; palm=np.cross(along,across)*(1 if s=='L' else -1); P['wrist.'+s]=ax(along,bend[2])@ax(palm,bend[1])@ax(across,bend[0]*(1 if s=='R' else 1))
    for q in range(2,6):
        c=curl if not isinstance(curl[0],(tuple,list)) else curl[q-2]
        for j in range(3): n=f'finger{q}-{j+1}.{s}'; P[n]=ax(across,-c[j]*SG[s])@(ax(palm,spread*(q-3.5)) if j==0 else np.eye(3))
    t1,t2=at(J,'finger1-1.'+s),at(J,'finger1-3.'+s); P['finger1-2.'+s]=ax(np.cross(t2-t1,palm),thumb[0]); P['finger1-3.'+s]=ax(np.cross(t2-t1,palm),thumb[1]); return P
SG={'L':1,'R':1}
