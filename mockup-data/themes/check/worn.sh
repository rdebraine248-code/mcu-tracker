# worn.sh OUTDIR PAR THEMES... < lines ("ct80 sokovia"): each line in each theme
S=${LIVE:?the live form, mklive.sh OUT}; export O=$1 P=$2; shift 2; mkdir -p $O; cd /home/user/mcu-tracker/mockup-data; [ -d $O/root ] || cp -r $S $O/root; L=$(cat); export O
one(){ T=$1; shift; f="$O/$T ${*}.txt"; f="${f// /_}"; s=$(date +%s); THEME=$T timeout 900 node -r ./tests/worn.js tests/$1.js $O/root/index.html ${@:2} > "$f" 2>&1; c=$?; echo "$(( $(date +%s)-s ))s $([ $c = 0 ] && echo ok || echo FAILED) | $T | $* | $(tail -3 "$f" | tr '\n' ' ' | cut -c1-420)" >> $O/ALL; }; export -f one
while read -r l; do for t in "$@"; do printf '%s\0' "$t $l"; done; done <<< "$L" | xargs -0 -P $P -I{} bash -c 'one {}'; echo "DONE $(grep -c 'FAILED |' $O/ALL) failed of $(wc -l < $O/ALL)" >> $O/ALL
