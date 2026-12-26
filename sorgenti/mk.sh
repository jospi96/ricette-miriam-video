e=$1; ls serie/*_$e.mp4 >/dev/null 2>&1 && exit 0
python3 ep.py $e audio >/tmp/a_$e 2>&1 || { echo "$e AUDIO"; tail -2 /tmp/a_$e; exit 0; }
python3 ep.py $e render >/tmp/r_$e 2>&1 || { echo "$e VIDEO"; tail -2 /tmp/r_$e; exit 0; }
v=$(ls serie/*_${e}_v.mp4); b=${v%_v.mp4}
ffmpeg -v error -y -i $b.wav -af loudnorm=I=-15:TP=-1.5:LRA=9 -ar 48000 $b.n.wav && ffmpeg -v error -y -i $v -i $b.n.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart $b.t.mp4 && mv $b.t.mp4 $b.mp4 && rm $v $b.wav $b.n.wav && echo "$e fatto"
