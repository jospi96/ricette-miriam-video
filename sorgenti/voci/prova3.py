from s3 import *; import soundfile as sf
N=['Uno','Due','Tre','Quattro','Cinque']; SR=44100; z=lambda s:np.zeros(int(SR*s),np.float32)
def n(a): return a/np.abs(a).max()*.85
def cat(sids,lines,fn):
    o=[]
    for k,i in enumerate(sids):
        o+=[n(say(N[k]+'.',i)[0]),z(.4)]
        for t in lines: o+=[n(say(t,i,1.05)[0]),z(.35)]
        o+=[z(.8)]
    sf.write(fn,np.concatenate(o),SR)
cat(range(0,5),["Seby! Stasera cucini tu!","Buonissime! Quindi domani cucini di nuovo tu."],'m.wav')
cat(range(5,10),["Certo, amore! Ma... dov'è la cucina?","Le ho fatte io? Le ho fatte davvero io?!"],'s.wav')
o=[]
for s,t,sp,g in [(1,"Seby! Stasera cucini tu!",1.05,.4),(7,"Certo, amore!",1.05,.7),(7,"Ma... dov'è la cucina?",.95,.9),(7,"Le ricette di Miriam! Miriam chi?",1.0,.35),(1,"Io!",1.0,.8),(7,"Le ho fatte io? Le ho fatte davvero io?!",1.05,.4),(1,"Buonissime! Quindi domani cucini di nuovo tu.",1.05,.3)]:
    a=say(t,s,sp)[0]; print(t,round(len(a)/SR,2)); o+=[n(a),z(g)]
sf.write('d.wav',np.concatenate(o),SR)
