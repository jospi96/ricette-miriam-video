import sys, film
from film import *; from props2 import *; import lines2
EPN=sys.argv[1]
P=lambda *a:a
SCS=dict(
salmone=[('o',[P('in',.3),'a1',P('p',.1),'a2',P('p2',.2),'a3',P('p3',.3)]),('ttl',[P('t',2.3)]),('k',[P('in',.3),'b1',P('slice',.9),'b2',P('p',.3),'b3',P('p2',.9),'b4',P('p3',.4)]),('sc',[P('eye',2.7)]),
 ('inv',[P('in',.2),'c1',P('det',3.6),'c2',P('p',.6),'c3',P('p2',.3),'c4',P('p3',.4)]),('fin',[P('in',.2),'d1',P('bake',1.7),'d2',P('p',.2),'d3',P('p2',.3),'d4',P('arr',2.8)]),('z',[P('in',.5),'z1',P('hold',2.8)])],
patatine=[('o',[P('in',.3),'a1',P('dry',1.0),'a2',P('shine',1.8),'a3',P('p',.3)]),('ttl',[P('t',2.3)]),('k',[P('in',.2),'b1',P('p',.2),'b2',P('dive',2.2),'b3',P('p2',.3),'b4',P('p3',.6)]),
 ('w',[P('in',.8),'c1',P('p',.05),'c2',P('p2',1.0),'c3',P('p3',.05),'c4',P('st',2.6)]),('e',[P('in',.3),'d1',P('p',.2),'d2',P('munch',2.2),'d3',P('p2',.2),'d4',P('p3',.4),'d5',P('p4',.1)]),('beg',[P('eye',3.0)]),('g',[P('in',.2),'d6',P('give',2.8)]),('z',[P('in',.5),'z1',P('hold',2.8)])],
tartufini=[('o',[P('in',.3),'a1',P('p',.8),'a2',P('p2',.2),'a3',P('st',1.9),'a4',P('p3',.3)]),('ttl',[P('t',2.3)]),('k',[P('in',.2),'b1',P('crumb',1.3),'b2',P('p',.1),'b3',P('drink',1.1),'b4',P('p2',.1),'b5',P('roll',1.9)]),
 ('t',[P('in',.3),'c1',P('p',.4),'c2',P('sq',1.9),'c3',P('p2',.5),'c4',P('p3',.3)]),('sc',[P('eye',3.0)]),('f',[P('in',.3),'d1',P('ok',2.6)]),('z',[P('in',.5),'z1',P('hold',2.8)])])
LN=lines2.EP[EPN]; film.LINES=LINES=LN; film.CAP={'a1':'Che bello! Un nuovo asciugacapelli!','a3':'È la friggitrice ad aria! Oggi facciamo le patatine.'} if EPN=='patatine' else ({'a3':'Giù le mani! Tutti e due!'} if EPN=='salmone' else {})
film.AU=AU={k:sf.read(f'/home/claude/corto/voice/L_{EPN}/{k}.wav',dtype='float32')[0] for k in LN}
film.ENV=ENV={k:env(a) for k,a in AU.items()}; film.CH={k:chunks(k) for k in LN}
TL=[];t0=0
for n,seq in SCS[EPN]:
    T={};t=0
    for q in seq:
        if isinstance(q,str): d=len(AU[q])/SR; T[q]=(t,t+d); t+=d+G
        else: assert q[0] not in LN; T[q[0]]=(t,t+q[1]); t+=q[1]
    D=round(t*FPS)/FPS; TL.append((n,t0,D,T)); t0+=D
film.TL=TL; film.TOTAL=TOTAL=t0
_bub,_big=bubble,None
def bubble(c,x,y,L,u,tail,size=54,shout=False):
    tl=c.user_to_device(*tail); c.save(); c.identity_matrix(); _bub(c,x,y,L,u,(cl(tl[0],150,930),max(tl[1],y+190)),size,shout); c.restore()
XS,XM,XD,Y0=225,585,925,1550
def zc(c,t,Z,sh=0):
    x,y,z=540,985,1.03
    for a,b,cx,cy,zz in Z: u=ease(seg(t,a,a+.35))*(1-ease(seg(t,b-.3,b))); x+=(cx-x)*u; y+=(cy-y)*u; z+=(zz-z)*u
    cam(c,x,y,z,sh,t)
def trio(c,t,sb,mm,st,items=lambda c:None,night=False,over=lambda c:None):
    for q in(-1,1): c.save(); c.translate(0 if q<0 else 2*W,0); c.scale(-1,1); bg(c,'kb',kback); c.restore()
    bg(c,'kb',kback)
    b=dict(apron=False,face=.5,look=(.8,.1),L=(-130,-335),R=(110,-340)); b.update(sb); dx,dy=b.pop('dx',0),b.pop('dy',0); seby(c,XS+dx,Y0+dy,.98,t,**b)
    m=dict(apron=True,L=(-130,-335),R=(130,-335),face=0); m.update(mm); miriam(c,XM,Y0,.98,t,**m)
    s=dict(look=(-.9,.1)); s.update(st); dx=s.pop('dx',0); dy=s.pop('dy',0); stella(c,XD+dx,1520+dy,1.02,t,**s)
    over(c); counter(c); items(c)
