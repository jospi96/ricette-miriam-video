import warnings; warnings.filterwarnings('ignore')
import pickle,sys,numpy as np,re
from sklearn.linear_model import LogisticRegression
D=pickle.load(open('/tmp/acc.pkl','rb')); X=[];y=[];g=[];I=[]
for fi,(f,(w,R)) in enumerate(D.items()):
    for wi,(wd,n,A) in enumerate(R):
        for q in range(len(A)): X.append(A[q]);y.append(q==n);g.append(fi);I.append((f,w,wd,n,q,len(A)))
X=np.array(X);y=np.array(y);g=np.array(g); sd=X.std(0)+1e-6; P=np.zeros(len(y))
for k in range(8):
    tr=g%8!=k; m=LogisticRegression(C=1,max_iter=2000).fit(X[tr]/sd,y[tr]); P[~tr]=m.decision_function(X[~tr]/sd)
m=LogisticRegression(max_iter=2000).fit(X/sd,y); pickle.dump((m,sd),open('acc_m.pkl','wb')); print('coef',m.coef_.round(2)); W={}
for p,(f,w,wd,n,q,L) in zip(P,I): W.setdefault((f,w,wd,n,L),[]).append(p)
ok=[int(np.argmax(v))==k[3] for k,v in W.items()]; print('parole',len(ok),'giuste',np.mean(ok), '3+',np.mean([a for a,k in zip(ok,W) if k[4]>2]))
for k,v in sorted(W.items(),key=lambda z:z[1][z[0][3]]-max(z[1])):
    d=v[k[3]]-max(v)
    if k[0].startswith('LE_'+sys.argv[1]) and (d<-1.2 or re.search('beccaf|ncasc|bianco|cacioc|finocch|Carm|nafta|eredit|calli|umid|leggib|custod|premed|cunz|frasc|primos|orig|zaff|biet|semol|acciu',k[2])): print(k[0][len('LE_'+sys.argv[1])+1:-4],k[1],k[2],k[3],np.round(v,1).tolist(),'<<<' if d<-1.2 else '')
