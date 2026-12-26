from s3 import *; from eps2 import EPS; import soundfile as sf,os,sys
V=dict(S=6,M=1,E=4); w=int(sys.argv[1])
for q,(e,d) in enumerate(EPS.items()):
    if q%2!=w: continue
    os.makedirs('E_'+e,exist_ok=True)
    for sh in d['shots']:
        for j,x in enumerate(sh[3]):
            if x['w'] in V:
                f=f"E_{e}/{sh[0]}{j}.wav"
                if os.path.exists(f): continue
                a,sr=say(x['x'],V[x['w']],x.get('sp',1.05),16); a=a/np.abs(a).max(); i=np.where(np.abs(a)>.02)[0]; a=a[max(0,i[0]-1300):i[-1]+3500]; sf.write(f,a*.85,sr)
