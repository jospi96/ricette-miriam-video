from s3 import *; import soundfile as sf
print(tts.num_speakers)
for i in range(tts.num_speakers):
    a,sr=say("Certo, amore! Ma... dov'è la cucina?",i); print(i,sr,round(len(a)/sr,2),round(f0(a,sr)))
