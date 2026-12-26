import sherpa_onnx as so, soundfile as sf, numpy as np, re, difflib; from cen_t import *; from scipy.signal import resample_poly
d='w/sherpa-onnx-whisper-small/small'
r=so.OfflineRecognizer.from_whisper(encoder=d+'-encoder.int8.onnx',decoder=d+'-decoder.int8.onnx',tokens=d+'-tokens.txt',language='it',num_threads=2)
n=lambda s:re.sub(r'[^a-zàèéìòù ]','',s.lower()); T=0
for q_,_,_,_,L in SC:
    for j,x in enumerate(L):
        if x['w'] in V:
            a,sr=sf.read(f"C1/{q_}{j}.wav",dtype='float32'); T+=len(a)/sr; b=np.pad(resample_poly(a,160,441).astype('float32'),(4000,14000)); s=r.create_stream(); s.accept_waveform(16000,b); r.decode_stream(s); q=difflib.SequenceMatcher(None,n(x['x']),n(s.result.text)).ratio()
            if q<.85: print(q_+str(j),round(q,2),'|',x['x'],'|',s.result.text)
print(T)
