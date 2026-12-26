# sfondi e oggetti degli episodi lunghi. Area visibile: x -238..1318, y 440..1400
from rig import *; from props import *; from props3 import *; from series import *
__all__=['BGS','OGG','flash','fumo','carta','grad','sock']
BGS={}; OGG={}
def grad(k,a,b,y0=440,y1=1440):
    g=C.LinearGradient(0,y0,0,y1); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); k.set_source(g); k.paint()
def kitn(k):
    k.save(); k.translate(540,800); k.scale(1.46,1.46); k.translate(-540,-640); kitchen(k,True); k.restore(); k.set_source_rgba(.1,.1,.35,.34); k.paint()
    g=C.RadialGradient(560,560,30,560,560,620); g.add_color_stop_rgba(0,1,.85,.5,.5); g.add_color_stop_rgba(1,1,.85,.5,0); k.set_source(g); k.paint()
BGS['kitn']=dict(f=kitn,mus='LUL')
# --- Paese delle Calze Vuote
def sock(c,x,y,s,rot,k,k2='#fff3dc',patch=0,hole=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); poly(c,[(-26,-80),(26,-80),(28,-10),(50,22),(84,34),(88,62),(56,74),(4,62),(-26,28),(-30,-20)]); fs(c,hx(k),6); rr(c,-34,-96,68,30,9); fs(c,hx(k2),5)
    if patch: c.save(); c.rotate(.2); rr(c,-14,-30,32,30,4); fs(c,hx('#f2c14e'),4); c.restore()
    if hole: ell(c,62,50,13,10,INK,0); ell(c,0,-20,11,9,INK,0)
    c.restore()
SK_=('#c8372d','#4fa3b8','#f2c14e','#7fae5a','#e58aa8','#e8803a')
def calze(k):
    grad(k,'#4b2f86','#c77bc0',440,1150)
    r=random.Random(3); [ell(k,r.uniform(-240,1320),r.uniform(440,820),r.uniform(1.5,4),r.uniform(1.5,4),(1,1,.9),0,a=.8) for _ in range(70)]
    for x,y,q,col in((1090,590,86,'#ffe9b0'),(930,520,40,'#f7b8c8')): ell(k,x,y,q*1.35,q*1.35,hx(col),0,a=.18); ell(k,x,y,q,q,hx(col),5); ell(k,x-q*.3,y-q*.2,q*.18,q*.14,mix(hx(col),INK,.15),0); ell(k,x+q*.3,y+q*.3,q*.24,q*.18,mix(hx(col),INK,.15),0)
    for pts,col in(([(-240,1120),(-120,800),(-20,690),(90,840),(200,1120)],'#fdf6ff'),([(120,1120),(280,760),(380,640),(500,800),(640,1120)],'#f3e6fa'),([(620,1120),(780,820),(880,740),(1000,850),(1130,1120)],'#fdf6ff'),([(980,1120),(1140,800),(1240,720),(1330,820),(1400,1120)],'#f3e6fa')):
        k.move_to(*pts[0]); [k.line_to(*p) for p in pts[1:]]; k.close_path(); fs(k,hx(col),7); x,y=pts[2]
        k.move_to(x,y); k.line_to(x-64,y+84); k.line_to(x-34,y+72); k.line_to(x-10,y+104); k.line_to(x+18,y+74); k.line_to(x+42,y+98); k.line_to(x+66,y+84); k.close_path(); fs(k,hx('#e08a4a'),6)
    k.move_to(-260,1440); k.line_to(-260,1010); k.curve_to(100,930,420,1060,700,1000); k.curve_to(950,950,1150,1030,1340,980); k.line_to(1340,1440); k.close_path(); fs(k,hx('#3b2350'),7)
    k.move_to(1340,1060); k.curve_to(1000,1000,1010,1110,760,1110); k.curve_to(520,1110,560,1180,300,1220); k.line_to(700,1300); k.curve_to(860,1200,1050,1190,1340,1180); k.close_path(); fs(k,hx('#fbfaf4'),6); [ (k.move_to(x,y),k.curve_to(x+30,y-12,x+60,y+12,x+90,y),k.set_source_rgb(*hx('#d9d6e6')),k.set_line_width(6),k.stroke()) for x,y in((1150,1110),(960,1090),(800,1150),(1060,1150))]
    for i in range(24):
        x=-230+i*66; y=1050+30*math.sin(i*1.7)
        if 640<x<1340 and i%2: continue
        k.move_to(x,y+60); k.curve_to(x-10,y+10,x+34,y-30,x+22,y-50); k.curve_to(x+6,y-72,x-20,y-50,x-4,y-36); k.set_source_rgb(*hx('#1c1026')); k.set_line_width(13); k.set_line_cap(1); k.stroke()
    for x,h,col in((-150,300,'#e58aa8'),(700,190,'#7fd0c0')):
        limb(k,[(x,1130),(x,1130-h)],20,(1,1,1),9); [ (k.move_to(x-9,1120-q),k.line_to(x+9,1104-q),k.set_source_rgb(*hx('#e2583c')),k.set_line_width(9),k.stroke()) for q in range(0,h-30,34)]; ell(k,x,1130-h-50,72,72,hx(col),7); k.set_source_rgb(1,1,1); k.set_line_width(9)
        for q in range(26): a=q*.42; k.line_to(x+a*5.4*math.cos(a),1080-h+a*5.4*math.sin(a))
        k.stroke()
def volano(c,t,x_,q):
    for i in range(9):
        a=(t*(34+i*5)+i*190)%1700; x=-300+a if i%2 else 1380-a; y=500+(i*67)%330+22*math.sin(t*1.7+i); w=math.sin(t*9+i*2)
        for g in(-1,1): c.move_to(x,y-30); c.curve_to(x+g*30,y-60-40*w,x+g*70,y-50-50*w,x+g*78,y-20-46*w); c.curve_to(x+g*50,y-20-20*w,x+g*24,y-14,x,y-6); c.close_path(); fs(c,(1,1,1),4)
        sock(c,x,y,.56,.25*w,SK_[i%6],patch=i%3==0)
