P=vx/bin/python
for g in 0 1; do
 [ -f fatto_$g ] && continue
 $P pk.py $g 1; $P ls.py $g 11; $P gv.py q$g.json 11; $P scegli.py $g; touch pronto_$g
 for s in 2 3 4; do $P pk.py $g $s r; done
 $P scegli.py $g; $P ls.py $g 23 r; $P gv.py q$g.json 23; $P scegli.py $g; $P ls.py $g 5 r; $P gv.py q$g.json 5; $P scegli.py $g; touch fatto_$g
done; echo TUTTO FINITO
