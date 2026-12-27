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
# ================= giro del mondo
def casette(k,y,cols,n=9,seed=2,h0=120):
    r=random.Random(seed)
    for i in range(n): x=-250+i*180; h=r.uniform(h0,h0+80); k.rectangle(x,y-h,172,h+200); fs(k,hx(cols[i%len(cols)]),6); k.rectangle(x-6,y-h-14,184,18); fs(k,hx('#c4694c'),5); [(rr(k,x+26+q*76,y-h+34,44,56,20 if len(cols)%2 else 4),fs(k,hx('#5a4a5a'),5)) for q in(0,1)]
def venez(k):
    grad(k,'#5fb8e8','#d8f0e0',440,1000); ell(k,1120,560,62,62,(1,.93,.55),0)
    for pts,col in(([(-260,1100),(-260,640),(120,620),(190,700),(230,1100)],'#5f8f5a'),([(150,1100),(210,660),(560,600),(700,680),(760,1100)],'#4f7f52'),([(680,1100),(740,760),(1000,700),(1340,740),(1340,1100)],'#6a9c60')): k.move_to(*pts[0]); [k.line_to(*p) for p in pts[1:]]; k.close_path(); fs(k,hx(col),7)
    k.rectangle(366,622,44,430); fs(k,(1,1,1),5); [(k.move_to(376+i*12,640),k.line_to(374+i*12,1040),k.set_source_rgba(.6,.8,.95,.8),k.set_line_width(4),k.stroke()) for i in range(3)]; [ell(k,388+a,1046,44,24,(1,1,1),0,a=.9) for a in(-40,0,40)]
    casette(k,1130,('#f2c14e','#e58aa8','#4fa3b8','#e8803a','#7fae5a'),h0=60)
    for x,h in((-190,440),(1010,400),(1270,470)):
        limb(k,[(x,1200),(x+20,1200-h*.5),(x-6,1200-h)],24,hx('#a87a4a'),9)
        for i in range(8): q=i*.785; k.move_to(x-6,1200-h); k.curve_to(x+80*math.cos(q),1140-h+60*math.sin(q),x+130*math.cos(q),1180-h+70*math.sin(q),x+150*math.cos(q),1240-h+80*math.sin(q)); k.curve_to(x+100*math.cos(q),1200-h+60*math.sin(q),x+50*math.cos(q),1190-h+30*math.sin(q),x-6,1200-h); fs(k,hx('#3f8f4a'),4)
def pappag(c,t,x,q):
    for i in range(3):
        a=(t*(70+i*20)+i*600)%1800-350; y=540+i*50+18*math.sin(t*3+i); w=math.sin(t*12+i); c.save(); c.translate(a,y); poly(c,[(-40,0),(0,-18),(34,-10),(44,4),(10,16),(-60,20)]); fs(c,hx(('#e2583c','#4fa3b8','#f2c14e')[i]),5); c.move_to(-10,-6); c.line_to(-4,-50*w); c.line_to(18,-4); c.close_path(); fs(c,hx('#2f8f6a'),5); ell(c,30,-6,4,4,INK,0); c.restore()
BGS['ven']=dict(f=venez,dyn=pappag,mus='VAL')
def maroc(k):
    grad(k,'#f2a65a','#fbe0a8',440,1050); ell(k,200,640,90,90,(1,.95,.7),0)
    for y,col,a,p in((900,'#e8b060',60,.3),(980,'#dc9c48',46,1.7),(1070,'#cf8a3a',36,3.1)):
        k.move_to(-260,1440); k.line_to(-260,y); [k.line_to(i,y+a*math.sin(i*.006+p)) for i in range(-260,1341,20)]; k.line_to(1340,1440); k.close_path(); fs(k,hx(col),6)
    k.save(); k.translate(960,960); [ (k.rectangle(x,-h,w,h+60),fs(k,hx(c_),6)) for x,h,w,c_ in((-200,170,150,'#e6c49a'),(-60,300,90,'#f0d3a8'),(40,200,190,'#e6c49a'),(230,150,120,'#dcb688'))]; ell(k,-15,-300,46,46,hx('#4fa3b8'),6); k.rectangle(-60,-300,90,60); fs(k,hx('#f0d3a8'),6)
    for x,h in((-150,90),(100,120),(280,80)): k.move_to(x-28,60); k.line_to(x-28,-h+30); k.arc(x,-h+30,28,math.pi,0); k.line_to(x+28,60); k.close_path(); fs(k,hx('#6a4a3a'),5)
    k.restore(); 
    for i in range(5): x=-200+i*330; k.move_to(x,440); k.line_to(x,560+20*(i%2)); k.set_source_rgb(*INK); k.set_line_width(4); k.stroke(); poly(k,[(x-34,600),(x,560),(x+34,600),(x+26,660),(x,684),(x-26,660)]); fs(k,hx(('#c8372d','#4fa3b8','#7a5aa0')[i%3]),6); ell(k,x,624,13,20,(1,.9,.5),0)
BGS['mar']=dict(f=maroc,mus='SNK')
def camel(c,x,y,t,mast=1):
    c.save(); c.translate(x,y); K=hx('#d9a860'); q=6*math.sin(t*9)*mast; limb(c,[(-40,60),(-10,-120),(30,-260)],70,K,12); poly(c,[(-10,-330),(60,-372),(130,-330),(196,-286),(200,-236),(150,-214+q),(80,-226),(10,-250)]); fs(c,K,7); [ (c.move_to(6+k*34,-344),c.line_to(-6+k*34,-396),c.line_to(34+k*34,-352),c.close_path(),fs(c,K,6)) for k in(0,1)]
    eye(c,92,-312,18,20,(.6,.3),0,1.,lid=.45,lidc=K); ell(c,184,-264,5,7,INK,0); c.move_to(130,-232+q*.5); c.curve_to(150,-222+q,176,-226+q,196,-244+q); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); [ell(c,-26+i*4,-60-i*60,16,13,hx(('#c8372d','#f2c14e')[i%2]),4) for i in range(3)]; c.restore()
OGG['camel']=camel
def cina(k):
    grad(k,'#f4b8a8','#fdeed8',440,1050); ell(k,980,620,74,74,hx('#e8604a'),0)
    for y,col,a,p,f in((830,'#a8c0b0',90,.2,.007),(930,'#86a890',70,2.2,.008),(1040,'#628f6c',50,4.,.006)): k.move_to(-260,1440); k.line_to(-260,y); [k.line_to(i,y-a*abs(math.sin(i*f+p))) for i in range(-260,1341,16)]; k.line_to(1340,1440); k.close_path(); fs(k,hx(col),6)
    P=[(-260,900),(-60,820),(140,890),(330,800),(520,880),(700,810),(900,900),(1100,830),(1340,900)]
    for (a,b),(d,e) in zip(P,P[1:]):
        k.move_to(a,b); k.line_to(d,e); k.line_to(d,e+64); k.line_to(a,b+64); k.close_path(); fs(k,hx('#cbb89a'),6)
        for j in range(5): u=j/5+.05; k.rectangle(a+(d-a)*u,b+(e-b)*u-18,20,18); fs(k,hx('#cbb89a'),4)
    for a,b in P[1::2]: k.rectangle(a-44,b-70,88,150); fs(k,hx('#bda784'),6); k.rectangle(a-54,b-84,108,18); fs(k,hx('#a8916c'),5); rr(k,a-14,b-40,28,40,14); fs(k,hx('#5a4a3a'),4)
def lant(c,t,x,q):
    for i in range(7):
        X=-190+i*230; c.save(); c.translate(X,430); c.rotate(.07*math.sin(t*1.6+i)); limb(c,[(0,0),(0,110)],4,INK,0); ell(c,0,170,58,50,hx('#d42f2f'),6); [ell(c,0,170,w,50) or (c.set_source_rgba(.45,.05,.05,.5),c.set_line_width(4),c.stroke()) for w in(20,40)]; rr(c,-26,112,52,16,5); fs(c,hx('#f2c14e'),5); rr(c,-26,212,52,16,5); fs(c,hx('#f2c14e'),5); [limb(c,[(a,230),(a,270)],4,hx('#f2c14e'),0) for a in(-12,0,12)]; c.restore()
BGS['cin']=dict(f=cina,dyn=lant,mus='LUL')
def messico(k):
    grad(k,'#4fb0d8','#ffe6b0',440,1050)
    for pts,col in(([(-260,1100),(-100,780),(60,700),(220,800),(420,1100)],'#c98a6a'),([(700,1100),(860,820),(1000,720),(1150,830),(1340,1100)],'#b87a5e')): k.move_to(*pts[0]); [k.line_to(*p) for p in pts[1:]]; k.close_path(); fs(k,hx(col),7)
    k.rectangle(-300,1040,1800,400); fs(k,hx('#e8c07a'),6)
    for i in range(6): w=300-i*44; k.rectangle(540-w/2-60,1040-(i+1)*42,w+120,42); fs(k,hx(('#d8b88a','#cba878')[i%2]),5)
    k.rectangle(510,740,60,50); fs(k,hx('#a8885c'),5)
    for x,h in((-150,380),(1230,420)):
        limb(k,[(x,1160),(x,1160-h)],64,hx('#4f9a5a'),12); [limb(k,[(x,1160-h*.4-20*g),(x+g*92,1160-h*.4-20*g),(x+g*96,1160-h*.75)],42,hx('#4f9a5a'),12) for g in(-1,1)]; [limb(k,[(x+a,1180-h+20),(x+a,1140)],4,hx('#2f6f3a'),0) for a in(-14,0,14)]; ell(k,x,1124-h,18,14,hx('#e58aa8'),5)
def papel(c,t,x,q):
    c.move_to(-260,470); [c.line_to(i,470+36*abs(math.sin((i+260)*.0066))) for i in range(-260,1341,20)]; c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for i in range(13):
        X=-240+i*122; Y=474+36*abs(math.sin((X+320)*.0066)); c.save(); c.translate(X,Y); c.rotate(.06*math.sin(t*2.4+i)); c.move_to(0,0); c.line_to(104,0); c.line_to(104,96); [c.line_to(104-j*13,96+(12 if j%2 else 0)) for j in range(1,9)]; c.close_path(); fs(c,hx(('#e2583c','#f2c14e','#4fa3b8','#7fae5a','#e58aa8','#7a5aa0')[i%6]),4); [ell(c,a,b,9,9,(1,1,1),0,a=.8) for a,b in((30,34),(74,34),(52,58),(30,80),(74,80))]; c.restore()
BGS['mes']=dict(f=messico,dyn=papel,mus='TAR')
def arepas(c,x,y,t,n=4,ch=1):
    dish(c,x,y,200)
    for i,(a,b) in enumerate(((-90,-22),(90,-22),(0,-34),(0,-92))[:n]):
        ell(c,x+a,y+b,78,30,hx('#f0d9a0'),6); 
        if ch: c.move_to(x+a-72,y+b-14); c.curve_to(x+a-40,y+b+16,x+a+40,y+b+16,x+a+72,y+b-14); c.line_to(x+a+70,y+b-26); c.line_to(x+a-70,y+b-26); c.close_path(); fs(c,hx('#ffd45e'),4); limb(c,[(x+a+30,y+b),(x+a+32,y+b+24+4*math.sin(t*2+i))],9,hx('#ffd45e'),4)
        ell(c,x+a,y+b-26,76,28,hx('#f7e6b8'),6); [ell(c,x+a+q,y+b-28+(q%3)*3,13,6,hx('#c98a3e'),0,a=.7) for q in(-36,-6,28)]
OGG['arepas']=arepas
def filante(c,t,q,dur):
    u=ease(q/(dur*.7)); [ (c.move_to(980-60+i*18,760),c.curve_to(980+i*10,760-120*u,1120+i*8,560,1230+i*6,500),c.set_source_rgb(*INK),c.set_line_width(24),c.stroke(),c.move_to(980-60+i*18,760),c.curve_to(980+i*10,760-120*u,1120+i*8,560,1230+i*6,500),c.set_source_rgb(*hx('#ffd45e')),c.set_line_width(14),c.stroke()) for i in range(int(1+6*u))]
def cuscus(c,x,y,t,v=1):
    c.move_to(x-200,y-50); c.curve_to(x-170,y+6,x+170,y+6,x+200,y-50); c.close_path(); fs(c,hx('#4fa3b8'),7); ell(c,x,y-50,200,34,hx('#2f7f96'),6); poly(c,[(x-170,y-52),(x-90,y-118),(x,y-146),(x+90,y-118),(x+170,y-52),(x,y-34)]); fs(c,hx('#f2cf72'),6); r=random.Random(3); [ell(c,x+a,y-54-(1-abs(a)/170)*r.uniform(0,80),4,4,hx('#c9953a'),0) for a in(r.uniform(-150,150) for _ in range(70))]
    if v: [ (c.save(),c.translate(x+a,y-b),c.rotate(q),rr(c,-26,-10,52,20,9),fs(c,hx(k),4),c.restore()) for a,b,q,k in((-80,96,.5,'#f08a3a'),(-20,140,-.3,'#7fae5a'),(50,128,.7,'#f08a3a'),(96,86,-.4,'#7fae5a'))]; [ell(c,x+a,y-b,10,10,hx('#e8c078'),4) for a,b in((-46,118),(18,112),(74,104),(-108,72),(0,80))]
OGG['cuscus']=cuscus
def ravioli(c,x,y,t,s_=0):
    for g in(0,): ell(c,x,y-6,200,34,hx('#a87a4a'),7); c.rectangle(x-200,y-66,400,60); c.set_source_rgb(*hx('#d9b070')); c.fill(); [ (c.move_to(x+k*200,y-66),c.line_to(x+k*200,y-6),c.set_source_rgb(*INK),c.set_line_width(7),c.stroke()) for k in(-1,1)]; [limb(c,[(x-200+i*40,y-60),(x-200+i*40,y-4)],4,hx('#a87a4a'),0) for i in range(1,10)]; ell(c,x,y-66,200,38,hx('#e8c88a'),7); ell(c,x,y-66,176,30,hx('#7fae5a'),4)
    if s_: [sock(c,x+a,y-100,.72,q,'#fbf2dc','#fbf2dc') for a,q in((-100,-.5),(0,.2),(100,.6))]; return
    for a,b in((-110,-72),(0,-66),(110,-72),(-56,-94),(56,-94)): c.move_to(x+a-52,y+b+10); c.curve_to(x+a-46,y+b-52,x+a+46,y+b-52,x+a+52,y+b+10); c.curve_to(x+a+20,y+b+20,x+a-20,y+b+20,x+a-52,y+b+10); fs(c,hx('#fbf2dc'),6); [ (c.move_to(x+a+q,y+b-30+abs(q)*.4),c.line_to(x+a+q*.8,y+b-14+abs(q)*.3),c.set_source_rgb(*hx('#c9b48d')),c.set_line_width(5),c.stroke()) for q in(-28,-10,10,28)]
    [ell(c,x-90+i*60+12*math.sin(t*2+i),y-150-90*((t*.5+i/4)%1),18,26,(1,1,1),0,a=.45*(1-(t*.5+i/4)%1)) for i in range(4)]
