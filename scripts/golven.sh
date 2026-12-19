#!/usr/bin/env bash
# 10 waves of 20 testers, one after the other (Bas, 18 December 2026). Each wave: dispatch with its
# own brief, wait for the run, decrypt the reports. Run ids go to $LOG.
# Usage: scripts/golven.sh <van> <tot>   (bijv. scripts/golven.sh 8 10)
set -u
cd /c/Users/Basva/Documents/weekhap-testers || exit 1
LOG=${GOLVEN_LOG:-runs/golven.log}
# GOLVEN_PERSONAS: fewer testers per wave; GOLVEN_MODEL: e.g. haiku (supermarkt#603 6: small waves on haiku)
PERSONAS=${GOLVEN_PERSONAS:-sanne,henk,fatima,daan,ruud,noor,kees,lotte,ahmed,ingrid,bram,eva,joost,mila,gerrit,yara,tim,anouk,wim,sophie}
for n in $(seq "${1:-1}" "${2:-10}"); do
  nn=$(printf %02d "$n")
  before=$(gh run list -R bas22boy/weekhap-testers --workflow agent-testers.yml -L 1 --json databaseId --jq '.[0].databaseId')
  gh workflow run agent-testers.yml --repo bas22boy/weekhap-testers -f web_url=https://homemeal.io/ \
    -f web_personas=$PERSONAS -f android_personas=none -f ios_personas=none \
    -f brief=briefs/weekhap-golf-$nn.md ${GOLVEN_MODEL:+-f model=$GOLVEN_MODEL} > /dev/null 2>&1
  run=$before
  for _ in $(seq 1 30); do
    sleep 10
    run=$(gh run list -R bas22boy/weekhap-testers --workflow agent-testers.yml -L 1 --json databaseId --jq '.[0].databaseId')
    [ "$run" != "$before" ] && break
  done
  if [ "$run" = "$before" ]; then echo "golf $n: geen run gestart" >> "$LOG"; exit 1; fi
  echo "golf $n: run $run gestart $(date +%H:%M)" >> "$LOG"
  gh run watch "$run" -R bas22boy/weekhap-testers --exit-status --interval 60 > /dev/null 2>&1
  echo "golf $n: run $run klaar (exit $?) $(date +%H:%M)" >> "$LOG"
  bash scripts/collect.sh "$run" > /dev/null 2>&1
  echo "golf $n: ontsleuteld" >> "$LOG"
done
echo "alle golven klaar $(date +%H:%M)" >> "$LOG"
