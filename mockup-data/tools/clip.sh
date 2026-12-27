#!/bin/bash
# an egg's clip: bash tools/clip.sh SCENE FROM [MIDDLE ...] TO   (ms on the egg's clock; one browser for each part, so three parts at most) -> out/rec/SCENE.mp4, and how much it flashes
# e.g. bash tools/clip.sh cleanup 700 4600 8200 13200        HTML=<built index.html> to record another build
cd /home/user/mcu-tracker/mockup-data; s=$1; shift; p=$1; shift; export TAG=$s DSF=${DSF:-2} SEED=${SEED:-5}; O=out/rec; rm -rf "$O/$s"; mkdir -p "$O"
for z in "$@"; do FROM=$p TO=$z node tools/rec.js "$s" > "$O/$s.$p.log" 2>&1 & p=$z; done; wait
n=$(ls "$O/$s" | head -1); n=$((10#${n%.jpg})); ffmpeg -v error -y -framerate 25 -start_number $n -i "$O/$s/%04d.jpg" -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2,format=yuv420p,setsar=1" -an -c:v libx264 -crf 21 -preset fast -movflags +faststart "$O/$s.mp4"
grep -h foundAt "$O/$s".*.log | cut -c1-160; python3 -I tools/flash.py "$s" | grep worst; ls -la "$O/$s.mp4"
