"""episodi lunghi 1920x1080:  python3 lungo.py EPISODIO sheet [ids] | render i n | audio | info"""
import sys,importlib; EPM=sys.argv[1]; MODE=sys.argv[2]; ARG=sys.argv[3:]
sys.argv=['x','salmone','none']
import film; import series; from series import *; import props3, rig; from props3 import *; 
sys.path.insert(0,'/home/claude/corto/voice'); EM=importlib.import_module('lep_'+EPM); SC,V,END,OPT,META=EM.SC,EM.V,EM.END,EM.OPT,EM.META
ALLC='SMDEZTBCGHJUNRKIYAXPQWVL'
VD=f'/home/claude/corto/voice/LE_{EPM}/'; PW,PH=1920,1080
COLR=dict(S=(.72,.93,1),M=(1,.93,.72),E=(.9,.82,1),Z=(.8,1,.82),T=(1,.86,.7)); COLR['*']=(1,1,1); COLR.update(L=(1,.9,.7),P=(1,.95,.8),Q=(.75,1,.9),W=(1,.85,.8),V=(.72,.93,1)); COLR.update(B=(.85,.75,1),C=(1,.8,.9),G=(1,.82,.75),H=(.75,.9,1),J=(.8,.95,.9),U=(.95,.95,.8),N=(.75,1,.95),R=(.6,1,1),K=(1,.95,.75),I=(.75,.9,1),Y=(1,.85,.6),A=(1,.9,.95),X=(.85,.8,1))
rd=lambda k:sf.read(VD+k+'.wav',dtype='float32')[0]
AU={}
for n,_,_,_,L in SC:
    for j,x in enumerate(L):
        if x['w'] in V: AU[f'{n}{j}']=rd(f'{n}{j}')
        if x['w']=='*': g=[rd(f'{n}{j}'+q) for q in x.get('who','MSEZT')]; m=max(map(len,g)); AU[f'{n}{j}']=sum(np.pad(a,(0,m-len(a))) for a in g)/2.6
AU['zz']=rd('zz')
film.AU=AU; film.ENV=ENV={k:env(a) for k,a in AU.items()}
TL=[];BT={};t0=0
for n,bgk,pos,mus_,L in SC:
    if n=='ttl': D,T=3.2,{}
    elif n=='z': d=len(AU['zz'])/SR; D,T=.5+d+4.2,{'zz':(.5,.5+d)}
    else:
        t=.35 if n!='a' else .7; T={}; B=[]
        for j,x in enumerate(L):
            k=f'{n}{j}'; d=len(AU[k])/SR+.24 if k in AU else (x['x'] if x['w']=='-' else 1.0+len(x['x'])*.045)
            if x.get('fw') and x['w']=='*': d+=1.1
            if k in AU: T[k]=(t,t+len(AU[k])/SR)
            B.append((t if j else 0,t+d,k,x)); t+=d
        D=t+.25; BT[n]=B
    D=round(D*FPS)/FPS; TL.append((n,t0,D,T)); t0+=D
film.TL=TL; TOTAL=t0
BASE=dict(S=dict(apron=False,face=.35,L=(-130,-335),R=(110,-340),wide=1.,mood=.6,brows=(0,0),lid=0,tilt=0,dx=0),M=dict(apron=True,face=0,L=(-130,-335),R=(130,-335),wide=1.,mood=.6,brows=(0,0),lid=0,tilt=0,dx=0),
 D=dict(wide=1.,brows=0,lid=0,tilt=0,ear=0,tongue=0,mouth_=0,dx=0),E=dict(granny=True,face=0,L=(-130,-335),R=(130,-335),wide=1.,mood=.1,brows=(0,.1),lid=.12,tilt=0,dx=0),
 Z=dict(face=-.15,L=(-130,-335),R=(130,-335),wide=1.,mood=.7,brows=(.2,0),lid=0,tilt=0,dx=0),T=dict(apron=False,face=-.3,L=(-130,-335),R=(110,-340),wide=1.,mood=.6,brows=(0,0),lid=0,tilt=0,dx=0))
from cast_l import *
PAL=dict(Z=dict(H='#c2703c',H2='#e09a62',CA='#3f8f6a',SK='#7a3b5a'),T=dict(T='#c9572f'))
PAL.update(PAL_L); BASE.update(BASE_L)
ST={}; XPOS={}
for n,bgk,pos,_,L in SC:
    if n not in BT: continue
    p=dict(pos or dict(M=0,S=1)); 'D' in p and p.setdefault('Y',p['D']); XPOS[n]=p; cur_={k:dict(BASE[k]) for k in ALLC}; it={}; ST[n]=[]
    if OPT.get(n,{}).get('noap'): cur_['M']['apron']=False
    for q_,v_ in OPT.get(n,{}).get('st',{}).items(): cur_[q_].update(v_)
    for (a,z_,k,x) in BT[n]:
        w=x['w']
        for q in ALLC:
            u=dict(x.get(q) or {})
            if q=='D' and isinstance(u.get('brows'),tuple): u['brows']=u['brows'][0]
            if q=='D': u.pop('mood',None)
            cur_[q].update(u); lk=x.get('look',{}).get(q)
            if lk is None:
                if w in p and q in p and w!=q: lk=(.85 if p[w]>p[q] else -.85,.02)
                elif w==q: lk=(-.35 if p.get(q,540)>600 else .35,0) if abs(p.get(q,540)-540)>140 else (0,0)
                else: lk=(0,.1)
            cur_[q]['look']=lk
        it=dict(it); it.update(x.get('it') or {}); it={q:v for q,v in it.items() if v}
        ST[n].append(({q:dict(v) for q,v in cur_.items()},it))
def tw(a,b,u):
    if isinstance(b,(bool,str)) or b is None or a is None or isinstance(a,(str,bool)): return b
    if isinstance(b,tuple): return tuple(p+(q-p)*u for p,q in zip(a,b))
    return a+(b-a)*u
