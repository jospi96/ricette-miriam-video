import sherpa_onnx as so, soundfile as sf, glob
from lines import *; from scipy.signal import resample_poly
d=glob.glob('w/*')[0]+'/small'
r=so.OfflineRecognizer.from_whisper(encoder=d+'-encoder.int8.onnx',decoder=d+'-decoder.int8.onnx',tokens=d+'-tokens.txt',language='it',num_threads=2)
T=0
for k in LINES:
    a,sr=sf.read(f'L/{k}.wav',dtype='float32'); T+=len(a)/sr; b=resample_poly(a,160,441).astype('float32')
    s=r.create_stream(); s.accept_waveform(16000,b); r.decode_stream(s); print(k,round(len(a)/sr,2),'|',s.result.text)
print(T)
