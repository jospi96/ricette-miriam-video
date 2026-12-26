"""python gv.py lista.json seme : [[uscita,testo],...]"""
import torch,json,time,soundfile as sf,sys,os
torch.set_num_threads(2); from voxcpm import VoxCPM; from intera import con_coda,taglia
Q='/home/claude/ricette-miriam-video/sorgenti/voci/catalogo'; r=Q+'/donna-d.wav'; p=json.load(open(Q+'/testi.json'))['donne']
J=json.load(open(sys.argv[1])); s=int(sys.argv[2]); J=[q for q in J if not os.path.exists(f'{q[0]}_{s}.wav')]
if J:
    m=VoxCPM.from_pretrained('/home/claude/corto/voice/vxm',load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate
    with torch.no_grad():
        for q in m.tts_model.parameters(): q.data=q.data.clone()
    G=lambda x,k:(torch.manual_seed(k),m.generate(text=x,prompt_wav_path=r,prompt_text=p,reference_wav_path=r,cfg_value=2.0,inference_timesteps=10,max_len=190,retry_badcase=False))[1]
    for o,x in J:
        for k in (s,s+100,s+200):
            w=taglia(G(con_coda(x),k),sr)
            if w is not None: break
        if w is None: print('CODA NON TROVATA',o,flush=True); w=G(x,s)
        sf.write(o+'_t.wav',w,sr); os.rename(o+'_t.wav',f'{o}_{s}.wav')
print('FINE',s,flush=True)
