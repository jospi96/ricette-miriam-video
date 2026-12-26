cd /home/claude/corto; mkdir -p vecchi_out
mux(){ # lista mix uscita
 ffmpeg -v error -y -i $2 -af loudnorm=I=-15:TP=-1.5:LRA=9 -ar 48000 /tmp/n_$3.wav && (cd out && ffmpeg -v error -y -f concat -safe 0 -i $1 -i /tmp/n_$3.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart ../$3.t.mp4) && mv $3.t.mp4 $3.mp4 && echo "$3 fatto"; }
for e in salmone:Il_caso_del_salmone tartufini:La_pallina_sbagliata; do k=${e%%:*}; o=${e##*:}; mv out/$k??.mp4 vecchi_out/; python3 audio2.py $k >/tmp/a_$k 2>&1 || tail -2 /tmp/a_$k; seq 0 6 | xargs -P2 -I{} python3 series.py $k render {} >/tmp/r_$k 2>&1; mux l_$k.txt mix_$k.wav $o; done
mv out/[01]?.mp4 vecchi_out/; python3 audio.py >/tmp/a_f 2>&1 || tail -2 /tmp/a_f; python3 run.py >/tmp/r_f 2>&1; mux l.txt mix.wav Seby_ai_fornelli
