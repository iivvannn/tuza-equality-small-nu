#!/bin/sh
cd /tmp/tz/c
NJ=50
for i in 1 6 2 5 8 3 7 9 4 10; do for j in $(seq 0 49); do [ -f jobs3/s${i}_$j.done ] || echo "$i $j"; done; done | \
xargs -P 4 -n 2 sh -c './tz8 jobs3/s$0_$1.eq '$NJ' $1 < s4a_$0.in > jobs3/s$0_$1.tmp 2>&1 && mv jobs3/s$0_$1.tmp jobs3/s$0_$1.done'
