"""Uso: python parla.py VOCE "Testo da dire" uscita.wav [seme]
VOCE = nome di un file del catalogo senza .wav, per esempio donna-d
Modello: cartella vxm/ accanto a questo file, oppure variabile VOXCPM."""
import os,sys,json,torch,soundfile as sf
Q=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,Q)
torch.set_num_threads(os.cpu_count())
from leggero import carica
voce,testo,out=sys.argv[1:4];torch.manual_seed(int(sys.argv[4]) if len(sys.argv)>4 else 11)
r=f'{Q}/{voce}.wav';p=json.load(open(Q+'/testi.json'));p=p.get(voce,p['donne'])
m=carica(os.environ.get('VOXCPM',Q+'/vxm'))
w=m.generate(text=testo,prompt_wav_path=r,prompt_text=p,reference_wav_path=r,cfg_value=2.0,inference_timesteps=10,max_len=250)
sf.write(out,w,m.tts_model.sample_rate);print('fatto',out,round(len(w)/m.tts_model.sample_rate,1),'s')
