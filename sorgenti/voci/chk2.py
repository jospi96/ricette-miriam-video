import sys; sys.path.insert(0,'/home/claude/corto')
import series,subprocess,sherpa_onnx as so, soundfile as sf
f={'salmone':'Il_caso_del_salmone','patatine':'Aria_fritta','tartufini':'La_pallina_sbagliata'}[series.EPN]
subprocess.run(['ffmpeg','-v','error','-y','-i',f'/home/claude/corto/{f}.mp4','-ac','1','-ar','16000','/tmp/a.wav'])
d='/home/claude/corto/voice/w/sherpa-onnx-whisper-small/small'
r=so.OfflineRecognizer.from_whisper(encoder=d+'-encoder.int8.onnx',decoder=d+'-decoder.int8.onnx',tokens=d+'-tokens.txt',language='it',num_threads=2)
a,_=sf.read('/tmp/a.wav',dtype='float32')
for n,s0,D,T in series.TL: s=r.create_stream(); s.accept_waveform(16000,a[int(s0*16000):int((s0+D)*16000)]); r.decode_stream(s); print(n,s.result.text)
