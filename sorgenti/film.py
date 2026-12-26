import sys, subprocess, re, os, numpy as np, soundfile as sf
from props import *
sys.path.insert(0,'/home/claude/corto/voice')
from lines import LINES
FPS=30; VD='/home/claude/corto/voice/L/'
AU={k:sf.read(VD+k+'.wav',dtype='float32')[0] for k in LINES}; SR=44100
CAP={'e1':'Coprire con un plaid e lasciare lievitare due ore. Due ore?! E io che faccio?'}
def env(a):
    n=SR//FPS; e=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a),n)]); e=e/ (np.percentile(e,95)+1e-6)
    return np.clip((e-.12)*1.1,0,1)
ENV={k:env(a) for k,a in AU.items()}
G=.28
SC=[ # name, sequence: line id | (cue, seconds)
('s1',[('in',.7),'a1',('p',.35),'a2',('beat',1.1),'a3',('p2',.2),'a4',('out',.5)]),
('s1b',[('eye',3.4)]),
('title',[('t',3.0)]),
('s2',[('in',.3),'b0',('p',.2),'b1',('out',.5)]),
('card5',[('t',1.7)]),
('s2b',[('smoke',2.0),'b2',('p',.5),'b3',('p2',.15),'b4',('slide',2.4)]),
('s3',[('in',.4),'c0',('p',.7),'c1',('miei',2.2),('push',2.4),'c2',('p2',.1),'c3',('p3',.9),'c4',('out',.6)]),
('s4',[('in',.4),'d1',('pour',1.3),('poof',1.5),'d2',('shake',2.2),'d5',('p',.5),'d3',('p2',.2),'d4',('mix',2.8)]),
('s5',[('in',.4),'e1',('p',.6),'e2',('sleep',5.2),'e3',('p2',.15),'e4',('p3',.5),('grow',.9),'f0',('out',.8)]),
('s6',[('in',.4),'f1',('p',.7),'f2',('fry',4.6),'f3',('p2',.4),'f4',('sugar',2.4)]),
('s7',[('in',.5),'g0',('bite',2.6),'g1',('p',.2),'g2',('p2',.4),'g3',('p3',.9),'g4',('p4',.2),'g5',('faint',2.8),'g6',('out',.7)]),
('s7b',[('eye',4.2)]),
('end',[('in',.9),'h1',('p',.15),'h2',('hold',4.6)]),
]
TL=[];t0=0
for n,seq in SC:
    T={};t=0
    for q in seq:
        if isinstance(q,str): d=len(AU[q])/SR; T[q]=(t,t+d); t+=d+G
        else: T[q[0]]=(t,t+q[1]); t+=q[1]
    D=round(t*FPS)/FPS; TL.append((n,t0,D,T)); t0+=D
TOTAL=t0
def mo(T,t,*ids):
    for k in ids:
        a,b=T[k]
        if a<=t<b: e=ENV[k]; f=(t-a)*FPS; i=int(f); return float(e[min(i,len(e)-1)]*(1-f%1)+e[min(i+1,len(e)-1)]*(f%1))
    return 0
def on(T,k,t): return T[k][0]<=t<T[k][1]
def af(T,k): return T[k][0]
def talkarm(t,x,y,a=18): return (x+a*math.sin(t*5.1),y+a*.8*math.sin(t*6.7+1))
def cam(c,cx=540,cy=960,z=1.,sh=0,t=0):
    c.translate(540+sh*math.sin(t*61),960+sh*math.cos(t*53)); c.scale(z,z); c.translate(-cx,-cy)
BG={}
def bg(c,name,fn,z=1.5):
    if name not in BG:
        s=C.ImageSurface(C.FORMAT_RGB24,int(1080*z),int(1920*z)); k=C.Context(s); k.scale(z,z); fn(k); BG[name]=s
    c.save(); c.scale(1/z,1/z); c.set_source_surface(BG[name],0,0); c.get_source().set_filter(C.FILTER_BILINEAR); c.paint(); c.restore()
def kback(k,night=False): k.translate(540,640); k.scale(1.32,1.32); k.translate(-540,-640); kitchen(k,night); k.set_source_rgba(1,.93,.78,.22); k.paint()
FEET=1606

