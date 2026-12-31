# wl.sh NAME THEME W H HOLD "times" COLS WIDTH
S=/tmp/claude-0/s/012384828940/scratchpad; cd $S; rm -f door/sh/$1_*; timeout 118 node door/westlive.js $S/sk/live2 door/sh/$1 $2 $3 $4 $5 "$6" | grep -v "GPU stall"; python3 -I ff/sheet3.py door/$1.png $7 "door/sh/$1_*" >/dev/null; python3 -I -c "
import sys; sys.path.insert(0,'$S/py'); import cv2; a=cv2.imread('$S/door/$1.png'); f=$8/a.shape[1]; cv2.imwrite('$S/door/$1.png',cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA))"
