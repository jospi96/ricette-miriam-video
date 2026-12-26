"""VoxCPM2 a volte si ferma prima dell'ultima parola. Rimedio: la frase viene letta con una coda ("Va bene."), poi la coda si toglie nella pausa."""
import numpy as np
CODA='Va bene.'
def con_coda(t):
    t=t.strip();return t+('' if t[-1:] in '.!?…' else '.')+' '+CODA
def taglia(a,sr,pausa=.07):
    """Audio senza la coda, oppure None se la pausa prima della coda non si trova."""
    a=np.asarray(a,dtype='float32').ravel();a=a/max(1e-6,np.abs(a).max());n=int(.01*sr)
    r=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a)-n,n)]);on=np.where(r>.012)[0]
    if len(on)<20:return None
    s,e=on[0],on[-1];j=e
    while j>s:
        if r[j]>=.012:j-=1;continue
        i=j
        while i>s and r[i]<.012:i-=1
        coda=(e-j)*.01
        if coda>1.1:return None
        if (j-i)*.01>=pausa and coda>=.22:
            b=a[max(0,s-3)*n:(i+1+min(8,j-i-2))*n].copy();m=int(.02*sr);b[-m:]*=np.linspace(1,0,m);return b*.89
        j=i
    return None
