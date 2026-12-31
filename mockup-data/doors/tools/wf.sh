# wf.sh KIND NAME THEME : clip_NAME.mp4 of the real thing (KIND west, chaos or doors)
S=/tmp/claude-0/s/012384828940/scratchpad; O=$S/door/fm_$2; rm -rf $S/sk/film_$2; cp -r $S/sk/live2 $S/sk/film_$2; cd $S; node door/wfilm.js $1 $O $S/sk/film_$2 $3 2>&1 | grep -v "GPU stall"
ffmpeg -y -loglevel error -framerate 30 -i $O/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -preset medium -movflags +faststart $S/door/clip_$2.mp4; ls -la $S/door/clip_$2.mp4; echo FILMED $2; rm -rf $S/sk/film_$2