def s1(c,t,D,T):
    cam(c,540,1000-20*ease(t/D),1.04+.05*ease(t/D)); bg(c,'k',kitchen)
    pt=ease(seg(t,.4,.8))*(1-ease(seg(t,af(T,'a2')+.8,af(T,'a2')+1.3)))
    p4=ease(seg(t,af(T,'a4')-.2,af(T,'a4')+.1))
    for x,w in((225,190),(845,150),(545,140)): ell(c,x,1482,w,22,(.3,.2,.1),0,a=.18)
    miriam(c,225,1480,1.,t,face=.6,look=(.8,0),m=mo(T,t,'a1','a4'),brows=(.2-.6*p4,.25*p4),mood=.8-1.1*p4,
      R=(140+100*pt+10*p4,-330-190*pt-30*p4),L=(-140+30*p4,-330),point=1 if pt>.3 else None,lid=.35*p4)
    lost=ease(seg(t,af(T,'beat'),af(T,'beat')+.4)); lk=(.8*math.sin((t-af(T,'beat'))*4.2),-.1) if lost and t<af(T,'a3')+.6 else (-.7,0)
    prd=ease(seg(t,af(T,'a2')-.1,af(T,'a2')+.2))*(1-lost)
    seby(c,845,1480,1.,t,face=-.6+.9*(lost*math.sin((t-af(T,'beat'))*4.2)*.8 if t<af(T,'a3')+.6 else 0),look=lk,m=mo(T,t,'a2','a3'),mood=.8-1.0*lost,wide=1+.2*lost,brows=(lost,-.25*lost),
      R=(150-40*lost,-330-330*lost*1),L=(-150+60*prd,-330-130*prd),sweat=lost>.5 and t>af(T,'a3')+.7,tilt=.08*lost)
    stella(c,545,1484,.86,t,look=(-.9 if t<af(T,'a2') else (.9 if t<af(T,'a4') else -.9),-.4),wag=1 if t<af(T,'beat') else 0,wide=1+.15*lost,ear=.3*lost)
def s1b(c,t,D,T):
    bg(c,'k',lambda k:kitchen(k)); c.set_source_rgba(1,.9,.7,.35); c.paint(); z=1.95+.35*ease(t/2.6)
    lx=-.95 if t<1.1 else (.95 if t<1.7 else 0)
    c.save(); cam(c,540,990,1); stella(c,540,1950,z,t,look=(lx,-.25 if t<1.7 else 0),tilt=-.05,lid=.0 if t<1.7 else .42,blink=0,ear=.1,brows=.3 if t>1.7 else 0); c.restore()
    bubble(c,540,480,['Siamo rovinati.'],seg(t,1.9,2.2),(600,820),82)
def title(c,t,D,T):
    burst(c,t);
    c.save(); u=back(seg(t,.5,.95)); stella(c,790,2250-520*u,1.35,t,look=(-.6,-.7),wag=1); seby(c,370,2275-520*u,1.12,t,look=(.3,-.6),apron=True,mood=.9,m=.35,L=(-190,-610),R=(150,-330),propL=lambda k:(k.scale(.9,.9),k.rotate(math.sin(t*9)*.2),pan(k,-110,-40,math.pi,False))); c.restore()
    for i,(s,y,sz,col) in enumerate((('SEBY',430,230,(1,1,1)),('AI FORNELLI',610,150,hx('#fff3b0')))):
        k=back(seg(t,.1+i*.2,.4+i*.2));
        if k<=.01: continue
        c.save(); c.translate(540,y); c.rotate(-.05); c.scale(k,k); text(c,s,8,10,sz,INK,ow=30,font='Lilita One'); text(c,s,0,0,sz,col,ow=26,ink=hx('#c8372d'),font='Lilita One'); c.restore()
    k=back(seg(t,.9,1.2))
    if k>.01: c.save(); c.translate(540,720); c.scale(k,k); text(c,'...e nessuno era pronto',0,0,58,INK,ow=0); c.restore()
def off(c,t,T,k,who,x=60):   # off-screen speaker tag
    a,b=T[k]
    if a-.1<=t<b+.2:
        u=back(seg(t,a-.1,a+.15)); c.save(); c.translate(x,330); c.scale(u,u); w=430; rr(c,0,-54,w,92,46); fs(c,hx('#e2683c'),7); text(c,who,w/2,8,44,ow=0); c.restore()
def s2(c,t,D,T):
    c.save(); cam(c,540,960-30*ease(t/D),1.0+.05*ease(t/D)); bg(c,'kb',kback)
    look=(-.8,-.1) if on(T,'b0',t) else (.3,0); th=ease(seg(t,af(T,'b1'),af(T,'b1')+.3))
    stella(c,840,1560,1.2,t,look=(-.9,0),brows=.6 if t>af(T,'b1')+1.6 else 0,lid=.25 if t>af(T,'b1')+2.2 else 0)
    seby(c,390,FEET,1.15,t,look=look,face=-.3 if on(T,'b0',t) else .4,m=mo(T,t,'b1'),mood=.9,brows=(.5*th,0),apron=True,L=talkarm(t,-160,-430) if th>.5 else (-140,-340),R=(120,-470-120*th),propR=lambda k:sfe(k),point=None)
    counter(c); pan(c,640,1216,0,False); c.restore(); off(c,t,T,'b0','Miriam, dal divano')
def sfe(k): ell(k,0,-46,30,38,(1,.97,.9),6);
sfe.over=False
def card5(c,t,D,T):
    burst(c,t,'#5f9bb8','#548ca8'); u=max(.01,back(seg(t,.05,.35))); c.save(); c.translate(540,860); c.rotate(-.04); c.scale(u,u); text(c,'5 minuti dopo...',0,0,122,ow=26,font='Lilita One'); c.restore()