OGG['ravioli']=ravioli
def tacos(c,x,y,t,n=3):
    dish(c,x,y,215)
    for i in range(n):
        a=x-124+i*124; [ell(c,a+q,y-92-(j%2)*12,20,17,hx(k),5) for j,(q,k) in enumerate(((-52,'#7fae5a'),(-28,'#a8562e'),(-4,'#e2583c'),(22,'#a8562e'),(46,'#7fae5a')))]; c.move_to(a-80,y-10); c.curve_to(a-84,y-110,a+84,y-110,a+80,y-10); c.close_path(); fs(c,hx('#f2c14e'),7); [ell(c,a+q,y-34-w,6,4,hx('#c98a3e'),0) for q,w in((-40,6),(-6,30),(30,14),(8,2))]
OGG['tacos']=tacos
def pepe(c,x,y,t): c.save(); c.translate(x,y-60); c.rotate(-.4+.05*math.sin(t*9)); c.move_to(-90,-10); c.curve_to(-60,-50,50,-40,110,30); c.curve_to(60,20,-40,40,-90,20); c.close_path(); fs(c,hx('#d42f2f'),7); c.move_to(-88,4); c.curve_to(-112,-6,-120,-30,-112,-46); c.set_source_rgb(*hx('#4f8f45')); c.set_line_width(15); c.stroke(); ell(c,-20,-14,34,7,(1,1,1),0,.1,.5); c.restore()
OGG['pepe']=pepe
def pacco(c,x,y,t,ap=0): rr(c,x-150,y-210,300,210,8); fs(c,hx('#c79468'),8); c.rectangle(x-22,y-206,44,202); c.set_source_rgb(*hx('#e6d2a0')); c.fill(); text(c,'FRAGILE',x-2,y-90,46,hx('#c8372d'),ow=0,font='Lilita One'); text(c,'(e permaloso)',x,y-50,26,INK,ow=0); [c.restore() for _ in ()]
OGG['pacco']=pacco
def pc(c,x,y,t): rr(c,x-150,y-200,300,190,14); fs(c,hx('#3a4048'),7); rr(c,x-134,y-186,268,162,6); fs(c,hx('#cfeaf2'),4); text(c,'CONCORSO',x,y-138,38,hx('#c8372d'),ow=0,font='Lilita One'); text(c,'4 Paesi, 4 piatti',x,y-100,28,INK,ow=0); rr(c,x-70,y-78,140,40,20); fs(c,hx('#7fae5a'),4); text(c,'ISCRITTI!',x,y-49,24,(1,1,1),ow=6); rr(c,x-190,y-14,380,20,8); fs(c,hx('#5a626c'),6)
OGG['pc']=pc
def zzz(c,t,q,dur): [bz(c,900+i*90+30*math.sin(t*2+i),560-((t*120+i*120)%480),90+i*10) for i in range(4)]
def bz(c,x,y,z): text(c,'Z',x,y,z,(1,1,1),ow=20,font='Lilita One')
def onde(c,t,q,dur):
    a=min(1,q/.4)*min(1,(dur-q)/.4)
    for i in range(14): c.arc(960,540,((q*700+i*110)%1540),0,6.3); c.set_source_rgba(*hx(('#8ad0f0','#f7b8c8','#ffe08a','#b8a0f0')[i%4]),a*.75); c.set_line_width(56); c.stroke()
def cartello(s,s2):
    def f(c,t,q,dur):
        k=back(q/.35)*(1 if q<2.2 else max(0,1-(q-2.2)/.3))
        if k>.02: c.save(); c.translate(430,250); c.scale(k,k); c.rotate(-.04); rr(c,-340,-120,680,230,40); fs(c,(1,.98,.92),9); text(c,s,0,-10,96,hx('#c8372d'),ow=0,font='Lilita One'); text(c,s2,0,66,48,INK,ow=0); c.restore()
    return f
__all__+=['filante','zzz','onde','cartello']
# ================= altri episodi
def pagina(k):
    k.set_source_rgb(*hx('#fdf5e2')); k.paint(); k.set_source_rgb(*hx('#d8e4ee')); k.set_line_width(4)
    for y in range(470,1440,54): k.move_to(-240,y); k.line_to(1340,y); k.stroke()
    k.move_to(-120,440); k.line_to(-120,1440); k.set_source_rgb(*hx('#e8a0a0')); k.stroke()
    for ch,x,y,z,a,col in(('R',30,820,330,-.15,'#e2583c'),('I',250,700,260,.1,'#4fa3b8'),('C',420,860,300,.12,'#f2c14e'),('E',700,740,280,-.1,'#7fae5a'),('T',930,870,320,.14,'#e58aa8'),('A',1170,720,280,-.12,'#7a5aa0')): k.save(); k.translate(x,y); k.rotate(a); text(k,ch,0,0,z,mix(hx(col),(1,1,1),.35),ow=22,font='Lilita One'); k.restore()
    k.move_to(-260,1060); [k.line_to(i,1060+34*math.sin(i*.008)) for i in range(-260,1341,20)]; k.line_to(1340,1440); k.line_to(-260,1440); k.close_path(); fs(k,hx('#f4e2b8'),6); [(k.save(),k.translate(x,1090),k.rotate(a),rr(k,-90,-26,180,40,18),fs(k,hx('#b8c2c8'),6),ell(k,120,-8,56,40,hx('#b8c2c8'),6),k.restore()) for x,a in((-60,-.2),(1040,.2))]
def lettere(c,t,x,q):
    for i in range(12): a=(t*(28+i*3)+i*150)%1700-300; text(c,'zuccherosalefarina'[i],a,520+(i*53)%260+16*math.sin(t*2+i),46,mix(hx('#6a5a4a'),(1,1,1),.3),ow=0,font='Lilita One')
BGS['pag']=dict(f=pagina,dyn=lettere,mus='LUL')
def ristor(k):
    grad(k,'#7a2f3a','#a84a50'); [ (k.rectangle(i,440,46,700),k.set_source_rgba(1,.9,.8,.07),k.fill()) for i in range(-240,1400,92)]
    rr(k,330,570,440,150,20); fs(k,hx('#2f3a34'),8); text(k,'DA SEBY',550,652,84,hx('#ffde59'),ow=0,font='Lilita One'); text(k,'cucina quasi sicura',550,698,34,(1,1,1),ow=0)
    for x in(-150,1010): rr(k,x,560,240,300,120); fs(k,hx('#c79a4a'),7); rr(k,x+18,578,204,264,102); k.save(); k.clip_preserve(); grad(k,'#24305c','#5a4a86',560,860); k.restore(); k.set_source_rgb(*INK); k.set_line_width(5); k.stroke(); ell(k,x+150,650,26,26,(1,.95,.75),0)
    k.rectangle(-300,1080,1800,400); fs(k,hx('#6a3a2a'),6)
def lampade(c,t,x,q):
    for X in(-60,290,800,1160): limb(c,[(X,440),(X,560)],5,INK,0); g=C.RadialGradient(X,620,10,X,620,230); g.add_color_stop_rgba(0,1,.85,.45,.5); g.add_color_stop_rgba(1,1,.85,.45,0); c.set_source(g); ell(c,X,620,230,230); c.fill(); c.move_to(X-60,612); c.curve_to(X-50,550,X+50,550,X+60,612); c.close_path(); fs(c,hx('#e8a94a'),6)
BGS['ris']=dict(f=ristor,dyn=lampade,front=tavolino,mus='VAL')
def giardino(k):
    grad(k,'#7fc4ea','#dff2ea',440,1000); ell(k,1150,560,64,64,(1,.95,.65),0)
    for y,col,a,p in((880,'#a8cf8a',50,.4),(960,'#8fbf6e',40,2.),(1050,'#74a854',26,3.6)): k.move_to(-260,1440); k.line_to(-260,y); [k.line_to(i,y+a*math.sin(i*.006+p)) for i in range(-260,1341,20)]; k.line_to(1340,1440); k.close_path(); fs(k,hx(col),6)
    for x,h in((-150,330),(1230,360)): limb(k,[(x,1130),(x,1130-h*.5)],34,hx('#9a7048'),10); [ell(k,x+a,1130-h+b,q,q*.9,hx('#5f9a4a'),6) for a,b,q in((-70,60,80),(70,60,80),(0,0,96))]; [ell(k,x+a,1130-h+b,11,11,hx('#f7b8c8'),3) for a,b in((-60,40),(30,-20),(70,70),(-10,60),(-30,-30))]
    r=random.Random(4); [ell(k,r.uniform(-230,1310),r.uniform(1060,1200),8,8,hx(('#ffffff','#f2c14e','#e58aa8')[i%3]),3) for i in range(60)]
def nuvole(c,t,x,q):
    for i in range(4): a=(t*14+i*460)%1900-400; [ell(c,a+u,520+(i%2)*60+v,w,w*.6,(1,1,1),0,a=.92) for u,v,w in((0,0,70),(64,12,50),(-60,14,46))]
BGS['gia']=dict(f=giardino,dyn=nuvole,mus='TAR')
def arco(k):
    giardino(k); 
    k.arc(540,900,330,math.pi,0); k.set_source_rgb(*INK); k.set_line_width(46); k.stroke(); k.arc(540,900,330,math.pi,0); k.set_source_rgb(1,1,1); k.set_line_width(32); k.stroke(); [ (limb(k,[(x,900),(x,1230)],32,(1,1,1),14)) for x in(210,870)]
    for i in range(22): g=math.pi+i*math.pi/21; x,y=540+330*math.cos(g),900+330*math.sin(g); [ell(k,x+17*math.cos(j*1.257),y+17*math.sin(j*1.257),13,13,hx(('#f7b8c8','#ffffff','#e2445c')[i%3]),3) for j in range(5)]; ell(k,x,y,9,9,hx('#f2c14e'),2)
BGS['noz']=dict(f=arco,dyn=nuvole,front=tavolino,mus='VAL')
def spiaggia(k):
    grad(k,'#4fb0e0','#cdeef6',440,820); ell(k,1120,560,70,70,(1,.95,.55),0); k.rectangle(-300,800,1800,300); g=C.LinearGradient(0,800,0,1060); g.add_color_stop_rgb(0,*hx('#1f7fb0')); g.add_color_stop_rgb(1,*hx('#5fd0d0')); k.set_source(g); k.fill()
    k.move_to(-260,1440); k.line_to(-260,1040); [k.line_to(i,1040+16*math.sin(i*.012)) for i in range(-260,1341,20)]; k.line_to(1340,1440); k.close_path(); fs(k,hx('#f2d9a0'),6); r=random.Random(3); [ell(k,r.uniform(-240,1320),r.uniform(1070,1300),3,3,hx('#d0b070'),0) for _ in range(160)]
    for x,a,b_ in((-120,'#e2583c','#ffffff'),(1180,'#4fa3b8','#fff3dc')):
        limb(k,[(x,1200),(x,660)],14,(1,1,1),10)
        for i in range(6): g0,g1=math.pi+i*math.pi/6,math.pi+(i+1)*math.pi/6; k.move_to(x,700); k.line_to(x+220*math.cos(g0),740+150*math.sin(g0)); k.line_to(x+220*math.cos(g1),740+150*math.sin(g1)); k.close_path(); fs(k,hx((a,b_)[i%2]),5)
def mare_(c,t,x,q):
    for j in range(4): y=850+j*46; c.move_to(-260,y); [c.line_to(i,y+7*math.sin(i*.03+t*(1.6+j*.3)+j)) for i in range(-260,1341,20)]; c.set_source_rgba(1,1,1,.55); c.set_line_width(5); c.stroke()
    X=(t*26)%1700-300; c.move_to(X-60,820); c.line_to(X+60,820); c.line_to(X+40,850); c.line_to(X-40,850); c.close_path(); fs(c,(1,1,1),5); c.move_to(X,814); c.line_to(X,720); c.line_to(X+56,806); c.close_path(); fs(c,hx('#e2583c'),5)
    for i in range(3): a=(t*60+i*520)%1800-350; y=540+i*46+10*math.sin(t*2+i); w=16*math.sin(t*7+i); c.move_to(a-34,y-w); c.curve_to(a-14,y-18,a-6,y-4,a,y); c.curve_to(a+6,y-4,a+14,y-18,a+34,y-w); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
def legno(c):
    c.rectangle(-500,1206,2300,46); fs(c,hx('#c9935a'),7); [ (rr(c,-300+i*230,1252,210,300,6),fs(c,hx(('#b98248','#c08c50')[i%2]),5)) for i in range(8)]
BGS['spi']=dict(f=spiaggia,dyn=mare_,front=legno,mus='SNK')
def studio(k):
    grad(k,'#241a4a','#4a2f78'); [ (k.arc(540,760,q,0,6.3),k.set_source_rgba(1,.85,.4,.13),k.set_line_width(30),k.stroke()) for q in(200,320,440,560,700)]
    text(k,'MASTER',540,700,120,hx('#ffde59'),ow=26,font='Lilita One'); text(k,'SEBY',540,810,120,(1,1,1),ow=26,font='Lilita One')
    for x in(-200,1080): rr(k,x,760,200,300,10); fs(k,hx('#3a2f66'),6); [ell(k,x+40+i*60,800+j*60,14,14,hx('#ffde59'),0) for i in range(3) for j in range(4)]
    k.rectangle(-300,1080,1800,400); fs(k,hx('#2a1f4a'),6)
def fari(c,t,x,q):
    for i,X in enumerate((-160,180,540,900,1240)):
        a=.35*math.sin(t*1.1+i*1.7); c.save(); c.translate(X,440); c.rotate(a); c.move_to(-20,0); c.line_to(20,0); c.line_to(120,760); c.line_to(-120,760); c.close_path(); c.set_source_rgba(*hx(('#ffde59','#6fe0e8','#ff9ab8')[i%3]),.13); c.fill(); rr(c,-34,-20,68,56,10); fs(c,hx('#5a626c'),6); c.restore()
BGS['stu']=dict(f=studio,dyn=fari,front=banco,mus='TAR')
def camper(k):
    k.set_source_rgb(*hx('#f4e6c8')); k.paint(); [ (k.rectangle(-300,y,1800,6),k.set_source_rgba(.6,.4,.2,.18),k.fill()) for y in range(460,1100,60)]
    k.rectangle(-300,440,1800,130); fs(k,hx('#c98a50'),6); [ (rr(k,-250+i*270,456,250,98,10),fs(k,hx('#dba468'),5),ell(k,-125+i*270,535,9,9,hx('#8a5a2c'),3)) for i in range(6)]
    rr(k,250,610,580,300,50); fs(k,hx('#e2583c'),8); rr(k,276,636,528,248,34); fs(k,hx('#8fb0c4'),5)
    rr(k,-180,640,280,190,14); fs(k,hx('#7fae5a'),6); text(k,'CASA',-40,720,52,(1,1,1),ow=12,font='Lilita One'); text(k,'(quasi)',-40,770,36,(1,1,1),ow=9)
    k.rectangle(930,640,300,20); fs(k,hx('#a8643a'),5); [ (rr(k,950+i*68,640-70-(i%2)*14,52,70+(i%2)*14,8),fs(k,hx(PLN[i]),5)) for i in range(4)]
    k.rectangle(-300,1040,1800,460); fs(k,hx('#b8794a'),6)
