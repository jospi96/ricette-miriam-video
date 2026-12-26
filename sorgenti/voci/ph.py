import sys,json,torch,numpy as np,soundfile as sf
from transformers import Wav2Vec2ForCTC
from scipy.signal import resample_poly
from math import gcd
m=Wav2Vec2ForCTC.from_pretrained('ph').eval(); V={v:k for k,v in json.load(open('ph/vocab.json')).items()}
def seq(f):
    a,sr=sf.read(f,dtype='float32'); g=gcd(16000,sr); a=resample_poly(a,16000//g,sr//g).astype('float32'); x=(a-a.mean())/(a.std()+1e-7)
    with torch.no_grad(): i=m(torch.tensor(x)[None]).logits[0].argmax(-1).tolist()
    o=[];p=None
    for t,k in enumerate(i):
        if k!=p and k>3: o.append([V[k],t*.02])
        p=k
    return o,a
if __name__=='__main__':
    for f in sys.argv[1:]: o,_=seq(f); print(f,' '.join(p for p,_ in o))
