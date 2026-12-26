import sys,re,os,glob,difflib,numpy as np,soundfile as sf,sherpa_onnx as so
from scipy.signal import resample_poly
from cen_t import *
d='w/sherpa-onnx-whisper-small/small'
r=so.OfflineRecognizer.from_whisper(encoder=d+'-encoder.int8.onnx',decoder=d+'-decoder.int8.onnx',tokens=d+'-tokens.txt',language='it',num_threads=2)
NUM={'novantadue':'92','cinque quattro tre due uno':'5 4 3 2 1','trecento':'300','centottanta':'180'}
def n(s):
    s=s.lower().replace('sebi','seby').replace('é','e').replace('è','e').replace("'",' '); s=re.sub(r'[^a-z0-9àìòù ]',' ',s); s=re.sub(r'\s+',' ',s).strip()
    for a,b in NUM.items(): s=s.replace(a,b)
    return s.replace(' ','')
def f0v(a,sr):
    z=[]
    for i in range(0,len(a)-2048,int(sr*.03)):
        w=a[i:i+2048]
        if np.sqrt((w**2).mean())<.02: continue
        c=np.correlate(w,w,'full')[2047:]; lo,hi=sr//350,sr//75; k=lo+c[lo:hi].argmax()
        if c[k]>.5*c[0]: z.append(np.log2(sr/k)*12)
    return float(np.std(z)) if len(z)>4 else 0
J=[]
for q_,_,_,_,L in SC:
    for j,x in enumerate(L):
        if x['w'] in V: J.append((f'{q_}{j}',x['x'],x['w']))
        if x['w']=='*': J+=[(f'{q_}{j}'+q,x['x'],q) for q in 'SMEZT']
J.append(('zz',END,'M')); bad=[]
for k,x,w in J:
    C=[]
    for f in sorted(glob.glob(f'T2/{k}_*.wav')):
        a,sr=sf.read(f,dtype='float32'); i=np.where(np.abs(a)>.015)[0]; a=a[max(0,i[0]-700):i[-1]+1900]
        s=r.create_stream(); s.accept_waveform(16000,np.pad(resample_poly(a,2,3).astype('float32'),(3000,14000))); r.decode_stream(s); t=s.result.text
        C.append((difflib.SequenceMatcher(None,n(x),n(t)).ratio(),f0v(a,sr),a,sr,t,f))
    m=max(c[0] for c in C); c=max((c for c in C if c[0]>=m-.03),key=lambda c:min(c[1],6)-.4*abs(len(c[2])/c[3]-np.median([len(q[2])/q[3] for q in C])))
    a=c[2]/np.abs(c[2]).max()*.85; a=resample_poly(a,147,80)
    if w=='E': # piu' anziana: tono un po' piu' basso, stessa durata
        from subprocess import run; sf.write('T2/x.wav',a,44100); run(['ffmpeg','-v','error','-y','-i','T2/x.wav','-af','asetrate=41100,aresample=44100,atempo=1.0730','C2/y.wav']); a,_=sf.read('C2/y.wav',dtype='float32')
    sf.write(f'C2/{k}.wav',a.astype('float32'),44100)
    if c[0]<.88: bad.append((round(c[0],2),k,x,'|',c[4]))
print(len(J),'scelte'); [print(*b) for b in sorted(bad)]
