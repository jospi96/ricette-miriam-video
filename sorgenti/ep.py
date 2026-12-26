"""beat-driven episode engine:  python3 ep.py <name> sheet|render|audio"""
import sys; EP_=sys.argv[1]; MODE=sys.argv[2]
sys.argv=['x','salmone','none']
import film; import series; from series import *; import props3; from props3 import *; from eps2 import EPS
bubble=series.bubble; E=EPS[EP_]; SHN={'o':0,'k':1,'f':2}; VO='/home/claude/corto/voice/'
AU={}; LN={}
for sh in E['shots']:
    for j,x in enumerate(sh[3]):
        if x['w'] in 'SME': k=f'{sh[0]}{j}'; AU[k]=sf.read(f'{VO}E_{EP_}/{k}.wav',dtype='float32')[0]; LN[k]=(6 if x['w']=='S' else 1,x['x'],1)
AU['z1']=sf.read(VO+'L_salmone/z1.wav',dtype='float32')[0]; LN['z1']=(1,"Questa e altre sessanta ricette sono nel mio libro! Le ricette di Miriam.",1)
film.LINES=LN; film.AU=AU; film.CAP={}; film.ENV=ENV={k:env(a) for k,a in AU.items()}; film.CH={k:chunks(k) for k in LN}
# timeline
TL=[];BT={};t0=0
def add(n,D,T): global t0; D=round(D*FPS)/FPS; TL.append((n,t0,D,T)); t0+=D
for si,sh in enumerate(E['shots']):
    n=sh[0]; T={}; t=.25; L=[]
    for j,x in enumerate(sh[3]):
        k=f'{n}{j}'; d=len(AU[k])/SR+.2 if k in AU else (x['x'] if x['w']=='-' else 1.55)
        if k in AU: T[k]=(t,t+len(AU[k])/SR)
        L.append((t if j else 0,t+d,k,x)); t+=d
    BT[n]=L; add(n,t+.15,T)
    if si==0: add('ttl',2.0,{'t':(0,2.0)})
d=len(AU['z1'])/SR; add('z',.4+d+.15+2.3,{'in':(0,.4),'z1':(.4,.4+d),'hold':(.55+d,2.85+d)})
film.TL=TL; film.TOTAL=TOTAL=t0
# state per beat
BASE=dict(S=dict(apron=False,face=.5,L=(-130,-335),R=(110,-340),wide=1.,mood=.6,brows=(0,0),lid=0,tilt=0,dx=0,dy=0,flour=0),M=dict(apron=True,face=0,L=(-130,-335),R=(130,-335),wide=1.,mood=.6,brows=(0,0),lid=0,tilt=0,dx=0,dy=0),
 D=dict(wide=1.,brows=0,lid=0,tilt=0,ear=0,tongue=0,mouth_=0,dx=0,dy=0),E=dict(granny=True,face=-.4,L=(-130,-335),R=(130,-335),wide=1.,mood=-.1,brows=(0,.15),lid=.2,tilt=0,dx=0,dy=0))
LK=dict(S=dict(S=(.7,.1),M=(-.85,0),D=(-.9,0),E=(-.9,0)),M=dict(S=(.85,0),M=(0,0),D=(-.85,-.1),E=(-.9,0)),D=dict(S=(.9,.1),M=(.9,.1),D=(0,0),E=(0,0)),E=dict(S=(.9,0),M=(.9,0),D=(0,0),E=(-.6,0)),**{'-':dict(S=(.7,.2),M=(-.5,.2),D=(-.8,.2),E=(-.6,.3))})
ST={}
for n,L in BT.items():
    cur={k:dict(v) for k,v in BASE.items()}; it={}; ST[n]=[]
    for (a,z_,k,x) in L:
        for w in 'SMDE':
            u=dict(x.get(w) or {});
            if w=='D' and isinstance(u.get('brows'),tuple): u['brows']=u['brows'][0]
            if w=='D': u.pop('mood',None); u.pop('blink',None)
            cur[w].update(u); cur[w]['look']=x.get('look',{}).get(w,LK[x['w']][w])
        it=dict(it); it.update(x.get('it') or {}); it={q:v for q,v in it.items() if v}
        ST[n].append(({w:dict(v) for w,v in cur.items()},it))
