"""python gv.py lista.json seme : [[uscita,testo],...]"""
import torch,json,time,soundfile as sf,sys,os
torch.set_num_threads(2); from voxcpm import VoxCPM
Q='/home/claude/ricette-miriam-video/sorgenti/voci/catalogo'; r=Q+'/donna-d.wav'; p=json.load(open(Q+'/testi.json'))['donne']
J=json.load(open(sys.argv[1])); s=int(sys.argv[2]); J=[q for q in J if not os.path.exists(f'{q[0]}_{s}.wav')]
if J:
    m=VoxCPM.from_pretrained('/home/claude/corto/voice/vxm',load_denoiser=False,optimize=False); sr=m.tts_model.sample_rate
    with torch.no_grad():
        for q in m.tts_model.parameters(): q.data=q.data.clone()
    for o,x in J:
        torch.manual_seed(s); w=m.generate(text=x,prompt_wav_path=r,prompt_text=p,reference_wav_path=r,cfg_value=2.0,inference_timesteps=10,max_len=170,retry_badcase=False); sf.write(o+'_t.wav',w,sr); os.rename(o+'_t.wav',f'{o}_{s}.wav')
print('FINE',s,flush=True)