def big(c,s,x,y,sz,u,col=hx('#ffde59'),rot=-.06):
    k=back(u)
    if k>.01: c.save(); c.identity_matrix(); c.translate(x,y); c.rotate(rot); c.scale(k,k); text(c,s,0,0,sz,col,ow=28,font='Lilita One'); c.restore()
def chip(c,t,L):
    for i,(q,n,t0) in enumerate(L):
        u=back(seg(t,t0,t0+.3))
        if u<=0: continue
        c.select_font_face('Fredoka Light'); c.set_font_size(42); w=c.text_extents(n)[4]; c.set_font_size(46); nx=max(205,c.text_extents(q)[4]+62); w+=nx+45; c.save(); c.identity_matrix(); c.translate(70-900*(1-u),240+i*92); rr(c,0,-52,w,80,40); fs(c,(1,.98,.92),6); text(c,q,34,6,46,hx('#c8372d'),ow=0,align=0); text(c,n,nx,5,42,INK,ow=0,align=0); c.restore()
def headS(dy=0,dx=0): return XS+dx+17,Y0+dy-.98*712
def close(c,t,say_,u0,shout=False,deco=None,wide=1.35,look2=(0,0),**k):
    bg(c,'k',kitchen); c.set_source_rgba(1,.9,.7,.35); c.paint(); z=2.0+.3*ease(t/2.5); lx=(-.95,0) if t<u0-.1 else look2
    stella(c,540,1950,z,t,look=lx,blink=0 if t<2.3 else 1*(t<2.42),wide=1+(wide-1)*ease(seg(t,u0-.15,u0)),**k); deco and deco(c,z)
    bubble(c,540,450,say_,seg(t,u0,u0+.25),(620,800),76,shout)
TIT=dict(salmone=('IL CASO','DEL SALMONE','#4f8fb0','#457f9e'),patatine=('ARIA','FRITTA','#ffd166','#ffbf3f'),tartufini=('LA PALLINA','SBAGLIATA','#d98a5b','#cc7c4e'))
def ttl(c,t,D,T):
    a,b,k1,k2=TIT[EPN]; burst(c,t,k1,k2); u=back(seg(t,.4,.8))
    if EPN=='salmone': stella(c,540,2330-560*u,1.75,t,look=(.8*math.sin(t*3),0),wide=1.1,paw=(-150,-300,-1)); hat(c,540,2330-560*u-1.75*505,1.75); lens(c,540-1.75*175,2330-560*u-1.75*390,86,.5)
    elif EPN=='patatine': seby(c,300,2230-520*u,1.05,t,look=(.7,.3),mood=.9,wide=1.15); stella(c,850,2230-520*u,1.15,t,look=(-.8,.3),tongue=1,mouth_=.3); fryer(c,575,2220-520*u,1.0,1,t)
    else:
        stella(c,770,2250-520*u,1.35,t,look=(-.8,-.1),wide=1.2); seby(c,300,2230-520*u,1.05,t,look=(.6,-.3),mood=.9)
        for i in range(5): y=1830-abs(math.sin(t*4+i))*170; truf(c,130+i*205,y,44,1 if i==3 else 0)
    for i,(s,y,sz) in enumerate(((a,400,170 if len(a)>6 else 220),(b,580,150 if len(b)>9 else (170 if len(b)>6 else 220)))):
        k=back(seg(t,.05+i*.2,.35+i*.2))
        if k>.01: c.save(); c.translate(540,y); c.rotate(-.05); c.scale(k,k); text(c,s,8,10,sz,INK,ow=30,font='Lilita One'); text(c,s,0,0,sz,(1,1,1) if i==0 else hx('#fff3b0'),ow=26,ink=hx('#c8372d'),font='Lilita One'); c.restore()
NM=dict(salmone='Rotolo patate e salmone',patatine='Patatine in friggitrice ad aria',tartufini='Tartufini al mascarpone')
def z(c,t,D,T):
    burst(c,t,'#c8483a','#bd3f32',540,800); u=max(.01,back(seg(t,.05,.4))); v=max(.01,back(seg(t,.25,.65)))
    c.save(); c.translate(370,640); c.scale(u,u); photo(c,EPN,0,0,560,-.07+.01*math.sin(t*1.5)); c.restore()
    c.save(); c.translate(790,700); c.scale(v,v); book(c,0,0,560,.06+.012*math.sin(t*1.4),glow=.4); c.restore()
    text(c,NM[EPN],540,270,66 if len(NM[EPN])<26 else min(60,int(1960/len(NM[EPN]))),ow=20,a=ease(seg(t,.3,.6)))
    w=back(seg(t,.4,.8)); y=1960+500*(1-w); hp=8*math.sin(t*6)
    miriam(c,190,y,.72,t,look=(.4,-.4),m=mo(T,t,'z1'),mood=1,R=(150,-600+14*math.sin(t*4)),face=.4,apron=True); seby(c,890,y,.72,t,look=(-.5,-.5),mood=.9,face=-.4); stella(c,540,y+20,.72,t,look=(0,-.8),wag=1,tongue=1,mouth_=.3)
    if EPN=='salmone': hat(c,540,y+20-.72*505,.72)
    k=ease(seg(t,T['hold'][0]-.1,T['hold'][0]+.3))
    if k>0: c.save(); c.translate(540,1160); c.scale(k,k); rr(c,-500,-62,1000,112,56); fs(c,hx('#ffde59'),8); text(c,'Disponibile su Amazon',0,20,74,INK,ow=0); c.restore()
    text(c,"Animazione e voci create con l'IA",540,1888,28,(1,1,1),ow=6,a=.9*ease(seg(t,.6,1)))