def cur(n,t):
    L=BT[n]; i=max(j for j,q in enumerate(L) if t>=q[0]-1e-6); s,it=ST[n][i]; q=t-L[i][0]
    if i==0: return i,q,{w:dict(v) for w,v in s.items()},{k:(v,q) for k,v in it.items()}
    p,pi=ST[n][i-1]; u=ease(q/.28); o={w:{k:tw(p[w].get(k,v),v,u) for k,v in s[w].items()} for w in s}
    return i,q,o,{k:(v,99 if k in pi and pi[k][0]==v[0] else q) for k,v in it.items()}
# ---- camera, automatica: primo piano sulle battute brevi
WIDE=(540,985,1.3); bgk_=lambda n:[q[1] for q in SC if q[0]==n][0]
for n,B in BT.items():
    if OPT.get(n,{}).get('nocam') or bgk_(n)=='board': continue
    pz=False
    for i,(a,z_,k,x) in enumerate(B):
        if 'z' in x: pz=True; continue
        w=x['w']; p=XPOS[n]
        if w=='D': x['z']=(p['D']-150,1000,1.72) if p['D']<1100 else WIDE; pz=True
        elif w in p and w!='Y' and i>0 and not pz and not x.get('chip') and not x.get('it') and not x.get('big') and not x.get('nz') and len(x['x'])<46: x['z']=(p[w]+(ST[n][i][0][w]['dx'])+(60 if p[w]<540 else -60),968,1.62); pz=True
        else: pz=False
def cm(c,z,sh=0,t=0): c.translate(960+sh*math.sin(t*61),540+sh*math.cos(t*53)); c.scale(z[2],z[2]); c.translate(-z[0],-z[1])
# ---- sfondi larghi
SURF={}
def wide(c,name,fn,x0=-240,y0=440,w=1560,h=1000,z=1.5):
    if name not in SURF:
        s=C.ImageSurface(C.FORMAT_RGB24,int(w*z),int(h*z)); k=C.Context(s); k.scale(z,z); k.translate(-x0,-y0); fn(k); SURF[name]=s
    c.save(); c.translate(x0,y0); c.scale(1/z,1/z); c.set_source_surface(SURF[name],0,0); c.get_source().set_filter(C.FILTER_BILINEAR); c.paint(); c.restore()
def kitw(k):
    k.save(); k.translate(540,800); k.scale(1.46,1.46); k.translate(-540,-640); kitchen(k); k.restore(); k.set_source_rgba(1,.93,.78,.2); k.paint()
def lights(k,y,seed=1):
    k.set_source_rgb(*hx('#3a4a3a')); k.set_line_width(6)
    for i in range(8): x=-240+i*220; k.move_to(x,y); k.curve_to(x+60,y+70,x+160,y+70,x+220,y); k.stroke()
WIN=(300,470,480,470)
def dinw(k):
    k.set_source_rgb(*hx('#8f3b46')); k.paint(); k.set_source_rgb(*hx('#9a434e'))
    for i in range(-240,1400,120): k.rectangle(i,300,60,800); k.fill()
    k.rectangle(-300,1030,1800,400); fs(k,hx('#f0e2c6'),6); 
    for i in range(-260,1400,180): rr(k,i,1060,150,160,10); fs(k,hx('#f8eed8'),4,hx('#c9b48d'))
    x,y,w,h=WIN; rr(k,x-26,y-26,w+52,h+52,14); fs(k,hx('#fffaf0'),6,hx('#8a7558'))
    for (a,b,col) in((-120,640,'#5f9bb8'),(-120,850,'#d8a03a'),(980,620,'#6fae5a')): rr(k,a,b,190,150,8); fs(k,hx('#c79a4a'),6); rr(k,a+16,b+16,158,118,4); fs(k,hx(col),4)
    for a,b in((-25,800),(-25,1010)): k.save(); k.rectangle(-104,656 if b==800 else 866,158,118); k.clip(); (stella(k,a,b+110,.42,0,look=(0,0),tongue=1,mouth_=.3) if b==800 else miriam(k,a,b+140,.34,1,face=0,mood=1)); k.restore()
    text(k,'2027',1075,712,58,(1,1,1),ow=10,font='Lilita One')
def firework(c,x,y,q,col,r=120):
    if q<=0 or q>1.5: return
    u=1-(1-min(1,q/.9))**3; a=max(0,1-q/1.5)
    for i in range(14):
        g=i*2*math.pi/14; c.move_to(x+r*u*.45*math.cos(g),y+r*u*.45*math.sin(g)+30*q*q); c.line_to(x+r*u*math.cos(g),y+r*u*math.sin(g)+40*q*q); c.set_source_rgba(*col,a); c.set_line_width(9); c.stroke()
    ell(c,x,y,16*(1-u)+.1,16*(1-u)+.1,(1,1,1),0,a=a)
FW=[((1,.85,.35)),((1,.5,.45)),((.5,.9,1)),((.7,1,.55)),((1,.6,.95))]
def window(c,t,fw):
    x,y,w,h=WIN; c.save(); rr(c,x,y,w,h,6); c.clip(); g=C.LinearGradient(0,y,0,y+h); g.add_color_stop_rgb(0,.07,.09,.26); g.add_color_stop_rgb(1,.2,.24,.46); c.set_source(g); c.paint()
    r=random.Random(4); [ell(c,r.uniform(x,x+w),r.uniform(y,y+h*.7),2.6,2.6,(1,1,.9),0,a=.8) for _ in range(26)]
    if fw is not None:
        for i in range(130):
            q=fw-i*.42; 
            if 0<q<1.5: rr_=random.Random(i); firework(c,x+rr_.uniform(60,w-60),y+rr_.uniform(60,220),q,FW[i%5],rr_.uniform(80,130))
    for i in range(9): a=x+i*60; hh=60+30*((i*7)%4); c.rectangle(a,y+h-hh,58,hh); c.set_source_rgb(*hx('#1b2140')); c.fill(); [(c.rectangle(a+10+q*18,y+h-hh+14,9,12),c.set_source_rgb(1,.85,.45),c.fill()) for q in range(2) if (i+q)%3]
    c.restore(); c.set_source_rgb(*hx('#fffaf0')); c.rectangle(x+w/2-9,y,18,h); c.rectangle(x,y+210,w,14); c.fill()
