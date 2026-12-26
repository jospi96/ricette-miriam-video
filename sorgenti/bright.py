import sys; sys.path.insert(0,'/home/claude/corto/voice')
import subprocess as sp,shutil,glob,os,soundfile as sf,numpy as np
def bright(f,o,st=.9):
    r=2**(st/12); n=sf.info(f).frames
    af=f"asetrate={44100*r:.0f},aresample=44100,atempo={1/r:.5f},highpass=f=95,equalizer=f=280:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1.1:g=3,treble=g=4:f=6500,aexciter=amount=1.6:drive=6:freq=6000,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=90:makeup=1.5,apad"
    sp.run(['ffmpeg','-v','error','-y','-i',f,'-af',af,'-t',str(n/44100),'-ar','44100','-ac','1',o],check=True); a,_=sf.read(o,dtype='float32'); a=np.pad(a[:n],(0,max(0,n-len(a)))); sf.write(o,a/np.abs(a).max()*.85,44100)
if __name__=='__main__':
    from cen_t import *
    mir=[f'{n}{j}' for n,_,_,_,L in SC for j,x in enumerate(L) if x['w']=='M']+['zz','i2M']
    for f in glob.glob('voice/C2/*.wav'):
        k=os.path.basename(f)[:-4]
        if k=='y': continue
        bright(f,f'voice/C3/{k}.wav') if k in mir else shutil.copy(f,f'voice/C3/{k}.wav')
