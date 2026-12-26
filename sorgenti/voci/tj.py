import sys,re,time,difflib,numpy as np,soundfile as sf,sherpa_onnx as so
from scipy.signal import resample_poly
from math import gcd
D='/home/claude/corto/voice/w/sherpa-onnx-whisper-turbo/turbo'
R=so.OfflineRecognizer.from_whisper(encoder=D+'-encoder.int8.onnx',decoder=D+'-decoder.int8.onnx',tokens=D+'-tokens.txt',language='it',num_threads=2)
NUM=[('trentuno','31'),('novantadue','92'),('cinque quattro tre due uno','5 4 3 2 1'),('trecento','300'),('centottanta','180')]
def n(s):
    s=s.lower().replace('é','e').replace('è','e').replace("'",' '); s=re.sub(r'[^a-z0-9àìòù ]',' ',s); s=re.sub(r'\s+',' ',s).strip(); s=re.sub(r'\b(sebi|sebbi|sebii|sebby)\b','seby',s)
    for a,b in NUM: s=s.replace(a,b)
    return s
def hear(f):
    a,sr=sf.read(f,dtype='float32'); g=gcd(16000,sr); s=R.create_stream(); s.accept_waveform(16000,np.pad(resample_poly(a,16000//g,sr//g).astype('float32'),(4000,16000))); R.decode_stream(s); return s.result.text
def score(x,f): t=hear(f); return difflib.SequenceMatcher(None,n(x),n(t)).ratio(),t