def bulbs(c,t,y):
    for i in range(8):
        for j,u in enumerate((.15,.38,.62,.85)):
            x=-240+(i+u)*220; yy=y+210*u*(1-u)+8; col=FW[(i*4+j)%5]; on_=.55+.45*math.sin(t*3+i*2+j*1.7); ell(c,x,yy,22,22,col,0,a=.22*on_); ell(c,x,yy,9,12,mix(hx('#6a5030'),col,.35+.65*on_),3)
# ---- oggetti nuovi
def nope(c,x,y,r=70):
    c.arc(x,y,r,0,7); c.set_source_rgba(1,1,1,.55); c.fill_preserve(); c.set_source_rgb(*hx('#d42f2f')); c.set_line_width(17); c.stroke(); c.move_to(x-r*.68,y-r*.68); c.line_to(x+r*.68,y+r*.68); c.stroke()
def lasag(c,x,y,t,big=0):
    k=1.45 if big else 1; c.save(); c.translate(x,y); c.scale(k,k); y=x=0
    ell(c,0,-4,170,16,(0,0,0),0,a=.15); c.move_to(-150,-74); c.line_to(150,-74); c.line_to(136,0); c.line_to(-136,0); c.close_path(); fs(c,hx('#4f8a92'),7)
    for k_ in(-1,1): rr(c,k_*158-20,-72,40,18,8); fs(c,hx('#4f8a92'),6)
    rr(c,-138,-112,276,46,14); fs(c,hx('#e8a94a'),7); r=random.Random(2)
    for i in range(16): ell(c,r.uniform(-120,120),r.uniform(-104,-80),r.uniform(8,17),6,hx(('#c4502c','#fff0c0','#b8742a')[i%3]),0)
    c.restore()
    if big: [ell(c,-90+i*60+16*math.sin(t*2+i),-190-90*((t*.5+i/4)%1),20,30,(1,1,1),0,a=.4*(1-(t*.5+i/4)%1)) for i in range(4)]
def cotec(c,x,y,t):
    dish(c,x,y,170); c.save(); c.translate(x-30,y-44); c.rotate(-.06); rr(c,-100,-34,190,68,34); fs(c,hx('#b8523f'),7); ell(c,-20,-16,60,8,(1,1,1),0,a=.3); c.restore()
    for i in range(3): ell(c,x+80+i*26,y-26-i*3,22,30,hx('#c96a55'),6); ell(c,x+80+i*26,y-26-i*3,12,18,hx('#e09a86'),0)
def crumbs(c,x,y,t,no=0,gf=0):
    rr(c,x-70,y-170,140,170,12); fs(c,hx('#7fb069' if gf else '#e0b050'),7); rr(c,x-56,y-128,112,88,10); fs(c,(1,.98,.92),5); text(c,'PAN',x,y-94,30,INK,ow=0); text(c,'GRATTATO',x,y-70,20,INK,ow=0)
    if gf: rr(c,x-64,y-56,128,30,8); fs(c,hx('#3f7a3a'),4); text(c,'SENZA GLUTINE',x,y-35,16,(1,1,1),ow=0)
    else: [ell(c,x+q,y-3,6,4,hx('#c98a3e'),0) for q in(-98,-86,84,96,108)]
    if no: nope(c,x,y-88,84)
def cheese(c,x,y,t,no=0):
    dish(c,x,y,140); c.move_to(x-96,y-20); c.line_to(x+90,y-20); c.line_to(x+90,y-84); c.line_to(x-96,y-46); c.close_path(); fs(c,hx('#f2d06a'),7); c.move_to(x-96,y-46); c.line_to(x+90,y-84); c.line_to(x+40,y-112); c.close_path(); fs(c,hx('#f8e29a'),7); c.rectangle(x+76,y-84,14,64); c.set_source_rgb(*hx('#b88a3a')); c.fill()
    if no: nope(c,x,y-66,80)
def lent(c,x,y,t):
    soup(c,x,y,t,'#8a5a32'); r=random.Random(7)
    for i in range(44):
        g=r.uniform(0,6.28); q=r.uniform(0,1)**.5; ell(c,x+128*q*math.cos(g),y-62+27*q*math.sin(g),9,6,hx(('#6a4022','#a87040','#7d5030')[i%3]),2)
    for a,b_ in((-50,-70),(40,-58),(70,-70)): rr(c,x+a,y+b_,18,11,3); fs(c,hx('#f08a3a'),2)
def choc(c,x,y,t):
    dish(c,x,y,215); ell(c,x,y-26,196,52,hx('#c98a3e'),7); ell(c,x,y-38,190,46,hx('#e8b765'),6); ell(c,x,y-40,160,36,hx('#5a3018'),4); c.save(); ell(c,x,y-40,160,36); c.clip()
    for k in(-1,1):
        for i in range(-5,6):
            for w,col in((20,INK),(12,hx('#e0a550'))): c.move_to(x+i*62-60*k,y-90); c.line_to(x+i*62+60*k,y+10); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    c.restore()
def empty(c,x,y,t): dish(c,x,y,170); [ell(c,x+a,y-6+b_,5,3,hx('#c98a3e'),0) for a,b_ in((-40,4),(10,-4),(50,5),(-10,8))]
def kibble(c,x,y,t):
    c.move_to(x-110,y-60); c.line_to(x+110,y-60); c.line_to(x+134,y); c.line_to(x-134,y); c.close_path(); fs(c,hx('#d9523c'),7); ell(c,x,y-60,110,26,hx('#b8412e'),6); r=random.Random(3); [ell(c,x+r.uniform(-84,84),y-66+r.uniform(-14,10),13,10,hx('#9a6a3a'),4) for _ in range(26)]; text(c,'STELLA',x,y-14,34,(1,1,1),ow=0)