def hide(t,a): return 330*(1-back(seg(t,a,a+.25)))
if EPN=='salmone':
    def beard(c,dy=0): slicefish(c,XS+6,Y0+dy-.98*608,.62,.5)
    def o(c,t,D,T):
        a2=af(T,'a2'); a3=af(T,'a3'); zc(c,t,[]); up=hide(t,a2-.15); scold=ease(seg(t,a3-.1,a3+.15))
        trio(c,t,dict(dy=up,m=mo(T,t,'a2'),wide=1.35-.2*scold,mood=.6-1.2*scold,look=(.7,.7) if t<a3 else (.8,-.1),brows=(.8,0)),dict(m=mo(T,t,'a1','a3'),face=0 if t<a3 else -.3,look=(0,0) if t<a3 else ((-.9,0) if int((t-a3)*1.6)%2==0 else (.9,0)),mood=.9-1.1*scold,brows=(.2,.3*scold),R=(150,-520) if scold<.5 else (150,-560),point=1 if scold>.5 else None),
          dict(dy=0 if t>a2-.1 else 250*(1-ease(seg(t,a2-.35,a2-.1))),wide=1.35 if t<a3 else 1,ear=.4*(t<a3),look=(-.5,.7) if t<a3 else (-.9,-.2),tongue=1 if a2<t<a3 else 0),lambda c:(dish(c,600,1228,170),[slicefish(c,600-84+i*42,1214-(i%2)*8,.9,.1*i-.2) for i in range(5)]))
    def k(c,t,D,T):
        b1,b2,b3,b4,sl=[af(T,q) for q in('b1','b2','b3','b4','slice')]; st0=[b1+.9,b2+.2,b2+1.7,b3+.2,b3+1.6]; n=5-sum(t>=q+.25 for q in st0)
        reach=max([1-abs(t-q-.2)/.35 for q in st0]+[0]); ch=any(q+.4<t<q+1.0 for q in st0); look_=t>=b4-.35
        zc(c,t,[(b4-.1,D+1,XM,960,1.4)]); lv=cl((t-b2)/3.0)+cl((t-b3)/.9)+cl((t-b3-1.0)/.8)
        def it(c):
            dish(c,250,1228,130); [slicefish(c,250-60+i*30,1214-(i%2)*8,.8,.1*i-.2) for i in range(n)]; tray(c,640,1236,lv)
            if reach>.05: hand(c,235+20*reach,1200-30*(1-reach),SKIN,0,r=27)
            if t<b2:
                for i in range(6): u=seg(t,sl-.9+i*.22,sl-.5+i*.22); u>0 and potdisc(c,560+i*36,1090+110*u*u-60*(1-u),34)
        shock=seg(t,b4-.3,b4-.1)
        trio(c,t,dict(mood=.3+.3*math.sin(t*14)*ch if not look_ else .2,m=.25*(ch and math.sin(t*22)>0),look=(.8,.1) if not reach else (.1,.8),L=(-130,-335),R=(20,-370) if reach>.3 else (90,-340),wide=1+.2*look_,brows=(.4*(reach>0)+.6*look_,0)),
          dict(m=mo(T,t,'b1','b2','b3','b4')*(1.2 if look_ else 1),look=(.15,.6) if not look_ else ((-.9,.6) if t<b4 else (0,0)),wide=1+.35*shock,mood=.8-1.6*shock,brows=(.9*shock,0),R=talkarm(t,120,-370) if not look_ else (150,-600),L=(-110,-360) if not look_ else (-150,-600)),
          dict(look=(-.95,.35) if not reach else (-.95,.1),brows=.8*(reach>0),wide=1+.25*(reach>.1),tilt=-.06*(reach>0)),it)
        if not look_: chip(c,t,[('2','patate a fettine',b1+.2),('100 g','provola',b2+.6),('100 g','grana padano',b2+1.7),('2 cucch.','pesto di basilico',b3+1.0)])
    def sc(c,t,D,T): close(c,t,['Stavolta','non sono stata io!'],.75,ear=.2,brows=.8)
    def inv(c,t,D,T):
        c1,dt,c2,c3,c4=[af(T,q) for q in('c1','det','c2','c3','c4')]; det=dt+.1<t; zz=[(dt+1.5,c2+2.9,XS+30,900,1.95)]
        pk=t>c4+1.1
        zc(c,t,zz); sad=ease(seg(t,c3,c3+.2))
        trio(c,t,dict(m=mo(T,t,'c1','c2','c4'),R=(190,-520) if t<dt else ((60,-560) if c2<t<c3 else (150,-430) if pk else (110,-340)),point=1 if t<dt else None,propR=pack if pk else None,look=(.9,0) if t<dt+1.6 or t>c3 else (0,.2),wide=1.25 if t>dt+1.5 else 1,mood=.5 if t<dt else (-.3 if not pk else .8),sweat=t>dt+1.2 and not pk,brows=(.6*(t>dt+1.3),-.25*(t>dt+1.3)*(not pk))),
           dict(m=mo(T,t,'c3')*1.2,look=(.9,0) if t<dt+1.2 else (-.9,0),mood=-.4 if t<c4+1.1 else .7,brows=(-.1,.45*(t>=c3-.1)*(1-pk)),L=(-130,-335),R=(130,-335),lid=.3*(c3+.6<t and not pk)),
           dict(look=(-.95,0) if t>dt+.6 or t<dt else (0,0),paw=(-140,-320,-1) if det else None,wide=1.2 if t<dt else 1,brows=.7 if t<dt else -.3),over=lambda c:(beard(c),det and (hat(c,XD,1520-1.02*505-120*(1-back(seg(t,dt+.1,dt+.4))),1.02),lens(c,XD-160,1520-1.02*408,50,.4))))
        if dt+.5<t<dt+1.6: bubble(c,690,470,['Elementare.'],seg(t,dt+.5,dt+.75),(900,820),72)
        q=ease(seg(t,dt+1.7,dt+2.0))*(1-ease(seg(t,c2+.0,c2+.3)))
        if q>0:
            c.save(); c.identity_matrix(); c.rectangle(0,0,W,H); ell(c,540,960,430,430); c.set_fill_rule(1); c.set_source_rgba(.08,.05,.03,.72*q); c.fill(); c.set_fill_rule(0); ell(c,540,960,430,430); c.set_source_rgba(*INK,q); c.set_line_width(64); c.stroke_preserve(); c.set_source_rgba(*hx('#e0b04a'),q); c.set_line_width(40); c.stroke(); c.restore()
            big(c,'BECCATO!',540,400,150,seg(t,dt+2.2,dt+2.45))
    def fin(c,t,D,T):
        d1,bk,d2,d3,d4,ar=[af(T,q) for q in('d1','bake','d2','d3','d4','arr')]; zc(c,t,[],3*(0<t-ar-.2<.3)); g=ease(seg(t,bk+.2,bk+1.5)); ro=ease(seg(t,d1+.3,d1+1.6))
        def it(c):
            if ro<1: tray(c,600,1236,4); 
            if ro>.02: roll(c,600,1222,g,.35+.65*ro)
            if t>d2-.2: [ell(c,540+i*60+14*math.sin(t*3+i),1080-((t*.5+i/3)%1)*130,16,24,(1,1,1),0,a=.5*(1-(t*.5+i/3)%1)) for i in range(3)]
        arr=t>ar+.2
        trio(c,t,dict(m=mo(T,t,'d3'),look=(.7,.6) if t<d3-.1 else (.8,0),mood=.9 if not arr else -.9,wide=1.15 if not arr else 1.35,R=(60,-420) if d3-.1<t<ar else (110,-340),L=(-60,-420) if d3-.1<t<ar else (-130,-335),brows=(.7,-.35*arr),sweat=arr),
          dict(m=mo(T,t,'d1','d2','d4'),look=(.1,.5) if t<d3 else ((-.8,0) if t<d4 else (.9,0)),mood=.9,R=(100-60*math.sin(t*9)*(0<ro<1),-370),L=(-100,-370) if t<d2 or t>d3 else (-160,-560),brows=(.3,0)),
          dict(look=(-.6,.5) if t<d4 else ((0,0) if t<ar+.2 else (-.95,0)),lid=.4*(d4<t),paw=(-140,-320,-1) if arr else None),it,over=lambda c:(hat(c,XD,1520-1.02*505,1.02),arr and lens(c,XD-160,1520-1.02*408,50,.4)))
        if bk<t<d2-.1: big(c,'30 minuti dopo...',540,460,104,seg(t,bk,bk+.25),(1,1,1))
        if arr:
            bubble(c,600,470,['Arrestatelo.'],seg(t,ar+.2,ar+.45),(900,820),84); f=int(t*6)%2; c.set_source_rgba(*((1,.1,.1) if f else (.1,.3,1)),.13); c.paint()
