# run.sh NAME THEME W H DPR TIMES COLS SCALE : rebuild the doors pack into the live form and photograph
S=/tmp/claude-0/s/012384828940/scratchpad; cd /home/user/mcu-tracker/mockup-data; python3 -I themes/split.py out/mainroot/index.html $S/sk/realo > $S/door/split.log && rm -f $S/sk/live2/doors*.js $S/sk/live2/west.*.js $S/sk/live2/kit.*.js $S/sk/live2/t-*.js && cp $S/sk/realo/* $S/sk/live2/; cd $S; rm -f door/sh/$1_*
ROOT=/tmp/claude-0/s/012384828940/scratchpad/sk/live2 timeout 110 node /home/user/mcu-tracker/mockup-data/doors/shots.js door/sh/$1 $2 $3 $4 $5 "$6" | grep -v "GPU stall\|vibrate\|Service W"; python3 -I ff/sheet3.py door/$1.png $7 "door/sh/$1_*" > /dev/null
python3 -I -c "
import sys; sys.path.insert(0,'$S/py'); import cv2; a=cv2.imread('$S/door/$1.png'); f=$8/a.shape[1]; cv2.imwrite('$S/door/$1.png',cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA))"
