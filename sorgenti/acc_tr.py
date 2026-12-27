import json,sys,os,re,pickle,numpy as np
from accenti import allinea,pitch,tonica,g2p,nz,VOC
import difflib
FIX={'beccafico':(2,4),'beccafichi':(2,4),'arrotolano':(1,5),'frascatula':(1,4),'mollica':(1,3)}
def vocali(f,x):
    ids,pa,en,sil,a=allinea(f); P=[]
    for i,k in enumerate(ids):
        w=np.where(pa==i)[0]; fr=[t for t in w if not sil[t]] or [int(w[0])]; q=nz(VOC[k]); v=any(c in 'aeiou' for c in q); pp=[pitch(a,t) for t in fr] if v else [np.nan]
        for c in q: P.append((c,len(fr)*.02/max(1,len(q)),20*np.log10(np.mean([en[t] for t in fr])),np.nanmean(pp) if np.isfinite(pp).any() else np.nan,np.nanmax(pp) if np.isfinite(pp).any() else np.nan))
    h=''.join(c for c,*_ in P); T='';sp=[]
    for w in re.findall(r"[\w']+",x): g=nz(g2p(w)); sp.append((w,len(T),len(T)+len(g))); T+=g
    M={}
    for b in difflib.SequenceMatcher(None,T,h,autojunk=False).get_matching_blocks():
        for k in range(b.size): M[b.a+k]=b.b+k
    R=[]
    for wi,(w,i,j) in enumerate(sp):
        n,tot=FIX.get(w.lower().strip("'"),(0,0)) if w.lower().strip("'") in FIX else tonica(w); vs=[k for k in range(i,j) if T[k] in 'aeiou']
        if len(vs)>tot: vs=[k for k in vs if not(T[k]=='i' and k+1<j and T[k+1] in 'aeou')]
        if n is None or tot<2 or tot!=len(vs) or not all(k in M for k in vs): continue
        A=np.array([P[M[k]][1:] for k in vs],float); mf=np.nanmean(A[:,2]) if np.isfinite(A[:,2]).any() else 0; A[:,2:]=np.where(np.isfinite(A[:,2:]),A[:,2:],mf); B=A-A.mean(0); X=[]
        for q,k in enumerate(vs): X.append([*np.clip(B[q],[-.2,-15,-8,-8],[.2,15,8,8]),min(A[q,0],.3),*[T[k]==c for c in 'aeiou'],q==len(vs)-1,q==0,k==j-1 and wi==len(sp)-1,k+2<j and T[k+1] not in 'aeiou' and T[k+2] not in 'aeiou'])
        R.append((w,n,np.array(X,float)))
    return R
if __name__=='__main__':
    out='/tmp/acc.pkl'; D=pickle.load(open(out,'rb')) if os.path.exists(out) else {}
    for e in sys.argv[1:]:
        for k,w,x in json.load(open(f'LE_{e}.json')):
            f=f'LE_{e}/{k}.wav'
            if 'BIIP' in x or f in D or not os.path.exists(f): continue
            try: D[f]=(w,vocali(f,x))
            except Exception: D[f]=(w,[])
            if len(D)%25==0: pickle.dump(D,open(out,'wb'))
        pickle.dump(D,open(out,'wb')); print(e,len(D),flush=True)
