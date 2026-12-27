"""vx/bin/python fixv.py EP chiave "testo vecchio" "testo nuovo" ["testo pronuncia"] : rifà una battuta M/S/C.. (senza effetti)"""
import sys,json,os,glob,subprocess as sp,numpy as np,soundfile as sf
e,k,old,new=sys.argv[1:5]; say=sys.argv[5] if len(sys.argv)>5 and sys.argv[5]!='solo' else new
R=json.load(open(f'LE_{e}.json')); r=[q for q in R if q[0]==k][0]; w=r[1]; assert r[2] in(old,new),r
p=f'lep_{e}.py'; s=open(p).read()
if old!=new: assert s.count('"'+old+'"')>=1 or new in s; s=s.replace('"'+old+'"','"'+new+'"',1); open(p,'w').write(s)
r[2]=new; json.dump(R,open(f'LE_{e}.json','w'),ensure_ascii=False)
V=dict(M='donna-d',C='donna-b',J='uomo-documentario',H='americana',U='straniero',K='uomo-seby-e',A='donna-c',I='uomo-documentario'); PK=dict(S='giovanni',T='paul',G='eve',Z='jane')
b=f'LN/fix_{e}_{k}'; 'solo' in sys.argv or [os.remove(f) for f in glob.glob(b+'_*')]; json.dump([[b,say.replace('Seby','Sebi'),V.get(w) or PK[w]]],open('/tmp/fix.json','w'))
for q in() if 'solo' in sys.argv else ((11,23,5,37,41) if w in V else (1,2,3,4,5,6,7,8)): sp.run(['vx/bin/python','gvm.py' if w in V else 'pkm.py','/tmp/fix.json',str(q)],capture_output=True)
print(e,k,w,new,len(glob.glob(b+'_*')))
from fin import check; from scipy.signal import resample_poly; from math import gcd
C=[]
for f in sorted(glob.glob(b+'_*.wav')): x=check(f,say); C.append((x[2],x[0]+.5*x[1],f,x[3])); print(round(C[-1][1],2),x[2],x[3])
ok,v,f,h=max(C); a,sr=sf.read(f,dtype='float32'); a=a/np.abs(a).max(); i=np.where(np.abs(a)>.015)[0]; a=a[max(0,i[0]-int(.03*sr)):i[-1]+int(.08*sr)]*.85; g=gcd(44100,sr); a=resample_poly(a,44100//g,sr//g).astype('f4'); sf.write(f'LE_{e}/{k}.wav',a,44100); print('SCELTA',f,ok)
