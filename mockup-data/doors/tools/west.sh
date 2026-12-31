# west.sh NAME PACK W H DPR "t;t;t,rel" COLS WIDTH : photograph Westview by itself on a stand-in page
S=/tmp/claude-0/s/012384828940/scratchpad; cd /home/user/mcu-tracker/mockup-data/wanda; python3 -c "
import sys; sys.path.insert(0,'.'); import westpack; open('$S/door/west_t.js','w').write(westpack.js('$2'))"
cd $S; rm -f door/sh/$1_*; timeout 115 node door/wshots.js door/sh/$1 $3 $4 $5 "$6" | grep -v "GPU stall"; python3 -I ff/sheet3.py door/$1.png $7 "door/sh/$1_*" > /dev/null
python3 -I -c "
import sys; sys.path.insert(0,'$S/py'); import cv2; a=cv2.imread('$S/door/$1.png'); f=$8/a.shape[1]; cv2.imwrite('$S/door/$1.png',cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA))"