def finc(c,t,x,q):
    c.save(); rr(c,276,636,528,248,34); c.clip(); g=C.LinearGradient(0,636,0,884); s_=x.get('sole',0); g.add_color_stop_rgb(0,*hx('#6fc0ea' if s_ else '#54687c')); g.add_color_stop_rgb(1,*hx('#dff2ea' if s_ else '#93a6b2')); c.set_source(g); c.paint()
    dx=-(t*180*x.get('va',0))%340
    for i in range(6): X=200+i*170-(dx if x.get('va') else 0); c.move_to(X,900); c.line_to(X+60,720); c.line_to(X+120,900); c.close_path(); fs(c,hx('#4f7f52' if s_ else '#3a5a48'),5)
    if s_: ell(c,720,700,34,34,(1,.95,.6),0)
    else:
        r=random.Random(int(t*20)); [ (c.move_to(X,Y),c.line_to(X-8,Y+34),c.set_source_rgba(1,1,1,.7),c.set_line_width(4),c.stroke()) for X,Y in((r.uniform(270,810),r.uniform(620,880)) for _ in range(40))]
    c.restore(); rr(c,276,636,528,248,34); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for i in range(5): X=-160+i*330; a=.12*math.sin(t*2.2+i)*(1+2*x.get('va',0)); c.save(); c.translate(X,570); c.rotate(a); limb(c,[(0,0),(0,50)],5,hx('#77706a'),3); ell(c,0,74,24,28,hx(('#b8c2c8','#c8743a')[i%2]),5); c.restore()
BGS['cmp']=dict(f=camper,dyn=finc,mus='TAR')
def uovo(c,x,y,t,rotto=0,wr=1):
    c.save(); c.translate(x,y); c.rotate(.02*math.sin(t*2)); 
    if rotto:
        for a,b,q,g in((-150,-30,60,.4),(-50,-20,76,-.3),(70,-26,70,.8),(170,-20,50,-.6),(20,-70,50,.2)): c.save(); c.translate(a,b); c.rotate(g); poly(c,[(-q,10),(-q*.6,-q*.5),(0,-q*.3),(q*.5,-q*.6),(q,6),(0,q*.35)]); fs(c,hx('#5a3018'),6); c.restore()
        c.restore(); return
    c.move_to(0,-430); c.curve_to(120,-430,190,-250,190,-160); c.curve_to(190,-50,110,0,0,0); c.curve_to(-110,0,-190,-50,-190,-160); c.curve_to(-190,-250,-120,-430,0,-430); c.close_path(); fs(c,hx('#5a3018'),8); c.save(); c.move_to(0,-430); c.curve_to(120,-430,190,-250,190,-160); c.curve_to(190,-50,110,0,0,0); c.curve_to(-110,0,-190,-50,-190,-160); c.curve_to(-190,-250,-120,-430,0,-430); c.close_path(); c.clip()
    if wr: [ (c.rectangle(-200,-400+i*84,400,46),c.set_source_rgb(*hx(PLN[i])),c.fill()) for i in range(5)]
    c.restore(); ell(c,-90,-250,18,60,(1,1,1),0,.3,.45); [ (c.move_to(0,-420),c.curve_to(g*40,-520,g*130,-510,g*110,-450),c.curve_to(g*90,-420,g*30,-410,0,-420),c.close_path(),fs(c,hx('#e2445c'),6)) for g in(-1,1)]; ell(c,0,-424,20,20,hx('#e2445c'),6); c.restore()
OGG['uovo']=uovo
OGG['lente']=lambda c,x,y,t: lens(c,x,y-90,70)
OGG['crostr']=lambda c,x,y,t: tart(c,x,y,t)
def briciole(c,x,y,t): r=random.Random(4); [ell(c,x+r.uniform(-300,300),y-r.uniform(0,26),r.uniform(5,12),r.uniform(4,8),hx('#5a3018'),3) for _ in range(26)]
OGG['briciole']=briciole
def menuc(c,x,y,t): c.save(); c.translate(x,y); c.rotate(-.05); rr(c,-90,-240,180,240,8); fs(c,hx('#fff3d6'),7); text(c,'MENÙ',0,-190,44,hx('#c8372d'),ow=0,font='Lilita One'); [text(c,s,0,-146+i*36,25,INK,ow=0) for i,s in enumerate(('involtini','involtini','sorpresa','(involtini)'))]; c.restore()
OGG['menuc']=menuc
def tubo(c,x,y,t): limb(c,[(x-90,y-10),(x-90,y-120),(x+60,y-120)],40,hx('#98a4aa'),10); rr(c,x+40,y-150,50,60,8); fs(c,hx('#c8743a'),6); [ell(c,x+110+i*26,y-120+((t*200+i*60)%130),9,14,(.55,.8,.95),4) for i in range(3)]
OGG['tubo']=tubo
def tnozze(c,x,y,t,giu=0):
    if giu:
        poly(c,[(x-230,y),(x-190,y-70),(x-60,y-50),(x+10,y-110),(x+120,y-60),(x+230,y-30),(x+240,y)]); fs(c,(1,.98,.94),7); [ell(c,x+a,y-b,20,16,hx('#e8b765'),5) for a,b in((-120,30),(60,50),(150,24))]; ell(c,x+190,y-20,14,30,INK,0,1.4); return
    for w,h,yy in((200,100,0),(140,90,-100),(84,80,-190)): rr(c,x-w,y+yy-h,2*w,h,14); fs(c,(1,.98,.94),7); [ell(c,x-w+14+i*(2*w-28)/7,y+yy-h+4,16,13,hx(('#f7b8c8','#ffffff')[i%2]),4) for i in range(8)]
    ell(c,x-20,y-306,18,20,hx('#f3c6a3'),4); rr(c,x-34,y-300,28,34,8); fs(c,INK,3); ell(c,x+22,y-306,18,20,hx('#f3c6a3'),4); c.move_to(x+22,y-296); c.line_to(x+46,y-268); c.line_to(x-2,y-268); c.close_path(); fs(c,(1,1,1),4)
OGG['tnozze']=tnozze
def castello(c,x,y,t): [ (rr(c,x+a,y-h,w,h,6),fs(c,hx('#e0c080'),6),[(c.rectangle(x+a+i*w/3+4,y-h-18,w/3-10,20),fs(c,hx('#e0c080'),5)) for i in range(3)]) for a,h,w in((-150,110,90),(-60,170,120),(60,110,90))]; rr(c,x-24,y-60,48,60,22); fs(c,hx('#a8804a'),5); limb(c,[(x,y-190),(x,y-260)],6,hx('#8a5a2c'),5); c.move_to(x,y-260); c.line_to(x+60,y-240); c.line_to(x,y-216); c.close_path(); fs(c,hx('#e2583c'),5)
OGG['castello']=castello
def granchio(c,x,y,t): a=30*math.sin(t*3); x+=a; ell(c,x,y-34,56,34,hx('#e2583c'),6); [ (limb(c,[(x+k*50,y-30),(x+k*88,y-60-8*math.sin(t*9)),(x+k*76,y-92)],12,hx('#e2583c'),8),ell(c,x+k*78,y-100,20,16,hx('#e2583c'),6),ell(c,x+k*20,y-76,11,13,(1,1,1),4),ell(c,x+k*20,y-76,5,6,INK,0),[limb(c,[(x+k*(30+j*12),y-14),(x+k*(48+j*14),y)],7,hx('#c8432a'),4) for j in range(3)]) for k in(-1,1)]
OGG['granchio']=granchio
def coppa(c,x,y,t): rr(c,x-60,y-30,120,30,6); fs(c,hx('#6a4630'),6); rr(c,x-14,y-90,28,62,4); fs(c,hx('#f2c14e'),6); c.move_to(x-80,y-230); c.curve_to(x-76,y-110,x-30,y-84,x,y-84); c.curve_to(x+30,y-84,x+76,y-110,x+80,y-230); c.close_path(); fs(c,hx('#f2c14e'),7); [ (c.arc(x+k*88,y-184,32,0,6.3),c.set_source_rgb(*INK),c.set_line_width(20),c.stroke(),c.arc(x+k*88,y-184,32,0,6.3),c.set_source_rgb(*hx('#f2c14e')),c.set_line_width(10),c.stroke()) for k in(-1,1)]; [star(c,x-60+i*60,y-250-20*math.sin(t*5+i),18,1) for i in range(3)]
OGG['coppa']=coppa
def fila(c,x,y,t): 
    for i in range(6): a=x+i*92; ell(c,a,y-60-6*math.sin(t*3+i),34,38,hx(('#f3c6a3','#c98a5e','#f0bd95')[i%3]),6); rr(c,a-40,y-26,80,90,20); fs(c,hx(PLN[i%5]),6); ell(c,a-10,y-66,4,6,INK,0); ell(c,a+12,y-66,4,6,INK,0); c.move_to(a-34,y-74); c.curve_to(a-30,y-112,a+30,y-112,a+34,y-74); c.close_path(); fs(c,hx(('#3a2418','#c98f3a','#6a6a70')[i%3]),5)
OGG['fila']=fila
def collare(c,x,y,t): rr(c,x-90,y-50,180,50,24); fs(c,hx('#6fe0e8'),7); rr(c,x-34,y-60,68,66,12); fs(c,hx('#3a4048'),6); ell(c,x,y-28,16,16,hx('#7fff9a') if int(t*4)%2 else hx('#2f8f4a'),4); text(c,'BAU-PHONE',x,y-72,26,INK,ow=0)
OGG['collare']=collare
def tovaglia(c,x,y,t): dish(c,x,y,130)
def ciambs(c,x,y,t): ring(c,x,y,t)
def peperoni(c,x,y,t): pass
def rose(c,x,y,t): [ (limb(c,[(x+a*.3,y-60),(x+a,y-150)],7,hx('#5f9448'),5),[ell(c,x+a+14*math.cos(i*1.257),y-166+14*math.sin(i*1.257),13,13,hx('#e2445c'),4) for i in range(5)]) for a in(-60,-20,20,60)]; c.move_to(x-60,y-90); c.line_to(x+60,y-90); c.line_to(x+24,y); c.line_to(x-24,y); c.close_path(); fs(c,hx('#fff3dc'),6)
OGG['rose']=rose
def confetti(c,t,q,dur):
    r=random.Random(2)
    for i in range(110): x=r.uniform(0,1920); v=r.uniform(260,460); y=(q*v+r.uniform(-900,200))%1200-60; c.save(); c.translate(x+30*math.sin(q*3+i),y); c.rotate(q*4+i); rr(c,-11,-7,22,14,3); c.set_source_rgb(*hx(PLN[i%5])); c.fill(); c.restore()
def pioggia(c,t,q,dur): c.set_source_rgba(.2,.28,.4,.25); c.paint()
__all__+=['confetti']
def riso(c,x,y,t):
    r=random.Random(6); ell(c,x,y-34,190,46,(1,1,1),7); c.move_to(x-150,y-40); c.curve_to(x-120,y-150,x+120,y-150,x+150,y-40); c.close_path(); fs(c,hx('#33263f'),7)
    for i in range(34): u=r.uniform(-1,1); a=x+u*122; h=y-46-r.uniform(0,72)*(1-u*u); rr(c,a-9,h-8,19,16,4); fs(c,hx(('#7fae5a','#f08a3a','#e2445c','#fff3c4','#e58a7a')[i%5]),3)
OGG['riso']=riso
def cozze(c,x,y,t):
    ell(c,x,y-34,190,46,(1,1,1),7); r=random.Random(3)
    for i in range(16): a=x-110+i*14.5; c.move_to(a-30,y-44); c.curve_to(a-20,y-130-10*(i%3),a+30,y-130,a+26,y-44); c.set_source_rgb(*INK); c.set_line_width(17); c.stroke_preserve(); c.set_source_rgb(*hx('#f3cf6a')); c.set_line_width(10); c.stroke()
    for i,(a,b) in enumerate(((-90,60),(-30,96),(40,70),(100,58),(6,50))): c.save(); c.translate(x+a,y-b); c.rotate(-.5+i*.3); ell(c,0,0,34,17,hx('#2f3350'),5); ell(c,4,2,19,9,hx('#f08a3a'),3); c.restore()
    for a,b in((-60,80),(66,100),(-6,112),(76,52)): ell(c,x+a,y-b,15,15,hx('#7fae5a'),4)
OGG['cozze']=cozze
def rotol(c,x,y,t):
    ell(c,x,y-28,180,38,(1,1,1),7)
    for i,(a,b) in enumerate(((-100,56),(-34,56),(34,56),(100,56),(-66,108),(0,108),(66,108))): ell(c,x+a,y-b,34,32,hx('#fff0cc'),6); ell(c,x+a,y-b,24,22,hx('#f2a0a0'),3); ell(c,x+a,y-b,14,13,(1,1,1),3); ell(c,x+a,y-b,6,6,hx('#7fae5a'),0)
OGG['rotol']=rotol
def ombra(c,x,y,t): rr(c,x-70,y-150,140,150,24); fs(c,hx('#4fa3b8'),7); rr(c,x-78,y-176,156,40,16); fs(c,(1,1,1),6); text(c,'FRIGO',x,y-70,36,(1,1,1),ow=8)
OGG['borsaf']=ombra

def pentola(c,x,y,t):
    rr(c,x-130,y-46,260,40,8); fs(c,hx('#3a4048'),6); rr(c,x-110,y-150,220,110,18); fs(c,hx('#c8d0d6'),7); [rr(c,x+k*128-18,y-120,36,22,10) or fs(c,hx('#3a4048'),5) for k in(-1,1)]; ell(c,x,y-150,110,20,hx('#f3cf6a'),6); [ell(c,x+a,y-152,16,8,hx('#7fae5a'),3) for a in(-60,-10,46)]
    for i in range(3): a=x-50+i*50; q=(t*.6+i*.33)%1; c.move_to(a,y-180-q*70); c.curve_to(a+16,y-200-q*70,a-16,y-220-q*70,a,y-240-q*70); c.set_source_rgba(1,1,1,.7*(1-q)); c.set_line_width(9); c.stroke()
OGG['pentola']=pentola
# ================= i ladri di ricette
def stanza(w1,w2,mob,num,tile):
    def f(k):
        grad(k,w1,w2); [(k.rectangle(i,440,40,640),k.set_source_rgba(1,1,1,.10),k.fill()) for i in range(-240,1400,80)]
        k.rectangle(-300,860,1800,230); fs(k,hx(tile),5); [(k.move_to(x,860),k.line_to(x,1090),k.set_source_rgba(1,1,1,.55),k.set_line_width(5),k.stroke()) for x in range(-300,1500,76)]; [(k.move_to(-300,y),k.line_to(1500,y),k.set_source_rgba(1,1,1,.55),k.set_line_width(5),k.stroke()) for y in (936,1012)]
        for x in(-200,960): rr(k,x,560,330,190,14); fs(k,hx(mob),7); k.move_to(x+165,560); k.line_to(x+165,750); k.set_source_rgb(*INK); k.set_line_width(5); k.stroke(); [ell(k,x+165+g*22,665,9,9,hx('#f2c14e'),4) for g in(-1,1)]
        rr(k,330,540,400,240,16); fs(k,hx('#fffaf0'),7); k.save(); rr(k,352,562,356,196,8); k.clip(); grad(k,'#8fd0f0','#e6f5fa',560,760); ell(k,640,610,34,34,(1,.93,.6),0); [(k.rectangle(352+i*62,700-(i%3)*26,58,120),k.set_source_rgb(*hx(('#c98a5a','#e0b080','#b8765a')[i%3])),k.fill()) for i in range(6)]; k.restore(); k.move_to(530,560); k.line_to(530,760); k.set_source_rgb(*hx('#fffaf0')); k.set_line_width(12); k.stroke()
        for g in(-1,1): k.move_to(530+g*220,528); k.curve_to(530+g*210,640,530+g*170,700,530+g*216,790); k.line_to(530+g*250,790); k.line_to(530+g*250,528); k.close_path(); fs(k,hx(mob),6)
        k.rectangle(-300,1090,1800,400); fs(k,hx('#9a6a44'),6)
    return f
