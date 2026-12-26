import sys,os,torch,numpy as np,soundfile as sf
from pocket_tts import TTSModel
from cen_t import *
CA=dict(M='anna',S='giovanni',E='mary',Z='jane',T='paul'); J=[]
FX=lambda x:x.replace('Seby','Sebi').replace('...',', ').replace(' ,',',')
for n,_,_,_,L in SC:
    for j,x in enumerate(L):
        if x['w'] in V: J.append((f'{n}{j}',FX(x['x']),CA[x['w']]))
        if x['w']=='*': J+=[(f'{n}{j}'+q,x['x'],CA[q]) for q in 'SMEZT']
J.append(('zz',END,'anna'))
m=TTSModel.load_model(language='italian_24l'); ST={v:m.get_state_for_audio_prompt(v) for v in CA.values()}
for s in(1,2,3):
    for k,x,v in J:
        f=f'T2/{k}_{s}.wav'
        if os.path.exists(f): continue
        torch.manual_seed(s*31); a=m.generate_audio(ST[v],x).numpy(); sf.write('T2/tmp.wav',a,m.sample_rate); os.rename('T2/tmp.wav',f)
print('FINE',len(J))
