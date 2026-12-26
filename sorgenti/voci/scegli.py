"""python scegli.py gruppo : controlla tutte le prese, copia la migliore, scrive rifai.json"""
import json,sys,glob,os,numpy as np,soundfile as sf; from fin import check; from scipy.signal import resample_poly; from math import gcd; from bright import bright
g=int(sys.argv[1]); C=json.load(open('voti.json')) if os.path.exists('voti.json') else {}; bad=[]; n=0
for o in json.load(open('coda.json')):
    if o['g']!=g: continue
    i=f"{o['e']}_{o['k']}"; L=[]
    for f in sorted(glob.glob(f'N/{i}_*.wav')):
        if f.endswith('.t.wav') or f.endswith('_t.wav'): continue
        if f not in C: r,e,ok,h=check(f,o['x']); C[f]=[round(r,3),round(e,3),bool(ok),h]
        r,e,ok,h=C[f]; L.append((ok,r+.5*e,f,h))
    if not L: bad.append(i); continue
    ok,v,f,h=max(L); a,sr=sf.read(f,dtype='float32'); a=a/np.abs(a).max(); q=np.where(np.abs(a)>.015)[0]; a=a[max(0,q[0]-int(.03*sr)):q[-1]+int(.08*sr)]*.85; k=gcd(44100,sr); a=resample_poly(a,44100//k,sr//k)
    d='L' if o['e']=='fornelli' else ('L_' if o['e'] in('salmone','tartufini') else 'E_')+o['e']; t=f"{d}/{o['k']}.wav"; sf.write(t,a.astype('float32'),44100); n+=1
    if o['w']=='E': bright(t,t+'.t.wav'); os.replace(t+'.t.wav',t)
    if not ok: bad.append(i); print('NO',i,o['w'],round(v,2),o['x'][-46:],'|',h[-30:],flush=True)
json.dump(C,open('voti.json','w')); json.dump(bad,open('rifai.json','w')); print('scelte',n,'da rifare',len(bad))
