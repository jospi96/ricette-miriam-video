import sherpa_onnx as so, soundfile as sf; from lines2 import EP; from scipy.signal import resample_poly
d='w/sherpa-onnx-whisper-small/small'
r=so.OfflineRecognizer.from_whisper(encoder=d+'-encoder.int8.onnx',decoder=d+'-decoder.int8.onnx',tokens=d+'-tokens.txt',language='it',num_threads=2)
for e in EP:
    T=0
    for k in EP[e]:
        a,sr=sf.read(f'L_{e}/{k}.wav',dtype='float32'); T+=len(a)/sr; import numpy as np; b=np.pad(resample_poly(a,160,441).astype('float32'),(4000,12000)); s=r.create_stream(); s.accept_waveform(16000,b); r.decode_stream(s); print(k,round(len(a)/sr,2),s.result.text)
    print(e,round(T,1))
