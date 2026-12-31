Q=/tmp/claude-0/s/012384828940/scratchpad/door/queue.txt; L=/tmp/claude-0/s/012384828940/scratchpad/door/queue.log
while true; do l=$(head -1 $Q); if [ -z "$l" ]; then sleep 4; continue; fi; sed -i 1d $Q; T=${l%%|*}; N=${l#*|}; echo "== $l" >> $L; bash /tmp/claude-0/s/012384828940/scratchpad/door/fullt.sh $T "$N" >> $L 2>&1; done
