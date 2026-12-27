import random
# personaggi degli episodi lunghi: aspetto, posa di base, accessori
from rig import *; from props3 import *
_m=lambda **k:dict(dict(face=0,L=(-130,-335),R=(130,-335),wide=1.,mood=.6,brows=(0,0),lid=0,tilt=0,dx=0),**k)
_s=lambda **k:dict(dict(apron=False,face=-.2,L=(-130,-335),R=(110,-340),wide=1.,mood=.5,brows=(0,0),lid=0,tilt=0,dx=0),**k)
BASE_L=dict(K=_s(mood=-.1,brows=(.2,.2)),I=_s(mood=.5),A=_m(mood=.8),X=dict(dx=0,dy=0,wide=1.,mood=0,lid=0,tilt=0),Y=dict(dx=0,wide=1.,mood=0,lid=0,tilt=0),R=dict(face=0,L=(-150,-335),R=(150,-335),wide=1.,mood=.5,tilt=0,dx=0,dy=0,hot=0,lid=0),B=_m(granny=True,mood=-.2,brows=(0,.25),lid=.15),C=_m(mood=.7,brows=(.3,0)),G=_m(mood=.7),H=_m(mood=.8),J=_s(mood=.2),U=_s(mood=-.1,brows=(0,.2)),N=_s(mood=.6))
PAL_L=dict(K=dict(T='#3a3a4c',nobeard=1),I=dict(T='#4f7fb0',B='#7a5a40'),A=dict(H='#2f2422',H2='#54423c',CA='#fdfaf4',SK='#f4efe6'),B=dict(CA='#5b4a86',SK='#3f3358',H='#cfcad4',H2='#ece8f0'),C=dict(H='#c98f3a',H2='#e8bb6a',CA='#e07f9f',SK='#8a4a78'),G=dict(H='#5a3420',H2='#7d4e30',CA='#2f8f96',SK='#5a3f7a'),H=dict(H='#2f2422',H2='#54423c',CA='#2c4f9c',SK='#223a78'),J=dict(T='#51607f',B='#8b8790'),U=dict(T='#f3f1ea',B='#4a3a30',nobeard=1),N=dict(T='#e0a02f',nobeard=1))
SCL=dict(N=.74)
def _befana(c,x,y,s,t,d,X,hy,f):
    # scialle
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-150,-520),(-70,-590),(0,-560),(70,-590),(150,-520),(168,-420),(90,-440),(0,-372),(-90,-440),(-168,-420)]); fs(c,hx('#8a5a3c'),7)
    for a,b,k in((-96,-500,'#c9a24a'),(92,-486,'#6fae9c'),(-20,-452,'#c8372d')): c.save(); c.translate(a,b); c.rotate(.2); rr(c,-24,-22,48,44,5); fs(c,hx(k),4); c.restore()
    c.restore()
    # fazzoletto
    k='#7a2f5a'; c.save(); c.translate(X,hy); c.scale(s,s); c.rotate(d.get('tilt',0))
    c.move_to(-134,60); c.curve_to(-176,-80,-120,-186,0,-186); c.curve_to(120,-186,176,-80,134,60); c.curve_to(128,-20,104,-74,56,-98); c.curve_to(20,-112,-20,-112,-56,-98); c.curve_to(-104,-74,-128,-20,-134,60); c.close_path(); fs(c,hx(k),7)
    for a,b in((-104,-70),(-66,-138),(0,-154),(66,-138),(104,-70),(-128,-8),(128,-8)): ell(c,a,b,9,9,hx('#f2c14e'),0)
    for g in(-1,1): c.move_to(0,122); c.line_to(g*52,104); c.line_to(g*46,160); c.close_path(); fs(c,hx(k),6)
    ell(c,0,126,15,13,hx(k),6)
    # naso e porro
    c.move_to(f/s-14,-2); c.curve_to(f/s-46,24,f/s-52,62,f/s-22,66); c.curve_to(f/s+6,70,f/s+30,54,f/s+16,4); c.close_path(); fs(c,mix(SKIN2,(.85,.35,.3),.35),6); ell(c,f/s-34,38,6,6,hx('#7a4a3a'),3)
    c.restore()
    if d.get('soot_',0): [ell(c,X+a*s,hy+b*s,q*s,q*.7*s,(.2,.18,.2),0,.4,a=.45) for a,b,q in((-70,20,30),(64,-20,26),(40,84,24))]
def _concetta(c,x,y,s,t,d,X,hy,f):
    for i,a in enumerate((-104,-56,0,56,104)): yy=hy+(-108-46*math.cos(a/75))*s; c.save(); c.translate(X+a*s,yy); c.rotate(a*.006); rr(c,-27*s,-21*s,54*s,42*s,16*s); fs(c,hx('#f08ab0'),6); [ell(c,(q-1)*15*s,0,3,15*s,hx('#c85a86'),0) for q in range(3)]; c.restore()
    for g in(-1,1): ell(c,X+g*118*s,hy+58*s,12*s,15*s,hx('#f2c14e'),4)
