import sherpa_onnx as so, soundfile as sf, numpy as np, re, difflib; from eps2 import EPS; from scipy.signal import resample_poly
d='w/sherpa-onnx-whisper-small/small'
r=so.OfflineRecognizer.from_whisper(encoder=d+'-encoder.int8.onnx',decoder=d+'-decoder.int8.onnx',tokens=d+'-tokens.txt',language='it',num_threads=2)
n=lambda s:re.sub(r'[^a-zàèéìòù ]','',s.lower()); T=0
for e,D in EPS.items():
    if D["i"]<21: continue
    for sh in D['shots']:
        for j,x in enumerate(sh[3]):
            if x['w'] in 'SME':
                a,_=sf.read(f"E_{e}/{sh[0]}{j}.wav",dtype='float32'); T+=len(a)/44100; b=np.pad(resample_poly(a,160,441).astype('float32'),(4000,14000)); s=r.create_stream(); s.accept_waveform(16000,b); r.decode_stream(s); q=difflib.SequenceMatcher(None,n(x['x']),n(s.result.text)).ratio()
                if q<.8: print(e,sh[0]+str(j),round(q,2),'|',x['x'],'|',s.result.text)
print(T)
