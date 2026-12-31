# THEME "names" OUT [q]: one after another
export PYTHONPATH=/tmp/claude-0/s/012384828940/scratchpad/pymi:/tmp/claude-0/s/012384828940/scratchpad/py:/tmp/claude-0/s/012384828940/scratchpad/pyoidn/lib; cd /home/user/mcu-tracker/mockup-data/doors; O=/tmp/claude-0/s/012384828940/scratchpad/door/${3:-rf_$1}; mkdir -p $O
for n in $2; do if [ $1 = shield ]; then nice python3 rooms.py shield $O $4 $n; else nice python3 $1.py $O $4 $n; fi; done; echo ALLDONE $1