def _mamma(c,x,y,s,t,d,X,hy,f):
    for k in(-1,1): rr(c,X+k*46*s+f-41*s,hy-46*s,82*s,72*s,26*s); c.set_source_rgba(.85,.95,1,.2); c.fill_preserve(); c.set_source_rgb(*hx('#c8372d')); c.set_line_width(9*s); c.stroke()
    c.move_to(X+f-7*s,hy-14*s); c.line_to(X+f+7*s,hy-14*s); c.stroke()
    c.set_source_rgb(*hx('#d8d2d0')); c.set_line_width(11*s); c.move_to(X-10*s,hy-154*s); c.curve_to(X+50*s,hy-150*s,X+104*s,hy-110*s,X+118*s,hy-40*s); c.stroke()
    [ell(c,X+(i-4)*17*s,hy+(158+8*math.cos((i-4)*.5)*1.6)*s,9*s,9*s,(1,.98,.94),3) for i in range(9)]
def _hostess(c,x,y,s,t,d,X,hy,f):
    c.save(); c.translate(X+16*s,hy-140*s); c.rotate(.16); c.scale(s,s); rr(c,-84,-34,168,58,16); fs(c,hx('#2c4f9c'),7); rr(c,-84,2,168,18,6); fs(c,hx('#f2c14e'),4); ell(c,0,-14,15,11,hx('#f2c14e'),3); c.restore()
    c.save(); c.translate(x,y-556*s); c.scale(s,s); poly(c,[(-58,-14),(0,-26),(58,-14),(48,16),(0,24),(-48,16)]); fs(c,hx('#e2583c'),6); poly(c,[(20,6),(76,30),(60,72),(14,28)]); fs(c,hx('#e2583c'),6); c.restore()
def _stache2(c,X,hy,s,f,col,w=1.):
    for k in(-1,1): c.move_to(X+f,hy+46*s); c.curve_to(X+f+k*30*s,hy+34*s,X+f+k*60*s*w,hy+62*s,X+f+k*88*s*w,hy+34*s); c.curve_to(X+f+k*92*s*w,hy+22*s,X+f+k*78*s*w,hy+20*s,X+f+k*78*s*w,hy+30*s); c.curve_to(X+f+k*70*s*w,hy+76*s,X+f+k*24*s,hy+68*s,X+f,hy+58*s); c.close_path(); fs(c,hx(col),4)
def _gaston(c,x,y,s,t,d,X,hy,f):
    c.save(); c.translate(X-20*s,hy-112*s); c.rotate(-.14); c.scale(s,s); poly(c,[(-136,8),(-150,-40),(-60,-84),(60,-78),(130,-34),(116,10),(0,22)]); fs(c,hx('#2f3350'),7); limb(c,[(-6,-80),(2,-104)],9,hx('#2f3350'),8); c.restore(); _stache2(c,X,hy,s,f,'#6f6a72')
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-70,-574),(0,-556),(70,-574),(60,-534),(0,-516),(-60,-534)]); fs(c,hx('#c8372d'),6); c.restore()
def _ubaldo(c,x,y,s,t,d,X,hy,f):
    g=d.get('floscio',0); w=6*math.sin(t*2)
    for k in(-1,1): poly(c,[(X+k*96*s,hy-60*s),(X+k*134*s,hy-40*s),(X+k*132*s,hy+20*s),(X+k*108*s,hy+16*s)]); fs(c,hx('#4a3a30'),5)
    c.save(); c.translate(X-4*s,hy-96*s); c.scale(s,s); h=330*(1-.62*g); q=150*g
    poly(c,[(-92,0),(-98,-h*.5),(-128+q*.3,-h*.8),(-70+q+w,-h-20*(1-g)),(20+q*1.3+w,-h+18*g),(120+q*.9,-h*.8+70*g),(98,-h*.5),(92,0)]); fs(c,(1,1,1),7)
    for a in(-54,-18,18,54): c.move_to(a,-20); c.curve_to(a,-h*.4,a+q*.4,-h*.6,a*1.2+q*.7,-h*.86+30*g); c.set_source_rgba(.6,.62,.68,.5); c.set_line_width(5); c.stroke()
    rr(c,-100,-34,200,50,10); fs(c,(1,1,1),7); c.restore(); _stache2(c,X,hy,s,f,'#33261f',.86)
    c.save(); c.translate(x,y); c.scale(s,s); [ell(c,a,b,8,8,hx('#c8372d'),3) for a in(-30,30) for b in(-500,-440,-380)]; poly(c,[(-64,-572),(0,-552),(64,-572),(20,-520),(0,-508),(-20,-520)]); fs(c,hx('#c8372d'),6); c.restore()