elif EPN=='patatine':
    def o(c,t,D,T):
        a1,dr,a2,sh,a3=[af(T,q) for q in('a1','dry','a2','shine','a3')]; blow=ease(seg(t,a1+1.4,a1+1.8))*(1-ease(seg(t,a2+.2,a2+.5))); zc(c,t,[(sh+.05,a3-.05,XS+70,900,1.6)])
        def it(c):
            fryer(c,400,1236,.95,blow,t)
        def ov(c):
            if blow>0:
                hx_,hy_=headS()
                for i in range(7): u=(t*1.8+i/7)%1; a=370-130*u; b=1040-330*u; c.move_to(a-20,b); c.curve_to(a-40,b-26,a+16,b-40,a-14,b-74); c.set_source_rgba(1,.75,.35,blow*(1-u)); c.set_line_width(11); c.set_line_cap(1); c.stroke()
            if sh<t<a3: star(c,XS-24,Y0-.98*815,30+60*math.sin(cl((t-sh)/.8)*3.14)*(1),1,(1,1,.75))
        trio(c,t,dict(m=mo(T,t,'a1'),blink=1 if blow>.5 and not mo(T,t,'a1') else (0 if t>a2 else None),mood=.9 if t<sh else -.3,tilt=.14*blow*math.sin(t*3),look=(.7,.5) if t<a2 else ((.9,0) if t<sh else (0,-.95)),L=(-120,-610) if blow>.5 else (-130,-335),R=(110,-360),wide=1+.25*(t>sh),brows=(.5*(t>sh),-.25*(t>sh))),
          dict(m=mo(T,t,'a2','a3'),look=(-.9,0) if t<a3 else (0,0),mood=.1 if t<a3 else .9,brows=(.4,0),lid=.3*(t<a3),R=talkarm(t,150,-470) if t>a3 else (130,-335)),dict(look=(-.9,0),brows=.5),it,over=ov)
        if sh+.5<t<a3: bubble(c,700,470,['Appunto.'],seg(t,sh+.5,sh+.75),(960,820),80)
    def k(c,t,D,T):
        b1,b2,dv,b3,b4=[af(T,q) for q in('b1','b2','dive','b3','b4')]; un=seg(t,dv+.1,dv+.45)*(1-seg(t,b3-.35,b3-.1)); msk=b2-.1<t; zc(c,t,[],0); dn=430*un
        fr=ease(seg(t,b4-.2,b4+.1)); wx=330-560*fr
        def it(c):
            water(c,wx,1240,t,int(12*seg(t,b1+.4,b1+2)),un,un)
            if t<b1+2.2:
                for i in range(6): u=seg(t,b1+.4+i*.25,b1+.75+i*.25); 0<u<1 and fry(c,330-60+i*24,800+320*u*u,u*4,.8,'#f8e9ae')
            if dv+.35<t<dv+.75 or b3-.35<t<b3+.1:
                q=t-(dv+.35 if t<b3-.4 else b3-.35)
                rr_=random.Random(3)
                for i in range(14): a=rr_.uniform(-1.2,1.2); v=rr_.uniform(300,800); ell(c,wx+math.sin(a)*v*q*1.1,1110-math.cos(a)*v*q+1500*q*q,10+i%3*3,13+i%3*3,hx('#8fd0ee'),4)
            if fr>0:
                fryer(c,745+700*(1-fr),1236,.95,seg(t,b4+3.6,b4+3.9),t,1-seg(t,b4+3.0,b4+3.3))
                for i in range(8): u=seg(t,b4+1.7+i*.14,b4+2.1+i*.14); 0<u<1 and fry(c,700+i*12,760+400*u*u,u*3,.75)
        def ov(c):
            if msk: x,y=headS(dn); un<.98 and mask(c,x-2,y-10,.98)
            if t>b3-.2: x,y=headS(dn); fry(c,x-30,y-134,.9,.8,'#f8e9ae'); fry(c,x+44,y-118,-.7,.7,'#f8e9ae'); [ell(c,x-70+i*46,y-60+((t*1.2+i*.3)%1)*190,8,12,hx('#8fd0ee'),3) for i in range(4)]
        trio(c,t,dict(dy=dn,m=mo(T,t,'b2'),mood=.9 if t<b3 else .1,look=(.4,.2) if t<b3 else (.8,0),L=(-130,-335) if t<b2 else (-130,-420),wide=1.15,R=(110,-340)),
          dict(m=mo(T,t,'b1','b3','b4'),look=(-.4,.5) if t<b2 else ((-.9,.4) if t<b3 else ((-.8,0) if t<b4 else (.3,.4))),mood=.8 if t<b2 or t>b4 else -.2,brows=(.8*(b2<t<b3),.25*(b3<t<b4)),wide=1.25 if dv<t<b3 else 1,lid=.35*(b3<t<b4),R=talkarm(t,130,-400),L=(-130,-335)),
          dict(look=(-.95,.3),wide=1.25 if dv<t<b3 else 1,brows=.7*(dv<t<b3)),it,over=ov)
        chip(c,t,[('6','patate a striscioline',b1+.2),('15 min','in acqua fredda',b1+1.8),('1 filo','di olio',b4+1.0),('180°','per 30 minuti',b4+2.8)])
    def w(c,t,D,T):
        c1,c2,c3,c4,st=[af(T,q) for q in('c1','c2','c3','c4','st')]; dg=st+1.9; zc(c,t,[(st-.0,st+1.9,XD-150,1000,1.45)]); near=1; h=7+.5*ease(seg(t,0,D-.7)); no=(c2<=t<c2+.5) or (c4<=t<c4+.5) or (st+1.0<t<st+1.5)
        def it(c): fryer(c,752,1236,.95,1 if t<dg else 0,t); t>dg and [star(c,752+math.cos(i)*160,1080+math.sin(i)*150,30*(1-seg(t,dg,D))) for i in range(6)]
        trio(c,t,dict(m=mo(T,t,'c1','c3'),look=(.95,.4),wide=1.2,mood=.6 if not no else -.5,R=(100,-360),L=(-60,-360),brows=(.6,-.2*no),bob=-6*abs(math.sin(t*6))),
          dict(m=mo(T,t,'c2','c4') if t<st else .7*(st+1.0<t<st+1.4),mood=-.2,look=(-.9,0) if t<st else ((.9,0) if t>st+.9 else (0,.2)),brows=(0,.35 if no else 0),lid=.25*(not no),L=(-60,-390),R=(60,-390)),dict(look=(-.7,.4),tongue=.8*(t<st),wide=1.2),it)
        c.save(); c.identity_matrix(); clock(c,250,330,h); c.restore()
        if st+.2<t<st+.95: bubble(c,560,620,['E adesso?'],seg(t,st+.2,st+.4),(800,860),80)
        if st+1.0<t<st+1.7: big(c,'NO!',480,660,200,seg(t,st+1.0,st+1.15),hx('#ffd9b8'))
        if t>dg: big(c,'DLIN!',560,640,190,seg(t,dg,dg+.2))
    def e(c,t,D,T):
        d1,d2,mu,d3,d4,d5=[af(T,q) for q in('d1','d2','munch','d3','d4','d5')]; n=26 if t<d2+1.6 else int(26-25*seg(t,d2+1.6,mu+1.9)); eat=d2+1.6<t<mu+2.0; zc(c,t,[(mu-.2,mu+2.1,XS+60,985,1.45)],2*eat)
        def it(c):
            fries(c,400,1238,max(1,n))
            if t<d2:
                for i in range(16): v=(t*1.6+i*.37)%1; d1+1.4<t<d1+2.8 and (c.rectangle(340+(i*47)%130,900+v*180,6,6),c.set_source_rgb(1,1,1),c.fill())
            if eat:
                for i in range(3): u=(t*3.2+i/3)%1; fry(c,390-140*u,1090-190*u-60*math.sin(u*3),u*5,.75)
        away=d2+.9<t<mu+1.9; full=mu<t
        def ov(c):
            if full and t<d5+.2: x,y=headS(); [ell(c,x+q*78,y+58,36,31,mix(SKIN,(.95,.5,.4),.25),6) for q in(-1,1)]
        trio(c,t,dict(m=mo(T,t,'d2','d4') if not eat else .5+.5*math.sin(t*26),look=(.5,.7) if t<mu else ((0,.7) if eat else (.9,0)),R=(70+20*math.sin(t*20),-430+60*math.sin(t*20)) if eat else (120,-370),L=(-60+16*math.sin(t*20+2),-430+60*math.cos(t*20)) if eat else (-130,-335),mood=.8,wide=1.2 if full else 1,brows=(.6*full,0),sweat=d3<t<d4),
          dict(m=mo(T,t,'d1','d3','d5'),look=(-.3,.5) if t<d2 else ((.9,-.3) if away else ((-.9,.3) if t<d5+.9 else (0,0))),face=.5 if away else -.2,mood=.9 if t<d3-.2 else 0,brows=(.2,.4*(d3-.1<t<d5)),R=(130,-335),L=(-130,-335) if t>d1+3 else (-130,-520+16*math.sin(t*20))),
          dict(look=(-.95,.3),wide=1.3 if eat else 1,tongue=.8 if t<d2 else 0,mouth_=.4*eat,brows=.6*eat),it,over=ov)
    def beg(c,t,D,T):
        for i,(col1,col2) in enumerate((('#7fb7c9','#6faabd'),('#f2b27a','#eaa567'))):
            c.save(); c.rectangle(540*i,0,540,H); c.clip(); burst(c,t*(1-2*i),col1,col2,270+540*i,900); g=1.25+.2*ease(seg(t,.2,2.2))
            if i==0: seby(c,270,1860+300*(g-1.25),1.6*g/1.25,t,face=0,look=(0,-.35),wide=1.25+.15*ease(t),mood=-.7,brows=(.8,-.5),blink=0,L=(-50,-420),R=(50,-420))
            else: stella(c,810,1760+200*(g-1.25),1.75*g/1.25,t,look=(0,-.35),wide=1.35+.25*ease(t),brows=1,blink=0,tilt=.14*ease(seg(t,.6,1.2)),ear=.2)
            c.restore()
        c.rectangle(533,0,14,H); c.set_source_rgb(1,1,1); c.fill()
        yb=0
        for x,y in((197,700),(343,700),(740,840),(872,840)): u=.6+.4*math.sin(t*7+x); star(c,x+20,y+10,26*u,.9,(1,1,1))
        c.save(); c.translate(540,1500); c.rotate(math.sin(t*2)*.2); fry(c,0,0,.5,3.0); c.restore(); big(c,'L\'ULTIMA!',540,270,150,seg(t,.2,.45))
    def g(c,t,D,T):
        d6,gv=af(T,'d6'),af(T,'give'); zc(c,t,[(gv+.4,D+1,XD-90,960,1.35)]); mv=ease(seg(t,d6+.7,gv+.2)); ch=gv+.3<t<gv+1.3
        fx_=lambda c: t<gv+.25 and fry(c,XM+130+(XD-XM-150)*mv,1050-150*math.sin(mv*2.6)*.6,.6+mv,1)
        trio(c,t,dict(look=(.9,.1),mood=-.9,brows=(.7,-.5),wide=1.2,sweat=0,blink=0),dict(m=mo(T,t,'d6'),look=(.9,.1),mood=.9,R=(120+100*mv,-460)),dict(look=(-.7,-.2) if t<gv else (0,0),wide=1.2 if t<gv else 1,mouth_=.7*(gv-.1<t<gv+.3)+.3*ch*abs(math.sin(t*14)),lid=.45*(t>gv+1.2),wag=1,brows=.4*(t>gv+1.2)),lambda c:fries(c,400,1238,0),over=fx_)
        x=XS; u=(t*.8)%1; ell(c,-999,0,1,1)
        if t>gv+1.0: bubble(c,560,450,['Talento naturale.'],seg(t,gv+1.0,gv+1.25),(760,800),80)