def cartpiano(n):
    def f(c,t,x,q): pass
    return f
BGS['pi1']=dict(f=stanza('#cfe0b0','#e8efcf','#7a9a5a',1,'#8fb07a'),mus='SNK')
BGS['pi2']=dict(f=stanza('#f2c4d0','#fbe2e6','#b8607a',2,'#e09ab0'),mus='SNK')
BGS['pi3']=dict(f=stanza('#f6d98a','#fdf0c4','#c4762f',3,'#e8b050'),mus='TAR')
def scale_(k):
    grad(k,'#c8b8a4','#e6dccb'); k.rectangle(-300,900,1800,190); fs(k,hx('#a4886c'),5)
    for i in range(9): x=560+i*92; y=1080-i*66; k.rectangle(x,y,1000,70); fs(k,hx(('#d8cbb8','#cbbca6')[i%2]),5)
    k.move_to(560,860); k.line_to(1300,330); k.set_source_rgb(*INK); k.set_line_width(26); k.stroke(); k.move_to(560,860); k.line_to(1300,330); k.set_source_rgb(*hx('#7a4a2c')); k.set_line_width(14); k.stroke(); [limb(k,[(600+i*92,840-i*66),(600+i*92,1040-i*66)],9,hx('#5a626c'),5) for i in range(8)]
    for x,col,n in((-170,'#7a9a5a','INT. 3'),(200,'#b8607a','INT. 4')): rr(k,x,570,250,520,10); fs(k,hx(col),8); rr(k,x+30,610,190,190,8); fs(k,mix(hx(col),(1,1,1),.2),5); rr(k,x+30,830,190,220,8); fs(k,mix(hx(col),(1,1,1),.2),5); ell(k,x+222,830,12,12,hx('#f2c14e'),4); text(k,n,x+125,554,34,INK,ow=0,font='Lilita One')
    k.rectangle(-300,1090,1800,400); fs(k,hx('#8a7a68'),6)
