from film import *; from scipy.signal import butter,sosfilt,lfilter
N=int((TOTAL+.2)*SR); rng=np.random.default_rng(3)
mus=np.zeros((N,2)); fx=np.zeros((N,2)); vo=np.zeros(N)
def add(b,s,t,g=1,pan=0):
    i=int(t*SR); 
    if i<0 or i>=N: return
    s=s[:N-i]
    if b.ndim==1: b[i:i+len(s)]+=s*g
    else: b[i:i+len(s),0]+=s*g*math.cos((pan+1)*math.pi/4)*1.2; b[i:i+len(s),1]+=s*g*math.sin((pan+1)*math.pi/4)*1.2
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,fs=SR,output='sos'),x)
def tt(d): return np.arange(int(d*SR))/SR
nz=lambda d:rng.standard_normal(int(d*SR))
_c={}
def pluck(m,d=.7,br=.5):
    k=(m,d,br)
    if k not in _c:
        f=440*2**((m-69)/12); p=SR/f-.5; n=int(p); fr=p-n; x=np.zeros(int(d*SR)); e=rng.uniform(-1,1,n); e=lfilter([1-br*.6],[1,-br*.6],e); x[:n]=e-e.mean()
        a=np.zeros(n+3); a[0]=1; g=.996*.5; a[n]-=g*(1-fr); a[n+1]-=g*(1-fr)+g*fr; a[n+2]-=g*fr
        y=lfilter([1],a,x); y*=np.minimum(1,(len(y)-np.arange(len(y)))/(.08*SR)); _c[k]=y/np.abs(y).max()
    return _c[k]
def marimba(m,d=.5): t=tt(d); f=440*2**((m-69)/12); return (np.sin(2*np.pi*f*t)*np.exp(-t*8)+.3*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*24))*np.minimum(1,t*400)
def soft(m,d): t=tt(d); f=440*2**((m-69)/12); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.minimum(1,t*12)*np.exp(-t*1.6)
shk=bp(nz(.06),5000,12000)*np.exp(-tt(.06)*70)
# themes: melody (steps, midi, len in eighths), chords per bar
C_=(48,52,55);G_=(43,50,55);F_=(41,48,53);Am=(45,52,57);Dm=(50,53,57);E_=(40,47,56)
TAR=dict(bpm=132*3,bar=6,ch=[C_,C_,G_,G_,F_,C_,G_,C_],mel=[(76,1),(79,1),(76,1),(72,2),(74,1),(76,1),(77,1),(76,1),(79,3),(74,1),(77,1),(74,1),(71,2),(72,1),(74,1),(76,1),(74,1),(77,3),(81,1),(79,1),(77,1),(76,2),(77,1),(79,1),(77,1),(76,1),(72,3),(74,1),(76,1),(77,1),(74,1),(71,1),(74,1),(72,3),(72,3)])
SNK=dict(bpm=250,bar=8,ch=[Am,E_,Am,E_],mel=[(69,2),(None,2),(72,2),(None,1),(71,1),(68,2),(None,2),(71,2),(None,2),(69,1),(71,1),(72,1),(74,1),(75,2),(None,2),(76,2),(75,1),(74,1),(71,2),(68,2)])
LUL=dict(bpm=170,bar=6,ch=[C_,F_,C_,G_],mel=[(76,3),(74,3),(72,3),(69,3),(67,3),(72,2),(74,1),(74,6)])
SAD=dict(bpm=150,bar=6,ch=[Am,Dm,Am,E_],mel=[(72,3),(71,3),(69,3),(65,3),(64,3),(69,3),(68,6)])
def play(T,a,b,g=1,kind='pl'):
    buf=np.zeros((int((b-a)*SR)+1,2)); e=60/T['bpm']; L=T['bar']*len(T['ch'])*e; t=0; global mus
    def put(s,t,g,p):
        i=int(t*SR); s=s[:max(0,len(buf)-i)]
        if len(s): buf[i:i+len(s),0]+=s*g*(1-p*.5); buf[i:i+len(s),1]+=s*g*(1+p*.5)
    while t<b-a:
        u=t
        for m,l in T['mel']:
            if m and u<b-a:
                if kind=='pl':
                    put(pluck(m,.6,.3),u,.5,.3); put(pluck(m-12 if T is SNK else m+.06,.6,.6),u+.012,.3,-.4)
                    if l>=3 and T is TAR:
                        for q in range(1,l*2): put(pluck(m,.35,.3),u+q*e/2,.22,.3)
                    if T is SNK: put(marimba(m),u,.35,-.1)
                else: put(soft(m,l*e+1),u,.3,.1); put(marimba(m+12,.8),u,.09,.3)
            u+=l*e
        for i,ch in enumerate(T['ch']):
            u=t+i*T['bar']*e
            if kind=='pl':
                for h in (range(0,6,3) if T['bar']==6 else range(0,8,4)):
                    put(pluck(ch[0]-(0 if h==0 else 5 if ch[0]>43 else -7),.9,.9),u+h*e,.75,0)
                    for q in((1,2) if T['bar']==6 else (2,)):
                        for n in ch[1:]: put(pluck(n+12,.25,.7),u+(h+q)*e,.17,-.3)
                if T is TAR:
                    for q in range(6): put(shk,u+q*e,.5 if q%3==0 else .25,.5)
            else:
                for q,n in enumerate((ch[0],ch[1],ch[2],ch[1]+12,ch[2],ch[1])): put(soft(n,1.6),u+q*e,.14,-.2)
        t+=L
    n=len(buf); w=np.minimum(1,np.arange(n)/(.03*SR))*np.minimum(1,(n-np.arange(n))/(.22*SR)); i=int(a*SR); m=min(n,N-i); mus[i:i+m]+=(buf*w[:,None])[:m]*g
