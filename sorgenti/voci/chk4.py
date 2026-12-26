import sys,glob,re,subprocess,difflib; sys.path.insert(0,'/home/claude/corto/voice'); from eps2 import EPS
import sherpa_onnx as so, soundfile as sf
d='/home/claude/corto/voice/w/sherpa-onnx-whisper-small/small'
r=so.OfflineRecognizer.from_whisper(encoder=d+'-encoder.int8.onnx',decoder=d+'-decoder.int8.onnx',tokens=d+'-tokens.txt',language='it',num_threads=2)
W=lambda s:set(w for w in re.findall(r'[a-zàèéìòù]{4,}',s.lower()))
for e,D in list(EPS.items())[-20:]:
    f=glob.glob(f'/home/claude/corto/serie/*_{e}.mp4')[0]; subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','16000','/tmp/a.wav']); a,_=sf.read('/tmp/a.wav',dtype='float32'); t=''
    for i in range(0,len(a),12*16000):
        s=r.create_stream(); s.accept_waveform(16000,a[i:i+13*16000]); r.decode_stream(s); t+=' '+s.result.text
    ref=W(' '.join(x['x'] for sh in D['shots'] for x in sh[3] if x['w'] in 'SME')); got=W(t); print(e,f'{len(ref&got)/len(ref):.0%}',round(len(a)/16000,1),'max',round(float(abs(a).max()),2))