BGS['sca']=dict(f=scale_,front=legno,mus='SNK')
def cantina(k):
    grad(k,'#3a2f38','#5a4640'); r=random.Random(5)
    for y in range(440,1090,62):
        for i in range(-3,14): x=i*130+(65 if (y//62)%2 else 0); rr(k,x+4,y+4,122,54,8); k.set_source_rgba(*mix(hx('#7a5f54'),hx('#4a3a3a'),r.random()),.75); k.fill()
    for x,col in((-220,'#6a4630'),(1000,'#6a4630')):
        for y in(640,790,940): k.rectangle(x,y,300,18); fs(k,hx(col),5); [(rr(k,x+14+i*56,y-70-(i%2)*14,40,70+(i%2)*14,10),fs(k,hx(('#7fae5a','#c8432a','#e8b050','#7a3f6a','#d8d0c0')[(i+y)%5]),4)) for i in range(5)]
    for i in range(3): ell(k,420+i*130,1040,64,78,hx('#8a5a36'),7); [ (k.move_to(360+i*130,1040+g*36),k.line_to(480+i*130,1040+g*36),k.set_source_rgb(*hx('#3a3a40')),k.set_line_width(9),k.stroke()) for g in(-1,1)]
    k.rectangle(-300,1110,1800,400); fs(k,hx('#4a3a34'),6)
def lampc(c,t,x,q):
    a=.09*math.sin(t*1.5); X=540+240*math.sin(a); limb(c,[(540,430),(X,600)],5,INK,0); g=C.RadialGradient(X,650,20,X,650,760); on=1 if x.get('luce',1) else .12; g.add_color_stop_rgba(0,1,.85,.45,.55*on); g.add_color_stop_rgba(1,1,.8,.4,0); c.set_source(g); c.rectangle(-300,430,1800,1000); c.fill(); c.move_to(X-70,640); c.curve_to(X-54,580,X+54,580,X+70,640); c.close_path(); fs(c,hx('#3f7a6a'),6); ell(c,X,646,22,18,(1,.95,.7) if on==1 else hx('#5a5648'),4)
    if x.get('buio'): c.set_source_rgba(.03,.03,.10,x['buio']); c.rectangle(-400,400,2000,1200); c.fill()
BGS['can']=dict(f=cantina,dyn=lampc,front=tavolino,mus='LUL')
def quad(c,x,y,t,nuovo=0,aperto=0):
    c.save(); c.translate(x,y); c.rotate(-.04)
    if aperto:
        for g in(-1,1): c.move_to(0,-16); c.curve_to(g*60,-52,g*150,-44,g*190,-26); c.line_to(g*190,-2); c.curve_to(g*140,-20,g*60,-24,0,6); c.close_path(); fs(c,hx('#fffaf0' if nuovo else '#f0dcae'),6); [(c.move_to(g*40,-34+i*6),c.line_to(g*160,-36+i*7),c.set_source_rgba(.3,.2,.1,.5),c.set_line_width(3),c.stroke()) for i in range(3)]
    else:
        rr(c,-120,-54,240,54,8); fs(c,hx('#2f6f8f' if nuovo else '#8a5a36'),7); c.rectangle(-108,-44,228,34); fs(c,hx('#fffaf0' if nuovo else '#ecd6a4'),4); rr(c,-124,-70,248,28,8); fs(c,hx('#3f86a8' if nuovo else '#9a6a42'),7)
        for a in(-40,): c.rectangle(a,-74,10,76); fs(c,hx('#d8b078'),4)
        c.move_to(-35,-72); c.curve_to(-90,-130,-100,-70,-35,-70); c.curve_to(30,-130,40,-70,-35,-70); c.set_source_rgb(*hx('#d8b078')); c.set_line_width(7); c.stroke()
        if not nuovo: [ell(c,a,-58,w,5,hx('#c8432a'),0,a=.55) for a,w in((50,18),(86,9),(14,8))]
    c.restore()
OGG['quad']=quad
def pag_(c,x,y,t):
    c.save(); c.translate(x,y); c.rotate(.08); poly(c,[(-70,-190),(66,-196),(74,-20),(50,-6),(24,-22),(0,-4),(-30,-20),(-56,-4),(-74,-16)]); fs(c,hx('#f0dcae'),6); [(c.move_to(-50,-160+i*24),c.line_to(50-(i%2)*24,-162+i*24),c.set_source_rgba(.35,.2,.1,.65),c.set_line_width(5),c.stroke()) for i in range(5)]; ell(c,30,-50,20,14,hx('#c8432a'),0,a=.5); c.restore()
OGG['pagina']=pag_
def macco(c,x,y,t):
    pentola(c,x,y,t); ell(c,x,y-150,106,18,hx('#8f9a4a'),5); [ell(c,x+a,y-152,10,6,hx('#b8c070'),0) for a in(-54,10,56)]; [(c.move_to(x+a,y-154),c.curve_to(x+a-10,y-184,x+a+12,y-190,x+a+4,y-206),c.set_source_rgb(*hx('#4f8f3a')),c.set_line_width(5),c.stroke()) for a in(-20,-10,0)]
OGG['macco']=macco
def maccop(c,x,y,t):
    ell(c,x,y-10,170,26,(1,1,1),6); c.move_to(x-140,y-70); c.curve_to(x-110,y+4,x+110,y+4,x+140,y-70); c.close_path(); fs(c,(1,1,1),7); ell(c,x,y-70,140,30,hx('#8f9a4a'),6); c.move_to(x-70,y-74); c.curve_to(x-30,y-90,x+30,y-56,x+76,y-76); c.set_source_rgb(*hx('#d8c04a')); c.set_line_width(7); c.stroke(); [ell(c,x+a,y-70+b,4,4,INK,0) for a,b in((-30,8),(20,-8),(50,6))]
OGG['maccop']=maccop
def sardeb(c,x,y,t,n=9):
    ell(c,x,y-24,210,40,hx('#c8743a'),7); ell(c,x,y-32,192,32,hx('#e09a5a'),4)
    P=[(-140,-34),(-84,-28),(-28,-26),(28,-26),(84,-28),(140,-34),(-90,-66),(-20,-66),(60,-66)]
    for i,(a,b) in enumerate(P[:n]): c.save(); c.translate(x+a,y+b); c.move_to(4,-22); c.curve_to(0,-52,-20,-60,-30,-78); c.curve_to(-4,-70,4,-70,26,-84); c.curve_to(24,-60,18,-50,16,-20); c.close_path(); fs(c,hx('#7f97a8'),5); ell(c,0,-14,32,26,hx('#8fa6b6'),6); ell(c,0,-14,18,14,hx('#d8a050'),4); ell(c,-4,-16,4,4,hx('#5a3018'),0); c.restore()
    for a,b in((-56,-54),(110,-58),(8,-92)): ell(c,x+a,y+b,24,9,hx('#4f7f3a'),4,.5)
OGG['sardeb']=sardeb
def ncas(c,x,y,t,rotta=0):
    rr(c,x-190,y-96,380,96,20); fs(c,hx('#b85a3a'),8); [rr(c,x+k*206-20,y-74,40,26,10) or fs(c,hx('#b85a3a'),6) for k in(-1,1)]; ell(c,x,y-98,182,34,hx('#d8923a'),7); r=random.Random(4)
    for i in range(46): g=r.uniform(0,6.28); q=r.uniform(0,1)**.5; a,b=x+168*q*math.cos(g),y-100+26*q*math.sin(g); c.save(); c.translate(a,b); c.rotate(r.uniform(-1,1)); rr(c,-13,-5,26,11,5); fs(c,hx(('#f0c860','#c8632f','#e8a94a','#5a2f4a','#fff0c0')[i%5]),3); c.restore()
    [ell(c,x+a,y-104+b,20,11,(1,1,1),4) or ell(c,x+a,y-104+b,10,6,hx('#f2b63c'),0) for a,b in((-90,2),(30,-10),(104,6))]
    for i in range(3): q=(t*.5+i*.33)%1; a=x-60+i*60; c.move_to(a,y-140-q*60); c.curve_to(a+14,y-160-q*60,a-14,y-180-q*60,a,y-200-q*60); c.set_source_rgba(1,1,1,.7*(1-q)); c.set_line_width(9); c.stroke()
OGG['ncas']=ncas
def bianco(c,x,y,t,trema=0):
    a=.05*math.sin(t*16) if trema else 0; ell(c,x,y-14,190,30,hx('#e8ddd0'),6); c.save(); c.translate(x,y-20); c.transform(C.Matrix(1,0,a*2,1,0,0)); c.move_to(-130,0); c.curve_to(-126,-90,-100,-140,-70,-150); c.curve_to(-40,-164,40,-164,70,-150); c.curve_to(100,-140,126,-90,130,0); c.curve_to(60,20,-60,20,-130,0); c.close_path(); fs(c,(1,.99,.96),7); [(c.move_to(g*36,-150),c.curve_to(g*56,-90,g*62,-40,g*64,6),c.set_source_rgba(.6,.5,.4,.25),c.set_line_width(6),c.stroke()) for g in(-1,1)]; [ell(c,b,-154+abs(b)*.05,16,9,hx('#c98a4a'),4,.4) for b in(-36,0,36)]; ell(c,-84,-90,9,30,(1,1,1),0); c.restore()
OGG['bianco']=bianco
def mano(c,t,q,dur):
    c.set_source_rgba(.03,.04,.14,.55); c.paint(); u=min(1,q/.9); v=max(0,min(1,(q-1.5)/.6)); X=1920-820*u+900*v; Y=700
    limb(c,[(X+900,Y-210),(X+120,Y-20)],150,hx('#3a3242'),12); limb(c,[(X+130,Y-20),(X+40,Y)],80,hx('#f3c6a3'),10); [limb(c,[(X+50,Y-26+i*24),(X-34,Y-34+i*30)],28,hx('#f3c6a3'),8) for i in range(4)]; ell(c,X-2,Y-6,17,20,hx('#f2c14e'),5); ell(c,X-2,Y-26,14,12,hx('#e2445c'),5)
    if q>1.35: c.save(); c.translate(X-70,Y+20); c.scale(1.6,1.6); pag_(c,0,60,t); c.restore()
def passi(c,t,q,dur):
    c.set_source_rgba(1,1,1,.0); c.paint()
def buio(c,t,q,dur): c.set_source_rgba(.03,.04,.16,.5); c.paint()
def nero(c,t,q,dur): c.set_source_rgb(.02,.02,.05); c.paint()
def impronte(c,x,y,t):
    for i in range(16): r=random.Random(i); ell(c,x+r.uniform(-330,330),y-r.uniform(0,16),r.uniform(30,70),r.uniform(6,12),(1,1,1),0,a=.9)
    for i in range(4): ell(c,x-250+i*120,y-10-(i%2)*8,26,8,hx('#b8a890'),0); ell(c,x-218+i*120,y-10-(i%2)*8,8,6,hx('#b8a890'),0)
    for i in range(3): ell(c,x+190+i*46,y-8,12,7,hx('#b8a890'),0); [ell(c,x+178+i*46+j*12,y-17,4,3,hx('#b8a890'),0) for j in range(3)]
OGG['impronte']=impronte
def campan(c,x,y,t):
    c.move_to(x-330,y-150); c.curve_to(x-120,y-60,x+120,y-60,x+330,y-150); c.set_source_rgb(*hx('#d8b078')); c.set_line_width(7); c.stroke()
    for i,(a,b) in enumerate(((-230,-112),(-110,-82),(0,-74),(110,-82),(230,-112))): c.save(); c.translate(x+a,y+b); c.rotate(.18*math.sin(t*3+i)); c.move_to(-26,44); c.curve_to(-22,10,-16,0,0,0); c.curve_to(16,0,22,10,26,44); c.close_path(); fs(c,hx(('#f2c14e','#b8c2c8')[i%2]),6); ell(c,0,48,8,8,INK,0); c.restore()
OGG['campan']=campan
def pacco2(c,x,y,t): rr(c,x-140,y-120,280,120,12); fs(c,hx('#d8b078'),7); c.rectangle(x-14,y-120,28,120); fs(c,hx('#c8432a'),5); [ (c.move_to(x,y-122),c.curve_to(x+g*40,y-200,x+g*110,y-170,x,y-122),c.close_path(),fs(c,hx('#c8432a'),6)) for g in(-1,1)]
OGG['pacco2']=pacco2
def favas(c,x,y,t): ell(c,x,y-12,22,13,hx('#c8b070'),5,.3); c.move_to(x-12,y-14); c.line_to(x-2,y-18); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
OGG['fava']=favas
__all__+=['mano','buio','nero']
# ================= il palazzo senza luce
def lumi(c,t,x,q):
    if not x.get('luce'): c.set_source_rgba(.04,.04,.16,x.get('buio',.5)); c.rectangle(-500,300,2200,1300); c.fill()
    if x.get('luce'): c.set_source_rgba(1,1,.85,.18); c.rectangle(-500,300,2200,1300); c.fill(); return
    f=1+.05*math.sin(t*9)+.03*math.sin(t*23)
    for X in x.get('lum',(200,820)):
        g=C.RadialGradient(X,1120,20,X,1120,560*f); g.add_color_stop_rgba(0,1,.78,.35,.62); g.add_color_stop_rgba(1,1,.7,.3,0); c.set_source(g); c.rectangle(-500,300,2200,1300); c.fill()
BGS['kbu']=dict(f=kitn,dyn=lumi,mus='LUL')
BGS['scb']=dict(f=scale_,dyn=lumi,front=tavolino,mus='LUL')
def kitl(k): BGS['kitn']['f'](k)
def lucine(c,t,x,q):
    c.move_to(-260,520); [c.curve_to(-260+i*270+80,620,-260+i*270+190,620,-260+(i+1)*270,520) for i in range(6)]; c.set_source_rgb(*hx('#3f6f4a')); c.set_line_width(7); c.stroke()
    for i in range(24): u=(i%4+.5)/4; X=-260+(i//4)*270+u*270; Y=520+75*4*u*(1-u)*1.0+14; on=(int(t*3)+i)%3; ell(c,X,Y,15,19,mix(hx(('#ff5a4a','#ffd23f','#5ad07a','#5aa8ff')[i%4]),(1,1,1),.35 if on else 0),5); (c.set_source_rgba(1,.9,.5,.22),c.arc(X,Y,34,0,7),c.fill()) if on else 0
BGS['kil']=dict(f=kitn,dyn=lucine,mus='SNK')
def occhi(c,t,q,dur):
    c.set_source_rgb(.015,.015,.04); c.paint(); bl=1 if (q%1.7)>.12 else .08
    for (a,b,y,r) in((365,480,345,40),(890,1005,365,40),(1455,1550,672,34)):
        for X in(a,b): ell(c,X,y,r,(r+4)*bl,(1,1,1),0); ell(c,X+10*math.sin(q*2.2),y+4,r*.42,r*.42*bl,(.05,.05,.1),0)
def facciata(on):
    def f(c,t,q,dur):
        g=C.LinearGradient(0,0,0,1080); g.add_color_stop_rgb(0,*hx('#141a44')); g.add_color_stop_rgb(1,*hx('#3a3f7a')); c.set_source(g); c.paint(); r=random.Random(4); [ell(c,r.uniform(0,1920),r.uniform(0,500),2.5,2.5,(1,1,.9),0,a=.8) for _ in range(70)]; ell(c,1650,190,80,80,(1,.97,.8),0); ell(c,1690,170,74,74,hx('#1b2250'),0)
        for x,w,h,k in((60,360,520,'#3a3560'),(1500,380,600,'#3f3866')): c.rectangle(x,1080-h,w,h); fs(c,hx(k),8); [(rr(c,x+50+i*100,1080-h+60+j*130,56,76,6),fs(c,hx('#20244e'),5)) for i in range(3) for j in range(4)]
        rr(c,520,170,880,960,18); fs(c,hx('#b8765a' if on else '#5a4460'),10); c.rectangle(490,150,940,50); fs(c,hx('#8a4a3a' if on else '#43345a'),9)
        for j in range(4):
            for i in range(4):
                X,Y=580+i*205,250+j*205; sc=i==2; l=on and not sc; rr(c,X,Y,136,150,10); fs(c,hx('#ffd86a') if l else hx('#252850'),8); c.move_to(X+68,Y); c.line_to(X+68,Y+150); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
                if l: c.set_source_rgba(1,.85,.4,.16); c.rectangle(X-24,Y-24,184,198); c.fill()
                if on and sc and j==1: g=C.RadialGradient(X+68,Y+90,6,X+68,Y+90,150); g.add_color_stop_rgba(0,1,.75,.3,.9); g.add_color_stop_rgba(1,1,.7,.3,0); c.set_source(g); c.arc(X+68,Y+90,150,0,7); c.fill(); rr(c,X+58,Y+92,20,50,4); fs(c,(1,.98,.9),4); ell(c,X+68,Y+76+3*math.sin(t*11),9,16,hx('#ff9a2e'),0)
    return f
pal0,pal1=facciata(0),facciata(1)
def bianco_(c,t,q,dur): c.set_source_rgba(1,1,.92,max(0,1-q/.9)); c.paint()
def nevica(c,t,q,dur):
    r=random.Random(8)
    for i in range(150): x0,v,s=r.uniform(0,1920),r.uniform(300,620),r.uniform(4,13); y=(r.uniform(-900,0)+v*q*1.7); ell(c,x0+30*math.sin(q*3+i),y,s,s,(1,.97,.85),0)
def phon(c,x,y,t):
    c.save(); c.translate(x,y); limb(c,[(10,0),(24,-70)],38,hx('#c0306a'),7); c.move_to(-90,-130); c.line_to(40,-146); c.curve_to(96,-146,96,-64,40,-64); c.line_to(-90,-84); c.close_path(); fs(c,hx('#e2508a'),7); c.rectangle(-108,-134,24,54); fs(c,hx('#3a3a48'),6); ell(c,40,-105,24,24,hx('#f7a0c0'),5)
    for i in range(3): q=(t*2+i*.33)%1; c.move_to(-120-q*70,-126+i*20); c.curve_to(-140-q*70,-140+i*20,-150-q*70,-110+i*20,-172-q*70,-124+i*20); c.set_source_rgba(.6,.8,1,.9*(1-q)); c.set_line_width(7); c.stroke()
    c.restore()
OGG['phon']=phon
def insal(c,x,y,t):
    c.move_to(x-110,y-76); c.curve_to(x-90,y+4,x+90,y+4,x+110,y-76); c.close_path(); fs(c,hx('#f6f1e4'),7); [ell(c,x+a+4*math.sin(t*14+a),y-84-(i%2)*16,34,20,hx(('#7fc05a','#5fa04a','#9ad070')[i%3]),5,(i-3)*.3) for i,a in enumerate((-84,-54,-24,8,38,68,90))]; [ell(c,x+a,y-96,13,13,hx('#e2503a'),4) for a in(-40,24,60)]
OGG['insal']=insal
def sedano(c,x,y,t):
    [limb(c,[(x+a*.5,y),(x+a,y-120)],19,hx('#a8d070'),6) for a in(-22,0,22)]; [ell(c,x+a,y-134-b_,24,18,hx('#5fa84a'),5,.3*a/20) for a,b_ in((-46,0),(-18,18),(14,20),(44,2),(0,-4))]
OGG['sedano']=sedano
def candb(c,x,y,t):
    ell(c,x,y-8,84,16,hx('#d8b04a'),6); limb(c,[(x,y-10),(x,y-190)],17,hx('#d8b04a'),6)
    for g in(-1,1):
        for w,h in((62,150),(120,170)): c.move_to(x,y-90); c.curve_to(x+g*w*.6,y-80,x+g*w,y-90,x+g*w,y-h); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*hx('#d8b04a')); c.set_line_width(10); c.stroke()
    for a,h in((-120,170),(-62,150),(0,190),(62,150),(120,170)): rr(c,x+a-11,y-h-64,22,66,5); fs(c,(1,.98,.92),5); f=1+.15*math.sin(t*12+a); ell(c,x+a,y-h-84,11,20*f,hx('#ff9a2e'),4); ell(c,x+a,y-h-80,5,10,hx('#ffe27a'),0)
OGG['candb']=candb
def panec(c,x,y,t,te=0,morso=0):
    ell(c,x,y-10,200,22,(1,1,1),6); c.move_to(x-170,y-34); c.curve_to(x-170,y-4,x+170,y-4,x+170,y-34); c.close_path(); fs(c,hx('#c98a4a'),7)
    rr(c,x-172,y-54,344,24,10); fs(c,hx('#fff2d0'),5); [ell(c,x-130+i*52,y-58,32,12,hx('#e2503a'),5) for i in range(6)]; [(rr(c,x-120+i*78,y-78,54,15,5),fs(c,(1,.99,.93),4)) for i in range(4)]; [ell(c,x-96+i*66,y-84,24,5,hx('#8a5a4a'),4,.15) for i in range(4)]
    if te: [ell(c,x-150+i*13,y-92-(i%4)*7,8,5,hx('#4f7a3a'),0,i) for i in range(24)]
    else: [ell(c,x-130+i*18,y-88+(i%3)*4,4,3,hx('#4f7a3a'),0) for i in range(15)]
    c.move_to(x-168,y-92); c.curve_to(x-150,y-168,x+150,y-168,x+168,y-92); c.close_path(); fs(c,hx('#d89a55'),7); [(c.move_to(x+a,y-142),c.line_to(x+a+26,y-120),c.set_source_rgb(*hx('#a86a34')),c.set_line_width(7),c.stroke()) for a in(-70,-10,50)]
OGG['panec']=panec
def frasc(c,x,y,t):
    pentola(c,x,y,t); ell(c,x,y-150,106,20,hx('#e8c868'),5); [ell(c,x+a,y-152+b_,14,7,hx('#5f9a4a'),3) for a,b_ in((-60,3),(-20,-6),(56,2))]; limb(c,[(x+18,y-150),(x+24,y-330)],17,hx('#b07a48'),6)
OGG['frasc']=frasc
def frascp(c,x,y,t):
    ell(c,x,y-10,150,22,(1,1,1),6); c.move_to(x-112,y-18); c.curve_to(x-100,y-84,x+100,y-84,x+112,y-18); c.close_path(); fs(c,hx('#e8c868'),7); [ell(c,x+a,y-50+b_,15,9,hx('#5f9a4a'),4) for a,b_ in((-60,8),(-16,-8),(30,4),(66,14),(0,18))]; q=(t*.5)%1; c.move_to(x,y-90-q*50); c.curve_to(x+14,y-110-q*50,x-14,y-130-q*50,x,y-150-q*50); c.set_source_rgba(1,1,1,.7*(1-q)); c.set_line_width(8); c.stroke()
OGG['frascp']=frascp
def cartoc(c,x,y,t):
    poly(c,[(x-150,y),(x-170,y-60),(x-90,y-50),(x-40,y-74),(x+30,y-52),(x+100,y-72),(x+160,y-50),(x+146,y)]); fs(c,hx('#d8c8a0'),7); limb(c,[(x-70,y-26),(x+64,y-26)],6,(1,1,1),4); [limb(c,[(x-50+i*24,y-44),(x-44+i*24,y-8)],5,(1,1,1),3) for i in range(5)]; poly(c,[(x+64,y-26),(x+96,y-46),(x+92,y-8)]); fs(c,(1,1,1),4); ell(c,x-84,y-26,20,16,(1,1,1),5); ell(c,x-88,y-30,4,4,INK,0)
OGG['cartoc']=cartoc
def sardam(c,x,y,t):
    ell(c,x,y-12,176,26,(1,1,1),6); c.move_to(x-140,y-24); c.curve_to(x-120,y-110,x+120,y-110,x+140,y-24); c.close_path(); fs(c,hx('#e8b84a'),7); r=random.Random(2)
    for i in range(16): a=r.uniform(-110,90); c.move_to(x+a,y-30-r.uniform(0,40)); c.curve_to(x+a+20,y-80,x+a+36,y-20,x+a+50,y-50); c.set_source_rgb(*hx(('#f6d078','#c98a2e')[i%2])); c.set_line_width(8); c.stroke()
    [ell(c,x+r.uniform(-90,90),y-r.uniform(40,80),9,6,hx(k),3) for k in('#5a2f3a','#fff0c8')*6]; [(c.move_to(x+a,y-60),c.curve_to(x+a-8,y-80,x+a+8,y-90,x+a+2,y-100),c.set_source_rgb(*hx('#4f8f3a')),c.set_line_width(5),c.stroke()) for a in(-60,-20,24,70)]; [ell(c,x+r.uniform(-100,100),y-r.uniform(50,86),4,3,hx('#a8642e'),0) for _ in range(26)]
OGG['sardam']=sardam
def frigog(c,x,y,t): zucch(c,x-60,y) ; sock(c,x+90,y-60,.8,.2,'#4fa3b8',patch=1)
def zucch(c,x,y): c.save(); c.translate(x,y-26); c.rotate(-.1); rr(c,-110,-24,210,48,24); fs(c,hx('#5f9a4a'),7); [(c.move_to(-90,b_),c.line_to(84,b_),c.set_source_rgba(.8,.95,.6,.6),c.set_line_width(5),c.stroke()) for b_ in(-8,8)]; rr(c,96,-12,24,24,5); fs(c,hx('#a8b870'),5); c.restore()
OGG['frigog']=frigog
def interr(c,x,y,t): pass
__all__+=['occhi','pal0','pal1','bianco_','nevica']
def ascens(c,t,x,q):
    lumi(c,t,x,q)
    for X in(500,): pass
    rr(c,455,470,430,640,12); fs(c,hx('#6a7078'),9); [(rr(c,480+i*192,500,188,600,6),fs(c,hx('#a8b0b8'),7)) for i in(0,1)]
    g=0 if not x.get('fess') else 26; c.rectangle(670-g/2,500,4+g,600); fs(c,(.05,.05,.1),5); ell(c,670,620,26,14,hx('#c8372d') if int(t*2)%2 else hx('#6a2a26'),5)
    for w in(0,1): rr(c,520+w*192,670,108,130,10); fs(c,(.04,.04,.09),6)
    b=1 if (t%2.1)>.13 else .08
    for X in(556,592): ell(c,X,730,17,20*b,(1,1,1),0); ell(c,X+4*math.sin(t*1.7),732,7,8*b,(.05,.05,.1),0)
    [ (c.set_source_rgb(*hx('#e2445c')),c.set_line_width(5),c.arc(X,730,24,0,7),c.stroke()) for X in(554,596)]
BGS['asc']=dict(f=scale_,dyn=ascens,front=tavolino,mus='SNK')
def telo(c,t,q,dur): # solo la luce del telefono
    occhi(c,t,q,dur); g=C.RadialGradient(620,700,10,620,700,300); g.add_color_stop_rgba(0,.6,.8,1,.8); g.add_color_stop_rgba(1,.4,.6,1,0); c.set_source(g); c.arc(620,700,300,0,7); c.fill(); rr(c,570,610,100,180,16); fs(c,hx('#20242e'),6); rr(c,580,626,80,144,8); fs(c,hx('#dfefff'),3); text(c,'1%',620,714,44,hx('#c8372d'),ow=0)
def ombra(k):
    def f(c,t,q,dur):
        c.set_source_rgb(*hx('#3a2f38')); c.paint(); g=C.RadialGradient(960,560,60,960,560,760); g.add_color_stop_rgba(0,1,.82,.45,.95); g.add_color_stop_rgba(1,.9,.6,.3,0); c.set_source(g); c.paint(); c.set_source_rgb(.13,.09,.12); c.save(); c.translate(960,560+10*math.sin(t*2)); w=.06*math.sin(t*5)
        if k=='mano': [limb(c,[(0,120),(-150+i*75,-150-(20 if 0<i<4 else -30))],58,(.13,.09,.12),0) for i in range(5)]; c.arc(0,120,130,0,7); c.fill(); limb(c,[(0,200),(20,560)],120,(.13,.09,.12),0)
        if k=='coniglio': c.arc(0,90,150,0,7); c.fill(); c.arc(130,200,190,0,7); c.fill(); [ (c.save(),c.translate(g*60,-60),c.rotate(g*.18+w),c.scale(.32,1),c.arc(0,-130,130,0,7),c.restore(),c.fill()) for g in(-1,1)]; ell(c,-50,70,14,18,(1,.85,.5),0)
        if k=='aquila':
            f_=.35*math.sin(t*5)
            for g in(-1,1): c.move_to(0,-40); c.curve_to(g*200,-260-200*f_,g*480,-230-260*f_,g*640,-120-300*f_); c.line_to(g*560,-60-220*f_); c.line_to(g*520,10-180*f_); c.line_to(g*420,20-120*f_); c.line_to(g*360,80-80*f_); c.line_to(g*240,70); c.line_to(0,130); c.close_path(); c.fill()
            c.save(); c.scale(.5,1); c.arc(0,40,150,0,7); c.restore(); c.fill(); c.arc(0,-150,74,0,7); c.fill(); c.move_to(50,-180); c.line_to(140,-140); c.line_to(50,-120); c.close_path(); c.fill(); poly(c,[(-60,170),(60,170),(110,300),(0,270),(-110,300)]); c.fill(); ell(c,22,-164,9,11,(1,.85,.5),0)
        c.restore()
    return f
om_m,om_c,om_a=ombra('mano'),ombra('coniglio'),ombra('aquila')
__all__+=['telo','om_m','om_c','om_a']
def bacheca(c,x,y,t):
    limb(c,[(x-120,y),(x-60,y-120)],14,hx('#8a5a36'),5); limb(c,[(x+120,y),(x+60,y-120)],14,hx('#8a5a36'),5); rr(c,x-190,y-300,380,220,10); fs(c,hx('#d8a868'),9); P=[(-130,-250,'#7fae5a'),(-20,-262,'#e58aa8'),(110,-246,'#f2c14e'),(-70,-150,'#8fa6b6'),(70,-146,'#fffaf0')]
    c.move_to(x-130,y-250); [c.line_to(x+a,y+b_) for a,b_ in((-20,-262),(70,-146),(-70,-150),(110,-246))]; c.set_source_rgb(*hx('#c8372d')); c.set_line_width(5); c.stroke()
    for i,(a,b_,k) in enumerate(P): c.save(); c.translate(x+a,y+b_); c.rotate((i%3-1)*.1); rr(c,-32,-26,64,58,4); fs(c,(1,1,1),5); (ell(c,0,2,17,19,hx(k),4),ell(c,-6,0,2.5,3,INK,0),ell(c,6,0,2.5,3,INK,0)) if i<3 else text(c,'?' if i==4 else '',0,16,44,hx('#c8372d'),ow=0); (ell(c,0,4,20,9,hx(k),4) if i==3 else 0); ell(c,0,-24,6,6,hx('#c8372d'),3); c.restore()
OGG['bacheca']=bacheca
def gelato(c,x,y,t):
    ell(c,x,y-4,150+8*math.sin(t),13,hx('#f3dcc0'),4); rr(c,x-104,y-84,208,84,14); fs(c,hx('#5aa8c8'),7); rr(c,x-112,y-98,224,22,8); fs(c,hx('#7fc4e0'),6); [ell(c,x+a,y-112-(i%2)*8,44,34,hx(k),6) for i,(a,k) in enumerate(((-58,'#f7b8c8'),(4,'#fff3dc'),(62,'#7a4a30')))]; [(c.move_to(x+a,y-96),c.curve_to(x+a-8,y-60,x+a+10,y-50,x+a+2,y-20-10*math.sin(t+a)),c.set_source_rgb(*hx(k)),c.set_line_width(13),c.set_line_cap(1),c.stroke()) for a,k in((-80,'#f7b8c8'),(-20,'#fff3dc'),(70,'#7a4a30'))]; text(c,'GELATO',x,y-30,34,(1,1,1),ow=6,font='Lilita One')
OGG['gelato']=gelato
# ================= la macchina del tempo
def siracusa(k):
    grad(k,'#8fd0f0','#fdf0c8',440,1000); ell(k,250,560,60,60,(1,.95,.6),0); k.rectangle(-300,860,1800,260); fs(k,hx('#3f9ac0'),6); [(k.move_to(-260+i*120,900+(i%3)*50),k.curve_to(-240+i*120,890+(i%3)*50,-220+i*120,890+(i%3)*50,-200+i*120,900+(i%3)*50),k.set_source_rgba(1,1,1,.7),k.set_line_width(6),k.stroke()) for i in range(14)]
    k.move_to(-300,870); k.curve_to(-160,760,-40,800,120,866); k.close_path(); fs(k,hx('#a8b870'),6)
    poly(k,[(560,560),(960,430),(1360,560)]); fs(k,hx('#f0e2c0'),8); rr(k,560,560,800,44,4); fs(k,hx('#f6ecd2'),8)
    for i in range(5): x=590+i*160; k.rectangle(x,604,76,480); fs(k,hx('#f6ecd2'),8); [(k.move_to(x+a,620),k.line_to(x+a,1070),k.set_source_rgba(.6,.5,.35,.4),k.set_line_width(5),k.stroke()) for a in(20,38,56)]; rr(k,x-14,600,104,26,6); fs(k,hx('#f6ecd2'),7)
    k.rectangle(-300,1070,1800,400); fs(k,hx('#d8c08a'),7)
    for x in(-170,40): k.move_to(x-40,1080); k.curve_to(x-90,980,x-60,900,x-22,880); k.line_to(x-26,840); k.line_to(x+26,840); k.line_to(x+22,880); k.curve_to(x+60,900,x+90,980,x+40,1080); k.close_path(); fs(k,hx('#c8703a'),7); k.rectangle(x-62,950,124,26); fs(k,hx('#3a2a24'),0)
BGS['sir']=dict(f=siracusa,front=legno,mus='SNK')
def emirato(k):
    grad(k,'#f6d9a0','#fbeccb'); k.rectangle(-300,840,1800,250); fs(k,hx('#2f8f96'),6)
    for i in range(24):
        for j in range(3): x,y=-280+i*76,866+j*76; k.save(); k.translate(x,y); k.rotate(.785); rr(k,-22,-22,44,44,4); fs(k,hx(('#f2c14e','#fbf3dc','#c8432a')[(i+j)%3]),4); k.restore()
    for x in(-140,360,860): k.move_to(x,1090); k.line_to(x,640); k.curve_to(x-30,520,x+70,470,x+180,440); k.curve_to(x+290,470,x+390,520,x+360,640); k.line_to(x+360,1090); k.close_path(); k.set_source_rgb(*hx('#bfe3ee')); k.fill_preserve(); k.set_source_rgb(*INK); k.set_line_width(20); k.stroke_preserve(); k.set_source_rgb(*hx('#fbf3dc')); k.set_line_width(10); k.stroke()
    for x in(40,540,1040): limb(k,[(x,1090),(x,820)],26,hx('#8a5a36'),7); [ell(k,x+a,760+b_,70,56,hx('#5f9a4a'),6) for a,b_ in((-50,20),(50,20),(0,-30))]; [ell(k,x+a,770+b_,16,16,hx('#f29a2e'),4) for a,b_ in((-60,10),(-10,-30),(40,20),(70,0),(10,30))]
    k.rectangle(-300,1090,1800,400); fs(k,hx('#e8c890'),7)
BGS['emi']=dict(f=emirato,front=tavolino,mus='LUL')
def monsub(k):
    grad(k,'#7a2f3a','#a84a50'); [(k.rectangle(i,440,30,700),k.set_source_rgba(1,.85,.5,.12),k.fill()) for i in range(-240,1400,90)]
    for x in(-190,300,790): rr(k,x,500,340,400,170); fs(k,hx('#e8c25a'),9); rr(k,x+26,526,288,348,144); fs(k,hx('#cfe6f2'),7); [(k.move_to(x+170,526),k.line_to(x+170,874),k.move_to(x+26,700),k.line_to(x+314,700),k.set_source_rgb(*hx('#e8c25a')),k.set_line_width(9),k.stroke())]
    k.rectangle(-300,930,1800,160); fs(k,hx('#5a2430'),8); [(rr(k,-260+i*200,956,160,110,8),fs(k,hx('#7a3440'),5)) for i in range(8)]; k.rectangle(-300,1090,1800,400); fs(k,hx('#8a5a36'),7)
def lampad(c,t,x,q):
    limb(c,[(540,400),(540,500)],8,hx('#c79a2a'),4)
    for g in(-1,1): [ (c.move_to(540,560),c.curve_to(540+g*a*.5,600,540+g*a,590,540+g*a,540),c.set_source_rgb(*hx('#c79a2a')),c.set_line_width(11),c.stroke()) for a in(70,150,230)]
    for a in(-230,-150,-70,0,70,150,230): rr(c,532+a,490,16,48,4); fs(c,(1,1,.95),4); ell(c,540+a,476+2*math.sin(t*9+a),8,15,hx('#ffb52e'),0); c.set_source_rgba(1,.85,.4,.14); c.arc(540+a,476,44,0,7); c.fill()
BGS['mon']=dict(f=monsub,dyn=lampad,front=tavolino,mus='VAL')
def futuro(k):
    grad(k,'#101b3a','#2a3f78'); [(k.rectangle(-240+i*92,440,46,400+(i*37)%140),k.set_source_rgba(.2,.4,.7,.35),k.fill()) for i in range(18)]; r=random.Random(3); [(k.rectangle(r.uniform(-240,1320),r.uniform(480,860),9,9),k.set_source_rgba(.6,.95,1,.7),k.fill()) for _ in range(90)]
    rr(k,-190,560,430,180,18); fs(k,hx('#16264e'),7); text(k,'MUSEO',25,634,66,hx('#6fe0e8'),ow=0,font='Lilita One'); text(k,'DEL MANGIARE',25,700,46,hx('#ffb0d8'),ow=0,font='Lilita One')
    k.rectangle(-300,1000,1800,480); fs(k,hx('#22366a'),7); [(k.move_to(540+(i-8)*80,1000),k.line_to(540+(i-8)*260,1440),k.set_source_rgba(.45,.9,1,.35),k.set_line_width(5),k.stroke()) for i in range(17)]
def suolog(c,t):
    from rig import miriam
    import rig
    c.push_group(); rig.PAL_.clear(); miriam(c,1060,1200,.78,t,face=0,granny=True,mood=-.1,lid=.35); g=c.pop_group(); c.set_source(g); c.paint_with_alpha(.62)
    [(c.rectangle(880,520+i*22+(t*30)%22,360,6),c.set_source_rgba(.4,.95,1,.28),c.fill()) for i in range(24)]
def ologr(c,t,x,q):
    a=.6+.2*math.sin(t*3); c.set_source_rgba(.4,.95,1,.13); c.move_to(1000,1010); c.line_to(860,560); c.line_to(1260,560); c.line_to(1120,1010); c.close_path(); c.fill(); x.get('suo') and suolog(c,t); text(c,x.get('olo','ANNO 2100'),1060,640,58,(.5,.97,1),ow=0,a=a,font='Lilita One')
    for i in range(3): X=-300+((t*120+i*620)%1900); Y=500+i*46; rr(c,X,Y,96,28,14); fs(c,hx(('#e2508a','#f2c14e','#5ad07a')[i]),5); ell(c,X+66,Y+6,20,10,hx('#bfeeff'),3)
BGS['fut']=dict(f=futuro,dyn=ologr,front=legno,mus='SNK')
def vortice(A,B):
    def f(c,t,q,dur):
        g=C.RadialGradient(960,540,20,960,540,1150); g.add_color_stop_rgb(0,1,.97,.8); g.add_color_stop_rgb(.25,*hx('#f2a0d0')); g.add_color_stop_rgb(.6,*hx('#5a4ac0')); g.add_color_stop_rgb(1,*hx('#17123f')); c.set_source(g); c.paint()
        for i in range(9): u=(q*.7+i/9)%1; r_=60+1150*u*u; c.save(); c.translate(960,540); c.rotate(q*2+i*.7); c.scale(1,.8); c.set_source_rgba(1,1,1,.5*(1-u)+.1); c.set_line_width(8+26*u); c.arc(0,0,r_,0,4.4); c.stroke(); c.restore()
        r=random.Random(5)
        for i in range(16):
            u=(q*.55+r.random())%1; a=r.uniform(0,6.28)+q; R_=1000*u*u; X,Y=960+R_*math.cos(a),540+R_*.7*math.sin(a); s_=.2+u; c.save(); c.translate(X,Y); c.rotate(q*3+i); ell(c,0,0,44*s_,44*s_,(1,.99,.93),6); [limb(c,[(0,0),(l*s_*math.cos(b_),l*s_*math.sin(b_))],5,INK,0) for l,b_ in((30,q*9),(20,q*2))]; c.restore()
        u=min(1,q/(dur*.8)); n=int(A+(B-A)*u*u*(3-2*u)); s_=f"{abs(n)} a.C." if n<0 else str(n); text(c,s_,960,610,210,hx('#ffde59'),ow=34,font='Lilita One')
    return f
def tmac(c,x,y,t,on=0):
    fryer(c,x,y,1,on,t); rr(c,x-60,y-214,120,46,10); fs(c,hx('#22283a'),6); text(c,'88:88' if on and int(t*8)%2 else '00:10',x,y-180,32,hx('#ff5a4a'),ow=0)
    limb(c,[(x-40,y-214),(x-66,y-290)],7,hx('#8a929a'),5); limb(c,[(x+40,y-214),(x+66,y-290)],7,hx('#8a929a'),5); [ell(c,x+g*66,y-296,13,13,hx('#f2c14e' if int(t*4+g)%2 else '#e2583c'),5) for g in(-1,1)]; [(c.move_to(x+110,y-60+i*20),c.curve_to(x+150,y-70+i*24,x+150,y-20+i*10,x+190,y-6),c.set_source_rgb(*hx(k)),c.set_line_width(7),c.stroke()) for i,k in enumerate(('#e2583c','#4fa3b8'))]
    if on: [star(c,x+math.cos(t*7+i*1.26)*150,y-130+math.sin(t*6+i*2)*120,20,1) for i in range(5)]
OGG['tmac']=tmac
def pesceg(c,x,y,t,f=1):
    ell(c,x,y-12,220,28,hx('#c8703a'),7); c.move_to(x-170,y-40); c.curve_to(x-120,y-86,x-40,y-20,x+30,y-60); c.curve_to(x+80,y-84,x+130,y-50,x+176,y-74); c.curve_to(x+150,y-30,x+90,y-24,x+40,y-26); c.curve_to(x-30,y+4,x-110,y-40,x-170,y-40); c.close_path(); fs(c,hx('#f08a6a'),7); ell(c,x-140,y-52,8,8,(1,1,1),4); ell(c,x-140,y-52,3,3,INK,0)
    if f: r=random.Random(3); [(rr(c,x-110+r.uniform(0,240),y-74+r.uniform(0,34),26,9,4),fs(c,hx('#fff0b8'),3)) for _ in range(12)]
OGG['pesceg']=pesceg
def papiro(c,x,y,t,firma=0):
    rr(c,x-120,y-150,240,140,4); fs(c,hx('#f0e0b0'),6); [(rr(c,x-134,y-170+i*150,268,28,14),fs(c,hx('#d8b878'),6)) for i in(0,1)]; [(c.move_to(x-94,y-122+i*22),c.line_to(x+90-(i%2)*30,y-122+i*22),c.set_source_rgba(.35,.2,.1,.7),c.set_line_width(5),c.stroke()) for i in range(3)]
    if firma: c.save(); c.translate(x,y-38); c.rotate(-.06); text(c,'SEBY È STATO QUI',0,0,27,hx('#c8372d'),ow=0,font='Lilita One'); c.restore()
OGG['papiro']=papiro
def cassf(c,x,y,t,fetta=0):
    ell(c,x,y-10,200,26,(1,1,1),6); c.move_to(x-160,y-28); c.line_to(x-150,y-104); c.curve_to(x-90,y-132,x+90,y-132,x+150,y-104); c.line_to(x+160,y-28); c.curve_to(x+90,y-2,x-90,y-2,x-160,y-28); c.close_path(); fs(c,hx('#d89a4a'),7); ell(c,x,y-106,150,28,hx('#fbf3e6'),6)
    [(c.move_to(x-130+i*52,y-118+(abs(i-2.5)<1)*-8),c.line_to(x-110+i*48,y-92),c.set_source_rgba(.8,.55,.25,.6),c.set_line_width(7),c.stroke()) for i in range(6)]; [(c.move_to(x-120,y-98-i*10),c.line_to(x+120,y-100-i*10),c.set_source_rgba(.8,.55,.25,.45),c.set_line_width(5),c.stroke()) for i in(0,1)]
OGG['cassf']=cassf
def cassr(c,x,y,t):
    ell(c,x-10,y-8,210,14,hx('#fbf3e6'),4); poly(c,[(x-150,y-10),(x-120,y-60),(x-40,y-80),(x-10,y-14)]); fs(c,hx('#d89a4a'),7); poly(c,[(x+20,y-10),(x+50,y-74),(x+130,y-50),(x+150,y-12)]); fs(c,hx('#d89a4a'),7); ell(c,x+6,y-22,70,22,(1,1,.97),6); [ell(c,x+a,y-24+b_,5,5,hx('#4a2a1a'),0) for a,b_ in((-30,2),(0,-6),(30,6),(48,-4))]
OGG['cassr']=cassr
def ricz(c,x,y,t):
    c.move_to(x-130,y-90); c.curve_to(x-110,y+6,x+110,y+6,x+130,y-90); c.close_path(); fs(c,hx('#2f8f96'),7); ell(c,x,y-90,130,26,(1,1,.97),6); [ell(c,x+a,y-104,40,24,(1,1,.98),5) for a in(-60,0,60)]; [(c.save(),c.translate(x-90+i*60,y-40),c.rotate(.785),rr(c,-11,-11,22,22,2),fs(c,hx('#f2c14e'),3),c.restore()) for i in range(4)]
OGG['ricz']=ricz
def timb(c,x,y,t,aperto=0):
    ell(c,x,y-10,230,26,hx('#d8d8e0'),7); c.move_to(x-180,y-26); c.line_to(x-170,y-110); c.curve_to(x-130,y-220,x+130,y-220,x+170,y-110); c.line_to(x+180,y-26); c.curve_to(x+90,y,x-90,y,x-180,y-26); c.close_path(); fs(c,hx('#d8923a'),8); [ (c.move_to(x-170+i*42,y-100+(i%2)*8),c.line_to(x-150+i*42,y-120),c.set_source_rgb(*hx('#a8642e')),c.set_line_width(7),c.stroke()) for i in range(8)]
    [ell(c,x+a,y-170+abs(a)*.18,24,12,hx('#e8ae5a'),4,.4*(1 if a>0 else -1)) for a in(-70,-24,24,70)]; ell(c,x,y-196,16,16,hx('#e8ae5a'),5)
    if aperto: poly(c,[(x+30,y-20),(x+44,y-190),(x+160,y-120),(x+172,y-24)]); fs(c,hx('#f6d078'),6); r=random.Random(5); [ell(c,x+r.uniform(60,150),y-r.uniform(36,120),12,7,hx(k),3) for k in('#c8432a','#7fae5a','#fff0c8','#8a4a2a','#f2b63c')*4]
OGG['timb']=timb
def teca(c,x,y,t):
    rr(c,x-150,y-60,300,60,8); fs(c,hx('#3a4f8a'),7); text(c,'LE RICETTE DI MIRIAM, 2026',x,y-22,20,hx('#bfeeff'),ow=0); c.save(); c.translate(x,y-150); c.scale(.36,.36); c.rotate(-.06+.01*math.sin(t)); book(c,0,0,430,0,glow=.5); c.restore(); rr(c,x-140,y-290,280,230,16); c.set_source_rgba(.7,.95,1,.18); c.fill_preserve(); c.set_source_rgba(.8,.98,1,.9); c.set_line_width(7); c.stroke()
OGG['teca']=teca
def pillole(c,x,y,t): ell(c,x,y-10,170,22,hx('#dfe8f2'),6); [(rr(c,x-90+i*66,y-44,46,22,11),fs(c,hx(k),5)) for i,k in enumerate(('#e2508a','#5ad07a','#f2c14e'))]
OGG['pillole']=pillole
v_a,v_b,v_c,v_d,v_e=vortice(2027,-400),vortice(-400,1000),vortice(1000,1850),vortice(1850,2100),vortice(2100,2027)
def v_g(c,t,q,dur):
    v_b(c,t,3.9,1.); c.set_source_rgba(.1,.05,.3,.0); c.paint(); 
def orolog(c,t,q,dur):
    c.set_source_rgb(*hx('#2a3468')); c.paint(); ell(c,960,560,330,330,(1,.99,.93),16); [limb(c,[(960+270*math.cos(i*.5236),560+270*math.sin(i*.5236)),(960+300*math.cos(i*.5236),560+300*math.sin(i*.5236))],12,INK,0) for i in range(12)]; a=q*14; limb(c,[(960,560),(960+240*math.sin(a),560-240*math.cos(a))],16,INK,0); limb(c,[(960,560),(960+150*math.sin(a/12),560-150*math.cos(a/12))],24,INK,0); ell(c,960,560,22,22,hx('#c8372d'),6); text(c,'+ 24 ORE',960,150,120,hx('#ffde59'),ow=26,font='Lilita One')
__all__+=['v_a','v_b','v_c','v_d','v_e','orolog']

def anni(k):
    grad(k,'#ead9a8','#f6ecc8'); [(k.arc(-240+i*90+(j%2)*45,470+j*80,9,0,7),k.set_source_rgba(.75,.45,.3,.35),k.fill()) for i in range(18) for j in range(5)]
    k.rectangle(-300,850,1800,240); fs(k,hx('#e8e0cc'),6); [(k.move_to(x,850),k.line_to(x,1090),k.set_source_rgba(.5,.45,.35,.35),k.set_line_width(4),k.stroke()) for x in range(-300,1500,80)]
    rr(k,-230,760,330,330,10); fs(k,hx('#8a4a34'),8); rr(k,-190,880,120,130,50); fs(k,hx('#2a1a16'),7); [ell(k,-130+a,975+b_,22,34,hx(c_),0) for a,b_,c_ in((-18,6,'#e2583c'),(16,4,'#f29a2e'),(0,-8,'#ffd86a'))]; rr(k,-40,880,110,130,50); fs(k,hx('#6a3626'),6); k.rectangle(-250,744,370,30); fs(k,hx('#5a5a62'),7); limb(k,[(-60,744),(-60,440)],40,hx('#5a5a62'),8)
    rr(k,330,500,170,220,8); fs(k,(1,1,.97),7); k.rectangle(330,500,170,56); fs(k,hx('#c8372d'),6); text(k,'1966',415,668,72,INK,ow=0,font='Lilita One'); text(k,'MARZO',415,600,34,hx('#c8372d'),ow=0,font='Lilita One')
    k.rectangle(600,700,640,22); fs(k,hx('#9a6a42'),6); rr(k,650,560,230,140,18); fs(k,hx('#a8642e'),7); ell(k,712,630,44,44,hx('#e8c890'),6); [(k.move_to(780+i*16,590),k.line_to(780+i*16,670),k.set_source_rgb(*hx('#5a3018')),k.set_line_width(6),k.stroke()) for i in range(5)]; [(rr(k,930+i*76,620-(i%2)*14,52,80+(i%2)*14,10),fs(k,hx(('#7fae5a','#e8b050','#c8d8e0')[i]),6)) for i in range(3)]
    k.rectangle(-300,1090,1800,400); fs(k,hx('#a8704a'),6)
BGS['ann']=dict(f=anni,front=tavolino,mus='VAL')
v_f,v_h=vortice(1850,1966),vortice(1966,2100)
def ombrsuo(c,t,x,q): pass
def macchiato(c,x,y,t): quad(c,x,y,t,aperto=1); ell(c,x+80,y-30,56,17,hx('#c8432a'),0,-.1); [ell(c,x+a,y-24+b_,r_,r_*.5,hx('#c8432a'),0) for a,b_,r_ in((20,6,12),(140,8,14),(-20,-12,8))]
OGG['macchiato']=macchiato
__all__+=['v_f','v_h']
# ================= il pranzo della domenica
def forno_(k):
    grad(k,'#f4dcb4','#fbeed4'); k.rectangle(-300,860,1800,230); fs(k,hx('#c98a5a'),6); [(k.move_to(x,860),k.line_to(x,1090),k.set_source_rgba(.4,.2,.1,.3),k.set_line_width(5),k.stroke()) for x in range(-300,1500,110)]
    rr(k,220,556,640,90,20); fs(k,hx('#8a3f2a'),8); text(k,'PANIFICIO',540,626,76,hx('#ffe9b0'),ow=0,font='Lilita One')
    for y in(720,836):
        k.rectangle(-240,y,1560,20); fs(k,hx('#8a5a36'),6)
        for i in range(12): x=-190+i*126; (ell(k,x,y-28,48,28,hx('#d89a55'),6) if (i+y//100)%2 else (rr(k,x-56,y-44,112,42,20),fs(k,hx('#c98a45'),6))); [(k.move_to(x+a,y-44),k.line_to(x+a+14,y-22),k.set_source_rgb(*hx('#a0642e')),k.set_line_width(6),k.stroke()) for a in(-24,2)]
    k.rectangle(-300,1090,1800,400); fs(k,hx('#a8704a'),6)
def numerino(c,t,x,q): rr(c,930,560,190,100,12); fs(c,hx('#22283a'),7); text(c,str(x.get('num',12)),1025,636,76,hx('#ff5a4a'),ow=0,font='Lilita One')
BGS['for']=dict(f=forno_,dyn=numerino,front=legno,mus='SNK')
def orol(k_):
    def f(c,t,q,dur):
        c.set_source_rgb(*hx('#c8432a')); c.paint(); [(c.save(),c.translate(960,540),c.rotate(i*.3927+q*.1),c.move_to(0,0),c.line_to(1300,-130),c.line_to(1300,130),c.close_path(),c.set_source_rgba(1,1,1,.07),c.fill(),c.restore()) for i in range(0,16,2)]
        ell(c,960,470,270,270,(1,.99,.93),16); H,M_=[int(z) for z in k_.split(':')]; u=min(1,q/.7); a=(M_/60)*6.283-(1-u)*6; b=((H%12)+M_/60)/12*6.283-(1-u)*.8; [limb(c,[(960+216*math.cos(i*.5236),470+216*math.sin(i*.5236)),(960+242*math.cos(i*.5236),470+242*math.sin(i*.5236))],11,INK,0) for i in range(12)]; limb(c,[(960,470),(960+195*math.sin(a),470-195*math.cos(a))],15,INK,0); limb(c,[(960,470),(960+125*math.sin(b),470-125*math.cos(b))],22,INK,0); ell(c,960,470,20,20,hx('#c8372d'),5); text(c,'Ore '+k_,960,910,130,hx('#ffde59'),ow=28,font='Lilita One')
    return f
o_7,o_8,o_9,o_10,o_11,o_12,o_1230,o_13,o_16=[orol(z) for z in('7:00','7:45','9:00','10:15','11:00','11:45','12:40','13:00','16:00')]
def caponp(c,x,y,t):
    ell(c,x,y-12,190,28,(1,1,1),6); c.move_to(x-150,y-26); c.curve_to(x-120,y-108,x+120,y-108,x+150,y-26); c.close_path(); fs(c,hx('#a8502e'),7); r=random.Random(4)
    for i in range(34): a=r.uniform(-120,120); h=r.uniform(6,66)*(1-(a/150)**2); k=('#5a2f4a','#5a2f4a','#7fae5a','#c8432a','#9ab84a')[i%5]; ell(c,x+a,y-30-h,17 if i%5<2 else 11,11 if i%5<2 else 9,hx(k),4,r.uniform(-1,1))
OGG['caponp']=caponp
def falsom(c,x,y,t,tagliato=0):
    ell(c,x,y-10,220,24,(1,1,1),6); rr(c,x-170,y-108,340,94,46); fs(c,hx('#9a5230'),8); [(c.move_to(x-120+i*48,y-106),c.curve_to(x-108+i*48,y-80,x-108+i*48,y-40,x-120+i*48,y-16),c.set_source_rgb(*hx('#f0e0c0')),c.set_line_width(7),c.stroke()) for i in range(6)]
    if tagliato: ell(c,x+150,y-60,46,50,hx('#b8683c'),7); ell(c,x+150,y-60,32,36,hx('#d89a6a'),4); ell(c,x+150,y-60,18,21,(1,1,1),4); ell(c,x+150,y-60,9,10,hx('#f2b63c'),0)
OGG['falsom']=falsom
def anell(c,x,y,t,aperto=0):
    ell(c,x,y-10,220,26,(1,1,1),6); c.move_to(x-160,y-26); c.line_to(x-146,y-140); c.curve_to(x-80,y-174,x+80,y-174,x+146,y-140); c.line_to(x+160,y-26); c.curve_to(x+80,y,x-80,y,x-160,y-26); c.close_path(); fs(c,hx('#6a3650'),8); [(c.move_to(x-146+i*49,y-142),c.curve_to(x-140+i*49,y-90,x-150+i*50,y-50,x-154+i*51,y-20),c.set_source_rgb(*hx('#4a2438')),c.set_line_width(6),c.stroke()) for i in range(1,6)]; ell(c,x,y-146,140,24,hx('#d8743a'),6); r=random.Random(3)
    for i in range(24): g=r.uniform(0,6.28); q=r.uniform(0,1)**.5; c.new_sub_path(); c.arc(x+124*q*math.cos(g),y-148+16*q*math.sin(g),7,0,7); c.set_source_rgb(*hx('#f6d078')); c.set_line_width(5); c.stroke()
    [ell(c,x+a,y-150+b_,7,7,hx('#7fae5a'),3) for a,b_ in((-60,4),(-10,-8),(40,6),(80,-4))]
OGG['anell']=anell
def gelop(c,x,y,t):
    a=.03*math.sin(t*9); ell(c,x,y-10,180,24,(1,1,1),6); c.save(); c.translate(x,y-18); c.transform(C.Matrix(1,0,a*2,1,0,0)); c.move_to(-120,0); c.curve_to(-116,-90,-90,-124,-60,-128); c.curve_to(-30,-140,30,-140,60,-128); c.curve_to(90,-124,116,-90,120,0); c.curve_to(50,18,-50,18,-120,0); c.close_path(); c.set_source_rgba(*hx('#f58a1f'),.94); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); ell(c,-74,-80,9,30,(1,1,1),0,a=.7); [ell(c,b_,-132,8,5,hx('#7fae5a'),3) for b_ in(-30,-8,14,34)]; c.restore()
OGG['gelop']=gelop
def busta(c,x,y,t,pane=1):
    if pane: [ (rr(c,x-60+i*50,y-240+i*16,44,150,20),fs(c,hx('#d89a55'),6)) for i in range(3)]
    poly(c,[(x-90,y),(x-100,y-150),(x-60,y-136),(x-20,y-154),(x+24,y-138),(x+70,y-152),(x+100,y-140),(x+90,y)]); fs(c,hx('#d8b078'),7); text(c,'PANE',x,y-50,46,hx('#8a4a2a'),ow=0,font='Lilita One')
OGG['busta']=busta
def pani(c,x,y,t):
    for i in range(9): a,b_=-190+(i%5)*95+(i//5)*48,(i//5)*56; rr(c,x+a-56,y-58-b_,112,54,26); fs(c,hx(('#d89a55','#c98a45','#e0ae6a')[i%3]),6); [(c.move_to(x+a+k,y-52-b_),c.line_to(x+a+k+14,y-28-b_),c.set_source_rgb(*hx('#a0642e')),c.set_line_width(6),c.stroke()) for k in(-24,4)]
OGG['pani']=pani
def tapper(c,x,y,t):
    for i in range(5): w=130-i*8; yy=y-i*50; rr(c,x-w,yy-46,w*2,46,10); c.set_source_rgba(.75,.9,.98,.9); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); rr(c,x-w+12,yy-32,w*2-24,26,6); fs(c,hx(('#d8743a','#a8502e','#9a5230','#f58a1f','#6a3650')[i]),0); rr(c,x-w-6,yy-54,w*2+12,14,6); fs(c,hx(('#c8432a','#4fa3b8','#f2c14e','#7fae5a','#e58aa8')[i]),5)
OGG['tapper']=tapper
def sedie(c,x,y,t):
    for i,k in enumerate(('#c8432a','#4fa3b8','#8a5a36','#f2c14e')): a=x-260+i*170; limb(c,[(a-40,y),(a-40,y-200)],12,hx(k),6); limb(c,[(a+40,y),(a+40,y-90)],12,hx(k),6); rr(c,a-52,y-104,104,24,8); fs(c,hx(k),6); rr(c,a-48,y-210,24,110,8); fs(c,hx(k),6)
OGG['sedie']=sedie
def aranc(c,x,y,t): [ (ell(c,x+a,y-34-b_,34,34,hx('#f58a1f'),6),ell(c,x+a+6,y-62-b_,12,6,hx('#5f9a4a'),3)) for a,b_ in((-80,0),(0,0),(80,0),(-40,56),(40,56))]
OGG['aranc']=aranc
__all__+=['o_7','o_8','o_9','o_10','o_11','o_12','o_1230','o_13','o_16']
# ================= l'isola dei fornelli
def isola_(k,notte=0):
    a,b_=('#101a44','#3a3a7a') if notte else ('#7fd0f0','#fdf3cf'); grad(k,a,b_,440,900)
    if notte: r=random.Random(6); [ell(k,r.uniform(-240,1320),r.uniform(440,760),r.uniform(1.5,3.5),r.uniform(1.5,3.5),(1,1,.9),0,a=.9) for _ in range(80)]; ell(k,1040,540,52,52,(1,.97,.82),0)
    else: ell(k,1060,560,64,64,(1,.95,.6),0)
    k.rectangle(-300,800,1800,220); fs(k,hx('#1c4a7a' if notte else '#35a8c8'),6); [(k.move_to(-270+i*130,836+(i%4)*40),k.curve_to(-250+i*130,824+(i%4)*40,-226+i*130,824+(i%4)*40,-206+i*130,836+(i%4)*40),k.set_source_rgba(1,1,1,.55),k.set_line_width(6),k.stroke()) for i in range(13)]
    k.move_to(-300,1440); k.line_to(-300,960); k.curve_to(0,900,300,1010,620,960); k.curve_to(900,920,1200,990,1500,950); k.line_to(1500,1440); k.close_path(); fs(k,hx('#8a7a5a' if notte else '#f2dca4'),7)
    # rocce di tufo e fichi d'India
    poly(k,[(-300,1010),(-300,640),(-210,600),(-120,680),(-90,800),(-20,880),(0,1000)]); fs(k,hx('#7a6a58' if notte else '#dcb87a'),8)
    for x,y,s in((-160,650,1.),(1230,960,1.2)):
        for a_,b2,q in((0,0,0),(-46,-64,-.4),(44,-70,.4),(0,-120,0),(80,-130,.6)): ell(k,x+a_*s,y+b2*s,34*s,48*s,hx('#2f5a3a' if notte else '#6fae5a'),6,q); [ell(k,x+(a_+g*16)*s,y+(b2-42)*s,9*s,12*s,hx('#e2503a'),4) for g in(-1,1)]
def capanna(k,notte=0):
    isola_(k,notte); [limb(k,[(x,1010),(x,690)],20,hx('#8a5a36'),7) for x in(330,730)]; poly(k,[(250,710),(530,520),(810,710)]); fs(k,hx('#b8934a' if not notte else '#6a5a3a'),8); [(k.move_to(530,524),k.line_to(270+i*52,712),k.set_source_rgba(.35,.22,.1,.5),k.set_line_width(5),k.stroke()) for i in range(11)]; rr(k,400,600,260,70,8); fs(k,hx('#d8a868'),6); text(k,'ISOLA',530,650,48,hx('#8a3f2a'),ow=0,font='Lilita One')
def fuoco(c,t,x,q):
    X=540; g=C.RadialGradient(X,1030,10,X,1030,620); g.add_color_stop_rgba(0,1,.7,.3,.6); g.add_color_stop_rgba(1,1,.6,.2,0); c.set_source(g); c.rectangle(-400,300,2000,1200); c.fill()
def gabb(c,t,x,q):
    for i in range(3): X=-260+((t*46+i*560)%1700); Y=520+i*46+14*math.sin(t*2+i); w=10*math.sin(t*7+i); c.move_to(X-34,Y-w); c.curve_to(X-20,Y-16-w,X-6,Y-8,X,Y); c.curve_to(X+6,Y-8,X+20,Y-16-w,X+34,Y-w); c.set_source_rgb(*hx('#4a5a6a')); c.set_line_width(7); c.stroke()
BGS['iso']=dict(f=capanna,dyn=gabb,front=legno,mus='TAR')
BGS['isn']=dict(f=lambda k:capanna(k,1),dyn=fuoco,front=legno,mus='LUL')
def confes(k):
    grad(k,'#c89a5a','#e0b878'); [(k.rectangle(-300+i*76,440,70,1000),fs(k,hx(('#c89650','#b8863f')[i%2]),5),k.rectangle(-300+i*76,640+(i%3)*90,70,12),k.set_source_rgba(.3,.18,.08,.5),k.fill()) for i in range(24)]
    rr(k,250,566,580,110,16); fs(k,hx('#8a3f2a'),8); text(k,'CONFESSIONALE',540,644,66,hx('#ffe9b0'),ow=0,font='Lilita One')
def rec(c,t,x,q):
    if int(t*2)%2: ell(c,-120,640,20,20,hx('#ff3a2a'),0)
    text(c,'REC',-30,660,52,(1,1,1),ow=8,font='Lilita One')
BGS['cfs']=dict(f=confes,dyn=rec,front=legno,mus='SNK')
def falo(c,x,y,t):
    [limb(c,[(x-90+i*10,y-6-i*6),(x+80-i*14,y-30+i*8)],22,hx('#7a4a2c'),6) for i in range(3)]; [ell(c,x+a,y-2,26,14,hx('#8a8a90'),5) for a in(-130,-90,90,130,0)]
    for i,(a,h,k) in enumerate(((-44,110,'#e2583c'),(44,120,'#e2583c'),(0,170,'#f29a2e'),(-14,100,'#ffd23f'),(18,80,'#fff0a0'))): h2=h*(1+.14*math.sin(t*11+i*2)); c.move_to(x+a-36,y-28); c.curve_to(x+a-46,y-28-h2*.5,x+a-6,y-28-h2*.6,x+a+6*math.sin(t*7+i),y-28-h2); c.curve_to(x+a+10,y-28-h2*.6,x+a+46,y-28-h2*.5,x+a+36,y-28); c.close_path(); fs(c,hx(k),5 if i<3 else 0)
OGG['falo']=falo
def brace(c,x,y,t):
    falo(c,x,y,t*.6); c.rectangle(x-190,y-120,380,12); fs(c,hx('#4a4a52'),5); [limb(c,[(x+g*176,y),(x+g*176,y-114)],12,hx('#4a4a52'),5) for g in(-1,1)]
    for i in(0,1): X=x-84+i*170; ell(c,X,y-140,70,26,hx('#9ab4c4'),7); poly(c,[(X+60,y-140),(X+100,y-166),(X+98,y-114)]); fs(c,hx('#7f97a8'),6); ell(c,X-46,y-146,7,7,(1,1,1),4); [(c.move_to(X-20+j*24,y-160),c.line_to(X-26+j*24,y-120),c.set_source_rgb(*hx('#4a3a34')),c.set_line_width(6),c.stroke()) for j in range(3)]
    for i in range(3): q=(t*.5+i*.33)%1; a=x-90+i*90; c.move_to(a,y-180-q*60); c.curve_to(a+14,y-200-q*60,a-14,y-220-q*60,a,y-240-q*60); c.set_source_rgba(1,1,1,.7*(1-q)); c.set_line_width(9); c.stroke()
OGG['brace']=brace
def salmor(c,x,y,t): c.move_to(x-90,y-70); c.curve_to(x-76,y+4,x+76,y+4,x+90,y-70); c.close_path(); fs(c,(1,1,.97),7); ell(c,x,y-70,90,20,hx('#d8c840'),6); [ell(c,x+a,y-72+b_,6,4,hx('#4f7f3a'),0) for a,b_ in((-50,0),(-20,6),(10,-6),(40,4),(62,-2),(-4,2))]; limb(c,[(x+30,y-74),(x+80,y-190)],8,hx('#8a7a3a'),4); [ell(c,x+80+a,y-196-b_,13,8,hx('#7a8a3a'),4,.6) for a,b_ in((-12,-10),(10,4),(-4,16),(12,24))]
OGG['salmor']=salmor
def maccof(c,x,y,t): ell(c,x,y-10,190,24,hx('#d8b878'),7); [(rr(c,x-150+(i%5)*62+(i//5)*30,y-58-(i//5)*44,52,42,8),fs(c,hx(('#c8a03a','#b8903a','#d8b04a')[i%3]),6),c.rectangle(x-142+(i%5)*62+(i//5)*30,y-50-(i//5)*44,14,6),c.set_source_rgba(1,1,1,.4),c.fill()) for i in range(9)]
OGG['maccof']=maccof
def panpom(c,x,y,t):
    ell(c,x,y-10,200,22,hx('#d8b878'),7)
    for i in(-1,0,1): X=x+i*120; ell(c,X,y-44,62,30,hx('#d89a55'),7); ell(c,X,y-50,52,22,hx('#e2583c'),4); [ell(c,X+a,y-52+b_,4,3,hx('#4f7a3a'),0) for a,b_ in((-24,0),(-6,6),(10,-6),(26,4))]; ell(c,X-10,y-56,14,5,(1,.9,.5),0,a=.6)
OGG['panpom']=panpom
def urna(c,x,y,t): rr(c,x-90,y-150,180,150,12); fs(c,hx('#b8863f'),7); [(c.rectangle(x-90+i*36,y-150,4,150),c.set_source_rgba(.3,.18,.08,.5),c.fill()) for i in range(1,5)]; rr(c,x-40,y-160,80,16,6); fs(c,INK,0); text(c,'VOTI',x,y-60,48,hx('#ffe9b0'),ow=12,font='Lilita One')
OGG['urna']=urna
def granita(c,x,y,t): c.move_to(x-46,y-130); c.line_to(x-34,y); c.line_to(x+34,y); c.line_to(x+46,y-130); c.close_path(); fs(c,hx('#fff3c8'),6); ell(c,x,y-134,48,26,(1,.99,.9),6); ell(c,x-10,y-152,30,20,(1,.99,.9),5); limb(c,[(x+16,y-140),(x+46,y-226)],8,hx('#e2508a'),4); ell(c,x+90,y-24,52,26,hx('#d89a55'),6); ell(c,x+90,y-50,24,18,hx('#d89a55'),6)
OGG['granita']=granita
def zattera(c,x,y,t): 
    for i in range(6): rr(c,x-190,y-24-i*4,380,22,10) if 0 else None
    [(rr(c,x-200+i*66,y-44,60,44,18),fs(c,hx(('#a8743c','#8a5a30')[i%2]),6)) for i in range(6)]; limb(c,[(x,y-40),(x,y-300)],14,hx('#8a5a36'),6); poly(c,[(x+8,y-290),(x+150,y-130),(x+8,y-90)]); fs(c,(1,1,.96),7); [ell(c,x+40+i*24,y-150+(i%2)*20,9,9,hx('#4fa3b8'),0) for i in range(3)]; text(c,'OFFERTA',x+62,y-168,20,hx('#c8372d'),ow=0)
OGG['zattera']=zattera
def porto(c,t,q,dur):
    g=C.LinearGradient(0,0,0,1080); g.add_color_stop_rgb(0,*hx('#7fd0f0')); g.add_color_stop_rgb(1,*hx('#e8f6f8')); c.set_source(g); c.paint(); c.rectangle(0,620,1920,460); fs(c,hx('#35a8c8'),8)
    for i in range(12): x=140+i*140; h=150+(i*53)%110; c.rectangle(x,620-h,128,h); fs(c,hx(('#f2c4a0','#f6e0a8','#e8a890','#f0d0c0')[i%4]),7); [(rr(c,x+20+j*52,650-h,34,44,4),fs(c,hx('#5a8aa8'),4)) for j in(0,1)]
    rr(c,820,470,280,70,10); fs(c,hx('#c8372d'),7); text(c,'GRANITE',960,522,50,(1,1,1),ow=0,font='Lilita One'); c.move_to(300,1000); c.curve_to(500,930,900,930,1100,1000); c.line_to(1100,1080); c.line_to(300,1080); c.close_path(); fs(c,hx('#f2dca4'),8); text(c,"L'ISOLA",700,1050,56,hx('#8a5a36'),ow=0,font='Lilita One')
    X=1300; c.move_to(1000,960); c.line_to(1000,700); c.set_dash([18,14]); c.set_source_rgb(*hx('#c8372d')); c.set_line_width(9); c.stroke(); c.set_dash([]); text(c,'200 metri',1190,840,72,hx('#ffde59'),ow=20,font='Lilita One')
__all__+=['porto']
def sasso(c,x,y,t): ell(c,x,y-8,150,18,(1,1,1),6); c.move_to(x-104,y-20); c.curve_to(x-112,y-96,x-40,y-110,x+20,y-100); c.curve_to(x+90,y-96,x+116,y-60,x+104,y-20); c.curve_to(x+40,y-4,x-50,y-4,x-104,y-20); c.close_path(); fs(c,hx('#7a7268'),8); [(c.move_to(x+a,y-84),c.line_to(x+a+16,y-62),c.line_to(x+a+8,y-44),c.set_source_rgb(*hx('#4a443e')),c.set_line_width(6),c.stroke()) for a in(-54,-8,40)]
OGG['sasso']=sasso
