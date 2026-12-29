# Everything of 29 December 2026 in order, as HANDOFF.md says; stops at the first problem. bash chain.sh, then mockup-data/tools/rebuild.sh
cd "$(dirname "$0")"; ok() { L=$(tail -1 <<<"$1"); echo "$2: $L"; grep -q "$3" <<<"$1" || { echo "$1" | tail -12 | cut -c1-300; exit 1; }; }
ok "$(python3 sample2/take.py 2>&1)" take "0 could not be placed"; ok "$(python3 sample2/restore.py 2>&1)" restore " 0 problems"; ok "$(python3 merge.py 2>&1)" merge "^0 problems"; ok "$(python3 earths.py 2>&1)" earths "0 left"; ok "$(python3 cases.py 2>&1)" cases " 0 problems"
ok "$(python3 text2.py 2>&1)" text2 "^0 problems"; ok "$(python3 text2.py 2>&1)" "text2 again" "^0 changed"
