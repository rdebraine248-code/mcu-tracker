# film3.sh THEME PLAN TOTALms NAME : three parts at once, joined
S=/tmp/claude-0/s/012384828940/scratchpad; cd /home/user/mcu-tracker/mockup-data/themes; T=$1 P=$2 E=$3 N=$4 O=$S/clips/$4; rm -rf $O; mkdir -p $O; A=$((E*42/100/40*40)); B=$((E*72/100/40*40))
PLANF=$P node film-plan.js $S/wk/d-$T.html $O/f 0 $A > $O/1.log 2>&1 & PLANF=$P node film-plan.js $S/wk/d-$T.html $O/f $A $B > $O/2.log 2>&1 & PLANF=$P node film-plan.js $S/wk/d-$T.html $O/f $B $E > $O/3.log 2>&1 & wait
ls $O/f/*.jpg | sort -V | awk '{print "file \x27"$0"\x27\nduration 0.04"}' > $O/l.txt; ffmpeg -y -loglevel error -r 25 -f concat -safe 0 -i $O/l.txt -r 25 -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -movflags +faststart $S/clips/$N.mp4; echo done > $O/done
