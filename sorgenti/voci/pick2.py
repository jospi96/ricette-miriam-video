import glob,sys; from tj import *; from cen_t import *; from subprocess import run
from scipy.signal import resample_poly
def f0v(a,sr):
    z=[]
    for i in range(0,len(a)-2048,int(sr*.03)):
        w=a[i:i+2048]
        if np.sqrt((w**2).mean())<.02: continue
        c=np.correlate(w,w,'full')[2047:]; lo,hi=sr//350,sr//75; k=lo+c[lo:hi].argmax()
        if c[k]>.5*c[0]: z.append(np.log2(sr/k)*12)
    return float(np.std(z)) if len(z)>4 else 0
def stress(a,sr): # frase che finisce in "glutine": energia della u rispetto alla i finale
    e=np.sqrt(np.convolve(a**2,np.ones(int(sr*.015))/int(sr*.015),'same')); n=len(e); lo=e<e.max()*.06; z=n-int(.42*sr); i=n-int(.12*sr)
    while i>z and not lo[i]: i-=1
    return e[max(0,i-int(.3*sr)):i].max()/(e[i:].max()+1e-6)
J=[]; seen=set()
for q_,_,_,_,L in SC:
    for j,x in enumerate(L):
        if x['w'] in V: J.append((f'{q_}{j}',x['x'],x['w']))
        if x['w']=='*': J+=[(f'{q_}{j}'+q,x['x'],q) for q in 'SMEZT']
J.append(('zz',END,'M')); bad=[]; i_,k_=int(sys.argv[1]),int(sys.argv[2])
for k,x,w in J[i_::k_]:
    fs=sorted(glob.glob(f'R_{k}_*.wav')); 
    if k=='d2': fs=sorted(glob.glob('R_d2_1_*.wav'))
    if k=='b0': fs=sorted(glob.glob('R_b0_0_*.wav'))
    fs=fs or sorted(glob.glob(f'T2/{k}_*.wav'))+(sorted(glob.glob(f'X_{k}_*.wav')) if k in('h5','a6','b6') else []); C=[]
    for f in fs:
        a,sr=sf.read(f,dtype='float32'); i=np.where(np.abs(a)>.015)[0]; a=a[max(0,i[0]-700):i[-1]+1900]; q,t=score(x,f); C.append((q,f0v(a,sr),a,sr,t,f,stress(a,sr) if n(x).endswith('glutine') else 0))
    m=max(c[0] for c in C); G=[c for c in C if c[0]>=m-.005]; med=np.median([len(c[2])/c[3] for c in C]); c=max(G,key=lambda c:min(c[1],6)-1.*abs(len(c[2])/c[3]-med)+2*min(c[6],2.5))
    a=resample_poly(c[2]/np.abs(c[2]).max()*.85,147,80)
    if w=='E': sf.write(f'T2/x{i_}.wav',a,44100); run(['ffmpeg','-v','error','-y','-i',f'T2/x{i_}.wav','-af','asetrate=41100,aresample=44100,atempo=1.0730',f'T2/y{i_}.wav']); a,_=sf.read(f'T2/y{i_}.wav',dtype='float32')
    sf.write(f'C2/{k}.wav',a.astype('float32'),44100)
    if c[6]: print('accento',k,round(c[6],2),c[5])
    if c[0]<.97: print(round(c[0],2),k,x,'|',c[4],flush=True)
