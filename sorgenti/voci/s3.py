import sherpa_onnx as so, numpy as np, glob
D=glob.glob('s3/*')[0]+'/'
c=so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(
 duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',
 vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin'),num_threads=1))
tts=so.OfflineTts(c)
def say(t,sid,speed=1.0,steps=16):
    g=so.GenerationConfig(); g.sid=sid; g.speed=speed; g.num_steps=steps; g.extra={'lang':'it'}
    a=tts.generate(t,g); return np.array(a.samples,dtype=np.float32),a.sample_rate
def f0(a,sr):
    r=[]
    for i in range(0,len(a)-2048,1024):
        w=a[i:i+2048]; 
        if np.sqrt((w**2).mean())<.03: continue
        ac=np.correlate(w,w,'full')[2047:]; lo,hi=sr//400,sr//65; k=lo+ac[lo:hi].argmax()
        if ac[k]>.4*ac[0]: r.append(sr/k)
    return float(np.median(r)) if r else 0