def jarl(c,x,y,t):
    rr(c,x-62,y-140,124,140,18); fs(c,hx('#8a5a32'),7); ell(c,x-34,y-80,10,40,(1,1,1),0,a=.35); rr(c,x-68,y-168,136,34,10); fs(c,hx('#d9523c'),6); rr(c,x-52,y-96,104,58,6); fs(c,(1,1,1),4); text(c,'SEBY',x,y-70,27,INK,ow=0); text(c,'domani',x,y-48,20,INK,ow=0)
PR=dict(lasag=lasag,cotec=cotec,crumbs=crumbs,cheese=cheese,lent=lent,choc=choc,empty=empty,kibble=kibble,jarl=jarl)
def counterw(c):
    c.rectangle(-500,1206,2300,74); fs(c,hx('#f6ecd6'),7); cloth(c,-500,1284,2300,760); c.set_source_rgba(0,0,0,.14); c.rectangle(-500,1284,2300,22); c.fill(); c.set_source_rgb(1,.95,.88)
    for i in range(-500,1800,60): c.arc(i+30,1284,30,0,math.pi); c.fill()
    c.set_source_rgb(*hx('#e2d2b0')); c.rectangle(-500,1264,2300,12); c.fill()
def polp(c,x,y,t,n=13):
    dish(c,x,y,190); L=[(-110,-16),(-56,-10),(0,-8),(56,-10),(110,-16),(-84,-48),(-28,-44),(28,-44),(84,-48),(-54,-80),(2,-78),(56,-80),(2,-112)]
    for i,(a,b_) in enumerate(L[:n]):
        ell(c,x+a,y+b_,34,30,hx('#b5682a'),6); ell(c,x+a-9,y+b_-10,12,7,hx('#dc9650'),0); r=random.Random(i); [ell(c,x+a+r.uniform(-20,20),y+b_+r.uniform(-12,18),3,2.5,hx('#7d4316'),0) for _ in range(6)]
    for a,b_ in((-20,-128),(24,-126)) if n>12 else (): ell(c,x+a,y+b_,16,7,hx('#5f9448'),4,.5 if a>0 else -.5)
PR['polp']=polp
def item(c,v,t,u):
    kw=dict(v[3]); kw.pop('bk',0); s=kw.pop('s',1); e=kw.pop('e',0)
    c.save(); c.translate(v[1],v[2]); c.scale(u*s,u*s); (PR.get(v[0]) or getattr(props3,v[0]))(c,0,0,t,**kw); c.restore()
def curls(c,x,y,s):
    r=random.Random(8)
    for ink in(1,0):
        for i in range(13):
            g=math.pi*(1.02+i*.96/12); q=124+6*(i%2); ell(c,x+s*q*math.cos(g)*.98,y+s*(-26+q*.98*math.sin(g)),s*(36+ (6 if ink else 0)),s*(34+(6 if ink else 0)),INK if ink else hx('#33261f'),0)
        for i in range(7): ell(c,x+s*(-84+i*28),y+s*(-128+abs(i-3)*7),s*(34+(6 if ink else 0)),s*(28+(6 if ink else 0)),INK if ink else hx('#33261f'),0)
        
import inspect
_ks,_km=[set(inspect.signature(g).parameters) for g in(rig.seby,rig.miriam)]
KS=lambda d:{k:v for k,v in d.items() if k in _ks}; KM=lambda d:{k:v for k,v in d.items() if k in _km}
def person(c,w,x,y,s,t,d,m,talk):
    if w=='X': return refuso(c,x+d.get('dx',0),y+d.get('dy',0),s,t,d,m)
    if w=='R': return robot(c,x+d.get('dx',0),y+d.get('dy',0),s,t,d,m)
    d=dict(d); dx=d.pop('dx'); on=d.pop('on',None); ch=d.pop('chew',0); ck=d.pop('cheek',0); stir=d.pop('stir',0); spoon=d.pop('spoon',0); sweat=d.pop('sweat',0); tear=d.pop('tear',0); rig.PAL_.clear(); rig.PAL_.update(PAL.get(w,{})); x+=dx; y+=d.pop('dy',0); s*=SCL.get(w,1)
    if talk:
        d['m']=m
        if m>0 and d.get('R') in((110,-340),(130,-335)): d['R']=(135+20*math.sin(t*5),-390+20*math.sin(t*6.5))
    if w in 'STJUNKIPQWV':
        if ch>.5: d['m']=.3+.3*math.sin(t*24)
        if stir>.5: d['R']=(262+44*math.cos(t*7),-545+10*math.sin(t*7))
        d['sweat']=sweat>.5; seby(c,x,y,s,t,**KS(d)); hx_,hy=x+s*17*(1 if d['face']>=0 else -.6),y-s*712; f=d['face']*34*s
        if ck>.5: [ell(c,hx_+g*78*s,hy+58*s,34*s,29*s,mix(SKIN,(.95,.5,.4),.25),6) for g in(-1,1)]
        if w=='T':
            curls(c,x,hy,s)
            for g in(-1,1): c.move_to(x+f*1.15,hy+50*s); c.curve_to(x+f*1.15+g*26*s,hy+36*s,x+f*1.15+g*52*s,hy+50*s,x+f*1.15+g*70*s,hy+66*s); c.curve_to(x+f*1.15+g*46*s,hy+74*s,x+f*1.15+g*16*s,hy+70*s,x+f*1.15,hy+58*s); c.close_path(); fs(c,hx('#33261f'),4)
        if w in DEC: DEC[w](c,x,y,s,t,d,hx_,hy,f)
        if on: (WEAR.get(on) or getattr(props3,'w_'+on))(c,hx_-17*s if on=='bow' else hx_,hy,s,t)
        if 0:
            c.save(); c.translate(x+s*d['R'][0],y+s*d['R'][1]); limb(c,[(0,-20),(14,96)],13,hx('#b98552'),9); ell(c,18,116,25,18,hx('#c99a62'),6)
            if spoon>.5: [ell(c,18+q*9,112+abs(q)*4,5,4,hx('#f0c060'),0) for q in(-2,-1,0,1,2)]
            hand(c,0,0,SKIN,.2); c.restore()
    else:
        if ch>.5 : d['chew']=1
        if tear>.5 and w=='E': d['tear']=1
        if on=='phone': d['R']=(150,-655)
        miriam(c,x,y,s,t,**KM(d)); hy=y-s*698; f=d['face']*32*s
        if on=='phone': rr(c,x+104*s,hy-50*s,46*s,116*s,12); fs(c,hx('#2c2f36'),6); hand(c,x+140*s,hy+36*s,SKIN2,.2)
        if w in DEC: DEC[w](c,x,y,s,t,d,x,hy,f)
        if on and on!='phone': (WEAR.get(on) or getattr(props3,'w_'+on))(c,x,hy,s,t)
        if w=='Z':
            for g in(-1,1): ell(c,x+g*118*s,hy+66*s,11*s,11*s,(1,1,.95),4)
            for i in range(5): q=i*1.257; ell(c,x+78*s+15*s*math.cos(q),hy-128*s+15*s*math.sin(q),12*s,12*s,hx('#f7e08a'),3)
            ell(c,x+78*s,hy-128*s,9*s,9*s,hx('#e08b3c'),3)
        if tear>.5: 
            for g in(-1,1): q=(t*.8+g*.25)%1; ell(c,x+f+g*56*s,hy+(28+q*70)*s,9*s,13*s,(.5,.8,.98),0,a=1-q*.6)
        if sweat>.5: q=(t*1.1)%1; ell(c,x-124*s,hy+(-60+q*80)*s,9*s,14*s,(.45,.75,.95),0,a=1-q)
    rig.PAL_.clear()