def _nino(c,x,y,s,t,d,X,hy,f):
    c.save(); c.translate(X,hy); c.scale(s,s); c.move_to(-130,0); c.curve_to(-160,-110,-90,-186,0,-180); c.curve_to(90,-186,160,-110,130,0); c.curve_to(118,-50,96,-66,70,-84); c.line_to(40,-62); c.line_to(16,-90); c.line_to(-14,-60); c.line_to(-40,-90); c.line_to(-70,-62); c.curve_to(-100,-60,-118,-40,-130,0); c.close_path(); fs(c,hx('#3a2418'),7)
    for a in(-1,1): c.move_to(a*20-10,-172); c.line_to(a*26,-214); c.line_to(a*20+16,-172); c.close_path(); fs(c,hx('#3a2418'),5)
    [ell(c,f/s+k*(74+q*10),30+abs(q)*8,4,4,hx('#b8733f'),0) for k in(-1,1) for q in(-1,0,1)]; c.restore()
def robot(c,x,y,s,t,d,m):
    lk=d.get('look',(0,0)); hot=d.get('hot',0); off=d.get('off',0); c.save(); c.translate(x,y+6*math.sin(t*3)*(0 if off else 1)); c.scale(s,s); c.rotate(d.get('tilt',0)); M=mix(hx('#c9d6de'),hx('#e2583c'),hot*.7); K=hx('#5a6a78')
    for k,h in((-1,d.get('L',(-150,-335))),(1,d.get('R',(150,-335)))):
        sh=(k*120,-500); e,h=ik(sh,h,140,140,-k); limb(c,[sh,e,h],26,K); [ell(c,*q,20,20,hx('#f2c14e'),6) for q in(sh,e)]
        if d.get('fork') and k==1: limb(c,[h,(h[0]+20,h[1]-120)],10,hx('#aeb8be'),7); [limb(c,[(h[0]+20+g,h[1]-120),(h[0]+20+g,h[1]-170)],6,hx('#aeb8be'),5) for g in(-16,0,16)]
        c.arc(h[0],h[1],26,.6,5.7) if k==1 else c.arc(h[0],h[1],26,3.7,8.8); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke(); c.arc(h[0],h[1],26,.6,5.7) if k==1 else c.arc(h[0],h[1],26,3.7,8.8); c.set_source_rgb(*M); c.set_line_width(14); c.stroke()
    rr(c,-110,-200,220,150,30); fs(c,K,7); rr(c,-130,-560,260,370,40); fs(c,M,8); rr(c,-90,-470,180,130,16); fs(c,hx('#16323c'),6)
    v=str(d.get('voto','')) 
    if v: text(c,v,0,-378,88 if len(v)<3 else (62 if len(v)<5 else 44),hx('#6fe0e8') if not hot else hx('#ffb52e'),ow=0,font='Lilita One')
    else:
        c.move_to(-76,-405)
        for i in range(20): c.line_to(-76+i*8,-405+26*math.sin(t*9+i*.9)*(.25+m))
        c.set_source_rgb(*hx('#6fe0e8')); c.set_line_width(7); c.stroke()
    [ell(c,q,-300,13,13,hx(col) if (int(t*3)+i)%3 else mix(hx(col),(1,1,1),.6),5) for i,(q,col) in enumerate(((-56,'#e2583c'),(0,'#f2c14e'),(56,'#7fae5a')))]; rr(c,-70,-262,140,34,10); fs(c,K,5); [(c.rectangle(-56+i*20,-256,10,22),c.set_source_rgb(*INK),c.fill()) for i in range(6)]
    limb(c,[(0,-570),(0,-610)],40,K); c.translate(0,-610); c.rotate(.04*math.sin(t*2)); rr(c,-140,-190,280,190,46); fs(c,M,8); rr(c,-112,-160,224,130,30); fs(c,hx('#16323c'),6)
    for k in(-1,1):
        X=k*54+lk[0]*16; Y=-108+lk[1]*10
        if off or (t*1.1)%3.9<.1: c.move_to(X-24,Y); c.line_to(X+24,Y); c.set_source_rgb(*hx('#6fe0e8')); c.set_line_width(9); c.stroke()
        elif d.get('xx'): 
            c.set_source_rgb(*hx('#ffb52e')); c.set_line_width(10); [ (c.move_to(X-20*g,Y-20),c.line_to(X+20*g,Y+20),c.stroke()) for g in(-1,1)]
        elif d.get('cuori'): c.save(); c.translate(X,Y+6); c.scale(1.1,1.1); c.move_to(0,20); c.curve_to(-50,-10,-30,-46,0,-22); c.curve_to(30,-46,50,-10,0,20); c.set_source_rgb(*hx('#ff6f91')); c.fill(); c.restore()
        else: ell(c,X,Y,24,28*d.get('wide',1.),hx('#6fe0e8'),0); ell(c,X+lk[0]*8,Y+lk[1]*8,10,12,hx('#16323c'),0)
        if d.get('mood',.5)<0 and not off: c.move_to(X-28,Y-(30 if k==1 else 46)); c.line_to(X+28,Y-(46 if k==1 else 30)); c.set_source_rgb(*hx('#6fe0e8')); c.set_line_width(8); c.stroke()
    for i in range(9): h=6+m*34*abs(math.sin(t*22+i*1.3)); c.rectangle(-58+i*14,-52-h/2,8,h); c.set_source_rgb(*hx('#6fe0e8')); c.fill()
    limb(c,[(0,-190),(0,-240)],10,K); ell(c,0,-256,20,20,hx('#e2583c') if int(t*4)%2 else hx('#ff9a86'),6); [ (rr(c,k*150-16,-130,32,64,12),fs(c,K,6)) for k in(-1,1)]
    if hot>.4:
        for i in range(6): u=(t*.9+i/6)%1; ell(c,-120+i*48+14*math.sin(t*4+i),-230-u*190,16+u*30,16+u*26,(.35,.34,.36),0,a=.55*(1-u))
        r=random.Random(int(t*12)); [star(c,r.uniform(-190,190),r.uniform(-260,420),r.uniform(14,30),1) for _ in range(5)]
    c.restore()