def s2b(c,t,D,T):
    c.save(); cam(c,540,950,1.06,4*(t<1.2),t); bg(c,'kb',kback); c.set_source_rgba(.25,.22,.22,.38); c.paint(); smoke(c,540,1100,t,12,900,.6,.3)
    sl=ease(seg(t,af(T,'slide')+.35,af(T,'slide')+1.7)); nose=ease(seg(t,.9,1.2))*(1-ease(seg(t,af(T,'b4')+.3,af(T,'b4')+.6)))
    offr=ease(seg(t,af(T,'b4')+.7,af(T,'b4')+1.2))
    stella(c,850,1560+620*sl,1.2,t,look=(-.9,0) if sl<.1 else (0,0),wide=1.15,paw=(10,-372,1) if nose>.5 else None,ear=.8*nose+.4*sl,blink=0,lid=.3 if sl>.05 else 0)
    seby(c,370,FEET,1.15,t,look=(.5*offr,.2) if t<af(T,'b3') or offr else (-.8,-.1),face=.2+.5*offr,m=mo(T,t,'b2','b4'),mood=-.4+1.2*offr,soot=1,wide=1.2 if t<af(T,'b4')+.7 else 1,apron=True,brows=(.7,-.35*(1-offr)),L=(-140,-330),R=(120,-340-40*offr))
    counter(c); pan(c,560+110*offr,1216-20*abs(math.sin(offr*3.14)),0,True); smoke(c,560+110*offr,1160,t+3,8,520,.7,.18); c.restore(); off(c,t,T,'b3','Miriam, dal divano')
    if t<1.7 and int(t*5)%2==0: c.set_source_rgba(1,.15,.1,.13); c.paint()
    if t<1.9:
        c.save(); c.translate(540,430); c.rotate(.05*math.sin(t*22)); text(c,'BIP! BIP! BIP!',0,0,120,hx('#ffde59'),ow=26,font='Lilita One'); c.restore()
def s3(c,t,D,T):
    pu=T['push']; gr=ease(seg(t,af(T,'c2')+.2,af(T,'c2')+.7)); zz=ease(seg(t,af(T,'c2')+.9,af(T,'c2')+1.6))*(1-ease(seg(t,af(T,'c3')-.1,af(T,'c3')+.1)))
    c.save(); cam(c,540-150*zz,960+90*zz,1+.38*zz); bg(c,'kb',kback)
    sad=1-gr; hide=1-ease(seg(t,af(T,'p'),af(T,'p')+.5)); happy=ease(seg(t,af(T,'c4'),af(T,'c4')+.3))
    p=seg(t,pu[0]+.2,pu[1]-.2); away=ease(seg(t,T['miei'][1]-.5,T['miei'][1])); steps=4; pp=(math.floor(p*steps)+ease((p*steps)%1))/steps if p<1 else 1
    sx=850 if t<T['miei'][1]-.5 else (850+520*away if t<pu[0] else 1370-490*pp); bx=sx-245
    hop=abs(math.sin((p*steps)*math.pi))*24 if 0<p<1 else 0
    mm=on(T,'miei',t)
    # Miriam pops up
    mu=back(seg(t,af(T,'c3')-.15,af(T,'c3')+.12))*(1-ease(seg(t,af(T,'p3')+.55,af(T,'p3')+.85)))
    stella(c,sx,1560-hop,1.2,t,look=(-.9,0) if not mm else (0,0),wide=1.45 if mm else 1,ear=.5 if mm else 0,tilt=-.12 if 0<p<1 else 0,wag=1,mouth_=.8*mm,brows=mm,blink=0 if mm else None,tongue=happy)
    if mu>0: miriam(c,820,FEET+760*(1-mu),1.1,t,face=-.6,look=(-.9,0),m=mo(T,t,'c3')*1.2,mood=-.4,brows=(-.3,.45),L=(-120,-600),point=-1)
    hx_=t<pu[0]
    bk=(lambda k: book(k,0,-470,236,0.03*math.sin(t*3),glow=.9*happy)) if gr>.6 else None
    seby(c,340,FEET+64*sad,1.15,t,face=.5 if not on(T,'c3',t) else .7,look=((.8,-.2) if hide>.3 or mu>.2 else ((.7,.4) if gr<.6 else ((0,.5) if t<af(T,'c2')+1.4 else (0,0)))),m=mo(T,t,'c0','c1','c2','c4'),mood=-.8*sad+.9*happy,brows=(.4*sad+happy*.8,-.4*sad),lid=.3*sad,tilt=.14*sad,apron=True,wide=1+.25*(mu>.3)+.12*happy,
         L=(-88,-440) if gr>.6 else (-120,-330),R=(88,-440) if gr>.6 else (110,-335),front=bk,bob=-10*abs(math.sin(t*9))*happy)
    counter(c)
    if hide>0: pan(c,560-60*(1-hide),1216+260*(1-hide),0,True)
    if t>=pu[0] and gr<=.6: book(c,bx+(340-bx)*gr*1.4 if gr else bx,1080-hop*.3-150*gr,270,-.05+.06*math.sin(p*20)*(0<p<1))
    if happy:
        for i in range(12): q=(t*.7+i/12)%1; star(c,340+math.cos(i*2.4)*(150+250*q),1130+math.sin(i*2.4)*(140+230*q),26*(1-q)+4,1-q)
    c.restore()
    if mm: bubble(c,700,480,['I MIEI?!'],seg(t,af(T,'miei')+.15,af(T,'miei')+.4),(800,800),92,True)
