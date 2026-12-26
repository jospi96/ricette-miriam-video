import sys,json,subprocess as sp,re; sys.path.insert(0,'voice'); from tj import *
Q=json.load(open('voice/coda.json')); Z='Questa e altre sessanta ricette sono nel mio libro! Le ricette di Miriam.'
def W(s): return re.findall(r'[a-zàèéìòù0-9]{4,}',n(s))
for v,e in [a.split(':') for a in sys.argv[1:]]:
    sp.run(['ffmpeg','-v','error','-y','-i',v,'-ac','1','-ar','16000','/tmp/c.wav'],check=True); a,sr=sf.read('/tmp/c.wav',dtype='float32'); t=''
    for i in range(0,len(a),sr*20): b=a[i:i+sr*24]; s=R.create_stream(); s.accept_waveform(sr,np.pad(b,(3000,8000))); R.decode_stream(s); t+=' '+s.result.text
    H=set(W(t)); w=[x for o in Q if o['e']==e for x in W(o['x'])]+W(Z); m=[x for x in w if x not in H and not any(x[:4]==h[:4] for h in H)]
    d=sp.run(['ffprobe','-v','error','-show_entries','stream=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout.split(); print(e,f'{100-100*len(m)//len(w)}%',m,d,flush=True)