def A(n,k,d=0,end=False): x=[x for x in TL if x[0]==n][0]; return x[1]+x[3][k][1 if end else 0]+d
def S(n): return [x for x in TL if x[0]==n][0][1]
def E(n): x=[x for x in TL if x[0]==n][0]; return x[1]+x[2]
play(SNK,0,A('s1','beat'),.7); play(SNK,A('s1b','eye',.1),A('s1b','eye',1.6),.7); play(TAR,S('title'),E('s2'),1)
play(SNK,S('s2b')+1.7,E('s2b'),.7); play(SAD,A('s3','p'),A('s3','miei'),.9); play(SNK,A('s3','push'),A('s3','c2',1.2),.7); play(TAR,A('s3','p3',.3),E('s3'),1)
play(TAR,S('s4'),A('s4','poof'),.9); play(TAR,A('s4','d5'),E('s4'),1); play(LUL,S('s5'),A('s5','e3'),1.1,'soft'); play(TAR,A('s5','f0',.1),E('s6'),.95)
play(TAR,S('s7'),A('s7','g3',-.1),.8); play(TAR,A('s7','g4',1.2),A('s7','faint',.4),.8); play(SNK,A('s7','faint',1.3),E('s7b'),.65); play(TAR,S('end')-.0,TOTAL,1.05)
# sfx
def sw(f0,f1,d,sh=1): t=tt(d); f=f0*(f1/f0)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)
def pop(): d=.09; return sw(350,1100,d)*np.exp(-tt(d)*35)
def whoosh(d=.4): x=nz(d); t=tt(d)/d; return bp(x,400,3500)*np.sin(np.pi*t)**2
def boing(): d=.7; t=tt(d); return np.sin(2*np.pi*np.cumsum(180+120*np.sin(2*np.pi*9*t)*np.exp(-t*3)+160*t)/SR)*np.exp(-t*5)
def thud(): d=.6; t=tt(d); return np.sin(2*np.pi*np.cumsum(50+90*np.exp(-t*30))/SR)*np.exp(-t*8)+.4*lp(nz(d),900)*np.exp(-t*25)
def beep(): t=tt(.16); return np.sign(np.sin(2*np.pi*2300*t))*.3*np.minimum(1,(.16-t)*200)
def ding(f=1568): t=tt(1.2); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*4.5)
def sizzle(d,g=1): x=bp(nz(d),2500,9000); m=.6+.4*lp(nz(d),30)*8; t=tt(d); return x*np.clip(m,.2,1.6)*np.minimum(1,t*6)*np.minimum(1,(d-t)*4)*g
def poof(): d=1.3; t=tt(d); return lp(nz(d),1400)*np.exp(-t*4)*2+thud()[:1].sum()
def bark(p=1): d=.2; t=tt(d); f=p*(330+260*np.sin(np.pi*np.minimum(1,t/.16)))*(1-.5*t/d); ph=2*np.pi*np.cumsum(f)/SR; s=sum(np.sin(k*ph)/k**.7 for k in range(1,14)); s=bp(s+nz(d)*1.2,350,2600); return s/np.abs(s).max()*np.sin(np.pi*np.minimum(1,t/d))**.6
def whine(d=.8): t=tt(d); f=900+260*np.sin(np.pi*t/d)+25*np.sin(2*np.pi*7*t); ph=2*np.pi*np.cumsum(f)/SR; return (np.sin(ph)+.25*np.sin(2*ph))*np.sin(np.pi*t/d)
def sneeze(): a=whine(.25)*.4; d=.35; t=tt(d); return np.concatenate([a,bp(nz(d),900,7000)*np.exp(-t*9)*1.5])
def snore(): d=1.1; t=tt(d); return lp(nz(d),700)*(.5+.5*np.sign(np.sin(2*np.pi*(26+6*t)*t)))*np.sin(np.pi*t/d)*2.2
def tick(): t=tt(.03); return np.sin(2*np.pi*1900*t)*np.exp(-t*160)
def glass(): return sum(ding(f)[:int(.5*SR)] for f in(2093,2637,3136))/3
def scratch(): d=.45; t=tt(d); return bp(nz(d),700,4000)*np.abs(np.sin(2*np.pi*6*t*(1+t)))*np.exp(-t*3)
def crunch(): x=np.zeros(int(.3*SR)); 
def munch():
    x=np.zeros(int(.16*SR)); 
    for i in rng.integers(0,int(.1*SR),14): n=int(.012*SR); x[i:i+n]+=nz(.012)[:n]*np.exp(-np.arange(n)/90)
    return bp(x,700,6000)