else:
    def o(c,t,D,T):
        a1,a2,a3,st,a4=[af(T,q) for q in('a1','a2','a3','st','a4')]; zc(c,t,[(a1+2.6,a2+.2,600,1130,1.7),(st+.1,st+1.9,XD-120,1000,1.4)])
        trio(c,t,dict(apron=True,m=mo(T,t,'a1','a3'),look=(.7,.5) if t<a2 else (.8,0),mood=-.4 if t<a3 else .2,brows=(.6,-.4),sweat=1,R=(190,-520) if a3<t<st else (120,-345),point=1 if a3<t<st else None),
          dict(m=mo(T,t,'a2','a4'),look=(0,.7) if t<a2+.5 else ((-.9,0) if t<a3 else ((.9,0) if t<a4 else (0,0))),mood=-.2 if t<a4 else .9,wide=1.3 if t<a2+1 else 1,brows=(.7 if t<a3 else .3,0),L=(-130,-335) if t<a4 else talkarm(t,-150,-500),R=(130,-335) if t<a4 else talkarm(t+1,150,-500)),
          dict(blink=1 if t<a3+.6 else 0,tilt=.12 if t<a3+.6 else 0,wide=1 if t<a3+1 else 1.25,look=(-.9,0) if t<st+.4 else (0,0),lid=.4*(t>st+.4)),lambda c:cake(c,600,1230))
        if t<a3+.6: [text(c,'z',XD+20+((t*.5+i/2)%1)*60,900-((t*.5+i/2)%1)*160,60,ow=10,a=1-(t*.5+i/2)%1,font='Lilita One') for i in range(2)]
        if st+.3<t<a4: bubble(c,480,480,['Ma se dormivo!'],seg(t,st+.3,st+.55),(760,830),80)
    def k(c,t,D,T):
        b1,cr,b2,b3,dr,b4,b5,rl=[af(T,q) for q in('b1','crumb','b2','b3','drink','b4','b5','roll')]; caf=dr+.55<t; jit=caf*(1 if t<b4 or t>b5-.1 else .5); zc(c,t,[(b5+.8,D-.1,560,1090,1.3)],2.5*(t>b5))
        crv=ease(seg(t,b1+.2,cr+1.0)); mix_=seg(t,b2+2.2,b4); nt=int(9*seg(t,b5-.2,rl+.6)); bl=seg(t,b5+1.2,rl+.5)
        def it(c):
            if t<b4: cake(c,600,1230,crv); 
            if b2+.1<t<b3+.2: cup(c,430,1228,.9); 
            if b2+.3<t<b4: cup(c,345 if t<b3+.3 else 430,1228,.9) if not(b3+.3<t<b4 and False) else 0; tub(c,840,1232)
            if t>=b4:
                cocoa(c,560,1240); sp=t>b5-.2
                for i in range(nt): truf(c,220+(i%5)*62,1218-(i//5)*56,30)
                a=t*(16 if sp else 4); truf(c,560+90*math.cos(a),1204+8*math.sin(a),32)
                if t>b5+.9:
                    if bl<1: truf(c,980-330*bl,1206-abs(math.sin(bl*9.4))*170*(1-bl),32,1)
                    else: truf(c,650-430*ease(seg(t,rl+.8,rl+1.3))+ (nt%5)*0,1204 if t<rl+.8 else 1110,32,0)
        dk=b3+.9<t<dr+.5
        trio(c,t,dict(apron=True,dx=jit*7*math.sin(t*70),dy=jit*5*math.cos(t*83),m=mo(T,t,'b3','b5'),mood=.8,wide=1+.5*caf,look=(.6,.5) if not caf else (.5*math.sin(t*31),.3*math.cos(t*27)),R=((40,-560) if dk else ((120,-345) if t<b1 or cr+1<t<b5-.2 else (200+30*math.sin(t*30),-390+20*math.cos(t*30)))) if t>b2 else (190+30*math.sin(t*18),-390),L=(-130,-335) if not caf or t<b5-.2 else (60+40*math.sin(t*33),-390+16*math.cos(t*30)),propR=(lambda k:cup(k,0,-10,.85)) if dk or b3+.5<t<=b3+.9 else None,brows=(.8*caf,0),blink=0 if caf else (1 if dk else None)),
          dict(m=mo(T,t,'b1','b2','b4'),look=(0,.5) if t<b3 else ((-.9,0) if t<b4 or t>b5 else (0,.5)),mood=.8 if t<b3 or b4<t<b5 else 0,wide=1.25 if t>b5 or dr+.5<t<b4 else 1,brows=(.6*(t>b5),0),R=talkarm(t,120,-380) if t<b5 else (130,-335),L=(-100,-360)),
          dict(look=(-.9,.2) if t<b5+.9 else ((-.2-.7*bl,.6)),wide=1 if t<b5+.9 else 1.3,brows=.8*(t>b5+.9),mouth_=.5*(bl>.5)),it)
        t<b5+.4 and chip(c,t,[('1','pan di Spagna senza glutine',b1+.2),('2','tazzine di caffè',b2+.2),('500 g','mascarpone',b2+1.2),('q.b.','cacao amaro',b4+1.4)])
        if dr+.6<t<b4+.1: big(c,'BZZZZZ!',360,600,150,seg(t,dr+.6,dr+.75))
        if rl+.5<t<rl+1.8: big(c,'OPS',850,560,130,seg(t,rl+.5,rl+.7),(1,1,1),.1)
    def tt_(c,t,D,T):
        c1,c2,sq,c3,c4=[af(T,q) for q in('c1','c2','sq','c3','c4')]; bon=ease(seg(t,c1+2.4,c1+3.0)); hb=c2+.7<t; bite=sq+.2<t<sq+1.7; zc(c,t,[(sq,c3+1.0,XS+70,930,1.6)])
        def it(c): truffles(c,560,1232,8)
        def ov(c): bon>0 and bone(c,XM+190+(XD-XM-190)*bon,1090+72*bon-60*math.sin(bon*3),.3,.8) if t<c1+3.6 else None
        sqz=abs(math.sin((t-sq-.2)*2*math.pi*1.33)) if bite else 0
        rb=lambda k:truf(k,0,-34,34*(1-.0*sqz),0)
        trio(c,t,dict(apron=True,m=mo(T,t,'c2','c3') if not bite else .15+.3*sqz,mood=.7 if t<sq else -.3,look=(.6,.6) if t<sq else ((0,.3) if t<c4 else (.8,0)),R=(120,-345) if not hb else ((60,-528) if sq-.05<t<c3 else (120,-440)),propR=rb if hb else None,wide=1.1 if t<sq+.4 else 1.35,brows=(.8*(t>sq+.2),-.3*(t>c3)),sweat=t>c4),
          dict(m=mo(T,t,'c1','c4'),look=(.9,.1) if t<c2 else (-.9,0),face=.3 if t<c2 else -.4,mood=.6 if t<c2 else -.1,R=(170,-520) if t<c1+2 else ((190,-430) if t<c2 else (130,-335)),point=1 if t<c1+2 else None,L=(-130,-335) if t<c4 else (-150,-600),wide=1.3 if t>sq+.4 else 1,brows=(.8*(t>sq+.4),0)),
          dict(look=(-.8,.5) if t<c1+2.4 else ((-.7,.1) if t<sq+.3 else (-.95,-.1)),wag=c1+2.4<t<sq,wide=1.3 if t>sq+.3 else 1,ear=.5*(t>sq+.3),mouth_=.35*(c1+3.1<t<c2+.8)*abs(math.sin(t*13))),it,over=ov)
        if bite: big(c,'SQUIK!',650,560,170,seg(t%.75,0,.12) if t<sq+1.6 else 1)
    def sc(c,t,D,T): close(c,t,['LA MIA PALLINA!'],.7,True,wide=1.5,brows=1,ear=.5,mouth_=.9*ease(seg(t,.65,.8)))
    def f(c,t,D,T):
        d1,ok=af(T,'d1'),af(T,'ok'); zc(c,t,[(ok+.2,D+1,XD-130,1030,1.4)]); ho=(lambda k:truf(k,0,-32,32)) if t<d1+.2 else None
        trio(c,t,dict(apron=True,look=(.6,.6),mood=-.6,brows=(.3,-.5),tilt=.1,m=.3),dict(m=mo(T,t,'d1'),chew=t<d1-.05,mood=1,look=(0,0),R=(80,-540) if t<d1+.2 else (150,-540),L=(-130,-335),propR=ho),dict(look=(-.4,.7) if t<ok+.4 else (0,0),wag=1,tongue=.7,mouth_=.3,lid=.3*(t>ok+.4)),lambda c:(truffles(c,560,1232,9),truf(c,830,1206,38,1),[star(c,830+58*math.cos(t*3+i*1.57),1200+44*math.sin(t*3+i*1.57),20) for i in range(4)]))
        if t>ok+.4: bubble(c,560,470,['Lavata, grazie.'],seg(t,ok+.4,ok+.65),(780,830),80)
film.FN={n:globals()["tt_" if n=="t" else n] for n,_ in SCS[EPN]}
_t=globals()
def sheet(L):
    from PIL import Image
    ims=[]
    for n,cue,d in L:
        s=[x for x in TL if x[0]==n][0]; still(s[1]+s[3][cue][0]+d,f'st/{EPN}.png'); ims.append(Image.open(f'st/{EPN}.png').convert('RGB').resize((360,640)))
    for p in range(0,len(ims),10):
        g_=Image.new('RGB',(1800,1280)); [g_.paste(im,((i%5)*360,(i//5)*640)) for i,im in enumerate(ims[p:p+10])]; g_.save(f'st/{EPN}{p//10}.jpg',quality=88)
if __name__=='__main__':
    if len(sys.argv)>2 and sys.argv[2]=='sheet':
        print(EPN,round(TOTAL,1)); sheet(eval(open(f'shots_{EPN}.txt').read()))
    else:
        i=int(sys.argv[3]); n,s,D,T=TL[i]; render(round(s*FPS),round((s+D)*FPS),f'out/{EPN}{i:02d}.mp4')
