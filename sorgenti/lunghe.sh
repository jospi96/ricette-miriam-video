P=vx/bin/python
for e in $EPS; do
 [ -f LN/$e.ok ] && continue
 [ -f LN/$e.ok ] && continue; rm -f LE_$e/*.wav
 $P lunghe.py $e liste; $P pkm.py LN/${e}_pocket.json 1; $P pkm.py LN/${e}_pocket.json 2; bash g.sh LN/${e}_vox.json 11; $P lunghe.py $e scegli
 $P lunghe.py $e liste r; for s in 3 4 5; do $P pkm.py LN/${e}_pocket.json $s; done; bash g.sh LN/${e}_vox.json 23; bash g.sh LN/${e}_vox.json 5; $P lunghe.py $e scegli; touch LN/$e.ok
done; echo fatti $EPS