def refuso(c,x,y,s,t,d,m):
    c.save(); c.translate(x,y-600*s+8*math.sin(t*2.4)); c.scale(s,s); lk=d.get('look',(0,0)); q=lambda i:1+.09*math.sin(t*3+i*1.9)
    poly(c,[(210*q(i)*math.cos(i*.524)*(1+.16*(i%2)),230*q(i+3)*math.sin(i*.524)*(1+.14*((i+1)%2))) for i in range(12)]); fs(c,hx('#2b2440'),8)
    [ell(c,a,b+14*math.sin(t*2+a),r_,r_*1.2,hx('#2b2440'),6) for a,b,r_ in((-150,240,30),(20,280,38),(150,236,24))]; ell(c,-90,-130,40,22,(1,1,1),0,-.5,.25)
    for k in(-1,1): ell(c,k*66,-40,44,50*d.get('wide',1),(1,1,.9),6); ell(c,k*66+lk[0]*18,-36+lk[1]*16,17,19,INK,0); c.move_to(k*22,-98); c.line_to(k*112,-124); c.set_source_rgb(*hx('#e2583c')); c.set_line_width(14); c.stroke()
    h=14+m*80; c.move_to(-90,60); c.curve_to(-50,60+h*.5,50,60+h*.5,90,50); c.curve_to(60,60+h*1.4,-60,60+h*1.4,-90,60); c.close_path(); fs(c,hx('#7a2f5a'),6)
    for i,(ch_,a) in enumerate((('E',0),('?',1.6),('Z',3.2),('Q',4.7))): g=t*.8+a; text(c,ch_,270*math.cos(g),-20+190*math.sin(g),64,hx(('#e2583c','#4fa3b8','#f2c14e','#7fae5a')[i]),ow=12,font='Lilita One')
    c.restore()
def _critico(c,x,y,s,t,d,X,hy,f):
    c.save(); c.translate(X,hy); c.scale(s,s); c.move_to(-128,-6); c.curve_to(-150,-120,-70,-172,20,-160); c.curve_to(100,-150,142,-90,126,-10); c.curve_to(112,-60,70,-96,-10,-98); c.curve_to(-70,-98,-112,-60,-128,-6); c.close_path(); fs(c,hx('#3a3238'),7); ell(c,f/s+46,-18,42,42); c.set_source_rgba(.8,.92,1,.25); c.fill_preserve(); c.set_source_rgb(*hx('#c79a2a')); c.set_line_width(8); c.stroke(); c.move_to(f/s+88,-10); c.curve_to(150,40,120,120,90,180); c.set_line_width(4); c.stroke(); c.restore(); _stache2(c,X,hy,s,f,'#3a3238',.7)
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-46,-574),(0,-556),(46,-574),(40,-300),(0,-290),(-40,-300)]); fs(c,(1,1,1),6); [(c.move_to(0,-540),c.line_to(g*54,-566),c.line_to(g*54,-512),c.close_path(),fs(c,hx('#c8372d'),5)) for g in(-1,1)]; c.restore()
def _idraulico(c,x,y,s,t,d,X,hy,f):
    c.save(); c.translate(X,hy); c.scale(s,s); c.move_to(-126,-58); c.curve_to(-120,-172,110,-172,118,-58); c.close_path(); fs(c,hx('#6a7a86'),7); c.move_to(20,-62); c.curve_to(90,-84,190,-70,204,-40); c.curve_to(150,-34,80,-40,20,-46); c.close_path(); fs(c,hx('#55636e'),6); c.restore(); c.save(); c.translate(x,y); c.scale(s,s); [limb(c,[(k*56,-570),(k*50,-460)],22,hx('#e0a02f'),8) for k in(-1,1)]; rr(c,-74,-470,148,150,14); fs(c,hx('#e0a02f'),6); text(c,'TUBI',0,-388,42,INK,ow=0,font='Lilita One'); c.restore()