BGS['calze']=dict(f=calze,dyn=volano,mus='VAL')
def bigsock(c,x,y,t,full=0):
    c.save(); c.translate(x,y); c.rotate(.02*math.sin(t*2)); limb(c,[(0,-470),(0,-420)],8,hx('#8a7558'),6); sock(c,0,-150,2.6,0,'#c8372d')
    if full: [ell(c,a,b,q,q,hx(k),6) for a,b,q,k in((-50,-420,34,'#f2c14e'),(6,-444,38,'#7fae5a'),(56,-418,32,'#e58aa8'))]; rr(c,-24,-500,30,84,10); fs(c,(1,1,1),5)
    c.restore()
OGG['bigsock']=bigsock
def scopa(c,x,y,t,lv=0,bow=0,h=1):
    c.save(); c.translate(x,y); c.scale(h,h)
    if lv: g=C.RadialGradient(0,-80,10,0,-80,300); g.add_color_stop_rgba(0,.75,.4,1,.22*lv+.08*math.sin(t*6)); g.add_color_stop_rgba(1,.75,.4,1,0); c.set_source(g); ell(c,0,-120,300,300); c.fill()
    limb(c,[(0,-120),(0,-520)],20,hx('#a8743a'),10)
    if lv: limb(c,[(0,-150),(0,-150-370*min(1,lv/3))],14,(.86,.55+.2*math.sin(t*8),1),0)
    poly(c,[(-30,-150),(30,-150),(64,-60),(84,10),(0,18),(-84,10),(-64,-60)]); fs(c,hx('#e0a93e'),7)
    for a in(-50,-25,0,25,50): c.move_to(a*.4,-130); c.line_to(a*1.2,8); c.set_source_rgb(*hx('#a8743a')); c.set_line_width(5); c.stroke()
    rr(c,-40,-160,80,28,8); fs(c,hx('#7a2f5a'),6)
    if bow:
        for g in(-1,1): c.move_to(0,-300); c.line_to(g*70,-340); c.line_to(g*70,-260); c.close_path(); fs(c,hx('#e2583c'),6)
        ell(c,0,-300,17,17,hx('#e2583c'),6)
    if lv>=3: [star(c,90*math.cos(i*1.3+t*2),-250+210*math.sin(i*1.3+t*2),20+8*math.sin(t*7+i),1) for i in range(6)]
    c.restore()
OGG['scopa']=scopa
def lista(c,x,y,t): 
    c.save(); c.translate(x,y); c.rotate(-.05); rr(c,-70,-250,140,250,10); fs(c,hx('#fff3d6'),6); text(c,'LISTA',0,-210,32,INK,ow=0); [(c.rectangle(-48,-186+i*28,96-14*(i%3),8),c.set_source_rgb(*hx('#c8372d' if i==2 else '#9a8a72')),c.fill()) for i in range(6)]; text(c,'11!',36,-14,34,hx('#c8372d'),ow=0); c.restore()
OGG['lista']=lista
def carbone(c,x,y,t): dish(c,x,y,150); [ (poly(c,[(x+a+q*math.cos(i*1.05)*(1+.15*(i%2)),y+b+q*.8*math.sin(i*1.05)) for i in range(6)]),fs(c,hx('#2b272c'),6),ell(c,x+a-10,y+b-12,10,6,(1,1,1),0,-.4,a=.35)) for a,b,q in((-50,-30,40),(44,-28,42),(0,-70,38))]
OGG['carbone']=carbone
def befcook(c,x,y,t):
    dish(c,x,y,190); c.save(); c.translate(x,y-96); c.scale(1.1,1.1); poly(c,[(-60,70),(-70,-10),(-40,-70),(0,-86),(40,-70),(70,-10),(60,70)]); fs(c,hx('#e8b765'),7); c.move_to(-14,-10); c.curve_to(-90,0,-150,20,-168,44); c.curve_to(-120,54,-40,44,0,24); c.close_path(); fs(c,hx('#e8b765'),6); [ell(c,a,-26,7,8,hx('#4a281a'),0) for a in(-20,24)]; c.move_to(-14,44); c.curve_to(0,56,20,54,30,42); c.set_source_rgb(*hx('#4a281a')); c.set_line_width(6); c.stroke(); c.restore()
    [ell(c,x+a,y-14,30,14,hx('#e8b765'),5) for a in(-130,130)]
OGG['befcook']=befcook
def toast(c,x,y,t):
    dish(c,x,y,140); c.save(); c.translate(x,y-20); rr(c,-74,-132,148,136,18); fs(c,hx('#1d1a1c'),7); rr(c,-58,-116,116,104,10); fs(c,hx('#2f2a2c'),4); [ell(c,a,b,6,4,hx('#4a4246'),0) for a,b in((-30,-80),(20,-60),(-10,-30),(36,-96))]; c.restore()
    for i in range(4): q=(t*.5+i/4)%1; ell(c,x-50+i*34+14*math.sin(t*3+i),y-170-q*190,16+q*26,16+q*24,(.4,.4,.43),0,a=.5*(1-q))
OGG['toast']=toast
def mare(c,x,y,t):
    r=random.Random(5)
    for i in range(150): sock(c,x+r.uniform(-800,800),y-40-abs(r.gauss(0,150)),r.uniform(.6,1),r.uniform(-1.4,1.4),SK_[i%6],patch=i%4==0,hole=i%3==0)