ING=[('250 g','farina senza glutine','d1',.4),('40 g','zucchero','d3',.1),('200 g','latte tiepido','d3',1.7),('8 g','lievito di birra fresco','d3',3.4)]
def chips(c,t,T):
    for i,(q,n,k,dl) in enumerate(ING):
        u=back(seg(t,af(T,k)+dl,af(T,k)+dl+.3))
        if u<=0: continue
        y=250+i*92; c.save(); c.translate(70-600*(1-u),y); rr(c,0,-52,760 if i in(0,3) else 560,80,40); fs(c,(1,.98,.92),6); text(c,q,34,6,46,hx('#c8372d'),ow=0,align=0); text(c,n,190,5,42,INK,ow=0,align=0); c.restore()
def s4(c,t,D,T):
    po=T['poof'][0]; boom=seg(t,po,po+.12); fl=boom; mx=t>=af(T,'d4'); sh=T['shake']
    fl_st=1-.55*ease(seg(t,af(T,'d3'),af(T,'d3')+1)); shk=1 if sh[0]+.3<t<sh[0]+1.3 else 0
    c.save(); cam(c,540,960,1.02,9*(po<=t<po+.5),t); bg(c,'kb',kback)
    pr=ease(seg(t,af(T,'pour'),af(T,'pour')+.4))*(1-ease(seg(t,po+.6,po+1))); d3=af(T,'d3')
    sn=seg(t,sh[0]+1.45,sh[0]+1.6)*(1-seg(t,sh[0]+1.8,sh[0]+2.1))
    stella(c,865,1560,1.18,t,look=(-.9,.1) if t<po else ((0,0) if t<d3 else (-.8,.2)),flour=fl*fl_st,wide=1+.3*boom*(t<sh[0]),shake=shk,ear=.7*sn+.3*shk,blink=1 if sn>.4 else (0 if po<t<sh[0] else None),tilt=.2*sn,mouth_=sn,hy=18*sn,lid=.3*(sh[1]<t<d3))
    wh=(lambda k:whisk(k)) if mx else None
    if wh: wh.over=False
    an=t*17
    seby(c,330,FEET,1.15,t,look=(.6,.4) if t<po or t>=d3 else ((0,0) if t<af(T,'d5')-.2 else (.9,0)),face=.35,flour=fl*fl_st,apron=True,m=mo(T,t,'d1','d2','d3','d4','d5') if not mx or on(T,'d4',t) else .5,mood=.7 if t<po else (-.6 if t<af(T,'d5') else .8),wide=1+.3*boom*(t<sh[0]+1),brows=(.6*boom*(t<d3),-.2*boom*(t<af(T,'d5'))),
        L=(-130,-330) if not mx else (90,-345),R=(150+40*pr,-330-190*pr) if not mx else (225+36*math.cos(an),-508+16*math.sin(an)),propR=wh,bob=4*math.sin(t*17)*mx,blink=1 if po<=t<po+.2 else None)
    counter(c);
    if t<po+.7 : bag(c,560-20*pr,1212-170*pr,-1.9*pr*.75,1)
    lv=.35*seg(t,po,po+.3)+.5*seg(t,d3,d3+5); bowl(c,590,1238,1.0,mix(FLOUR,hx('#f6e3b4'),seg(t,af(T,'d4'),D)),lv)
    if mx:
        c.save(); c.translate(330+1.15*(225+36*math.cos(an)),FEET+1.15*(-508+16*math.sin(an))); c.scale(1.15,1.15); c.rectangle(-90,27,180,72); c.clip(); whisk(c); c.restore()
        for i in range(8): u=(t*2.2+i/8)%1; ell(c,590+math.cos(i*2.6)*(60+190*u),1110-240*u+330*u*u,10,10,hx('#f6e3b4'),4)
    if pr>.5 and t<po:
        c.set_source_rgb(*FLOUR); c.rectangle(566,1030,22,90); c.fill()
    for k,dl,fn in((0,.1,lambda:jar(c,0,0,2.2)),(1,1.7,lambda:jug(c,0,0,-2.0)),):
        u=seg(t,d3+dl,d3+dl+1.3)
        if 0<u<1:
            yy=1000+20*math.sin(u*12); xx=690 if k else 500; a=math.sin(u*math.pi); c.save(); c.translate(xx,yy-500*(1-min(1,a*2.2))); fn(); c.restore()
            if a>.6:
                if k: c.set_source_rgb(1,1,1); c.rectangle(583,1050,20,76); c.fill()
                else:
                    for i in range(20): v=(t*3+i/20)%1; c.rectangle(570+(i*37)%50,1010+v*110,7,7); c.set_source_rgb(1,1,1); c.fill()
    u=seg(t,d3+3.4,d3+4.1)
    if 0<u<1: c.save(); c.translate(590,700+430*u*u); c.rotate(u*4); rr(c,-32,-26,64,52,8); fs(c,hx('#d9b98a'),6); c.restore()
    # explosion
    e=seg(t,po,po+1.9)
    if 0<e<1:
        r=random.Random(6)
        for i in range(34):
            a=r.random()*6.28; d=(200+r.random()*520)*ease(min(1,e*2.6)); q=(70+r.random()*110)*(.5+e); ell(c,560+math.cos(a)*d*1.05,1000+math.sin(a)*d*.95+60*e,q,q*.85,FLOUR,0,a=.95*(1-e)**.8)
    c.restore()
    if po<=t<po+1.1: k=back(seg(t,po,po+.2)); c.save(); c.translate(540,640); c.rotate(-.08); c.scale(k,k); text(c,'PUFF!',0,0,230,hx('#ffde59'),ow=34,font='Lilita One'); c.restore()
    if sn>.05: c.save(); c.translate(730,770); c.rotate(.1); c.scale(sn,sn); text(c,'ETCIÙ!',0,0,130,ow=26,font='Lilita One'); c.restore()
    if t>=af(T,'d1'): chips(c,t,T)