for n,L in BT.items():
    pz=False
    for i,(a,z_,k,x) in enumerate(L):
        w=x['w']; auto=not x.get('z') and not x.get('big') and not x.get('shake') and w!='-' and i>0
        if auto and w=='D': x['z']=(XD-95,985,1.36); pz=True
        elif auto and not pz and not x.get('chip') and len(x['x'])<40 and z_-a>.7: x['z']=(dict(S=XS+110,M=XM,E=XD-110)[w],975,1.27); pz=True
        else: pz=bool(x.get('z'))
def tw(a,b,u):
    if isinstance(b,bool) or b is None or a is None or isinstance(b,str) or isinstance(a,(str,bool)): return b
    if isinstance(b,tuple): return tuple(p+(q-p)*u for p,q in zip(a,b))
    return a+(b-a)*u
def cur(n,t):
    L=BT[n]; i=max(j for j,q in enumerate(L) if t>=q[0]-1e-6); s,it=ST[n][i]; q=t-L[i][0]
    if i==0: return i,q,{w:dict(v) for w,v in s.items()},{k:(v,99) for k,v in it.items()}
    p,pi=ST[n][i-1]; u=ease(q/.28); o={w:{k:tw(p[w].get(k,v),v,u) for k,v in s[w].items()} for w in s}; I={}
    for k,v in it.items():
        if k in pi and pi[k][0]==v[0]: a=pi[k]; w=ease(q/(.75 if abs(a[2]-v[2])>300 else 1.0 if abs(a[1]-v[1])>300 else .35)); I[k]=((v[0],tw(a[1],v[1],w),tw(a[2],v[2],w),{z:tw(a[3].get(z,y),y,w) for z,y in v[3].items()}),99)
        else: I[k]=(v,q)
    return i,q,o,I
def wrap2(s):
    if len(s)<22: return [s]
    w=s.split(); n=min(range(1,len(w)),key=lambda q:abs(len(' '.join(w[:q]))-len(' '.join(w[q:])))); return [' '.join(w[:n]),' '.join(w[n:])]
