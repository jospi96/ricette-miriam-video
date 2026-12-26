from s3 import *; from lines import *; import soundfile as sf,os,sys
os.makedirs('L',exist_ok=True); only=sys.argv[1:]
for k,(s,t,sp) in LINES.items():
    if only and k not in only: continue
    a,sr=say(t,s,sp,20); a=a/np.abs(a).max()
    i=np.where(np.abs(a)>.02)[0]; a=a[max(0,i[0]-1300):i[-1]+3500]
    sf.write(f'L/{k}.wav',a*.85,sr)
