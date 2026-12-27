"""fixa.py EP lista.json : [[chiave,parola/e a rischio,testo pronuncia|null],...] rifà, controlla fonemi e accento, sceglie"""
import sys,json,glob,os,subprocess as sp,pickle,warnings,numpy as np,soundfile as sf,re
warnings.filterwarnings('ignore')
e,q=sys.argv[1:3]; J=json.load(open(q)); R={k:(w,x) for k,w,x in json.load(open(f'LE_{e}.json'))}
V=dict(M='donna-d',C='donna-b',J='uomo-documentario',H='americana',U='straniero',K='uomo-seby-e',A='donna-c',I='uomo-documentario',P='uomo-documentario',Q='uomo-seby-e',W='straniero',L='donna-c'); PK=dict(S='giovanni',T='paul',G='eve',Z='jane',E='anna',N='jane',B='mary',V='giovanni')
A=[[],[]]
for k,wd,say in J:
    w,x=R[k]
    for i,s in enumerate([x]+([say] if say else [])): (A[0] if w in V else A[1]).append([f'LN/ac{i}_{e}_{k}',s.replace('Seby','Sebi'),V.get(w) or PK[w]])
if 'solo' not in sys.argv:
    for n,(a,t,seeds) in enumerate(((A[0],'gvm.py',(23,5,37)),(A[1],'pkm.py',(1,2,3,4,5)))):
        if a:
            json.dump(a,open(f'/tmp/fa{n}.json','w')); [sp.run(['vx/bin/python',t,f'/tmp/fa{n}.json',str(s)],capture_output=True) for s in seeds]
from fin import check; from acc_tr import vocali; from scipy.signal import resample_poly; from math import gcd; from bright import bright
m,sd=pickle.load(open('acc_m.pkl','rb')); SC={}
for k,wd,say in J:
    w,x=R[k]; C=[]
    for f in sorted(glob.glob(f'LN/{e}_{k}_*.wav')+glob.glob(f'LN/ac?_{e}_{k}_*.wav')):
        r,en,ok,h=check(f,x); mg=[]
        try:
            for a,n,X in vocali(f,x):
                if any(z in a.lower() for z in wd.split('|')): p=m.decision_function(X/sd); mg.append(round(float(p[n]-max(np.delete(p,n))),1))
        except Exception: pass
        C.append((min(mg) if mg else -9,ok,round(r+.5*en,2),f,h))
    C.sort(key=lambda c:(c[1] and c[2]>1.1,min(c[0],2.5)+4*c[2]),reverse=True)
    print(k,w,wd,'|',x[:50]); [print('   ',c[0],c[1],c[2],c[3][3:],c[4][:70]) for c in C[:5]]; SC[k]=C[0][3]
json.dump(SC,open(f'LN/scelte_{e}.json','w'))
for k,f in SC.items():
    w=R[k][0]; a,sr=sf.read(f,dtype='float32'); a=a/np.abs(a).max(); i=np.where(np.abs(a)>.015)[0]; a=a[max(0,i[0]-int(.03*sr)):i[-1]+int(.08*sr)]*.85; g=gcd(44100,sr); a=resample_poly(a,44100//g,sr//g).astype('f4')
    if w in 'BNEYX':
        sf.write('/tmp/v1.wav',a,44100)
        if w=='E': bright('/tmp/v1.wav','/tmp/v2.wav')
        else: st=dict(B=-1.6,N=3.2)[w]; rr=2**(st/12); sp.run(['ffmpeg','-v','error','-y','-i','/tmp/v1.wav','-af',f'asetrate={44100*rr:.0f},aresample=44100,atempo={1/rr:.5f}','/tmp/v2.wav'],check=True)
        a=sf.read('/tmp/v2.wav',dtype='float32')[0]; a=a/np.abs(a).max()*.85
    sf.write(f'LE_{e}/{k}.wav',a,44100)
