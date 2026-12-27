"""python lunghe.py EP liste|scegli   EP: befana febbre mamma2 parigi corso
liste: scrive LN/ep_vox.json e ep_pocket.json ; scegli: controlla, unisce i BIIP, scrive LE_ep/"""
import sys,json,re,os,glob,subprocess as sp,numpy as np,soundfile as sf
e,md=sys.argv[1:3]; R=json.load(open(f'LE_{e}.json')); os.makedirs('LN',exist_ok=True)
VOX=dict(M='donna-d',C='donna-b',J='uomo-documentario',H='americana',U='straniero',K='uomo-seby-e',A='donna-c',Y='donna-e',I='uomo-documentario',P='uomo-documentario',Q='uomo-seby-e',W='straniero',L='donna-c'); PK=dict(S='giovanni',T='paul',G='eve',B='mary',N='jane',Z='jane',E='anna',R='paul',X='giovanni',V='giovanni')
def parti(x): return [q.strip(' ,') for q in re.split(r'BIIP',x)]
ACC={'beccafico':'beccafìco','beccafichi':'beccafìchi','pinoli':'pinòli','frascatula':'frascàtula'}
def acc(x):
    for a,b in ACC.items(): x=x.replace(a,b)
    return x
L=[]
for k,w,x in R:
    if 'BIIP' in x:
        for i,q in enumerate(parti(x)):
            if re.search(r'\w',q): L.append((f'{k}-{i}',w,q if q[-1] in '.!?' else q+('...' if w in PK else '.')))
    else: L.append((k,w,x))
bad=set(json.load(open(f'LN/{e}_rifai.json'))) if len(sys.argv)>3 else None
if md=='liste':
    q=[z for z in L if bad is None or z[0] in bad]
    json.dump([[f'LN/{e}_{k}',acc(x.replace('Seby','Sebi')),VOX[w]] for k,w,x in q if w in VOX],open(f'LN/{e}_vox.json','w'),ensure_ascii=False); json.dump([[f'LN/{e}_{k}',acc(re.sub(r'\bSeby\b','Sebi',x)),PK[w]] for k,w,x in q if w in PK],open(f'LN/{e}_pocket.json','w'),ensure_ascii=False)
if md=='scegli':
    from fin import check; from scipy.signal import resample_poly; from math import gcd; from bright import bright
    S={}; no=[]; os.makedirs(f'LE_{e}',exist_ok=True)
    for k,w,x in L:
        C=[]
        for f in glob.glob(f'LN/{e}_{k}_*.wav'):
            if re.fullmatch(rf'LN/{re.escape(e+"_"+k)}_\d+\.wav',f): r,en,ok,h=check(f,x); C.append((ok,r+.5*en,f,h))
        if not C: no.append(k); print('MANCA',k); continue
        ok,v,f,h=max(C); a,sr=sf.read(f,dtype='float32'); a=a/np.abs(a).max(); i=np.where(np.abs(a)>.015)[0]; a=a[max(0,i[0]-int(.03*sr)):i[-1]+int(.08*sr)]*.85; g=gcd(44100,sr); a=resample_poly(a,44100//g,sr//g).astype('f4')
        if w in 'BNEYX':
            sf.write('/tmp/v1.wav',a,44100)
            if w=='E': bright('/tmp/v1.wav','/tmp/v2.wav')
            else: st=dict(B=-1.6,N=3.2,Y=2.6,X=-3.)[w]; rr=2**(st/12); sp.run(['ffmpeg','-v','error','-y','-i','/tmp/v1.wav','-af',f'asetrate={44100*rr:.0f},aresample=44100,atempo={1/rr:.5f}','/tmp/v2.wav'],check=True)
            a=sf.read('/tmp/v2.wav',dtype='float32')[0]; a=a/np.abs(a).max()*.85
        if w=='X': d=int(.06*44100); a=np.pad(a,(0,d*2)); a=a+np.pad(a,(d,0))[:len(a)]*.16; a=(a/np.abs(a).max()*.85).astype('f4')
        if w=='R':
            t=np.arange(len(a))/44100; a=a*(.62+.38*np.sign(np.sin(2*np.pi*52*t))*.9); d=int(.011*44100); a=a+np.pad(a,(d,0))[:len(a)]*.45; a=np.round(a*40)/40; a=(a/np.abs(a).max()*.85).astype('f4')
        S[k]=a
        if not ok: no.append(k); print('NO',k,w,round(v,2),x[-50:],'|',h[-30:])
    def beep(d): t=np.arange(int(d*44100))/44100; return (np.sin(2*np.pi*1000*t)*.42*np.minimum(1,np.minimum(t,d-t)*200)).astype('f4')
    for k,w,x in R:
        if 'BIIP' in x:
            P=parti(x); o=[]; lungo=x.count('BIIP')>2
            for i,q in enumerate(P):
                if f'{k}-{i}' in S: o+=[S[f'{k}-{i}'],np.zeros(1800,'f4')]
                if i<len(P)-1: o+=[beep(1.7 if lungo and i==len(P)-2 else .55),np.zeros(1800,'f4')]
            S[k]=np.concatenate(o)
        if k in S: sf.write(f'LE_{e}/{k}.wav',S[k],44100)
    json.dump(no,open(f'LN/{e}_rifai.json','w')); print(e,'battute',len(L),'da rifare',len(no))