def clock(c,x,y,h):
    ell(c,x,y,112,112,hx('#fffaf0'),12)
    for i in range(12): ell(c,x+88*math.sin(i*.5236),y-88*math.cos(i*.5236),5,5,INK,0)
    for L_,w,a in((54,12,h*math.pi/6),(80,8,h*2*math.pi)): c.move_to(x,y); c.line_to(x+L_*math.sin(a),y-L_*math.cos(a)); c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_cap(1); c.stroke()
    ell(c,x,y,10,10,hx('#c8372d'),0)
def s5(c,t,D,T):
    sl=T['sleep']; a3=af(T,'e3'); zz=ease(seg(t,sl[0]+.2,sl[0]+.9)) if t<a3+.35 else 0; h=7+2*ease(seg(t,sl[0]+.6,sl[1]-.5))
    gr=.12+.45*ease(seg(t,sl[0]+.8,sl[1]))+.75*back(seg(t,T['grow'][0]+.25,T['grow'][0]+.7)); rev=ease(seg(t,T['grow'][0],T['grow'][0]+.3)); lull=on(T,'e2',t)
    c.save(); z=1+.1*ease(seg(t,af(T,'e2'),af(T,'e2')+1.5)); cam(c,540-20*(z-1)*10,960+30*(z-1)*10,z); bg(c,'n',night); clock(c,640,520,h)
    rk=.07*math.sin(t*2.2) if t<sl[0]+.4 else 0; jump=(1-seg(t,a3+.3,a3+.9))*seg(t,a3+.25,a3+.32)
    stella(c,800,1470-60*jump,1.05,t,look=(-.8,.1),blink=1 if zz>.4 else None,tilt=.16*zz,hy=20*zz,ear=.2*zz,wide=1.2 if rev or jump else 1,lid=.35*lull)
    seby(c,330,1590-70*jump,1.1,t,look=(.2,.5) if lull else ((0,0) if t<a3 else ((.8,-.1) if t<T['grow'][0] else (.5,.3))),face=.3,tilt=(.2*zz if zz else rk*.8),blink=1 if zz>.4 else (1 if lull and int(t*2)%3==0 else None),m=mo(T,t,'e1','e2','e4','f0') if not zz else .25+.25*math.sin(t*3.2),mood=.6 if lull or zz else .1,wide=1.3 if jump or rev else 1,brows=(.6*rev+.5*jump,-.2),L=(-70,-290),R=(210,-290) if not rev else (230,-560),
         front=None)
    sofafront(c)
    # bowl on lap with plaid
    c.save(); c.translate(455,1330); c.rotate(rk);
    bowl(c,0,0,1.12,hx('#f6e3b4'),.6,gr if rev or gr>.3 else 0)
    if gr>1:
        for k in(-1,1): ell(c,k*36,-210,13,16,INK,0); ell(c,k*36+4,-216,4,4,(1,1,1),0)
        mouth(c,0,-180,24,.35,.8)
    c.restore()
    if rev<1:
        d=700*rev; q=rk*200; up=120*min(1,gr)*(1-rev)
        c.save(); c.translate(d*1.4,d*.5); c.rotate(rev*.6); plaid(c,[(270+q*.3,1190-up),(455+q,1150-up*1.5),(640+q*.3,1190-up),(700,1300),(740,1440),(560,1476),(360,1470),(190,1440),(220,1300)]); c.restore()
    if zz>.3:
        for i in range(3):
            u=(t*.5+i/3)%1; text(c,'Z',470+u*110,880-u*230,50+60*u,(1,1,1),ow=12,a=1-u,font='Lilita One'); text(c,'z',900+u*60,940-u*170,36+40*u,(1,1,1),ow=10,a=1-u,font='Lilita One')
    if a3-.1<=t<af(T,'p3')+.5:
        mu=back(seg(t,a3-.1,a3+.12))*(1-ease(seg(t,af(T,'p3')+.1,af(T,'p3')+.45))); c.save(); c.translate(1180-250*mu,1500); c.rotate(-.22*mu); miriam(c,0,60,1.1,t,face=-.6,look=(-.9,.1),m=mo(T,t,'e3')*1.2,mood=-.3,brows=(-.2,.4),L=(-190,-620)); c.restore()
    c.restore()
    if sl[0]+.5<t<sl[1]:
        k=back(seg(t,sl[0]+.5,sl[0]+.8)); c.save(); c.translate(640,320); c.scale(k,k); text(c,'2 ore dopo...',0,-75,84,ow=20,font='Lilita One'); c.restore()