def harp(up=1): o=np.zeros(int(1.6*SR)); [o.__setitem__(slice(int(i*.05*SR),int(i*.05*SR)+int(.7*SR)),o[int(i*.05*SR):int(i*.05*SR)+int(.7*SR)]+pluck(m,.7,.2)) for i,m in enumerate((72,76,79,84,88,91,96)[::up])]; return o*.6
F=lambda s,t,g=.4,p=0: add(fx,s,t,g,p)
F(scratch(),A('s1','beat',-.05),.8); F(tick(),A('s1','beat',.5),.5); F(tick(),A('s1','beat',.9),.5)
F(pluck(33,1.6,.9),A('s1b','eye',1.72),1.2); F(pluck(27,1.6,.9),A('s1b','eye',2.05),1.3); F(whoosh(.3),S('s1b')-.12,.6); F(pop(),A('s1b','eye',1.92),.5)
F(whoosh(),S('title')-.15,.8); F(thud(),S('title')+.2,.8); F(thud(),S('title')+.45,.8); F(bark(),S('title')+1.35,.5,.4); F(bark(1.08),S('title')+1.65,.5,.4)
F(whoosh(),S('s2')-.15,.6); F(pop(),A('s2','b0',-.1),.4); F(boing(),A('s2','b1',2.6),.25); F(whoosh(),S('card5')-.15,.8); F(ding(1175),S('card5')+.15,.35)
for i in range(6): F(beep(),S('s2b')+.05+i*.31,.32)
F(sizzle(E('s2b')-S('s2b')),S('s2b'),.10); F(whine(.6),A('s2b','smoke',1.3),.22,.4); F(whine(1.),A('s2b','slide',-.1),.3,.4); F(sw(900,220,1.25)*np.sin(np.pi*tt(1.25)/1.25),A('s2b','slide',.35),.22,.4)
F(whoosh(),A('s3','p',.0),.5); F(pop(),A('s3','miei',.15),.6); F(bark(1.15),A('s3','miei',.25),.75,.4); F(whoosh(.5),A('s3','miei',1.6),.6,.6)
for i in range(4): F(scratch()[:int(.3*SR)],A('s3','push',.25+i*.5),.35,.6-i*.15); F(pop(),A('s3','push',.6+i*.5),.25,.4)
F(boing(),A('s3','c3',-.18),.5,.4); F(whoosh(),A('s3','p3',.55),.5,.4); F(harp(),A('s3','c4',-.05),.55); F(bark(),A('s3','c4',3.5),.45,.4)
F(pop(),A('s4','d1',.4),.4); F(sizzle(1.2),A('s4','pour',.2),.12); F(poof(),A('s4','poof'),1.1); F(thud(),A('s4','poof'),1.); F(sizzle(1.0),A('s4','shake',.3),.35,.4); F(sneeze(),A('s4','shake',1.25),.7,.4)
for k,d in(('d3',.1),('d3',1.7),('d3',3.4)): F(pop(),A('s4',k,d),.4)
F(sizzle(.9),A('s4','d3',.4),.12); 
t=tt(1.); F(bp(nz(1.),300,1500)*(.6+.4*np.sin(2*np.pi*14*t)),A('s4','d3',2.0),.25); F(pop(),A('s4','d3',4.1),.3)
for i in range(int((E('s4')-A('s4','d4'))*5.4)): F(glass()[:int(.12*SR)],A('s4','d4',.1+i/5.4),.13,.1); F(whoosh(.14),A('s4','d4',i/5.4),.3)
for i in range(3): F(snore(),A('s5','sleep',.9+i*1.45),.55,-.3)
for i in range(18): F(tick(),A('s5','sleep',.5+i*.24),.25)
F(boing(),A('s5','e3',-.1),.45,.4); F(whoosh(),A('s5','grow'),.7); F(boing(),A('s5','grow',.25),.7); F(harp(),A('s5','grow',.45),.4); F(whine(.5),A('s5','f0',.9),.25,.4)
F(sizzle(3.4),A('s6','f1',.9),.10); F(sizzle(A('s6','fry',4.1)-A('s6','f2',.6)),A('s6','f2',.6),.26)
for i in range(6): F(pop(),A('s6','f2',.7+i*.42),.45); F(sizzle(.4),A('s6','f2',.72+i*.42),.3)
F(ding(),A('s6','fry',4.2),.5); F(harp(),A('s6','fry',4.25),.4); F(bark(1.1),A('s6','f3',2.6),.45,.4); F(bark(1.2),A('s6','f3',2.9),.45,.4); F(sizzle(3.4),A('s6','f4',.6),.13)
F(munch(),A('s7','bite',1.15),1.2)
for i in range(4): F(munch(),A('s7','bite',1.45+i*.25),.8)
F(harp(),A('s7','g1',-.1),.35); F(scratch(),A('s7','g3',-.12),.6); F(pop(),A('s7','g3',-.05),.4); F(sw(1100,180,.55)*.8,A('s7','faint',.42),.35,-.5); F(thud(),A('s7','faint',.95),1.6,-.4); F(boing(),A('s7','faint',1.15),.4,-.4)
for i in range(5): F(munch(),A('s7','faint',1.05+i*.18),.7,.4)
F(ding(1319),A('s7','faint',1.6),.2); F(whoosh(.3),S('s7b')-.12,.6); F(pop(),A('s7b','eye',1.8),.5); F(tick(),A('s7b','eye',1.7),.5); F(whine(.35),A('s7b','eye',2.9),.12)
F(whoosh(),S('end')-.1,.8); F(thud(),S('end')+.35,.9); F(harp(),S('end')+.4,.45); F(pop(),A('end','h2',.35),.5); F(bark(),A('end','hold',.8),.55); F(bark(1.08),A('end','hold',1.1),.55)
for n,s,D,T in TL:
    for k,(a,b) in T.items():
        if k in AU: 
            x=AU[k]; r=np.sqrt((x[np.abs(x)>.03]**2).mean()); add(vo,x*(.16/r),s+a)
e=np.abs(vo); w=int(.12*SR); e=np.convolve(e,np.ones(w)/w,'same'); duck=1-.62*np.clip(np.convolve(np.clip(e/.03,0,1),np.ones(w*2)/(w*2),'same'),0,1)
mus/=np.abs(mus).max(); room=np.zeros((N,2))
for d,g in((.031,.2),(.047,.15),(.071,.1)): i=int(d*SR); room[i:]+=mus[:-i,::-1]*g
f=np.ones(N); k=int(.6*SR); f[-k:]=np.linspace(1,0,k)
mix=((mus+room)*.34*duck[:,None]+fx*.42*(.55+.45*duck[:,None])+vo[:,None]*1.15)*f[:,None]
print('peaks',np.abs(mix).max(),[float(np.sqrt((v**2).mean())) for v in(mus*.34,fx*.42,vo)])
mix=np.tanh(mix*1.1)*.95; sf.write('mix.wav',mix[:int(TOTAL*SR)],SR)
