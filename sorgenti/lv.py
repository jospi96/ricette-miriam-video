"""python lv.py EP finte : voci provvisorie mute per provare le scene"""
import sys,os,importlib,numpy as np,soundfile as sf; sys.path.insert(0,'voice'); e=sys.argv[1]; sys.argv=['x','salmone','none']; import json; m=importlib.import_module('lep_'+e); d=f'voice/LE_{e}'; os.makedirs(d,exist_ok=True)
for n,_,_,_,L in m.SC:
    for j,x in enumerate(L):
        for w in (x.get('who','MSEZT') if x['w']=='*' else x['w'] if x['w'] in m.V else ''):
            f=f"{d}/{n}{j}{w if x['w']=='*' else ''}.wav"
            os.path.exists(f) or sf.write(f,np.random.default_rng(1).normal(0,.05,int(44100*(.3+len(x['x'])/15))).astype('f4'),44100)
f=d+'/zz.wav'; os.path.exists(f) or sf.write(f,np.zeros(44100*6,'f4')+.01,44100)
R=[[f"{n}{j}"+(w if x['w']=='*' else ''),w,x['x']] for n,_,_,_,L in m.SC for j,x in enumerate(L) for w in (x.get('who','MSEZT') if x['w']=='*' else x['w'] if x['w'] in m.V else '')]+[['zz','M',m.END]]
json.dump(R,open(f'voice/LE_{e}.json','w'),ensure_ascii=False); print(len(R),'battute')
