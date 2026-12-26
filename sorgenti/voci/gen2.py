from s3 import *; from lines2 import EP; import soundfile as sf,os,sys
for e in EP:
    os.makedirs('L_'+e,exist_ok=True)
    for k,(s,t,sp) in EP[e].items():
        if len(sys.argv)>1 and e+k not in sys.argv: continue
        a,sr=say(t,s,sp,20); a=a/np.abs(a).max(); i=np.where(np.abs(a)>.02)[0]; a=a[max(0,i[0]-1300):i[-1]+3500]; sf.write(f'L_{e}/{k}.wav',a*.85,sr)
