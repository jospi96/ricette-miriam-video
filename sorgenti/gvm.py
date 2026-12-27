"""python gvm.py lista.json seme : [[uscita,testo,voce],...]  voci del catalogo, oppure americana/straniero"""
import torch,json,sys,os,soundfile as sf
torch.set_num_threads(2); from voxcpm import VoxCPM; from intera import con_coda,taglia
Q='/home/claude/ricette-miriam-video/sorgenti/voci/catalogo'; T=json.load(open(Q+'/testi.json')); X=dict(americana='cast/americana.wav',straniero='cast/giudice_straniero.wav')
s=int(sys.argv[2]); J=[q for q in json.load(open(sys.argv[1])) if not os.path.exists(f'{q[0]}_{s}.wav')]
if J:
    m=VoxCPM.from_pretrained('/home/claude/corto/voice/vxm',load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate
    with torch.no_grad():
        for q in m.tts_model.parameters(): q.data=q.data.clone()
    def G(x,k,v):
        torch.manual_seed(k); K=dict(reference_wav_path=X[v]) if v in X else dict(prompt_wav_path=f'{Q}/{v}.wav',prompt_text=T.get(v,T['donne']),reference_wav_path=f'{Q}/{v}.wav')
        return m.generate(text=x,cfg_value=2.0,inference_timesteps=10,max_len=190,retry_badcase=False,**K)
    for nq,(o,x,v) in enumerate(J):
        if nq>=40: print('PAUSA',flush=True); os._exit(3)
        for k in (s,s+100,s+200):
            w=taglia(G(con_coda(x),k,v),sr)
            if w is not None: break
        if w is None: print('CODA NON TROVATA',o,flush=True); w=G(x,s,v)
        sf.write(o+'_t.wav',w,sr); os.rename(o+'_t.wav',f'{o}_{s}.wav')
print('FINE',s,flush=True)