def _sposa(c,x,y,s,t,d,X,hy,f):
    c.save(); c.translate(X,hy); c.scale(s,s); [(c.move_to(k*30,-150),c.curve_to(k*200,-120,k*210,160,k*190,330),c.line_to(k*130,300),c.curve_to(k*140,120,k*120,-40,k*30,-110),c.close_path(),c.set_source_rgba(1,1,1,.75),c.fill_preserve(),c.set_source_rgb(*INK),c.set_line_width(5),c.stroke()) for k in(-1,1)]; [ell(c,-80+i*40,-146+abs(i-2)*10,24,24,hx(('#fff','#f7b8c8')[i%2] if 0 else ('#ffffff','#f7b8c8')[i%2]),5) for i in range(5)]; c.restore()
PAL_L.update(P=dict(T='#f3ead2',B='#e8e4dc'),Q=dict(T='#2f7f7a',B='#2f2422'),W=dict(T='#fbf8f0',nobeard=1),V=dict())
BASE_L.update(P=_s(mood=.6),Q=_s(mood=.6),W=_s(mood=-.05,brows=(.2,.1)),V=_s(mood=.6))
def _miteco(c,x,y,s,t,d,X,hy,f):
    c.save(); c.translate(X,hy); c.scale(s,s); c.rotate(d.get('tilt',0))
    for g in(-1,1):
        for i in range(6): a=-.15-i*.24; c.save(); c.translate(g*134*math.cos(a),134*math.sin(a)-6); c.rotate(g*(1.1+i*.24)); ell(c,0,0,26,11,hx('#7fae5a'),4); c.restore()
    c.move_to(-96,50); c.curve_to(-120,150,-60,232,0,250); c.curve_to(60,232,120,150,96,50); c.curve_to(60,96,-60,96,-96,50); c.close_path(); fs(c,hx('#efece4'),7); [(c.move_to(a,120),c.curve_to(a+6,160,a-6,190,a*.6,214),c.set_source_rgba(.5,.5,.5,.5),c.set_line_width(5),c.stroke()) for a in(-50,-16,18,52)]; h=8+60*d.get('m',0); ell(c,f/s,96,26,h*.5+4,hx('#6a2a2a'),5); c.restore()
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-120,-560),(-60,-590),(130,-330),(120,-250)]); fs(c,hx('#c8432a'),6); c.restore()
def _emiro(c,x,y,s,t,d,X,hy,f):
    c.save(); c.translate(X,hy); c.scale(s,s); c.rotate(d.get('tilt',0)); c.move_to(-128,-30); c.curve_to(-170,-130,-90,-210,0,-206); c.curve_to(90,-210,170,-130,128,-30); c.curve_to(60,-76,-60,-76,-128,-30); c.close_path(); fs(c,hx('#fbf3dc'),7)
    for a in(-1,0,1): c.move_to(-120+a*20,-60-a*34); c.curve_to(-40,-130-a*30,50,-120-a*30,126,-60-a*20); c.set_source_rgb(*hx('#d8c08a')); c.set_line_width(6); c.stroke()
    ell(c,0,-96,17,20,hx('#2f8f96'),5); [(c.move_to(g*8+f/s,62),c.curve_to(g*40+f/s,48,g*70+f/s,60,g*80+f/s,40),c.curve_to(g*72+f/s,84,g*30+f/s,84,g*8+f/s,72),c.close_path(),fs(c,hx('#2f2422'),4)) for g in(-1,1)]; c.restore()
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-20,-560,40,300,6); fs(c,hx('#e8b84a'),6); [ell(c,0,-520+i*60,9,9,hx('#c8432a'),3) for i in range(4)]; c.restore()
def _monsu(c,x,y,s,t,d,X,hy,f):
    c.save(); c.translate(X,hy); c.scale(s,s); c.rotate(d.get('tilt',0)); rr(c,-92,-250,184,180,20); fs(c,(1,1,1),7); [(c.move_to(a,-244),c.line_to(a,-110),c.set_source_rgba(.6,.6,.65,.6),c.set_line_width(5),c.stroke()) for a in(-56,-20,18,54)]; rr(c,-104,-104,208,44,14); fs(c,(1,1,1),7); [ell(c,a,-256,52,40,(1,1,1),7) for a in(-66,66,0)]
    for g in(-1,1): c.move_to(f/s+g*4,58); c.curve_to(f/s+g*40,40,f/s+g*84,60,f/s+g*104,18); c.curve_to(f/s+g*108,64,f/s+g*50,84,f/s+g*4,68); c.close_path(); fs(c,hx('#3a2a24'),4)
    c.restore(); c.save(); c.translate(x,y); c.scale(s,s); [ell(c,g*34,-500+i*64,10,10,hx('#c79a2a'),4) for g in(-1,1) for i in range(4)]; poly(c,[(-70,-575),(0,-520),(70,-575),(40,-500),(-40,-500)]); fs(c,hx('#c8372d'),6); c.restore()
