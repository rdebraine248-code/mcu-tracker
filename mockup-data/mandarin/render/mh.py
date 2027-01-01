# the open human model (MakeHuman's base and its shape targets): mh.body({target: amount}) -> vertices (metres, z up, facing -y), quads, uvs, face groups
import json,numpy as np
P=__import__('os').environ['WORK']+'/md/npm/mh/package/'
_m=json.load(open(P+'public/data/models/human_full_size.json')); _V=np.array(_m['vertices'],float).reshape(-1,3); _F=np.array(_m['faces']).reshape(-1,10)
GROUP=[x.get('DbgName') for x in _m['materials']]; QUADS=_F[:,1:5]; MAT=_F[:,5]; UVI=_F[:,6:10]; UV=np.array(_m['uvs'][0],float).reshape(-1,2)
SKI=np.array(_m['skinIndices']).reshape(-1,4); SKW=np.array(_m['skinWeights'],float).reshape(-1,4); BONES=_m['bones']
_T=json.load(open(P+'src/json/targets/target-list.json'))['targets']; NAMES=[k.replace('data/targets/','').replace('.target','') for k in sorted(_T)]; _B=np.memmap(P+'public/data/targets/targets.bin',dtype=np.int16,mode='r')
def target(n,order=None):
    i=NAMES.index(n); N=len(NAMES); return np.array(_B[i*_V.size:(i+1)*_V.size],float).reshape(-1,3)*1e-3
def body(mix):
    v=_V.copy()
    for n,a in mix.items(): v+=target(n)*a
    return v
def world(v,o=(0,0,0)): w=np.stack([v[:,0],-v[:,2],v[:,1]],1)*.1; return w-np.array(o)