def shot(n):
    bgk=[s for s in E['shots'] if s[0]==n][0][1]
    def f(c,t,D,T):
        i,q,s,I=cur(n,t); a,z_,key,x=BT[n][i]; dur=z_-a; Z=x.get('z'); zz=1.03
        if Z: e=ease(q/.22)*(1-ease((q-dur+.2)/.2)); cam(c,540+(Z[0]-540)*e,985+(Z[1]-985)*e,1.03+(Z[2]-1.03)*e)
        else: cam(c,540,985,1.03,(9*max(0,1-q/.5) if x.get('shake') else 0),t)
        nt=bgk=='kbn'
        if Z:
            for g in(-1,1): c.save(); c.translate(0 if g<0 else 2*W,0); c.scale(-1,1); bg(c,bgk,(lambda k:kback(k,True)) if nt else (terrace if bgk=='ter' else kback)); c.restore()
        bg(c,bgk,(lambda k:kback(k,True)) if nt else (terrace if bgk=='ter' else kback))
        if nt: c.set_source_rgba(.12,.14,.35,.24); c.rectangle(-1100,-200,3300,2400); c.fill()
        tk=x['w']; m=mo(T,t,key) if key in T else 0; nod=x.get('nod')
        S=s['S']; dx,dy=S.pop('dx'),S.pop('dy'); on=S.pop('on',None); ch=S.pop('chew',0); ck=S.pop('cheek',0); stir=S.pop('stir',0); spin=S.pop('spin',0); diz=S.pop('dizzy',0); S.pop('look2',0)
        if tk=='S': S['m']=m; (S.get('R')==(110,-340) and m>0) and S.update(R=(125+22*math.sin(t*5),-395+22*math.sin(t*6.7)))
        if ch>.5: S['m']=.3+.3*math.sin(t*24)
        if stir>.5: S['R']=(190+34*math.cos(t*7),-480+14*math.sin(t*7))
        if diz: S['look']=(.6*math.cos(t*9),.6*math.sin(t*9)); S['tilt']=S['tilt']+.08*math.sin(t*4)
        if S.get('blink') is not None and S['blink']<.5: S['blink']=0
        yS=Y0+dy
        if spin>.5: c.save(); c.translate(XS+dx,0); c.scale(math.cos(t*22) or .01,1); c.translate(-XS-dx,0)
        seby(c,XS+dx,yS,.98,t,**S)
        hxx,hyy=XS+dx+17,yS-.98*712; ti=S['tilt']; hxx+=.98*112*math.sin(ti); hyy+=.98*112*(1-math.cos(ti))
        if ck>.5: [ell(c,hxx+g*78,hyy+58,34,29,mix(SKIN,(.95,.5,.4),.25),6) for g in(-1,1)]
        if on: getattr(props3,'w_'+on)(c,hxx,hyy,.98,t)
        if on in('phone','phoneb'): hand(c,hxx+122,hyy+36,SKIN,.2)
        if spin>.5: c.restore()
        ME=s['M']; dx,dy=ME.pop('dx'),ME.pop('dy'); ME.pop('sweat2',0); tk=='M' and ME.update(m=m)
        if tk=='M' and ME.get('R')==(130,-335) and m>0: ME['R']=(135+18*math.sin(t*5),-385+20*math.sin(t*6.3))
        miriam(c,XM+dx,Y0+dy,.98,t,**ME)
        if nod:
            e_=s['E']; dx,dy=e_.pop('dx'),e_.pop('dy'); e_['chew']=e_.get('chew',0)>.5; e_['tear']=e_.get('tear',0)>.5; tk=='E' and e_.update(m=m)
            if dy<700: miriam(c,XD-35+dx,Y0+dy,.95,t,**e_)
        else:
            d=s['D']; dx,dy=d.pop('dx'),d.pop('dy'); on=d.pop('on',None); p=d.get('paw')
            stella(c,XD+dx,1520+dy,1.02,t,wag=.4,**d)
            if on: getattr(props3,'w_'+on)(c,XD+dx,1520+dy-1.02*416,1.02,t)
        if x.get('zz'): [text(c,'Z',hxx+110+((t*.5+g/3)%1)*90,hyy-110-((t*.5+g/3)%1)*170,46+50*((t*.5+g/3)%1),ow=12,a=1-(t*.5+g/3)%1,font='Lilita One') for g in range(3)]
        counter(c)
        for k,(v,age) in I.items():
            u=max(.02,back(age/.3)) if age<.3 else 1
            c.save(); c.translate(v[1],v[2]); c.scale(u,u); v[0].startswith('_') or getattr(props3,v[0])(c,0,0,t,**v[3]); c.restore()
        if stir>.5: c.save(); c.translate(XS+.98*S['R'][0],Y0+.98*S['R'][1]); limb(c,[(0,-20),(14,96)],13,hx('#b98552'),9); ell(c,18,116,25,18,hx('#c99a62'),6); hand(c,0,0,SKIN,.2); c.restore()
        C_=[(g,h,r[0]+w) for r in BT[n] for (g,h,w) in r[3].get('chip',[])]; C_=[q for q in C_ if t>=q[2]][-5:]; C_ and tk!='D' and not x.get('big') and chip(c,t,C_)
        if x.get('big'): B_=x['big']; big(c,B_[0],B_[1],B_[2],B_[3],seg(q,.05,.25)*(1 if q<dur-.05 else 0),(1,1,1) if 'dopo' in B_[0] else hx('#ffde59'))
        if tk=='D': bubble(c,620,470,wrap2(x['x']),seg(q,.1,.32),(XD-20,820),74)
    return f
def ttl2(c,t,D,T):
    a,b_,k1,k2=E['title']; burst(c,t,k1,k2); u=back(seg(t,.35,.75)); u=max(u,0)
    seby(c,250,2240-520*u,.98,t,look=(.6,-.3),mood=.9,wide=1.1); miriam(c,560,2250-520*u,.98,t,look=(0,-.4),mood=.9,apron=True); stella(c,875,2250-520*u,1.05,t,look=(-.7,-.3),wag=1,tongue=1,mouth_=.3) if EP_ not in('mamma','pastieri') else miriam(c,880,2250-520*u,.98,t,look=(-.7,0),granny=True,mood=.2)
    if EP_=='pastieri': pass
    for i,(s_,y) in enumerate(((a,400),(b_,590)) if b_ else ((a,490),)):
        sz=min(220,int(1500/max(4,len(s_)))+10); sz=min(sz,int(960/(len(s_)*.56))); k=back(seg(t,.05+i*.18,.32+i*.18))
        if k>.01: c.save(); c.translate(540,y); c.rotate(-.05); c.scale(k,k); text(c,s_,8,10,sz,INK,ow=30,font='Lilita One'); text(c,s_,0,0,sz,(1,1,1) if i==0 else hx('#fff3b0'),ow=26,ink=hx('#7c2230'),font='Lilita One'); c.restore()