def dog(c,x,y,s,t,d):
    d=dict(d); x+=d.pop('dx'); y+=d.pop('dy',0); on=d.pop('on',None); stella(c,x,y,s,t,wag=.4,**d)
    if on: (WEAR.get(on) or getattr(props3,'w_'+on))(c,x,y-s*416,s*.95,t)
def chips2(c,t,B,i):
    L=[]
    if B[i][3].get('nochip'): return
    for j in range(i+1):
        if B[j][3].get('nc'): L=[]
        L+=[(q,n,B[j][0]+w) for q,n,w in B[j][3].get('chip',[])]
    for k,(q,n,a) in enumerate(L):
        u=back(seg(t,a,a+.3))
        if u<=0: continue
        c.select_font_face('Fredoka Light'); c.set_font_size(46); w=c.text_extents(q)[4]; w2=c.text_extents(n)[4]; W_=w+w2+110
        c.save(); c.translate(1870-W_+1100*(1-u),64+k*98); rr(c,0,0,W_,82,41); fs(c,(1,.98,.92),6); text(c,q,36,57,46,hx('#c8372d'),ow=0,align=0); text(c,n,w+74,57,46,INK,ow=0,align=0); c.restore()
def think(c,x,y,s,u,tail):
    if u<=0: return
    ws=s.split(); k=1 if len(s)<=19 else 2 if len(s)<=48 else 3; L=[s]
    if k==2: n=min(range(1,len(ws)),key=lambda q:abs(len(' '.join(ws[:q]))-len(' '.join(ws[q:])))); L=[' '.join(ws[:n]),' '.join(ws[n:])]
    if k==3: P=[(a,b_) for a in range(1,len(ws)-1) for b_ in range(a+1,len(ws))]; a,b_=min(P,key=lambda q:max(len(' '.join(ws[:q[0]])),len(' '.join(ws[q[0]:q[1]])),len(' '.join(ws[q[1]:])))); L=[' '.join(ws[:a]),' '.join(ws[a:b_]),' '.join(ws[b_:])]
    c.select_font_face('Fredoka Light'); c.set_font_size(62); w=max(c.text_extents(l)[4] for l in L)/2+110
    series._bub(c,min(x,1905-w),y+(26 if k==3 else 0),L,u,tail,68 if k<3 else 60)
def splitcap(s):
    P=[];out=[]
    for p in re.findall(r'[^.?!]+[.?!]+|[^.?!]+$',s):
        if p.strip(): P+= [p] if len(p)<=64 else re.findall(r'[^:,]+[:,]?',p)
    for p in P:
        if out and len(out[-1])+len(p)<=60: out[-1]+=p
        else: out.append(p)
    return [o.strip() for o in out]
def cap(c,t,k,s,w,T):
    a,b_=T[k]; 
    if not a<=t<b_+.15: return
    cs=splitcap(s); tot=sum(len(x)+4 for x in cs); u=a
    for i,x in enumerate(cs):
        e=u+(b_-a)*(len(x)+4)/tot
        if t<e or i==len(cs)-1:
            L=[x]; c.select_font_face('Fredoka Light'); c.set_font_size(62)
            if c.text_extents(x)[4]>1560: ws=x.split(); n=min(range(1,len(ws)),key=lambda q:max(len(' '.join(ws[:q])),len(' '.join(ws[q:])))); L=[' '.join(ws[:n]),' '.join(ws[n:])]
            for j,l in enumerate(L): text(c,l,960,1032-(len(L)-1-j)*70,62,COLR[w],ow=20)
            return
        u=e
CALL=dict(Z=('ZIA PINA','#5fae86','#54a079'),T=('CUGINO TOTÒ','#e0a03c','#d39331'),E=('LA SUOCERA','#8a6aa8','#7d5d9b'))
def call(c,w,t,q,d,m,talk):
    u=back(q/.35) if q<.35 else 1; c.save(); c.translate(1330,470); c.scale(max(.01,u),max(.01,u)); rr(c,-420,-390,840,800,60); fs(c,INK,8); rr(c,-396,-366,792,752,42); c.save(); c.clip(); nm,k1,k2=CALL[w]
    c.set_source_rgb(*hx(k1)); c.paint(); c.set_source_rgb(*hx(k2))
    for i in range(16): g=i*math.pi/8+t*.12; c.move_to(0,0); c.line_to(900*math.cos(g),900*math.sin(g)); c.line_to(900*math.cos(g+.196),900*math.sin(g+.196)); c.close_path(); c.fill()
    d=dict(d); d['look']=(-.3,.05); person(c,w,0,1035,1.42,t,d,m,talk); c.restore()
    rr(c,-230,318,460,86,43); fs(c,(1,.98,.92),7); text(c,nm,0,378,50,INK,ow=0,font='Lilita One'); c.restore()