OGG['mare']=mare
def calzini(c,x,y,t):
    for i,(a,b,q) in enumerate(((-120,-30,1.2),(-30,-50,-.3),(70,-34,.5),(130,-20,-1.2),(10,-20,1.6))): sock(c,x+a,y+b,.8,q,SK_[i],hole=1)
    c.move_to(x+150,y-110); c.line_to(x+230,y-20); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.move_to(x+150,y-110); c.line_to(x+230,y-20); c.set_source_rgb(*hx('#cfd6da')); c.set_line_width(6); c.stroke()
OGG['calzini']=calzini
def flash(col='#c58aff'):
    def f(c,t,q,dur):
        a=max(0,1-abs(q-dur*.5)/(dur*.5))**.6; c.set_source_rgba(*hx(col),a*.92); c.paint()
        r=random.Random(int(q*14))
        for i in range(5):
            x=r.uniform(100,1820); y=0; c.move_to(x,y)
            while y<1080: x+=r.uniform(-110,110); y+=r.uniform(70,170); c.line_to(x,y)
            c.set_source_rgba(1,1,.85,a); c.set_line_width(r.uniform(6,18)); c.stroke()
    return f
def fumo(c,t,q,dur):
    for i in range(26): u=(t*.35+i*.137)%1; ell(c,300+i*61%1400+40*math.sin(t+i),1080-u*1150,70+u*120,60+u*100,(.42,.41,.44),0,a=.5*(1-u))
def carta(s,s2=''):
    def f(c,t,q,dur):
        k=ease(q/.2)*(1-ease((q-dur+.15)/.15)); c.set_source_rgba(*hx('#2b3566'),k); c.paint(); text(c,s,960,560 if not s2 else 520,110,(1,.93,.7),ow=26,font='Lilita One',a=k); s2 and text(c,s2,960,640,64,(1,1,1),ow=18,a=k)
    return f
# ================= camera da letto
def quadro(k,x,y,w,h,col,f=None): rr(k,x,y,w,h,8); fs(k,hx('#c79a4a'),6); rr(k,x+14,y+14,w-28,h-28,4); fs(k,hx(col),4); f and (k.save(),k.rectangle(x+16,y+16,w-32,h-32),k.clip(),f(),k.restore())
def camera(k):
    k.set_source_rgb(*hx('#b9d3dc')); k.paint(); k.set_source_rgb(*hx('#c6dde4'))
    for i in range(-240,1400,90): k.rectangle(i,300,45,900); k.fill()
    rr(k,560,470,330,360,12); fs(k,hx('#fffaf0'),6,hx('#8a7558')); k.save(); rr(k,584,494,282,312,6); k.clip(); grad(k,'#8fa9bd','#d5dfe4',494,806); r=random.Random(2); [limb(k,[(x,y),(x-8,y+24)],3,(1,1,1),0) for x,y in((r.uniform(590,860),r.uniform(500,780)) for _ in range(34))]; ell(k,640,820,120,60,hx('#7a8f7a'),0); ell(k,820,826,110,50,hx('#6a806c'),0); k.restore(); k.set_source_rgb(*hx('#fffaf0')); k.rectangle(717,494,16,312); k.rectangle(584,640,282,14); k.fill()
    for g,x in((1,545),(-1,905)): k.move_to(x,450); k.curve_to(x+g*80,540,x+g*60,740,x+g*6,860); k.line_to(x-g*24,860); k.line_to(x-g*24,450); k.close_path(); fs(k,hx('#f2c14e'),5)
    quadro(k,1010,500,210,170,'#e8a0a8',lambda:(seby(k,1080,790,.3,1),miriam(k,1160,800,.3,1,face=0)))
    k.rectangle(-300,1190,1800,400); k.set_source_rgb(*hx('#c79468')); k.fill(); k.set_source_rgb(*hx('#a8764c')); k.set_line_width(4)
    for i in range(-300,1500,150): k.move_to(i,1190); k.line_to(i-40,1450); k.stroke()
    k.rectangle(-300,1176,1800,18); fs(k,(1,.98,.94),5)
    # testiera e cuscini
    k.move_to(-200,1200); k.line_to(-200,760); k.curve_to(-100,620,560,620,640,760); k.line_to(640,1200); k.close_path(); fs(k,hx('#a8643a'),8); k.move_to(-160,1190); k.line_to(-160,790); k.curve_to(-70,670,520,670,600,790); k.line_to(600,1190); k.close_path(); fs(k,hx('#c07c4c'),5)
    for a,b_ in((-150,-.05),(210,.05)): k.save(); k.translate(a+170,980); k.rotate(b_); rr(k,-180,-100,360,220,70); fs(k,(1,.99,.96),7); k.restore()
    rr(k,1180,980,180,230,8); fs(k,hx('#c07c4c'),6); ell(k,1210,1090,9,9,hx('#f2c14e'),4)
