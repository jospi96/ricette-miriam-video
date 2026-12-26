from s3 import *; from cen_t import *; import soundfile as sf,os,sys
J=[]
for n,_,_,_,L in SC:
    for j,x in enumerate(L):
        if x['w'] in V: J.append((f'{n}{j}',x['x'],V[x['w']],x.get('sp',1.05)))
        if x['w']=='*': J+=[(f'{n}{j}'+q,x['x'],V[q],1.0) for q in 'SMEZT']
J.append(('zz',END,1,1.03))
if sys.argv[1]=='v': J=[(f'v{i}',"Io e il latte abbiamo litigato. Ti ricordi che sono celiaca?",i,1.05) for i in range(10)]; sys.argv[1]='0'; VV=1
else: VV=0
for i,(k,t,s,sp) in enumerate(J):
    if not VV and i%2!=int(sys.argv[1]): continue
    f=f'C1/{k}.wav'
    if os.path.exists(f): continue
    a,sr=say(t,s,sp,16); a=a/np.abs(a).max(); q=np.where(np.abs(a)>.02)[0]; a=a[max(0,q[0]-1300):q[-1]+3500]; sf.write(f,a*.85,sr)
    if VV: print(s,round(f0(a,sr)),round(len(a)/sr,2))
print('ok',len(J),sr)