series.EPN=EP_; series.NM[EP_]=E['name']
film.FN=dict(o=shot('o'),k=shot('k'),f=shot('f'),ttl=ttl2,z=series.z)
OUTN='/home/claude/corto/serie/%02d_%s'%(E['i'],EP_)
if MODE=='sheet':
    from PIL import Image
    ims=[]
    for n in('o','k','f'):
        s=[x for x in TL if x[0]==n][0][1]
        for (a,z_,k,x) in BT[n]: film.still(s+min(a+(z_-a)*.62,a+1.6),f'/tmp/{EP_}.png'); ims.append(Image.open(f'/tmp/{EP_}.png').convert('RGB').resize((270,480)))
    for w in('ttl','z'): s=[x for x in TL if x[0]==w][0]; film.still(s[1]+s[2]*.9,f'/tmp/{EP_}.png'); ims.append(Image.open(f'/tmp/{EP_}.png').convert('RGB').resize((270,480)))
    g=Image.new('RGB',(270*8,480*((len(ims)+7)//8))); [g.paste(im,((i%8)*270,(i//8)*480)) for i,im in enumerate(ims)]; g.save(f'/home/claude/corto/st/ep_{EP_}.jpg',quality=80); print(EP_,round(TOTAL,1))
elif MODE=='render':
    _p=subprocess.Popen
    def P2(a,**k): a=list(a); a[a.index('-crf')+1]='21'; return _p(a,**k)
    subprocess.Popen=P2; film.render(0,round(TOTAL*FPS),OUTN+'_v.mp4'); print(EP_,'ok')
elif MODE=='audio':
    SHOTS=E['shots']
    src=open('/home/claude/corto/audio.py').read(); src=src[src.index('N=int('):]; i=src.index("play(SNK,0,"); j=src.index("# sfx"); k=src.index("F(scratch(),A('s1'"); l=src.index("for n,s,D,T in TL:\n    for k,(a,b)")
    from scipy.signal import butter,sosfilt,lfilter
    exec(src[:i]); exec(src[j:k]); s2=open('/home/claude/corto/audio2.py').read(); exec(s2[s2.index('def bubs'):s2.index('def sting')])
    SFX=dict(boing=lambda:boing(),pop=lambda:pop(),thud=lambda:thud(),bark=lambda:bark(1.1),whoosh=lambda:whoosh(),munch=lambda:munch(),tick=lambda:tick(),ding=lambda:ding(),harp=lambda:harp(),snore=lambda:snore(),squeak=lambda:squeak(),splash=lambda:splash(),scratch=lambda:scratch(),whine=lambda:whine(.8),up=lambda:sw(300,1500,.9)*np.sin(np.pi*tt(.9)/.9),down=lambda:sw(1500,250,.7)*np.sin(np.pi*tt(.7)/.7)**.5,ring=lambda:np.sin(2*np.pi*np.where((tt(.5)*24).astype(int)%2==0,1250,1580)*tt(.5))*.5)
    TH=dict(TAR=(TAR,'pl',.85),SNK=(SNK,'pl',.8),LUL=(LUL,'soft',1.1))
    for sh in SHOTS:
        n=sh[0]; st=S(n); mu=sh[2]; m0=st; L=BT[n]
        for (a,z_,key,x) in L:
            if 'mus' in x and x['mus']!=mu:
                if mu and st+a>m0+.3: play(TH[mu][0],m0,st+a,TH[mu][2],TH[mu][1])
                mu=x['mus']; m0=st+a
            elif x.get('mus','')=='' and mu is None and x['w']!='-': mu='LUL' if sh[1]=='kbn' else 'TAR'; m0=st+a+.4
            for (s_,o,g) in x.get('fx',[]): F(SFX[s_](),st+a+o,g*.9)
            if x['w']=='D': F(pop(),st+a+.1,.45,.4)
            for (_,_,o) in x.get('chip',[]): F(pop(),st+a+o,.3,-.4)
        if mu and st+[q for q in TL if q[0]==n][0][2]>m0+.3: play(TH[mu][0],m0,st+[q for q in TL if q[0]==n][0][2],TH[mu][2],TH[mu][1])
    play(TAR,S('ttl'),S('ttl')+2.0,1.05); F(whoosh(),S('ttl')-.12,.8); F(thud(),S('ttl')+.15,.7); F(thud(),S('ttl')+.33,.7); F(bark(),S('ttl')+1.1,.45)
    play(TAR,S('z'),TOTAL,1.05); F(whoosh(),S('z')-.1,.8); F(harp(),S('z')+.3,.4); F(pop(),A('z','hold'),.5); F(bark(),A('z','hold',.7),.45); F(bark(1.08),A('z','hold',1.),.45)
    exec(src[l:].replace("'mix.wav'","OUTN+'.wav'"))
