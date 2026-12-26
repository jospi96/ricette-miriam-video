import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
print([v for v in k.get_voices() if v[0]=='i'])
M,S='if_sara','im_nicola'
L=[(M,"Seby, stasera cucini tu!",1.0),(S,"Certo, amore! ... Dov'è la cucina?",1.0),
(S,"Le ricette di Miriam. Miriam chi?",.95),(M,"Io!",.9),
(S,"Le ho fatte io? Le ho fatte davvero io?",1.05),(M,"Buonissime! Quindi domani cucini di nuovo tu.",1.0)]
out=[];parts={M:[],S:[]}
for v,t,sp in L:
    a,sr=k.create(t,voice=v,speed=sp,lang='it'); a=a/np.abs(a).max()*.85
    print(v,t,round(len(a)/sr,2)); g=np.zeros(int(sr*.45)); out+=[a,g]; parts[v]+=[a,g]
sf.write('d.wav',np.concatenate(out),sr); sf.write('m.wav',np.concatenate(parts[M]),sr); sf.write('s.wav',np.concatenate(parts[S]),sr)