PAL_L.update(L=dict(H='#4a2c1c',H2='#6b4228',CA='#c8a03a',SK='#f4efe2')); BASE_L.update(L=_m(mood=.8))
def _carmela(c,x,y,s,t,d,X,hy,f):
    c.save(); c.translate(X,hy); c.scale(s,s); c.rotate(d.get('tilt',0)); c.move_to(-126,-20); c.curve_to(-150,-130,-80,-178,0,-176); c.curve_to(80,-178,150,-130,126,-20); c.curve_to(80,-86,-80,-86,-126,-20); c.close_path(); fs(c,hx('#c8432a'),7); [ell(c,a,b,9,9,(1,1,1),0) for a,b in((-86,-88),(-44,-128),(8,-140),(58,-122),(94,-80),(-10,-104),(36,-98))]
    for g in(-1,1): c.move_to(120,-40); c.curve_to(170,-60+g*30,186,-40+g*50,150,-30+g*30); c.close_path(); fs(c,hx('#c8432a'),6)
    c.restore()
DEC=dict(L=_carmela,P=_miteco,Q=_emiro,W=_monsu,K=_critico,I=_idraulico,A=_sposa,B=_befana,C=_concetta,G=_mamma,H=_hostess,J=_gaston,U=_ubaldo,N=_nino)
def w_milk(c,x,y,s,t):
    for k in(-1,1): c.move_to(x,y+50*s); c.curve_to(x+k*30*s,y+30*s,x+k*60*s,y+58*s,x+k*84*s,y+36*s); c.curve_to(x+k*70*s,y+84*s,x+k*24*s,y+80*s,x,y+62*s); c.close_path(); fs(c,(1,1,1),4)
    for a in(-80,-30,30,84): q=(t*.9+a*.013)%1; ell(c,x+a*s,y+(130+q*90)*s,8*s,13*s,(1,1,1),3)
def w_colander(c,x,y,s,t):
    c.save(); c.translate(x,y-70*s); c.rotate(-.12); c.scale(s,s); c.move_to(-128,10); c.curve_to(-124,-130,124,-130,128,10); c.close_path(); fs(c,hx('#b8c2c8'),7); [ell(c,a,b,6,6,hx('#5a646a'),0) for a,b in((-80,-20),(-40,-30),(0,-34),(40,-30),(80,-20),(-50,-62),(0,-70),(50,-62))]; rr(c,-142,0,284,20,10); fs(c,hx('#98a4aa'),6); c.restore()
def w_scarf(c,x,y,s,t):
    rr(c,x-104*s,y+112*s,190*s,58*s,26*s); fs(c,hx('#c8372d'),7); rr(c,x+24*s,y+150*s,52*s,130*s,12*s); fs(c,hx('#c8372d'),7); [(c.rectangle(x+k*s,y+116*s,16*s,50*s),c.set_source_rgb(1,.95,.88),c.fill()) for k in(-76,-30,16,60)]
    ell(c,x-14*s,y-150*s,70*s,40*s,hx('#bfe0f0'),7); rr(c,x-34*s,y-204*s,40*s,24*s,6); fs(c,hx('#4f8fb8'),6); c.move_to(x-120*s,y-60*s); c.curve_to(x-110*s,y-150*s,x+80*s,y-150*s,x+92*s,y-60*s); c.set_source_rgb(*hx('#5f9bb8')); c.set_line_width(14*s); c.stroke()
def w_beret(c,x,y,s,t):
    c.save(); c.translate(x+10*s,y-104*s); c.rotate(.16); c.scale(s*.9,s*.9); poly(c,[(-110,12),(-128,-34),(-40,-72),(60,-66),(116,-26),(100,14),(0,24)]); fs(c,hx('#c8372d'),7); limb(c,[(0,-68),(8,-92)],9,hx('#c8372d'),8); c.restore(); w_shades(c,x,y+4*s,s*.95,t)
def w_mummy(c,x,y,s,t):
    X=x-17*s; Y=y+712*s; c.save(); c.translate(X,Y); c.scale(s,s); cols=('#e2583c','#f2c14e','#4fa3b8','#7fae5a','#b06ab8')
    for i in range(8): yy=-590+i*52; c.move_to(-134,yy); c.curve_to(-60,yy+44,60,yy-10,136,yy+30); c.line_to(134,yy+66); c.curve_to(60,yy+30,-60,yy+84,-134,yy+42); c.close_path(); fs(c,hx(cols[i%5]),6)
    c.restore(); c.save(); c.translate(x,y-96*s); c.rotate(.05); rr(c,-126*s,-22*s,240*s,44*s,12); fs(c,hx('#f2c14e'),6); c.restore()