def s6(c,t,D,T):
    f1,f2,fr,f3,f4,su=[af(T,k) for k in('f1','f2','fry','f3','f4','sugar')]
    zz=ease(seg(t,f1+.3,f1+1.0))*(1-ease(seg(t,fr+3.9,fr+4.5))); c.save(); cam(c,540+20*zz,960+110*zz,1.0+.5*zz); bg(c,'kbn',lambda k:kback(k,True))
    fin=t>=fr+4.2; joy=ease(seg(t,f3,f3+.3))*(1-ease(seg(t,f4-.2,f4+.1)))
    stella(c,880,1560,1.15,t,look=(-.8,.3),wide=1+.4*joy,mouth_=.8*joy+.15*zz,tongue=.8 if zz and not joy else 0,ear=.4*joy,wag=1,brows=joy)
    n=6; P=[(-110,-6),(-40,18),(40,-12),(112,8),(-6,-26),(70,30)]; sfl=[]
    for i,(a,b) in enumerate(P):
        d=f2+.7+i*.42; s=back(seg(t,d,d+.25))*1.0; sfl.append((a,b,ease(seg(t,d+1.2,d+3.2)),s if not fin else 0))
    dip=0
    for i in range(n): d=f2+.7+i*.42; dip=max(dip,1-abs(t-d)/.21)
    tp=f1+.5<t<f2+.3; idx=min(n-1,max(0,int((t-f2-.55)/.42)))
    if tp: R=(287,-583)
    elif f2+.3<t<fr+1.3: R=(232+P[idx][0]*.55,-600+55*max(0,dip))
    elif fin and t<f4: R=(170,-600-40*math.sin(t*9))
    else: R=(230,-560+18*math.sin(t*24)*(t>f4+.3)) if t>=f4 else (140,-350)
    def spoon(k): limb(k,[(0,-10),(18,90)],12,hx('#b98552'),9); ell(k,22,112,26,20,hx('#c99a62'),6)
    pr=(None) if t<f4 else ((lambda k:jar(k,0,30,2.6)) if t>=f4 else None)
    seby(c,310,FEET,1.15,t,face=.4,look=(.6,.6) if t<f3 or t>f4 else (.9 if t>f3+1.9 else 0,-.1),apron=True,m=mo(T,t,'f1','f2','f3','f4'),mood=.7,wide=1+.25*joy,brows=(.8*joy+.2,0),L=(-140,-340) if not joy else (-170,-620),R=R,propR=pr,bob=-16*abs(math.sin(t*8))*joy,sweat=zz>.4 and t<fr)
    counter(c)
    if not fin:
        pot(c,600,1262,t,sfl,1 if t>f2+.6 else .15,1. if tp else None)
        if f2+.3<t<fr+1.3: c.save(); c.translate(310+1.15*R[0],FEET+1.15*R[1]); c.scale(1.15,1.15); spoon(c); hand(c,0,0,SKIN,.2); c.restore()
        elif tp: hand(c,310+1.15*R[0],FEET+1.15*R[1],SKIN,.2,r=30)
    else:
        u=back(seg(t,fr+4.2,fr+4.6)); plate(c,600,1226,10,ease(seg(t,f4+.6,su+1.5)),1.15*max(.01,u))
        for i in range(8): q=(t*.6+i/8)%1; star(c,600+math.cos(i*2.4)*(170+90*q),1120+math.sin(i*2.4)*(110+70*q),24*(1-q)+3,1-q)
        if t>f4+.3:
            for i in range(46): v=(t*1.7+i*.37)%1; c.rectangle(470+(i*61)%270,970+v*230,7,7); c.set_source_rgba(1,1,1,1-.4*v); c.fill()
    c.restore()
