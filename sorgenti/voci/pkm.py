import os; os.environ["HF_HUB_OFFLINE"]="1"; os.environ["TRANSFORMERS_OFFLINE"]="1"
import torch,json,sys,os,soundfile as sf; from pocket_tts import TTSModel
torch.set_num_threads(2); s=int(sys.argv[2]); J=[q for q in json.load(open(sys.argv[1])) if not os.path.exists(f'{q[0]}_{s}.wav')]
if J:
    m=TTSModel.load_model(language='italian_24l'); st={}
    for o,x,v in J:
        if v not in st: st[v]=m.get_state_for_audio_prompt(v)
        torch.manual_seed(s*19+3); a=m.generate_audio(st[v],x).numpy(); sf.write(o+'_t.wav',a,m.sample_rate); os.rename(o+'_t.wav',f'{o}_{s}.wav')
print('FINE pocket',flush=True)