def w_choco(c,x,y,s,t):
    for i,(k,yy) in enumerate((('#4a2414',-150),('#a4653a',-96),('#fff3dc',-40))): poly(c,[(x-134*s,y+(yy+10)*s),(x-70*s,y+(yy-26)*s),(x+40*s,y+(yy-30)*s),(x+112*s,y+(yy+8)*s),(x+100*s,y+(yy+46)*s),(x+66*s,y+(yy+30)*s),(x+44*s,y+(yy+60)*s),(x+6*s,y+(yy+28)*s),(x-40*s,y+(yy+50)*s),(x-76*s,y+(yy+26)*s),(x-112*s,y+(yy+56)*s)]) if i<2 else None; i<2 and fs(c,hx(k),6)
    X=x-17*s; [ell(c,X+a*s,y+b*s,q*s,q*.8*s,hx(k),5) for a,b,q,k in((-70,170,40,'#fff3dc'),(50,200,50,'#a4653a'),(-20,270,46,'#4a2414'),(84,300,30,'#fff3dc'),(-96,310,34,'#a4653a'),(70,60,18,'#fff3dc'))]
def w_party(c,x,y,s,t): c.save(); c.translate(x-6*s,y-118*s); c.rotate(.1); c.move_to(-62*s,0); c.line_to(0,-170*s); c.line_to(62*s,0); c.close_path(); fs(c,hx('#4fa3b8'),7); [ell(c,a*s,b*s,11*s,11*s,hx(k),0) for a,b,k in((-24,-26,'#f2c14e'),(20,-40,'#e2583c'),(-4,-90,'#fff'if 0 else '#ffffff'))]; ell(c,0,-172*s,17*s,17*s,hx('#f2c14e'),5); c.restore()
def w_sombrero(c,x,y,s,t):
    c.save(); c.translate(x-6*s,y-92*s); c.rotate(-.05); c.scale(s,s); c.move_to(-230,-20); c.curve_to(-190,40,190,40,230,-20); c.curve_to(170,6,110,-8,96,-20); c.curve_to(80,-150,-80,-150,-96,-20); c.curve_to(-110,-8,-170,6,-230,-20); c.close_path(); fs(c,hx('#e0a93e'),7); c.move_to(-96,-30); c.curve_to(-40,-8,40,-8,96,-30); c.set_source_rgb(*hx('#c8372d')); c.set_line_width(16); c.stroke(); [ell(c,-190+i*63,14+ (6-abs(i-3)*4),9,9,hx(('#4fa3b8','#7fae5a')[i%2]),3) for i in range(7)]; c.restore()
def w_fez(c,x,y,s,t): c.save(); c.translate(x-6*s,y-104*s); c.scale(s,s); c.move_to(-70,0); c.line_to(-54,-112); c.curve_to(-20,-124,20,-124,54,-112); c.line_to(70,0); c.curve_to(30,14,-30,14,-70,0); c.close_path(); fs(c,hx('#b8322a'),7); limb(c,[(0,-118),(60,-104),(74,-30)],5,hx('#2c2422'),0); ell(c,74,-22,9,16,hx('#2c2422'),0); c.restore()
def w_cinese(c,x,y,s,t): c.save(); c.translate(x-4*s,y-76*s); c.scale(s,s); c.move_to(-196,18); c.line_to(0,-140); c.line_to(196,18); c.curve_to(110,44,-110,44,-196,18); c.close_path(); fs(c,hx('#e6c47a'),7); [ (c.move_to(0,-136),c.line_to(a,30),c.set_source_rgba(.5,.32,.12,.45),c.set_line_width(5),c.stroke()) for a in(-130,-70,0,70,130)]; c.restore()
def w_notte(c,x,y,s,t): c.save(); c.translate(x-6*s,y-90*s); c.scale(s,s); c.move_to(-112,10); c.curve_to(-100,-110,20,-150,90,-110); c.curve_to(170,-70,176,10,168,70); c.curve_to(150,10,130,-20,104,-20); c.line_to(104,10); c.close_path(); fs(c,hx('#4f8fb8'),7); rr(c,-124,-8,240,36,16); fs(c,(1,1,1),6); ell(c,168,80,22,22,(1,1,1),6); c.restore()
def w_detective(c,x,y,s,t):
    c.save(); c.translate(x-4*s,y-84*s); c.scale(s,s); c.move_to(-110,0); c.curve_to(-104,-110,104,-110,110,0); c.close_path(); fs(c,hx('#a87a4a'),7); [(c.move_to(k*70,4),c.curve_to(k*130,-6,k*190,10,k*196,34),c.curve_to(k*150,30,k*110,26,k*70,20),c.close_path(),fs(c,hx('#a87a4a'),6)) for k in(-1,1)]; [(c.move_to(a,-90+abs(a)*.4),c.line_to(a,-4),c.set_source_rgba(.35,.2,.1,.5),c.set_line_width(5),c.stroke()) for a in(-60,-20,20,60)]; ell(c,0,-92,14,10,hx('#a87a4a'),5); c.restore()