def s7(c,t,D,T):
    g1,g2,g3,g4,g5,fa=[af(T,k) for k in('g1','g2','g3','g4','g5','faint')]; bi=T['bite']
    c.save(); shk=5*(fa+.95<t<fa+1.25); z=1.02+.04*ease(t/D); cam(c,540,985,z,shk,t); bg(c,'kbn',lambda k:kback(k,True))
    fall=seg(t,fa+.45,fa+.95)**2; y0=1550; up=back(seg(t,fa+1.15,fa+1.45))
    vain=ease(seg(t,g2,g2+.3))*(1-ease(seg(t,g3,g3+.2))); caught=ease(seg(t,g3,g3+.2))*(1-ease(seg(t,g4+.6,g4+1))); sc=ease(seg(t,g5+1.0,g5+1.5))
    gone=t>fa+1.6; steal=0
    if fall<1: seby(c,225,y0+720*fall,.98,t,rot=-.55*fall,face=.5,look=(.8,0),apron=True,m=mo(T,t,'g0','g2','g4'),mood=.9-1.3*caught-1.5*sc,wide=1+.2*caught+.35*sc,brows=(.7*vain+.9*sc,-.3*caught-.35*sc),lid=.45*vain+(.5 if fall>0 else 0),blink=1 if fall>.1 else None,tilt=-.12*vain,L=(-130,-335),R=(60,-500) if vain>.5 else ((100,-345) if caught<.5 else (170,-430)),sweat=caught>.5 or sc>.5)
    if up>0:
        for k in(-1,1):
            x=225+k*46; tw=.12*math.sin(t*3+k); c.save(); c.translate(x,1290); c.rotate(k*.18+tw*.4); limb(c,[(0,0),(0,-150*up)],60,hx('#3f618f')); c.translate(0,-190*up); rr(c,-38,-46,76,72,30); fs(c,hx('#76808a')); c.set_source_rgb(*hx('#e8803a')); c.set_line_width(6); c.move_to(-16,-20); c.line_to(16,-20); c.move_to(-16,-6); c.line_to(16,-6); c.stroke(); c.restore()
    hold=bi[0]+.3<t<bi[1]; chew=bi[0]+1.3<t<bi[1]-.1; bk=g3-.1<t<g5+.2; ask=t>=af(T,'g6')-.1
    ra=(110-70*ease(seg(t,bi[0]+.6,bi[0]+1.1)),-345-215*ease(seg(t,bi[0]+.6,bi[0]+1.1))) if hold else ((150,-430) if t<g2 else ((175,-420) if ask else (130,-330)))
    ps=(lambda k:sfincia(k,0,-22,.8,1,1,3)) if bi[0]+.3<t<bi[0]+1.3 else None
    ub=back(seg(t,g3-.1,g3+.2)); pb=(lambda k:book(k,-6,-62,225*max(.05,ub),-.08)) if bk else None
    miriam(c,600,y0,.98,t,face=(-.6 if t<fa+1.6 and not hold else .1) if not ask else .6,look=((-.9,0) if g1+1<t<fa+1.7 else ((0,.2) if t<g1+1 else ((.9,.1) if ask else (-.6,.5)))),m=mo(T,t,'g1','g3','g5','g6'),chew=chew,mood=.9 if t<g3 or t>g4 and not ask else -.1,wide=1.25 if on(T,'g1',t) or ask else 1,brows=(.8 if on(T,'g1',t) else (.6*caught),-.2*caught if not ask else -.2),
        L=(-175,-440) if bk else (-130,-335),propL=pb,R=ra,propR=ps,blink=1 if chew else None)
    eat=seg(t,fa+1.0,fa+1.9); stella(c,925,1520-14*abs(math.sin(t*10))*(0<eat<1),1.02,t,look=(-.9,.35) if not ask else (.9,-.3),sugar=1 if t>fa+1.5 else 0,wag=t<fa,hy=20*math.sin(eat*3.14),tilt=-.25*math.sin(eat*3.14))
    counter(c); left=10 if t<bi[0]+.4 else 9
    if t>fa+1.0: left=max(0,int(9*(1-eat)))
    plate(c,745,1226,left,1,.98)
    if up>0:
        for i in range(4): a=t*4+i*1.57; star(c,225+130*math.cos(a),1010+26*math.sin(a),28)
    c.restore()
    if fa+.95<t<fa+1.7: k=back(seg(t,fa+.95,fa+1.1)); c.save(); c.translate(300,760); c.rotate(-.1); c.scale(k,k); text(c,'TONF!',0,0,170,hx('#ffde59'),ow=30,font='Lilita One'); c.restore()
