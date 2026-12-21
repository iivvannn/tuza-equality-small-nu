#!/bin/sh
cd /tmp/tz/c/jobs3
for i in 1 2 3 4 5 6 7 8 9 10; do
  n=$(ls s${i}_*.done 2>/dev/null | wc -l)
  agg=$(cat s${i}_*.done 2>/dev/null | grep RESULT | sed 's/.*inner=\([0-9]*\) leaves=\([0-9]*\) counter=\([0-9]*\) eq=\([0-9]*\)/\1 \2 \3 \4/' | awk '{a+=$1;b+=$2;c+=$3;d+=$4} END {printf "inner=%d leaves=%d counter=%d eq=%d",a,b,c,d}')
  echo "forma $i: trozos $n/50 $agg"
done