def w_snork(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-96,-64,176,86,34); c.set_source_rgba(.6,.9,1,.45); c.fill_preserve(); c.set_source_rgb(*hx('#e2583c')); c.set_line_width(16); c.stroke(); limb(c,[(110,60),(134,-40),(130,-190)],20,hx('#f2c14e'),9); c.restore()
def w_crown(c,x,y,s,t): c.save(); c.translate(x-6*s,y-108*s); c.scale(s,s); c.move_to(-90,0); [c.line_to(-90+i*30,-84 if i%2 else -34) for i in range(7)]; c.line_to(90,0); c.close_path(); fs(c,hx('#f2c14e'),7); [ell(c,a,-14,9,9,hx('#e2445c'),4) for a in(-50,0,50)]; c.restore()
def w_mic(c,x,y,s,t): c.save(); c.translate(x,y+190*s); c.scale(s,s); limb(c,[(60,60),(40,-20)],22,hx('#3a4048'),8); ell(c,34,-44,34,36,hx('#8a949e'),6); c.restore()
def w_flower(c,x,y,s,t): [ell(c,x+(82+22*math.cos(i*1.257))*s,y+(-100+22*math.sin(i*1.257))*s,16*s,16*s,hx('#e2445c'),4) for i in range(5)]; ell(c,x+82*s,y-100*s,12*s,12*s,hx('#f2c14e'),4)
def w_visiera(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-126,-58); c.curve_to(-120,-172,110,-172,118,-58); c.close_path(); fs(c,hx('#e2583c'),7); c.move_to(20,-62); c.curve_to(90,-84,190,-70,204,-40); c.curve_to(150,-34,80,-40,20,-46); c.close_path(); fs(c,hx('#b8412a'),6); ell(c,20,-110,22,22,(1,1,1),5); c.restore()
def w_aereo(c,x,y,s,t):
    c.save(); c.translate(x+10*s,y-120*s); c.rotate(.12+.03*math.sin(t*6)); c.scale(s,s); poly(c,[(-120,20),(110,-60),(20,34)]); fs(c,hx('#f0dcae'),6); poly(c,[(-120,20),(110,-60),(-30,-54)]); fs(c,hx('#fff0c8'),6); poly(c,[(-40,10),(20,34),(-20,54)]); fs(c,hx('#d8c08a'),5); c.restore()
def w_farina(c,x,y,s,t):
    r=random.Random(3); [ell(c,x+r.uniform(-120,120)*s,y+r.uniform(-130,100)*s,r.uniform(14,34)*s,r.uniform(10,22)*s,(1,1,1),0,a=.8) for _ in range(22)]
def w_miner(c,x,y,s,t,on=0):
    c.move_to(x-140*s,y-60*s); c.curve_to(x-130*s,y-196*s,x+118*s,y-196*s,x+128*s,y-60*s); c.close_path(); fs(c,hx('#f2b63c'),7); rr(c,x-156*s,y-72*s,300*s,24*s,10*s); fs(c,hx('#d8952a'),6); ell(c,x-4*s,y-116*s,32*s,30*s,hx('#5a626c'),6); ell(c,x-4*s,y-116*s,22*s,20*s,(1,.97,.7) if on else (.7,.72,.74),4)
def w_minero(c,x,y,s,t): w_miner(c,x,y,s,t,1); g=C.RadialGradient(x,y-10*s,10,x,y-10*s,210*s); g.add_color_stop_rgba(0,1,.97,.6,.62); g.add_color_stop_rgba(1,1,.95,.5,0); c.set_source(g); c.arc(x,y-10*s,210*s,0,7); c.fill()
def w_cionaso(c,x,y,s,t): ell(c,x+4*s,y+18*s,19*s,14*s,hx('#6b3d22'),5); ell(c,x+22*s,y+52*s,11*s,8*s,hx('#6b3d22'),4)
def w_spia(c,x,y,s,t): import props3; props3.w_shades(c,x,y,s,t); props3.w_stache(c,x,y,s,t)
WEAR=dict(cionaso=w_cionaso,spia=w_spia,miner=w_miner,minero=w_minero,aereo=w_aereo,farina=w_farina,visiera=w_visiera,detective=w_detective,snork=w_snork,crown=w_crown,mic=w_mic,flower=w_flower,sombrero=w_sombrero,fez=w_fez,cinese=w_cinese,notte=w_notte,milk=w_milk,colander=w_colander,scarf=w_scarf,beret=w_beret,mummy=w_mummy,choco=w_choco,party=w_party)
