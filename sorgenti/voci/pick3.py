import glob,sys,os,shutil; sys.path.insert(0,'..'); from tj import *; from cen_t import *; from bright import bright
G2=lambda x:x
for q_,_,_,_,L in SC+[('zz',0,0,0,[dict(w='M',x=END)])]:
    for j,x in enumerate(L):
        if q_=='zz': K=[('zz','M')]
        elif x['w']=='*': K=[(f'{q_}{j}{c}',c) for c in 'SMEZT']
        elif x['w'] in V: K=[(f'{q_}{j}',x['w'])]
        else: continue
        for k,w in K:
            fs=sorted(glob.glob(f'D1/{k}_*.wav'))
            if not fs: shutil.copy(f'C2/{k}.wav',f'C5/{k}.wav'); continue
            C=[]
            for f in fs:
                a,sr=sf.read(f,dtype='float32'); i=np.where(np.abs(a)>.015*np.abs(a).max())[0]; a=a[max(0,i[0]-int(.03*sr)):i[-1]+int(.08*sr)]; s,t=score(x['x'],f); C.append((s,len(a)/sr,a,sr,t,f))
            m=max(c[0] for c in C); B=[c for c in C if c[0]>=m-.01]; c=sorted(B,key=lambda c:c[1])[len(B)//2 if w!='M' else 0]
            a=c[2]/np.abs(c[2]).max()*.85; g=gcd(44100,c[3]); a=resample_poly(a,44100//g,c[3]//g); sf.write(f'C5/{k}.wav',a.astype('float32'),44100)
            if w=='E': bright(f'C5/{k}.wav',f'C5/{k}.wav.t.wav'); os.replace(f'C5/{k}.wav.t.wav',f'C5/{k}.wav')
            if c[0]<.97: print(round(c[0],2),k,x['x'],'|',[q[4] for q in C],flush=True)
