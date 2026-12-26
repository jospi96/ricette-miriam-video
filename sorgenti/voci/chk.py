import sys; sys.path.insert(0,'/home/claude/corto')
import film,sherpa_onnx as so, soundfile as sf
d='/home/claude/corto/voice/w/sherpa-onnx-whisper-small/small'
r=so.OfflineRecognizer.from_whisper(encoder=d+'-encoder.int8.onnx',decoder=d+'-decoder.int8.onnx',tokens=d+'-tokens.txt',language='it',num_threads=2)
a,_=sf.read('/home/claude/corto/st/a.wav',dtype='float32')
for n,s0,D,T in film.TL:
    for k in range(0,int(D),13):
        x=a[int((s0+k)*16000):int((s0+min(D,k+13))*16000)]
        if len(x)<16000: continue
        s=r.create_stream(); s.accept_waveform(16000,x); r.decode_stream(s); print(n,s.result.text)
