# personaggi degli episodi lunghi: aspetto, posa di base, accessori
from rig import *; from props3 import *
_m=lambda **k:dict(dict(face=0,L=(-130,-335),R=(130,-335),wide=1.,mood=.6,brows=(0,0),lid=0,tilt=0,dx=0),**k)
_s=lambda **k:dict(dict(apron=False,face=-.2,L=(-130,-335),R=(110,-340),wide=1.,mood=.5,brows=(0,0),lid=0,tilt=0,dx=0),**k)
BASE_L=dict(B=_m(granny=True,mood=-.2,brows=(0,.25),lid=.15),C=_m(mood=.7,brows=(.3,0)),G=_m(mood=.7),H=_m(mood=.8),J=_s(mood=.2),U=_s(mood=-.1,brows=(0,.2)),N=_s(mood=.6))
PAL_L=dict(B=dict(CA='#5b4a86',SK='#3f3358',H='#cfcad4',H2='#ece8f0'),C=dict(H='#c98f3a',H2='#e8bb6a',CA='#e07f9f',SK='#8a4a78'),G=dict(H='#5a3420',H2='#7d4e30',CA='#2f8f96',SK='#5a3f7a'),H=dict(H='#2f2422',H2='#54423c',CA='#2c4f9c',SK='#223a78'),J=dict(T='#51607f',B='#8b8790'),U=dict(T='#f3f1ea',B='#4a3a30',nobeard=1),N=dict(T='#e0a02f',nobeard=1))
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
DEC=dict(B=_befana,C=_concetta,G=_mamma,H=_hostess,J=_gaston,U=_ubaldo,N=_nino)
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
WEAR=dict(milk=w_milk,colander=w_colander,scarf=w_scarf,beret=w_beret,mummy=w_mummy,choco=w_choco,party=w_party)
