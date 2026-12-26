"""python pk.py gruppo seme : Seby=giovanni, suocera=anna"""
import torch,json,sys,os,soundfile as sf,re; from pocket_tts import TTSModel; from fix import fix
torch.set_num_threads(2); g,s=int(sys.argv[1]),int(sys.argv[2]); R=set(json.load(open('rifai.json'))) if len(sys.argv)>3 else None
m=TTSModel.load_model(language='italian_24l'); st={w:m.get_state_for_audio_prompt(v) for w,v in(('S','giovanni'),('E','anna'))}
for o in json.load(open('coda.json')):
    i=f"{o['e']}_{o['k']}"; f=f'N/{i}_{s}.wav'
    if o['w']=='M' or o['g']!=g or os.path.exists(f) or (R is not None and i not in R): continue
    x=re.sub(r'\bSeby\b','Sebi',o['x']); gl='glutine' in x; x=x.replace('glutine','gluutine'); torch.manual_seed(s*19+3); a=m.generate_audio(st[o['w']],x).numpy(); sf.write(f+'.t.wav',a,m.sample_rate)
    if gl and fix(f+'.t.wav',f,ku=2.0,ki=.45,up=3.5,dn=-3,gu=5,gi=-7): os.remove(f+'.t.wav'); print('glutine ok',i,flush=True)
    else: os.rename(f+'.t.wav',f)
print('FINE pk',g,s,flush=True)
