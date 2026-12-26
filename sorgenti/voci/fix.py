import parselmouth as P,numpy as np,soundfile as sf; from parselmouth.praat import call
from ph import seq
def loc(f):
    o,_=seq(f)
    for j in range(len(o)-3):
        if o[j][0][0] in 'uʊo' and o[j+1][0][0]=='t' and o[j+2][0][0] in 'iɪ' and o[j+3][0][0] in 'nŋɲ' and j and o[j-1][0][0] in 'lɡrɾɹbʎ': return o[j][1],o[j+1][1],o[j+2][1],o[j+3][1]
def fix(f,out,ku=1.6,ki=.6,up=2.,dn=-2.,gu=3.,gi=-4.):
    L=loc(f)
    if not L: return False
    u,t,i,n=L; u-=.015; s=P.Sound(f); M=call(s,'To Manipulation',.01,75,400); D=call('Create DurationTier','d',0,s.duration); e=.004
    for a,b,k in((u,t-.03,ku),(i,n,ki)):
        for x,v in((a-e,1),(a,k),(b,k),(b+e,1)): call(D,'Add point',x,v)
    call([M,D],'Replace duration tier'); T=call(M,'Extract pitch tier')
    call(T,'Multiply frequencies',u-.03,t,2**(up/12)); call(T,'Multiply frequencies',t+.001,n+.03,2**(dn/12)); call([M,T],'Replace pitch tier')
    x=s.values[0].copy(); sr=s.sampling_frequency; g=np.interp(np.arange(len(x))/sr,[0,u-.02,u+.02,t-.02,i,i+.02,n,n+.03,s.duration],[0,0,gu,gu,0,gi,gi,0,0])
    s2=P.Sound(x*10**(g/20),sr); M2=call(s2,'To Manipulation',.01,75,400); call([M2,D],'Replace duration tier'); call([M2,T],'Replace pitch tier'); r=call(M2,'Get resynthesis (overlap-add)'); sf.write(out,r.values[0]/np.abs(r.values[0]).max()*.85,int(sr)); return True