def s7b(c,t,D,T):
    bg(c,'kn',lambda k:kitchen(k,True)); c.set_source_rgba(1,.9,.7,.35); c.paint(); z=2.05+.25*ease(t/3); lx=.95 if t<1 else (-.95 if t<1.7 else 0)
    lick=.9*math.sin(seg(t,2.9,3.5)*3.14)
    stella(c,540,1950,z,t,look=(lx,-.3 if t<1.7 else 0),blink=0 if t<3.6 else 1*(t<3.75),sugar=1,brows=.5,ear=.15,tongue=lick,mouth_=.3*lick)
    bubble(c,540,460,['Io non so niente.'],seg(t,1.8,2.1),(600,820),80)
def end(c,t,D,T):
    burst(c,t,'#c8483a','#bd3f32',540,900)
    u=back(seg(t,.1,.55)); c.save(); c.translate(540,650); c.scale(max(.01,u),max(.01,u)); book(c,0,0,700,-.03+.015*math.sin(t*1.4),glow=.6); c.restore()
    for i in range(10): q=(t*.4+i/10)%1; star(c,540+math.cos(i*2.4)*(300+160*q),650+math.sin(i*2.4)*(380+90*q),34*(1-q)+4,1-q)
    v=back(seg(t,.5,.95)); w=on(T,'h2',t); y=1960-0*v+500*(1-v)
    miriam(c,190,y,.72,t,look=(.5,-.5),m=mo(T,t,'h1'),mood=1,R=(150,-600+14*math.sin(t*4)),face=.4); seby(c,890,y,.72,t,look=(-.5,-.5) if not w else (-.9,0),m=mo(T,t,'h2')*1.3,mood=.8 if not w else -.6,apron=True,wide=1.25 if w else 1,brows=(0,.35 if w else 0),face=-.4); stella(c,540,y+20,.72,t,look=(.0,-.8),sugar=1,wag=1,tongue=1,mouth_=.3)
    k=ease(seg(t,af(T,'h2')+.3,af(T,'h2')+.7))
    text(c,'61 ricette dolci e salate',540,230,68,ow=18,a=ease(seg(t,.9,1.3)));
    if k>0: c.save(); c.translate(540,1150); c.scale(k,k); rr(c,-500,-62,1000,112,56); fs(c,hx('#ffde59'),8); text(c,'Disponibile su Amazon',0,20,74,INK,ow=0); c.restore()
    text(c,"Animazione e voci create con l'IA",540,1888,28,(1,1,1),ow=6,a=.9*ease(seg(t,1,1.5)))

COL={1:hx('#ffd9b8'),6:(1,1,1)}
def chunks(k):
    s=CAP.get(k,LINES[k][1]); P=[]; out=[]
    for p in re.findall(r'[^.?!]+[.?!]+|[^.?!]+$',s):
        if p.strip(): P+= [p] if len(p)<=52 else re.findall(r'[^:,]+[:,]?',p)
    for p in P:
        if out and len(out[-1])+len(p)<=42: out[-1]+=p
        else: out.append(p)
    return [o.strip() for o in out]
CH={k:chunks(k) for k in LINES}
def caps(c,t,T,name):
    for k,(a,b) in T.items():
        if k in LINES and a<=t<b+.12:
            cs=CH[k]; tot=sum(len(x)+4 for x in cs); u=a
            for i,x in enumerate(cs):
                e=u+(b-a)*(len(x)+4)/tot
                if t<e or i==len(cs)-1:
                    ws=x.split(); L=[x]
                    if len(x)>24:
                        n=min(range(1,len(ws)),key=lambda q:max(len(' '.join(ws[:q])),len(' '.join(ws[q:])))); L=[' '.join(ws[:n]),' '.join(ws[n:])]
                    y={'s1':1600,'end':1110,'z':1090,'s5':1690}.get(name,1510); m=max(map(len,L)); sz=74 if m<25 else 66
                    for j,l in enumerate(L): text(c,l,540,y+j*84,sz,COL[LINES[k][0]],ow=20)
                    return
                u=e
FN={n:globals()[n] for n,_ in SC}
def frame(c,T_):
    for n,s,D,T in TL:
        if s<=T_<s+D-1e-6:
            t=T_-s; c.save(); FN[n](c,t,D,T); c.restore(); caps(c,t,T,n)
            if n=='s1b' or n=='s7b' or n=='end': pass
            if n=='end' and t>D-.5: c.set_source_rgba(0,0,0,ease(seg(t,D-.5,D-.05))); c.paint()
            return
def render(i0,i1,out):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-g','60',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(i0,i1): c=C.Context(s); frame(c,i/FPS+1e-4); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); assert p.wait()==0; os.rename(out+'.tmp.mp4',out)
def still(T_,fn):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); frame(C.Context(s),T_); s.write_to_png(fn)
if __name__=='__main__':
    print(round(TOTAL,2)); [print(n,round(s,2),round(D,2)) for n,s,D,T in TL]