FOOD=['Lasagne','Cotechino','Panettone','Tartine al salmone','Acqua']; COLS=[('SEBY','né carne né pesce'),('ZIA PINA','niente glutine'),('TOTÒ','niente lattosio')]
def board(c,t,B,i,q,s,T):
    x=B[i][3]; wide(c,'kit',kitw) if 0 else None
    c.save(); cm(c,(540,985,1.3)); wide(c,'kit',kitw); c.restore(); c.set_source_rgba(.2,.1,.05,.35); c.paint()
    for w,xx in(('M',1425),('S',1735)):
        k=B[i][2]; tk=x['w']==w; person(c,w,xx,1440,1.12,t,s[w],mo(T,t,k) if tk and k in T else 0,tk)
    c.rectangle(0,985,1920,95); fs(c,hx('#c03a2c'),0)
    rr(c,50,40,1180,900,20); fs(c,hx('#a8743a'),9); rr(c,82,72,1116,836,8); fs(c,hx('#2f5a48'),6); ch=(.96,.96,.9)
    for j,(a,b_) in enumerate(COLS): text(c,a,600+j*215,160,44,(1,.9,.55),ow=0); text(c,b_,600+j*215,204,26,ch,ow=0)
    c.set_source_rgba(*ch,.7); c.set_line_width(5); c.move_to(110,232); c.line_to(1170,232); c.stroke()
    for r_ in range(5):
        a=[(B[j][0]+(.1 if B[j][3]['row']==r_ else 2.2)) for j in range(len(B)) if B[j][3].get('row') is not None and (B[j][3]['row']==r_ or (r_==1 and B[j][3]['row']==2))]
        if r_==1: a=[B[3][0]+.1]
        if r_==2: a=[B[3][0]+2.0]
        if t>=a[0]: 
            f=FOOD[r_]; n=int((t-a[0])*30); text(c,f[:n],120,330+r_*122,46 if len(f)<12 else 37,ch,ow=0,align=0)
    for j in range(i+1):
        for mk in B[j][3].get('mk',[]):
            u=seg(t,B[j][0]+mk[2],B[j][0]+mk[2]+.2)
            if u<=0: continue
            X,Y=600+mk[1]*215,316+mk[0]*122; c.set_line_width(15); c.set_line_cap(1)
            if len(mk)>3: c.set_source_rgb(.55,.95,.55); c.move_to(X-34,Y); c.line_to(X-8,Y+28); c.line_to(X-8+48*u,Y+28-62*u); c.stroke()
            else:
                c.set_source_rgb(1,.45,.4); v=min(1,u*2); c.move_to(X-32,Y-32); c.line_to(X-32+64*v,Y-32+64*v); c.stroke(); v=max(0,u*2-1); v and (c.move_to(X+32,Y-32),c.line_to(X+32-64*v,Y-32+64*v),c.stroke())
def bigt(c,s,x,y,sz,u,col=hx('#ffde59')):
    k=back(u)
    if k>.01: c.save(); c.translate(x,y); c.rotate(-.05); c.scale(k,k); text(c,s,8,sz*.36+10,sz,INK,ow=34,font='Lilita One'); text(c,s,0,sz*.36,sz,col,ow=30,font='Lilita One'); c.restore()
def scene(n,bgk):
    def f(c,t,D,T):
        i,q,s,I=cur(n,t); B=BT[n]; a,z_,key,x=B[i]; dur=z_-a; p=XPOS[n]; tk=x['w']; m=mo(T,t,key) if key in T else 0
        if bgk=='board': board(c,t,B,i,q,s,T); key in T and cap(c,t,key,x['x'],tk,T); return
        z=WIDE; Z=x.get('z')
        if Z: e=ease(q/.25)*(1-ease((q-dur+.2)/.2)); z=tuple(u+(v-u)*e for u,v in zip(WIDE,Z))
        dr=1+.012*math.sin(t*.35); z=(z[0],z[1],z[2]*dr); hw=960/z[2]; z=(min(max(z[0],-238+hw),1318-hw),z[1],z[2])
        c.save(); x.get('roll') and (c.translate(960,540),c.rotate(x['roll'](q)),c.scale(1.12,1.12),c.translate(-960,-540)); cm(c,z,9*max(0,1-q/.6) if x.get('shake') else 0,t); BG=BGS[bgk]; wide(c,bgk,BG['f']); BG.get('dyn') and BG['dyn'](c,t,x,q)
        fw=None
        if BG.get('din'):
            fb=[y for y in B if y[3].get('fw')]; fw=t-fb[0][0] if fb and t>=fb[0][0] else None; window(c,t,fw); lights(c,578); bulbs(c,t,578)
        sc,yb=BG.get('sc',.98),BG.get('yb',1550)
        for k,(v,age) in I.items():
            if v[3].get('bk'): item(c,v,t,max(.02,back(age/.3)) if age<.3 else 1)
        for w in sorted((w for w in p if w not in 'DY'),key=lambda w:w==tk): person(c,w,p[w],yb,sc,t,s[w],m if tk in(w,'*') else 0,tk in(w,'*'))
        if tk=='Y' and m>0: s['D']['mouth_']=.12+m*.8
        if 'D' in p: dog(c,p['D'],BG.get('yd',1520),BG.get('sd',1.02),t,s['D'])
        BG.get('front',counterw)(c)
        for k,(v,age) in I.items(): v[3].get('bk') or item(c,v,t,max(.02,back(age/.3)) if age<.3 else 1)
        dS=s['S']
        if dS.get('stir',0)>.5 or dS.get('spoon',0)>.5:
            st_=dS.get('stir',0)>.5; R=(262+44*math.cos(t*7),-545+10*math.sin(t*7)) if st_ else dS['R']; c.save(); st_ and (c.rectangle(-300,500,1800,612+8),c.clip()); c.translate(p['S']+dS['dx']+sc*R[0],yb+sc*R[1]); limb(c,[(0,-20),(14,96)] if st_ else [(0,20),(26,-120)],13,hx('#b98552'),9); st_ or (ell(c,30,-140,32,25,hx('#c99a62'),6),[ell(c,30+g*8,-142+abs(g)*5,6,5,hx('#f7d060'),2) for g in(-2,-1,0,1,2)]); hand(c,0,0,SKIN,.2); c.restore()
        c.restore()
        if x.get('ov'):
            j=i
            while j and B[j-1][3].get('ov')==x['ov']: j-=1
            w=x['ov']; call(c,w,t,t-B[j][0],s[w],m if tk==w else 0,tk==w)
        chips2(c,t,B,i)
        if x.get('count') and key in T:
            a_,b_=T[key]; k=int(cl((t-a_)/(b_-a_)*5,0,4.99)); u=((t-a_)/(b_-a_)*5)%1; t>=a_ and bigt(c,str(5-k),900,135,250,cl(u*3))
        if x.get('ink'): x['ink'](c,t,q,dur)
        if x.get('big'): B_=x['big']; bigt(c,B_[0],B_[1],B_[2],B_[3],seg(q,.02,.25)*(1 if q<dur-.05 else 0))
        if tk=='D':
            X=(p['D']-z[0])*z[2]+960; think(c,min(X,1380),200,x['x'],seg(q,.1,.32),(X-10,430)) if p['D']<1100 else think(c,1480,125,x['x'],seg(q,.1,.32),(1740,400))
        if key in T and tk!='D' and not x.get('count') and tk!='*': cap(c,t,key,x['x'],tk,T)
    return f