def letto(c):
    c.move_to(-300,1130); c.curve_to(-100,1080,60,1120,220,1096); c.curve_to(380,1080,520,1120,680,1112); c.curve_to(730,1120,744,1180,744,1250); c.line_to(744,1500); c.line_to(-300,1500); c.close_path(); fs(c,hx('#d9523c'),8)
    c.save(); c.move_to(-300,1130); c.curve_to(-100,1080,60,1120,220,1096); c.curve_to(380,1080,520,1120,680,1112); c.curve_to(730,1120,744,1180,744,1250); c.line_to(744,1500); c.line_to(-300,1500); c.close_path(); c.clip()
    for i in range(-300,800,110):
        for j in range(1190,1500,110): rr(c,i+8,j,94,94,10); c.set_source_rgb(*hx(('#f2c14e','#4fa3b8','#fff3dc','#7fae5a','#e58aa8')[(i//110*2+j//110)%5])); c.fill()
    c.restore(); c.move_to(-300,1130); c.curve_to(-100,1080,60,1120,220,1096); c.curve_to(380,1080,520,1120,680,1112); c.line_to(700,1172); c.curve_to(520,1176,380,1140,220,1156); c.curve_to(60,1176,-100,1140,-300,1186); c.close_path(); fs(c,(1,.99,.96),6)
BGS['cam']=dict(f=camera,front=letto,mus='LUL',yd=1400,sd=.9)
def bell(c,x,y,t,on=0):
    a=.35*math.sin(t*30)*on; c.save(); c.translate(x,y-110); c.rotate(a); limb(c,[(0,0),(0,-46)],16,hx('#a8643a'),9); c.move_to(-14,0); c.curve_to(-46,20,-40,70,-60,92); c.line_to(60,92); c.curve_to(40,70,46,20,14,0); c.close_path(); fs(c,hx('#f2c14e'),7); ell(c,0,98,13,11,hx('#c79a2a'),5); c.restore()
    if on: [ (c.arc(x,y-60,90+i*34,g-.5,g+.5),c.set_source_rgba(1,1,1,.8-.2*i),c.set_line_width(9),c.stroke()) for i in range(2) for g in(0,math.pi)]
OGG['bell']=bell
OGG['zuccona']=lambda c,x,y,t: pumpkin_(c,x,y-118,1.45)
def sapone(c,x,y,t):
    rr(c,x-110,y-50,130,50,12); fs(c,hx('#f2c14e'),6); rr(c,x-110,y-66,130,22,8); fs(c,hx('#7fae5a'),6); rr(c,x+40,y-150,70,150,14); fs(c,hx('#4fa3b8'),6); rr(c,x+58,y-184,34,36,6); fs(c,(1,1,1),6); text(c,'PIATTI',x+75,y-66,20,(1,1,1),ow=6); [ell(c,x-70+i*30,y-90-22*math.sin(t*2+i),13,13,(.85,.95,1),4) for i in range(4)]
OGG['sapone']=sapone
def schiuma(c,x,y,t):
    r=random.Random(4); [ell(c,x+r.uniform(-240,240),y-abs(r.gauss(0,90))+6*math.sin(t*2+i),r.uniform(20,52),r.uniform(20,48),(.95,.98,1),5) for i in range(46)]; [ell(c,x+r.uniform(-260,260),y-(t*60+i*70)%460,12,12,(.8,.92,1),3) for i in range(9)]
OGG['schiuma']=schiuma
def vassoio(c,x,y,t,olio=0):
    rr(c,x-210,y-22,420,30,12); fs(c,hx('#c79468'),7); soup(c,x-40,y-20,t); ell(c,x+130,y-34,40,10,(1,1,1),4); ell(c,x+130,y-60,9,26,hx('#e58aa8'),4)
    if olio: c.move_to(x-90,y-86); c.curve_to(x-60,y-110,x-20,y-60,x+20,y-90); c.set_source_rgb(*hx('#c9b52a')); c.set_line_width(8); c.stroke()
OGG['vassoio']=vassoio
def oliera(c,x,y,t): rr(c,x-34,y-120,68,120,20); fs(c,hx('#c9b52a'),6); rr(c,x-14,y-168,28,54,6); fs(c,hx('#c9b52a'),6); rr(c,x-18,y-186,36,22,6); fs(c,hx('#a8643a'),5); text(c,'OLIO',x,y-50,24,(1,1,1),ow=7)
OGG['oliera']=oliera
def termo(c,x,y,t,s_='38,2',col='#c8372d'):
    c.save(); c.translate(x,y); c.rotate(-.18); rr(c,-150,-26,300,52,26); fs(c,(1,1,1),7); rr(c,-60,-18,130,36,8); fs(c,hx('#cfe6c8'),4); text(c,s_,5,12,34,hx(col),ow=0); ell(c,-140,0,18,18,hx('#b8c2c8'),5); c.restore()
OGG['termo']=termo
# ================= salotto della mamma
def centro(k,x,y,r):
    for i in range(12): ell(k,x+r*math.cos(i*.524),y+r*.36*math.sin(i*.524),r*.24,r*.12,(1,1,1),3)
    ell(k,x,y,r,r*.36,(1,1,1),3)
def salotto(k):
    k.set_source_rgb(*hx('#e6d2a0')); k.paint(); r=random.Random(9)
    for i in range(16):
        for j in range(8):
            x,y=-230+i*104+(j%2)*52,470+j*96; [ell(k,x+13*math.cos(a*1.257),y+13*math.sin(a*1.257),9,9,hx('#d99a8a'),0) for a in range(5)]; ell(k,x,y,7,7,hx('#f2c14e'),0); ell(k,x+20,y+20,12,5,hx('#9ab07a'),0,.7)
    for (x,y,w,h,col,fn) in((-190,580,190,220,'#cfe0d0',lambda:miriam(k,-95,1090,.42,1,face=0)),(30,550,230,170,'#f0c8b0',lambda:(seby(k,100,860,.3,1),miriam(k,190,870,.3,1,face=0))),(40,760,140,140,'#b8d0e0',lambda:stella(k,110,960,.34,0,look=(0,0),tongue=1,mouth_=.3)),(1120,580,170,210,'#e0c8e0',lambda:miriam(k,1205,1040,.4,2,face=0,mood=1))): quadro(k,x,y,w,h,col,fn)
    rr(k,320,500,300,330,10); fs(k,(1,.98,.94),6,hx('#8a7558')); k.save(); rr(k,342,522,256,286,5); k.clip(); grad(k,'#7fbfe0','#e8f4f0',522,808); ell(k,400,830,130,70,hx('#8fae6a'),0); ell(k,560,836,110,60,hx('#7a9c5c'),0); k.restore(); k.set_source_rgb(1,.98,.94); k.rectangle(462,522,16,286); k.fill()
    for i in range(6): x=316+i*52; k.move_to(x,496); k.line_to(x+52,496); k.line_to(x+52,590); k.arc(x+26,590,26,0,math.pi); k.close_path(); fs(k,(1,1,1),4,hx('#c9b48d')); ell(k,x+26,570,9,9,hx('#e6d2a0'),2)
    k.rectangle(-300,1130,1800,400); fs(k,hx('#b8794a'),6)
    rr(k,-220,930,420,300,14); fs(k,hx('#8a4f2c'),7); rr(k,-196,960,180,240,8); fs(k,hx('#a8643a'),5); rr(k,2,960,180,240,8); fs(k,hx('#a8643a'),5); centro(k,-10,928,130); rr(k,-60,820,100,104,10); fs(k,hx('#4fa3b8'),6); [ell(k,-10+a,800-abs(a)*.4,24,24,hx(q),5) for a,q in((-44,'#e58aa8'),(0,'#f2c14e'),(44,'#e2583c'))]
def cucu(c,t,x,q):
    X,Y=965,690; k=x.get('cucu',0); u=ease(q/.25)*(1-ease((q-1.6)/.25)) if k else 0
    c.move_to(X-110,Y-60); c.line_to(X,Y-160); c.line_to(X+110,Y-60); c.close_path(); fs(c,hx('#6a3a1c'),7); rr(c,X-90,Y-64,180,190,8); fs(c,hx('#8a4f2c'),7); ell(c,X,Y+46,58,58,(1,.98,.9),6)
    for a,l in((t*.1+1,30),(t*.02,42)): c.move_to(X,Y+46); c.line_to(X+l*math.sin(a),Y+46-l*math.cos(a)); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    rr(c,X-30,Y-66,60,54,6); fs(c,hx('#2f1a0e') if u>.05 else hx('#a8643a'),5)
    if u>.05:
        s=.6+.7*u; c.save(); c.translate(X,Y-30+20*u); c.scale(s,s); ell(c,0,0,38,34,hx('#4fa3b8'),6); ell(c,-14,-8,11,13,(1,1,1),4); ell(c,14,-8,11,13,(1,1,1),4); ell(c,-14,-6,5,6,INK,0); ell(c,14,-6,5,6,INK,0); c.move_to(-9,6); c.line_to(0,24); c.line_to(9,6); c.close_path(); fs(c,hx('#f2a03a'),4); c.restore()
    w=26*math.sin(t*2.6); limb(c,[(X,Y+126),(X+w,Y+230)],5,hx('#c79a4a'),4); ell(c,X+w,Y+240,20,20,hx('#f2c14e'),5)
BGS['sal']=dict(f=salotto,dyn=cucu,mus='TAR')
def divano(c):
    rr(c,-400,1090,1900,500,60); fs(c,hx('#7a5aa0'),9); rr(c,-400,1130,1900,80,30); fs(c,hx('#8e6cb4'),6)
    for x in(-60,280,620,960): centro(c,x+60,1112,84)
BGS['sof']=dict(f=salotto,dyn=cucu,front=divano,mus='TAR')
PLN=('#e2583c','#f2c14e','#4fa3b8','#7fae5a','#e58aa8')
def pallon(c,x,y,t,n=6):
    for i in range(n):
        a,b=x+(i-(n-1)/2)*92+12*math.sin(t*1.3+i),y-430-46*(i%2)+12*math.sin(t*1.7+i*2); c.move_to(a,b+70); c.curve_to(a+10,b+160,x,y-160,x,y); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); ell(c,a,b,58,70,hx(PLN[i%5]),6); ell(c,a-20,b-26,11,18,(1,1,1),0,.4,a=.6); text(c,'Buon',a,b-2,25,(1,1,1),ow=7); text(c,'viaggio',a,b+24,25,(1,1,1),ow=7)
OGG['pallon']=pallon
def torta(c,x,y,t,cr=0,cand=0,fire=1,num=''):
    dish(c,x,y,200); c.rectangle(x-160,y-120,320,104); ell(c,x,y-16,160,36,hx('#e0a94e'),7); c.rectangle(x-160,y-116,320,100); c.set_source_rgb(*hx('#e8b765')); c.fill()
    for g in(-1,1): c.move_to(x+g*160,y-116); c.line_to(x+g*160,y-16); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    if cr: c.rectangle(x-157,y-78,314,24); c.set_source_rgb(*hx('#fff0a8')); c.fill()
    ell(c,x,y-116,160,36,hx('#fff3b8' if cr else '#d99a44'),7)
    if cr: [ell(c,x+150*math.cos(i*.524),y-116+30*math.sin(i*.524),20,14,(1,1,1),4) for i in range(12)]; num and text(c,num,x,y-104,46,hx('#c8372d'),ow=0,font='Lilita One')
    if cand:
        for i in range(5):
            a=x-90+i*45; rr(c,a-7,y-190,14,74,4); fs(c,hx(PLN[i]),4)
            if fire: q=5*math.sin(t*11+i*2); c.move_to(a,y-234+q); c.curve_to(a+20,y-206,a+12,y-190,a,y-190); c.curve_to(a-12,y-190,a-20,y-206,a,y-234+q); fs(c,hx('#ffb52e'),4); ell(c,a,y-200,5,8,(1,1,.8),0)
            else: u=(t*.8+i*.2)%1; ell(c,a+8*math.sin(t*4+i),y-200-u*80,7+u*9,7+u*8,(.75,.75,.78),0,a=.6*(1-u))
OGG['torta']=torta
def festone(c,x,y,t):
    c.move_to(x-420,y-560); c.curve_to(x-200,y-450,x+200,y-450,x+420,y-560); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    for i in range(11):
        u=(i+.5)/11; a=x-420+840*u; b=y-560+330*u*(1-u)*1.0; c.move_to(a-34,b-4); c.line_to(a+34,b-4); c.line_to(a,b+62); c.close_path(); fs(c,hx(PLN[i%5]),5)
OGG['festone']=festone
def crema(c,x,y,t): potty(c,x,y,t,'#f7dd7a')
OGG['crema']=crema
# ================= aeroporto, aereo, Parigi
def aeroporto(k):
    grad(k,'#dfe8ee','#c3d2dc'); 
    for i in range(6): x=-230+i*270; rr(k,x,460,240,470,10); fs(k,hx('#f7fafc'),6,hx('#7a8a96')); k.save(); rr(k,x+14,474,212,442,6); k.clip(); grad(k,'#6fb4dc','#e2f1f6',470,920); k.restore()
    k.save(); k.translate(650,690); k.scale(1.15,1.15); poly(k,[(-250,10),(-170,-34),(120,-34),(200,-8),(210,10),(120,30),(-170,30)]); fs(k,(1,1,1),6); k.move_to(-210,-16); k.line_to(-262,-110); k.line_to(-214,-110); k.line_to(-140,-30); k.close_path(); fs(k,hx('#e2583c'),6); k.move_to(-40,8); k.line_to(-130,100); k.line_to(-80,100); k.line_to(60,8); k.close_path(); fs(k,hx('#d5dfe6'),6); [ell(k,-130+i*36,-10,9,11,hx('#4fa3b8'),3) for i in range(8)]; k.restore()
    rr(k,620,470,420,120,12); fs(k,hx('#22304a'),7); [text(k,s,650,518+i*46,32,col,ow=0,align=0) for i,(s,col) in enumerate((('PARIGI   18:30   IN ORARIO',hx('#ffde59')),('PALERMO  18:55   ORARIO',(1,1,1))))]
    k.rectangle(-300,1000,1800,500); k.set_source_rgb(*hx('#aebcc6')); k.fill()
def nastro(c):
    rr(c,-400,1206,1900,70,20); fs(c,hx('#4a525c'),7); [ell(c,-220+i*90,1240,20,20,hx('#8a949e'),5) for i in range(18)]; c.rectangle(-400,1276,1900,300); fs(c,hx('#6f7b86'),6)
BGS['con']=dict(f=aeroporto,front=nastro,mus='SNK')
def raggi(c,x,y,t):
    c.save(); c.translate(x,y); rr(c,-300,-420,600,420,24); fs(c,hx('#39424c'),8); rr(c,-270,-392,540,340,12); fs(c,hx('#0f3040'),5); K=hx('#6fe0e8'); rr(c,-220,-330,440,250,30); c.set_source_rgba(*K,.18); c.fill_preserve(); c.set_source_rgb(*K); c.set_line_width(6); c.stroke(); rr(c,-60,-372,120,46,14); c.stroke()
    def out(f): f(); c.set_source_rgba(*K,.35); c.fill_preserve(); c.set_source_rgb(*K); c.set_line_width(5); c.stroke()
    out(lambda:rr(c,-196,-190,130,84,14)); out(lambda:rr(c,-200,-206,138,18,6)); c.move_to(-62,-176); c.line_to(-20,-176); c.stroke()
    c.save(); c.translate(150,-210); c.scale(62,54); c.new_sub_path(); c.arc(0,0,1,0,6.3); c.restore(); c.set_source_rgba(1,.7,.2,.4); c.fill_preserve(); c.set_source_rgb(1,.75,.3); c.stroke(); [ (c.save(),c.translate(150,-210),c.scale(q,54),c.new_sub_path(),c.arc(0,0,1,0,6.3),c.restore(),c.stroke()) for q in(18,42)]
    c.save(); c.translate(-10,-270); c.rotate(.12); out(lambda:rr(c,-100,-18,200,36,16)); out(lambda:rr(c,-140,-9,38,18,8)); out(lambda:rr(c,102,-9,38,18,8)); c.restore()
    for q in(-26,-9,9,26): c.move_to(20,-100); c.curve_to(20+q*1.4,-150,20+q*1.4,-190,20,-206); c.stroke()
    a=(t*260)%540; c.rectangle(-270+a,-392,8,340); c.set_source_rgba(.6,1,1,.6); c.fill(); c.restore()
OGG['raggi']=raggi
def aereo(k):
    grad(k,'#f4f1ea','#d9d3c6'); k.rectangle(-300,440,1800,60); fs(k,hx('#e6e0d4'),5); rr(k,-300,430,1800,120,30); fs(k,(1,.99,.96),6)
    for i in range(6): x=-180+i*270; ell(k,x,760,92,116,hx('#fffdf8'),7); 
    k.rectangle(-300,1010,1800,500); k.set_source_rgb(*hx('#8a98b0')); k.fill()
def cielo(c,t,x,q):
    for i in range(6):
        X=-180+i*270; c.save(); ell(c,X,760,70,92); c.clip(); g=C.LinearGradient(0,660,0,860); g.add_color_stop_rgb(0,*hx('#3f8fd0')); g.add_color_stop_rgb(1,*hx('#c8e6f4')); c.set_source(g); c.paint()
        for j in range(4): a=(j*420+i*0-t*120)%1700-300; [ell(c,a+u,790+v+(j%2)*26,w,w*.6,(1,1,1),0) for u,v,w in((0,0,60),(56,10,46),(-52,12,42))]
        c.restore(); ell(c,X,760,70,92); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for X in(210,560,930): rr(c,X-150,790,300,560,70); fs(c,hx('#3a5a9c'),8); rr(c,X-96,800,192,70,24); fs(c,(1,1,1),5)
def vassoietto(c):
    for X in(210,560,930): rr(c,X-160,1190,320,34,12); fs(c,hx('#e8e4da'),7)
    c.rectangle(-300,1224,1800,300); fs(c,hx('#2c4470'),7)
    for X in(40,400,745,1100): rr(c,X-24,1130,48,200,20); fs(c,hx('#5a6a86'),6)
BGS['aer']=dict(f=aereo,dyn=cielo,front=vassoietto,mus='SNK')
def torre(c,x,y,h,on=0,t=0,col='#6a5648'):
    c.save(); c.translate(x,y); c.scale(h/600,h/600); K=mix(hx(col),hx('#f7b84a'),on)
    if on: g=C.RadialGradient(0,-280,30,0,-280,430); g.add_color_stop_rgba(0,1,.8,.4,.5*on); g.add_color_stop_rgba(1,1,.8,.4,0); c.set_source(g); ell(c,0,-280,430,430); c.fill()
    for g in(-1,1): c.move_to(g*170,0); c.curve_to(g*110,-150,g*44,-260,g*14,-540); c.line_to(0,-540); c.line_to(0,-330); c.curve_to(g*20,-240,g*50,-150,g*100,0); c.close_path(); fs(c,K,6)
    c.arc(0,-20,84,math.pi,2*math.pi); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke(); c.arc(0,-20,84,math.pi,2*math.pi); c.set_source_rgb(*K); c.set_line_width(10); c.stroke()
    for w,yy in((116,-150),(62,-300)): rr(c,-w,yy-13,2*w,26,6); fs(c,K,6)
    limb(c,[(0,-540),(0,-600)],7,K,6)
    for i in range(9): yy=-20-i*34 if i<4 else -170-(i-4)*30; w=(140 if i<4 else 66)*(1-i*.07); c.move_to(-w,yy); c.line_to(w,yy-24); c.move_to(w,yy); c.line_to(-w,yy-24); c.set_source_rgba(*INK,.35); c.set_line_width(4); c.stroke()
    if on: r=random.Random(int(t*9)); [star(c,r.uniform(-1,1)*(150+yy*.24),yy,r.uniform(12,30),.95,(1,1,.85)) for yy in(r.uniform(-560,-10) for _ in range(22))]
    c.restore()
def tetti(k,y0=0):
    r=random.Random(6)
    for i in range(16): x=-260+i*104; h=r.uniform(90,190); k.rectangle(x,1010-h+y0,108,400); fs(k,hx(('#a9a6b2','#b8b3ba','#9a99aa')[i%3]),5); k.move_to(x-6,1010-h+y0); k.line_to(x+12,966-h+y0); k.line_to(x+96,966-h+y0); k.line_to(x+114,1010-h+y0); k.close_path(); fs(k,hx('#6f7488'),5); rr(k,x+66,936-h+y0,18,34,2); fs(k,hx('#c4694c'),4); [ (k.rectangle(x+18+q*44,1040-h+y0,24,34),k.set_source_rgb(*hx('#ffe2a0' if (i+q)%3 else '#5a5f74')),k.fill()) for q in(0,1)]
def mansarda(k):
    k.set_source_rgb(*hx('#f3e3d3')); k.paint(); k.set_source_rgb(*hx('#ecd8c4')); [ (k.rectangle(i,400,50,900),k.fill()) for i in range(-240,1400,100)]
    rr(k,300,460,560,560,10); fs(k,(1,.99,.96),7,hx('#8a7558'))
    for x,y in((-200,520),(-60,520)): quadro(k,x,y,120,150,'#cfe0ea')
    text(k,'PARIS',-70,760,64,hx('#c8372d'),ow=0,font='Lilita One')
    k.rectangle(960,560,320,16); fs(k,hx('#a8643a'),5); [ (rr(k,980+i*62,500-(i%2)*16,44,60+(i%2)*16,6),fs(k,hx(PLN[i]),5)) for i in range(5)]
    k.rectangle(-300,1010,1800,60); fs(k,hx('#b98552'),6); k.rectangle(-300,1070,1800,500); fs(k,hx('#8fa8b8'),6)
def finestra(c,t,x,q):
    on=x.get('eif',0); c.save(); c.rectangle(324,484,512,512); c.clip(); nt=x.get('sera',0); g=C.LinearGradient(0,484,0,996); a,b=(('#1b2350','#5a4a86') if nt else ('#f2a06a','#ffe0b0')); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint(); torre(c,640,980,430,on*(.75+.25*math.sin(t*7)),t); c.save(); c.translate(0,60); tetti(c); c.restore(); c.restore()
    c.set_source_rgb(1,.99,.96); c.rectangle(572,484,16,512); c.fill(); [ (c.move_to(x_,470),c.curve_to(x_+g_*110,600,x_+g_*50,800,x_+g_*4,1010),c.line_to(x_-g_*30,1010),c.line_to(x_-g_*30,470),c.close_path(),fs(c,hx('#e58aa8'),6)) for g_,x_ in((1,300),(-1,860))]
BGS['par']=dict(f=mansarda,dyn=finestra,mus='VAL')
def balcone(k):
    grad(k,'#141b44','#6a4a8c',440,1060); r=random.Random(8); [ell(k,r.uniform(-240,1320),r.uniform(440,820),r.uniform(1.5,3.6),r.uniform(1.5,3.6),(1,1,.9),0) for _ in range(90)]; ell(k,-90,560,52,52,(1,.96,.8),0); ell(k,-112,548,46,46,hx('#1c2450'),0); tetti(k,90)
def ringh(c,t,x,q):
    torre(c,1075 if not x.get('tx') else x['tx'],1130,640,.85+.15*math.sin(t*6),t); c.rectangle(-300,1040,1800,20); fs(c,hx('#2a2a34'),5)
    for i in range(24): X=-250+i*70; limb(c,[(X,1050),(X,1230)],7,hx('#2a2a34'),4); ell(c,X+35,1130,20,30); c.set_source_rgb(*hx('#2a2a34')); c.set_line_width(7); c.stroke()
def tavolino(c):
    c.rectangle(-500,1206,2300,60); fs(c,(1,.99,.96),7); c.rectangle(-500,1266,2300,400); fs(c,(1,.97,.92),6)
    for i in range(-500,1800,120): 
        for j in(1290,1370): c.rectangle(i+(j==1370)*60,j,60,80); c.set_source_rgb(*hx('#d9606a')); c.fill()
BGS['bal']=dict(f=balcone,dyn=ringh,front=tavolino,mus='VAL')
def candele(c,x,y,t): [candle(c,x+a,y,t+a) for a in(-40,40)]; 
OGG['candele']=candele
def biglietti(c,x,y,t):
    for i,a in enumerate((-.16,.12)): c.save(); c.translate(x+i*70-30,y-90); c.rotate(a); rr(c,-120,-56,240,112,10); fs(c,(1,.99,.94),6); c.rectangle(-117,-53,234,30); c.set_source_rgb(*hx('#4fa3b8')); c.fill(); text(c,'PARIGI',-20,22,44,hx('#c8372d'),ow=0,font='Lilita One'); text(c,'14 FEB',-20,46,20,INK,ow=0); c.restore()
OGG['biglietti']=biglietti
def cracker(c,x,y,t): dish(c,x,y,80); rr(c,x-24,y-38,48,30,4); fs(c,hx('#e8c078'),5); [ell(c,x+a,y-23,2.5,2.5,INK,0) for a in(-12,0,12)]
OGG['cracker']=cracker
def splat(c,x,y,t):
    for a,b,q,k in((-120,-60,46,'#4a2414'),(40,-140,60,'#a4653a'),(170,-20,40,'#fff3dc'),(-20,20,34,'#4a2414'),(230,-150,30,'#a4653a')): poly(c,[(x+a+q*(1+.3*(i%2))*math.cos(i*.7),y+b+q*(1+.3*(i%2))*math.sin(i*.7)) for i in range(9)]); fs(c,hx(k),5); limb(c,[(x+a,y+b),(x+a,y+b+q*1.8)],12,hx(k),0)
OGG['splat']=splat
OGG['cuore']=lambda c,x,y,t: [ (c.save(),c.translate(x+a+14*math.sin(t*2+a),y-(t*70+a*3)%420),c.scale(q,q),c.move_to(0,20),c.curve_to(-50,-10,-30,-46,0,-22),c.curve_to(30,-46,50,-10,0,20),fs(c,hx('#e2445c'),5),c.restore()) for a,q in((-150,1),(-60,1.4),(40,1.1),(130,1.5))]
# ================= scuola di cucina
def scuola(k):
    grad(k,'#dfe6e2','#cdd8d4'); k.set_source_rgb(*hx('#b8c8c4')); k.set_line_width(3)
    for i in range(-240,1400,80): k.move_to(i,440); k.line_to(i,1100); k.stroke()
    for j in range(440,1100,80): k.move_to(-240,j); k.line_to(1400,j); k.stroke()
    rr(k,250,470,600,330,10); fs(k,hx('#a8743a'),8); rr(k,272,492,556,286,5); fs(k,hx('#2f5a48'),5)
    for y in(560,): k.rectangle(-230,y+80,420,16); fs(k,hx('#a8643a'),5); [ (rr(k,-210+i*100,y+80-62-(i%2)*18,74,62+(i%2)*18,8),fs(k,hx(('#c8743a','#b8c2c8','#e08b3c','#98a4aa')[i]),6)) for i in range(4)]
    k.move_to(910,540); k.line_to(1300,540); k.set_source_rgb(*hx('#5a646a')); k.set_line_width(12); k.stroke()
    for i in range(5): x=940+i*80; limb(k,[(x,540),(x,600)],7,hx('#77706a'),4); ell(k,x,650,34,40,hx(('#b8c2c8','#c8743a')[i%2]),6)
    k.rectangle(-300,1080,1800,420); k.set_source_rgb(*hx('#8fa09c')); k.fill()
def lavagna(c,t,x,q):
    for i,s in enumerate(x.get('lav') or ('OGGI:','Pasta alla Norma','Silenzio!')): text(c,s,550,560+i*84,66 if i<2 else 44,(.96,.96,.9) if i!=0 else (1,.9,.55),ow=0)
def banco(c):
    c.rectangle(-500,1206,2300,64); fs(c,hx('#cfd8dc'),7); c.rectangle(-500,1270,2300,400); fs(c,hx('#9aa8ae'),6); [ (rr(c,-240+i*320,1296,290,200,12),fs(c,hx('#b4c0c6'),5),rr(c,-160+i*320,1316,130,16,8),fs(c,hx('#7a868c'),4)) for i in range(6)]
BGS['scu']=dict(f=scuola,dyn=lavagna,front=banco,mus='SNK')
def pentole(c,x,y,t,n=26):
    r=random.Random(3)
    for i in range(n):
        lv=int(((8*i+1)**.5-1)/2); 
    k=0
    for lv in range(7,0,-1):
        for i in range(lv):
            if k>=n: return
            a=x+(i-(lv-1)/2)*104; b=y-(7-lv)*74; q=hx(('#b8c2c8','#c8743a','#7a868c','#d9523c')[(k*3)%4]); rr(c,a-48,b-70,96,70,10); fs(c,q,6); rr(c,a-54,b-80,108,16,6); fs(c,mix(q,(1,1,1),.2),5); [ell(c,a+g*56,b-50,10,8,q,5) for g in(-1,1)]; ell(c,a-20,b-40,7,16,(1,1,1),0,a=.4); k+=1
OGG['pentole']=pentole
def telpan(c,x,y,t): dish(c,x,y,130); c.save(); c.translate(x,y-34); c.rotate(-.1); rr(c,-84,-34,168,64,14); fs(c,hx('#d9973c'),7); rr(c,-62,-20,118,36,6); fs(c,hx('#2c2f36'),4); r=random.Random(2); [ell(c,r.uniform(-76,76),r.uniform(-28,24),3,3,hx('#8a5418'),0) for _ in range(30)]; c.restore()
OGG['telpan']=telpan
def libroc(c,x,y,t): c.save(); c.translate(x,y-20); book(c,0,-60,230,-.3); c.restore()
OGG['libroc']=libroc
