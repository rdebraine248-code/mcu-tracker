# a picture close up with a grid in its own pixels, to trace from: python3 zoom.py NAME x0 y0 x1 y1 OUT.png [step] [traced.json]
from press import *; import json
n,x0,y0,x1,y1,o=sys.argv[1],*map(int,sys.argv[2:6]),sys.argv[6]; st=int(sys.argv[7]) if len(sys.argv)>7 else 50
im=(load(n)[y0:y1,x0:x1]*255).astype(np.uint8)[...,::-1].copy(); k=min(1500/(x1-x0),1200/(y1-y0)); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
for x in range((x0//st+1)*st,x1,st): cv2.line(im,(int((x-x0)*k),0),(int((x-x0)*k),im.shape[0]),(255,120,0),1); cv2.putText(im,str(x),(int((x-x0)*k)+2,11),0,.4,(0,0,255),1,cv2.LINE_AA)
for y in range((y0//st+1)*st,y1,st): cv2.line(im,(0,int((y-y0)*k)),(im.shape[1],int((y-y0)*k)),(255,120,0),1); cv2.putText(im,str(y),(2,int((y-y0)*k)-2),0,.4,(0,0,255),1,cv2.LINE_AA)
if len(sys.argv)>8:
    for P in json.load(open(sys.argv[8])).get(n,{}).values(): cv2.polylines(im,[np.round((np.array(P,f)-[x0,y0])*k).astype(np.int32)],True,(0,255,0),1,cv2.LINE_AA)
cv2.imwrite(o,im)