def burst2(c,t,a,b_):
    c.set_source_rgb(*hx(a)); c.paint(); c.set_source_rgb(*hx(b_))
    for i in range(16): q=i*math.pi/8+t*.15; c.move_to(960,480); c.line_to(960+2400*math.cos(q),480+2400*math.sin(q)); c.line_to(960+2400*math.cos(q+.196),480+2400*math.sin(q+.196)); c.close_path(); c.fill()
def ttl(c,t,D,T):
    m=META; burst2(c,t,*m['cols']); m.get('tbg') and m['tbg'](c,t)
    P_=dict(look=(0,-.4),mood=.9); W_=m['who']; n_=len(W_)
    for j,w in enumerate(W_):
        x=960+(j-(n_-1)/2)*min(400,1700/n_); u=max(0,back(seg(t,.4+j*.1,.8+j*.1)))
        if w=='D': stella(c,x,1640-430*u,1.05,t,look=(0,-.6),wag=1,tongue=1,mouth_=.3); continue
        d=dict(BASE[w]); d.update(P_); person(c,w,x,2010-580*u,1.05,t,d,0,0)
    for i,(s_,y,sz) in enumerate(m['ttl']): k=seg(t,.05+i*.2,.32+i*.2); bigt(c,s_,960,y,sz,k,(1,1,1) if i==0 else hx('#ffde59'))
def zend(c,t,D,T):
    burst2(c,t,'#c8483a','#bd3f32'); u=max(.01,back(seg(t,.1,.5))); c.save(); c.translate(330,430); c.scale(u,u); book(c,0,0,560,-.05+.012*math.sin(t*1.4),glow=.4); c.restore()
    R=META['ric']; y0=300-49*len(R)
    text(c,META['rt'],1200,y0+30,84,hx('#ffe9b0'),ow=22,font='Lilita One',a=ease(seg(t,.3,.6)))
    for i,n_ in enumerate(R):
        k=back(seg(t,.6+i*.35,.9+i*.35))
        if k>0: c.save(); c.translate(720+900*(1-k),y0+90+i*104); rr(c,0,0,1120,86,43); fs(c,(1,.98,.92),6); text(c,n_,44,60,52,INK,ow=0,align=0); l_=META.get('ricl',['nel libro']*9)[i]; text(c,l_,1080,58,38,hx('#3f7a3a' if l_=='nel libro' else '#c8372d'),ow=0,align=1); c.restore()
    w=back(seg(t,.5,.9)); y=1075+500*(1-w)
    person(c,'M',160,y+230,.62,t,dict(BASE['M'],mood=1,look=(.3,-.3),R=(150,-600+14*math.sin(t*4))),mo(T,t,'zz'),bool(mo(T,t,'zz'))); person(c,'S',480,y+230,.62,t,dict(BASE['S'],mood=1,look=(.3,-.3)),0,0); stella(c,320,y+225,.62,t,look=(.3,-.7),wag=1,tongue=1,mouth_=.3)
    k=ease(seg(t,1.8,2.2))
    if k>0: c.save(); c.translate(1280,700+max(0,len(R)-3)*60); c.scale(k,k); rr(c,-520,-64,1040,120,60); fs(c,hx('#ffde59'),8); text(c,'Il libro è su Amazon: link in descrizione',0,18,48,INK,ow=0); c.restore()
    if t>T['zz'][1]+.2: k=ease(seg(t,T['zz'][1]+.2,T['zz'][1]+.6)); text(c,META['next'],1280,890+max(0,len(R)-3)*30,46,(1,1,1),ow=14,a=k)
    text(c,"Animazione e voci create con l'IA",1280,812+max(0,len(R)-3)*60,32,(1,1,1),ow=8,a=.9*ease(seg(t,.6,1)))
    cap(c,t,'zz',END,'M',T)
    if t>D-.6: c.set_source_rgba(0,0,0,ease(seg(t,D-.6,D-.05))); c.paint()
from sfondi import *
BGS.update(kit=dict(f=kitw),din=dict(f=dinw,din=1,sc=.84,yb=1512,yd=1500,sd=.86,mus='VAL')); PR.update(OGG); getattr(EM,'setup',lambda g:0)(globals())
FN={n:scene(n,bgk) for n,bgk,*_ in SC if n in BT}; FN['ttl']=ttl; FN['z']=zend
def frame(c,t_):
    for n,s,D,T in TL:
        if s<=t_<s+D-1e-6: c.save(); FN[n](c,t_-s,D,T); c.restore(); return
