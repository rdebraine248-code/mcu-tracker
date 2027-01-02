#!/bin/bash
# the full suite against out/mainroot, three browsers at a time (about 25 minutes); $1 = log name -> ${LOGDIR:-/tmp}/$1/: a file for each test, and ALL with one line each, slowest known first
# ONLY='ct85|ct77|smoke' runs just the lines that match, for a small change that only needs the tests that cover it; PAR=2 runs two at a time
# SRC=DIR runs it on another build, such as the one with the themes in it (themes/split.py), which also gets swtheme. ct81 access and ct83 access need that build: the doors are a file split.py writes
# it works on a copy of the build, so the source can be edited while it runs. Run it in the background and read ALL: the last line says DONE and how many failed
cd /home/user/mcu-tracker/mockup-data; export L=${LOGDIR:-/tmp}/$1; rm -rf "$L"; mkdir -p "$L"; cp -r ${SRC:-out/mainroot} "$L/root"; export ROOT=$L/root
t(){ n="$*"; s=$(date +%s); f="$L/${n// /_}.txt"; case $1 in content) node tests/content.js;; swtest) node tests/swtest.js $ROOT $ROOT/sw.js;; swtheme) node tests/swtheme.js $ROOT hydra && node tests/swtheme.js $ROOT mystic && node tests/swtheme.js $ROOT ff;; ct35) node tests/ct35.js $PWD/out/datapad-test.html;; check|smoke|feat) node tests/$1.js;; *) timeout 1200 node tests/$1.js $ROOT/index.html ${@:2};; esac > "$f" 2>&1; c=$?
  echo "$(( $(date +%s)-s ))s $([ $c = 0 ] && echo ok || echo FAILED) | $n | $(tail -2 "$f" | tr '\n' ' ' | cut -c1-240)" >> "$L/ALL"; }; export -f t
{ cat <<'LIST'
ct91 x
ct80 damage
ct81 puny penny wsoldier onyourleft
ct81 fury page moon groot
ct81 defenders studio access glitch
ct81 skrull tbolts prune mend
ct81 comiclock menddock shatter doodles
ct81 lucky herbie jameson decrypt
ct81 postcredits darkhold accords refuse
ct81 level7 locked
ct81 wade
ct80 newyork titan jump
ct80 road duat tiamut
ct80 bifrost dormammu sokovia
ct80 four iron left
ct80 mutants1
ct80 mutants2
ct80 mutants3
ct80 wolf doom line assem
ct80 hop goose minutes
ct80 compound worthy variant
ct79 raft hela
ct79 loki
ct79 rings storm wait
ct79 shield arrows carol
ct79 minds web stone
ct79 radar runes quantum
ct79 ock goblin lizard
ct79 sandman electro
ct82 mind power soul
ct82 chars compound
ct82 raft
ct82 network calm
ct83 access nothing sling
ct83 expo mandarin
ct83 ceiling worlds
ct93
ct94 shield ff
ct94 mystic
ct95 shield hydra
ct95 tva wakanda
ct95 mystic ff
ct96 shield hydra mystic
ct96 tva wakanda ff
ct97 shield
ct97 mystic ff
ct98 shield mystic
ct98 tva ff
ct99 shield mystic
ct99 hydra wakanda
ct99 tva ff
ct100 shield mystic
ct100 hydra wakanda
ct100 tva ff
ct101 shield hydra
ct101 mystic wakanda
ct101 tva ff more
ct102 rule
ct102 shield hydra mystic
ct102 wakanda tva ff
ct103 shield hydra
ct103 mystic wakanda
ct103 tva ff
ct104 shield hydra icon
ct104 mystic wakanda
ct104 tva ff
ct90 x
ct90 x still
ct84 map touch
ct85 open links
ct85 locked
ct85 boards sideways
ct86 pill line pages atlas
ct86 scenes papers
ct86 endgame gate
back stones accords level7 sector pick
back themes close choose late dock doors note
LIST
for x in ct88 ct89 smoke feat ct32 ct36 ct37b $(seq -f 'ct%g' 38 78 | grep -vE 'ct(69|74|76)$') ct35 content swtest check; do echo $x; done; ls ${SRC:-out/mainroot} | grep -q "^kit\." && echo swtheme; } | grep -E "${ONLY:-.}" | tr '\n' '\0' | xargs -0 -P ${PAR:-3} -I{} bash -c 't {}'
echo "DONE, $(grep -c 's FAILED |' "$L/ALL") failed of $(wc -l < "$L/ALL")" >> "$L/ALL"; grep -E "FAILED|DONE" "$L/ALL"