def still(t_): s=C.ImageSurface(C.FORMAT_RGB24,PW,PH); frame(C.Context(s),t_+1e-4); return s
O=f'/home/claude/corto/lung/{EPM}/'; os.makedirs(O,exist_ok=True)
if MODE=='info': print(TOTAL,[(n,round(s,1),round(D,1)) for n,s,D,_ in TL])
if MODE=='sheet':
    from PIL import Image
    for n in ARG or [x[0] for x in TL]:
        s,D=[(x[1],x[2]) for x in TL if x[0]==n][0]
        ts=[a+min((z_-a)*.7,(z_-a)-.25) for a,z_,_,_ in BT[n]] if n in BT else [D*.3,D*.55,D*.9]
        ims=[]
        for t in ts: f=still(s+t); ims.append(Image.frombuffer('RGB',(PW,PH),bytes(f.get_data()),'raw','BGRX',f.get_stride(),1).resize((640,360)))
        g=Image.new('RGB',(1920,360*((len(ims)+2)//3))); [g.paste(m,((i%3)*640,(i//3)*360)) for i,m in enumerate(ims)]; g.save(f'{O}s_{n}.jpg',quality=82); print(n,len(ims))
if MODE=='render':
    i,k=int(ARG[0]),int(ARG[1]); N_=round(TOTAL*FPS); A_,B_=N_*i//k,N_*(i+1)//k; out=f'{O}p{i}.mp4'; s=C.ImageSurface(C.FORMAT_RGB24,PW,PH)
    if os.path.exists(out): sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60',O+f'p{i}.tmp.mp4'],stdin=subprocess.PIPE)
    for q in range(A_,B_): frame(C.Context(s),q/FPS+1e-4); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); assert p.wait()==0; os.rename(O+f'p{i}.tmp.mp4',out); print('ok',i)
if MODE=='audio':
    src=open('/home/claude/corto/audio.py').read(); src=src[src.index('N=int('):]; i=src.index("play(SNK,0,"); j=src.index("# sfx"); k=src.index("F(scratch(),A('s1'"); l=src.index("for n,s,D,T in TL:\n    for k,(a,b)")
    from scipy.signal import butter,sosfilt,lfilter
    exec(src[:i]); exec(src[j:k])
    VAL=dict(bpm=360,bar=6,ch=[C_,Am,F_,G_,C_,Am,Dm,G_],mel=[(67,2),(72,1),(76,2),(74,1),(72,2),(69,1),(69,3),(69,2),(72,1),(77,2),(76,1),(74,3),(71,3),(67,2),(72,1),(76,2),(79,1),(81,2),(76,1),(72,3),(74,2),(77,1),(76,2),(74,1),(71,3),(74,3)])
    def fire(): d=1.3; q=tt(d); return thud_()*0 if 0 else np.concatenate([lp(nz(.25),500)*np.exp(-tt(.25)*12)*2.2,bp(nz(d),1500,8000)*(rng.random(int(d*SR))>.985)*np.exp(-q*2.4)*6])
    def low(): return pluck(33,1.8,.9)
    def buzz(): q=tt(.35); return np.sign(np.sin(2*np.pi*130*q))*.4*np.minimum(1,(.35-q)*20)
    SFX=dict(pop=pop,thud=thud,bark=lambda:bark(1.1),whoosh=whoosh,munch=munch,tick=tick,ding=ding,harp=harp,scratch=scratch,whine=lambda:whine(.8),fire=fire,low=low,buzz=buzz,ring=lambda:np.sin(2*np.pi*np.where((tt(.5)*24).astype(int)%2==0,1250,1580)*tt(.5))*.5)
    TH=dict(TAR=(TAR,'pl',.8),SNK=(SNK,'pl',.8),LUL=(LUL,'soft',1.1),VAL=(VAL,'pl',.7))
    for n,bgk,pos,mu,L in SC:
        if n not in BT: continue
        st=S(n); m0=st; en=st+[q for q in TL if q[0]==n][0][2]
        for (a,z_,key,x) in BT[n]:
            if 'mus' in x and x['mus']!=mu:
                if mu and st+a>m0+.3: play(TH[mu][0],m0,st+a,TH[mu][2],TH[mu][1])
                mu=x['mus']; m0=st+a
            elif mu is None and 'mus' not in x and x['w'] not in '-': mu=BGS[bgk].get('mus','TAR'); m0=st+a+.4
            for (s_,o,g) in x.get('fx',[]): F(SFX[s_](),st+a+o,g*.9)
            if x['w']=='D': F(pop(),st+a+.1,.45,.4)
            for (_,_,o) in x.get('chip',[]): F(pop(),st+a+o,.3,.4)
            for mk in x.get('mk',[]): F(buzz() if len(mk)<4 else ding(),st+a+mk[2],.22 if len(mk)<4 else .2)
            if x.get('fw') and x['w']!='*':
                for q in range(int((z_-a)/.9)): F(fire(),st+a+.4+q*.9,.14,.6 if q%2 else -.6)
        if mu and en>m0+.3: play(TH[mu][0],m0,en,TH[mu][2],TH[mu][1])
    a=S('ttl'); play(TH[META.get('tm','TAR')][0],a,a+3.2,1.05); F(whoosh(),a-.12,.8); F(thud(),a+.1,.8); F(thud(),a+.3,.8); F(bark(),a+1.5,.45)
    a=S('z'); play(TAR,a,TOTAL,1.0); F(whoosh(),a-.1,.7); F(harp(),a+.2,.35); [F(pop(),a+.6+q*.35,.4) for q in range(len(META['ric']))]; F(pop(),a+1.8,.5); F(bark(),A('z','zz',.8,True),.45); F(bark(1.08),A('z','zz',1.1,True),.45)
    MIR={f'{n}{j}' for n,_,_,_,L in SC for j,x in enumerate(L) if x['w']=='M'}|{'zz'}; exec(src[l:].replace("add(vo,x*(.16/r),s+a)","add(vo,x*(.16/r)*(1.08 if k in MIR else 1),s+a)").replace("'mix.wav'","O+'mix.wav'"))
