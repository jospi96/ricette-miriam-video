from props2 import *
CR=hx('#e2b36a'); DO=hx('#f7ead0')
def dough(c,x,y,t,r=95): ell(c,x,y,r*(1+.03*math.sin(t*9)),r*.3,DO,7); ell(c,x-r*.2,y-r*.07,r*.4,r*.08,(1,1,1),0,a=.6)
def pizza(c,x,y,t):
    ell(c,x,y,190,46,CR,7); ell(c,x,y-5,165,36,hx('#d4492f'),0); r=random.Random(1)
    for i in range(9): a=r.random()*6.3; q=r.random()**.5; ell(c,x+a*0+130*q*math.cos(a),y-6+26*q*math.sin(a),28,9,hx('#fff6e0'),3,ink=hx('#e8c9a0'))
    for i in range(6): a=i*1.05; ell(c,x+90*math.cos(a),y-7+18*math.sin(a),15,6,hx('#4f9a45'),3,a)
def chicken(c,x,y,t,g=1):
    k=mix(hx('#f5d3b5'),hx('#b8682a'),g); dish(c,x,y,190); poly(c,[(x-130,y-30),(x-110,y-100),(x-20,y-134),(x+90,y-110),(x+136,y-50),(x+90,y-8),(x-70,y-6)]); fs(c,k,7)
    for q in(-1,1): poly(c,[(x+q*70-10,y-30),(x+q*96,y-74),(x+q*142,y-64),(x+q*150,y-30),(x+q*100,y-12)]); fs(c,mix(k,INK,.08),6); limb(c,[(x+q*146,y-46),(x+q*186,y-62)],12,(1,.97,.9),9)
    ell(c,x-30,y-100,40,13,(1,1,1),0,-.2,.35)
    if g>.5:
        for i in range(5): ell(c,x-60+i*30,y-60+(i%2)*14,8,4,hx('#4f8a3a'),0,.5)
def lemon(c,x,y,t): ell(c,x,y,40,30,hx('#f7d93d'),6,-.2); ell(c,x+36,y-8,8,7,hx('#f7d93d'),5); ell(c,x-12,y-10,12,6,(1,1,1),0,a=.6)
def fryer_(c,x,y,t,on=0): fryer(c,x,y,1,on,t)
def bowl_(c,x,y,t,lvl=.7,dome=0,face=0):
    c.save(); c.translate(x,y); c.scale(1.05,1.05); bowl(c,0,0,1,hx('#f6e3b4'),lvl,dome*(1+.02*math.sin(t*3)))
    if face>.5:
        for k in(-1,1): ell(c,k*36,-190,12,15,INK,0); ell(c,k*36+4,-196,4,4,(1,1,1),0)
        mouth(c,0,-164,22,.3,.8)
    c.restore()
def loaf(c,x,y,t):
    dish(c,x,y,200)
    for a,b in((-100,-34),(0,-30),(100,-34),(-52,-84),(52,-84)):
        ell(c,x+a,y+b,66,44,hx('#d69a4e'),6); ell(c,x+a-8,y+b-14,40,16,hx('#f3dcae'),0,-.1,.8); c.move_to(x+a-26,y+b-8); c.curve_to(x+a-8,y+b-24,x+a+10,y+b-24,x+a+30,y+b-10); c.set_source_rgb(*hx('#9a6428')); c.set_line_width(5); c.stroke()
def pumpkin_(c,x,y,s,eyes=False):
    c.save(); c.translate(x,y); c.scale(s,s); O=hx('#ee8a2e')
    for k in(-92,92,-48,48,0): ell(c,k,0,68,126,mix(O,INK,.05*abs(k)/60),7)
    c.move_to(-14,-116); c.curve_to(-18,-160,4,-176,24,-182); c.line_to(36,-160); c.curve_to(16,-150,14,-136,16,-114); c.close_path(); fs(c,hx('#5f8a3a'),6); ell(c,-60,-60,14,30,(1,1,1),0,.3,.35); c.restore()
def pump(c,x,y,t): c.save(); c.translate(x,y); c.rotate(t*5); pumpkin_(c,0,0,.9); c.restore()
def cubes(c,x,y,t,col='#ee9a3e'):
    dish(c,x,y,190); r=random.Random(3)
    for a,b in[(-110,-14),(-56,-8),(0,-14),(56,-8),(108,-14),(-80,-52),(-24,-50),(30,-52),(84,-50),(-46,-90),(12,-90),(56,-88),(4,-124)]: c.save(); c.translate(x+a,y+b); c.rotate(r.uniform(-.4,.4)); rr(c,-24,-22,48,42,8); fs(c,hx(col),5); c.rectangle(-15,-15,18,7); c.set_source_rgba(1,1,1,.4); c.fill(); c.restore()
def potty(c,x,y,t,col='#e8963c'):
    for k in(-1,1): limb(c,[(x+k*170,y-104),(x+k*216,y-100),(x+k*172,y-70)],14,hx('#4c4744'))
    ell(c,x,y-140,178,48,hx('#8f8882'),8); c.save(); ell(c,x,y-137,160,38); c.clip(); c.set_source_rgb(*hx(col)); c.paint()
    for i in range(8): u=(t*.9+i*.37)%1; ell(c,x+((i*73)%280)-140,y-137+((i*31)%50)-25,6+12*u,3+6*u,mix(hx(col),(1,1,1),.45),0,a=1-u)
    c.restore(); c.move_to(x-178,y-140); c.line_to(x-166,y-18); c.curve_to(x-160,y+4,x+160,y+4,x+166,y-18); c.line_to(x+178,y-140); c.curve_to(x+168,y-72,x-168,y-72,x-178,y-140); c.close_path(); fs(c,hx('#4f8a92'),8); ell(c,x-104,y-54,13,30,(1,1,1),0,.1,.35)
    for i in range(3): u=(t*.5+i/3)%1; ell(c,x-60+i*60+14*math.sin(t*3+i),y-170-150*u,18+14*u,26+14*u,(1,1,1),0,a=.4*(1-u))
def soup(c,x,y,t,col='#f0a040'):
    ell(c,x,y-60,176,46,(1,1,1),7); ell(c,x,y-60,146,33,hx(col),4); c.new_path(); c.set_source_rgba(1,1,.8,.7); c.set_line_width(6); c.move_to(x-70,y-62); c.curve_to(x-30,y-86,x+20,y-40,x+76,y-66); c.stroke(); c.move_to(x-176,y-60); c.curve_to(x-150,y-6,x-80,y+6,x,y+6); c.curve_to(x+80,y+6,x+150,y-6,x+176,y-60); c.curve_to(x+140,y-2,x-140,y-2,x-176,y-60); c.close_path(); fs(c,hx('#eef2f4'),7)
def balls(c,x,y,t,n=10,red=0):
    dish(c,x,y,185)
    for i in range(int(round(n))): sfincia(c,x+SP[i][0]*1.05,y+SP[i][1]-4,.98,1 if not red else .9,0,i+40); red and ell(c,x+SP[i][0]*1.05,y+SP[i][1]-4,30,24,hx('#c4502c'),0,a=.45)
def auberg(c,x,y,t):
    dish(c,x,y,190)
    for i in range(6): ell(c,x-120+i*48,y-16-(i%2)*8,40,26,hx('#5a2f66'),6,.2); ell(c,x-120+i*48,y-18-(i%2)*8,31,18,hx('#f1e7c4'),0,.2)
    c.save(); c.translate(x,y-78); c.rotate(-.15); poly(c,[(-120,0),(-90,-34),(0,-32),(90,-44),(124,0),(90,42),(0,30),(-90,32)]); fs(c,hx('#5a2f66'),7); ell(c,20,-18,60,8,(1,1,1),0,a=.35); limb(c,[(-116,0),(-150,-10)],18,hx('#5f9448'),9); c.restore()
def pasta(c,x,y,t):
    dish(c,x,y,190); poly(c,[(x-140,y-10),(x-110,y-64),(x-40,y-104),(x+40,y-106),(x+110,y-64),(x+140,y-10),(x,y+6)]); fs(c,hx('#d9582f'),7); r=random.Random(5)
    for i in range(22): a,b=r.uniform(-105,105),r.uniform(-74,-10); c.save(); c.translate(x+a,y+b); c.rotate(r.random()*3); rr(c,-26,-8,52,16,7); fs(c,hx('#f0b850'),4); c.restore()
    for i in range(7): ell(c,x-90+i*30,y-60+((i*37)%30),20,8,hx('#5a2f66'),4,i)
    for i in range(24): c.save(); c.translate(x+r.uniform(-60,60),y-100+r.uniform(-10,34)); c.rotate(r.random()*3); c.rectangle(-9,-3,18,6); c.set_source_rgb(1,1,1); c.fill(); c.restore()
def ring(c,x,y,t,n=1):
    dish(c,x,y,200)
    if n<=.02:
        ell(c,x,y-4,30,9); c.set_source_rgb(*hx('#c79a5a')); c.set_line_width(4); c.set_dash([8,8]); c.stroke(); c.set_dash([]); return
    a=2*math.pi*n; c.save()
    if n<.99: c.move_to(x,y-60); c.arc(x,y-60,330,-1.2,-1.2+a); c.close_path(); c.clip()
    ell(c,x,y-54,172,70,hx('#c98a3e'),7); rr(c,x-172,y-62,344,2,1); ell(c,x,y-72,170,62,hx('#e8b765'),6); ell(c,x,y-78,52,17,hx('#7a4a1e'),6); r=random.Random(4)
    for i in range(60): q=r.random()*6.3; d=r.uniform(.45,.95); ell(c,x+160*d*math.cos(q),y-74+54*d*math.sin(q),4,3,(1,1,1),0)
    c.restore()
def buns(c,x,y,t,g=1):
    dish(c,x,y,200)
    for a,b in((-110,-26),(0,-22),(110,-26),(-56,-76),(56,-76),(0,-122)): ell(c,x+a,y+b,62,38+8*g,mix(DO,hx('#d58f3e'),g),6); ell(c,x+a-14,y+b-16,24,9,(1,1,1),0,-.3,.5)
def graffe(c,x,y,t,sug=0):
    dish(c,x,y,195); r=random.Random(2)
    for a,b in((-104,-24),(0,-20),(104,-24),(-52,-72),(52,-72),(0,-118)):
        ell(c,x+a,y+b,58,34,hx('#d08a3a'),6); ell(c,x+a,y+b-4,18,9,hx('#8a5220'),5)
        for i in range(int(26*sug)): q=r.random()*6.3; d=r.uniform(.45,.92); c.rectangle(x+a+54*d*math.cos(q),y+b+30*d*math.sin(q),5,5); c.set_source_rgb(1,1,1); c.fill()
def candle(c,x,y,t,h=1):
    ell(c,x,y,44,12,hx('#d9b04a'),6); H=max(10,170*h); rr(c,x-15,y-H,30,H,6); fs(c,hx('#fdf1e0'),6); f=1+.12*math.sin(t*17+x); g=C.RadialGradient(x,y-H-34,4,x,y-H-34,130); g.add_color_stop_rgba(0,1,.85,.4,.6); g.add_color_stop_rgba(1,1,.8,.3,0); c.set_source(g); ell(c,x,y-H-34,130,130); c.fill(); poly(c,[(x,y-H-62*f),(x+15,y-H-22),(x,y-H-4),(x-15,y-H-22)]); fs(c,hx('#ffb52e'),4,hx('#d9641e'))
def mousse(c,x,y,t,l=3):
    dish(c,x,y,190)
    for i,k in enumerate(('#3a2016','#6b3d22','#b07a48','#f7ead2')): rr(c,x-120,y-40-i*36,240,42,10); fs(c,hx(k),6)
    for i in range(9): ell(c,x-96+i*24,y-156-(i%2)*8,11,9,hx('#8a4a24'),4)
def bone_(c,x,y,t): bone(c,x,y,.2,.75)
def rolls(c,x,y,t):
    dish(c,x,y,195)
    for a,b in((-104,-26),(0,-22),(104,-26),(-52,-76),(52,-76)): rr(c,x+a-50,y+b-26,100,52,24); fs(c,hx('#6b3f58'),6); ell(c,x+a+30,y+b,19,24,hx('#f3e6c0'),5); ell(c,x+a+30,y+b,9,12,hx('#e2796a'),3); c.move_to(x+a-30,y+b-12); c.line_to(x+a+4,y+b-12); c.set_source_rgba(1,1,1,.35); c.set_line_width(6); c.stroke()
def sponge(c,x,y,t,h=1):
    dish(c,x,y,190); H=16+150*max(.05,h); rr(c,x-140,y-H,280,H,18); fs(c,hx('#efc46c'),7); rr(c,x-146,y-H-8,292,30,15); fs(c,hx('#c5823a'),7); h>.7 and ell(c,x-60,y-H+2,50,6,(1,1,1),0,a=.4)
def oven(c,x,y,t,h=.6):
    c.save(); c.translate(x,y); c.scale(.76,.76); oven0(c,0,0,t,h); c.restore()
def oven0(c,x,y,t,h=.6):
    rr(c,x-190,y-300,380,300,24); fs(c,hx('#e9e4da'),8); rr(c,x-150,y-214,300,180,18); fs(c,hx('#4a2c1e'),7); g=C.RadialGradient(x,y-120,10,x,y-120,170); g.add_color_stop_rgba(0,1,.7,.25,.85); g.add_color_stop_rgba(1,1,.5,.1,.1); c.set_source(g); rr(c,x-146,y-210,292,172,16); c.fill()
    H=14+110*h; rr(c,x-90,y-52-H,180,H,16); fs(c,hx('#efc46c'),6); rr(c,x-94,y-58-H,188,22,11); fs(c,hx('#c5823a'),6); rr(c,x-110,y-56,220,16,6); fs(c,hx('#6d6966'),5)
    for i in range(4): ell(c,x-120+i*80,y-256,17,17,hx('#c8504a'),6)
    rr(c,x-150,y-26,300,14,7); fs(c,hx('#8b837a'),5)
def spuds(c,x,y,t,g=1):
    dish(c,x,y,200); r=random.Random(6)
    for a,b in[(-124,-16),(-66,-10),(-6,-16),(54,-10),(116,-16),(-94,-52),(-34,-50),(26,-52),(86,-50),(-60,-88),(0,-88),(56,-86),(0,-122)]: poly(c,[(x+a+38*math.cos(q)+r.uniform(-5,5),y+b+25*math.sin(q)+r.uniform(-4,4)) for q in(0,1.2,2.4,3.6,4.9)]); fs(c,mix(hx('#f8e59a'),hx('#d9922f'),g),5); g>.5 and ell(c,x+a+8,y+b-6,8,4,hx('#4f8a3a'),0,a)
def tart(c,x,y,t,n=1):
    dish(c,x,y,215); c.save()
    if n<.99: c.move_to(x-300,y-200); c.line_to(x+70,y-200); c.line_to(x+30,y-60); c.line_to(x+90,y-30); c.line_to(x+40,y+100); c.line_to(x-300,y+100); c.close_path(); c.clip()
    ell(c,x,y-26,196,52,hx('#c98a3e'),7); ell(c,x,y-38,190,46,hx('#e8b765'),6); ell(c,x,y-40,160,36,hx('#fff3d6'),4); c.save(); ell(c,x,y-40,160,36); c.clip()
    for k in(-1,1):
        for i in range(-5,6):
            for w,col in((20,INK),(12,hx('#e0a550'))): c.move_to(x+i*62-60*k,y-90); c.line_to(x+i*62+60*k,y+10); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    c.restore(); c.restore()
def ruler(c,x,y,t): c.save(); c.translate(x+20*math.sin(t*2),y); c.rotate(-.12); rr(c,-150,-22,300,44,5); fs(c,hx('#f4c542'),6); c.set_source_rgb(*INK); c.set_line_width(4); [(c.move_to(-138+i*20,-22),c.line_to(-138+i*20,-22+(20 if i%5==0 else 11)),c.stroke()) for i in range(15)]; c.restore()
def foc(c,x,y,t,g=0,face=0):
    k=mix(DO,hx('#dfa044'),g); c.move_to(x-210,y-66); c.line_to(x+210,y-66); c.line_to(x+246,y+8); c.line_to(x-246,y+8); c.close_path(); fs(c,hx('#6d6966'),7); poly(c,[(x-190,y-70),(x,y-78),(x+190,y-70),(x+222,y-30),(x+206,y-4),(x,y+2),(x-206,y-4),(x-222,y-30)]); fs(c,k,7); d=mix(k,INK,.42)
    if face>.5:
        ell(c,x,y-38,112,32,mix(k,INK,.14),4,ink=d)
        for q in(-1,1): ell(c,x+q*40,y-48,20,9,d,0)
        ell(c,x,y-36,15,7,d,0); c.move_to(x-44,y-24); c.curve_to(x-20,y-10,x+20,y-10,x+44,y-24); c.set_source_rgb(*d); c.set_line_width(8); c.stroke()
    for a,b in((-160,-44),(-140,-18),(160,-44),(140,-18),(-120,-60),(120,-60)): ell(c,x+a,y+b,13,6,d,0,a=.8)
def cutlets(c,x,y,t,k=0):
    dish(c,x,y,205); r=random.Random(8); B=hx('#d9973c')
    def crumb(p):
        fs(c,B,6); 
        for i in range(26): c.rectangle(p[0]+r.uniform(-52,52),p[1]+r.uniform(-28,28),5,5); c.set_source_rgb(*(hx('#f0c070') if i%2 else hx('#a86a22'))); c.fill()
    if k:
        rr(c,x-150,y-70,84,56,12); crumb((x-108,y-42)); c.save(); c.translate(x+10,y-50); c.rotate(-.2+(.12*math.sin(t*40))); rr(c,-34,-60,68,116,12); fs(c,B,6); rr(c,-24,-46,48,78,5); fs(c,hx('#5a7a9a'),4); [ (c.rectangle(r.uniform(-32,28),r.uniform(-58,50),5,5),c.set_source_rgb(*hx('#a86a22')),c.fill()) for i in range(26)]; c.restore()
        c.save(); c.translate(x+124,y-46); c.rotate(.3); rr(c,-20,-60,40,112,10); fs(c,B,6); [ell(c,-8+(i%2)*16,-40+(i//2)*22,5,5,hx('#c8372d') if i==0 else INK,0) for i in range(8)]; c.restore()
    else:
        for a,b in((-84,-30),(80,-30),(0,-78)): poly(c,[(x+a-80,y+b),(x+a-50,y+b-34),(x+a+20,y+b-30),(x+a+80,y+b-10),(x+a+54,y+b+28),(x+a-30,y+b+26)]); crumb((x+a,y+b))
def salami(c,x,y,t,n=0):
    rr(c,x-230,y-10,460,22,8); fs(c,hx('#c08a52'),6); W_=300-90*n; K=hx('#4a281a'); r=random.Random(5); rr(c,x-200,y-86,W_,78,38); fs(c,K,7)
    for i in range(16): ell(c,x-185+r.random()*(W_-50),y-48+r.uniform(-24,24),9,6,hx('#e0bb82'),0,r.random()*3)
    for i in range(int(round(4*n))+1): q=x-200+W_-34+i*50; ell(c,q,y-46,34,40,K,6); [ell(c,q+r.uniform(-20,20),y-46+r.uniform(-24,24),8,6,hx('#e0bb82'),0) for j in range(7)]
def panino(c,x,y,t): rr(c,x-80,y-22,160,34,14); fs(c,hx('#d9a04e'),6); poly(c,[(x-88,y-22),(x-40,y-36),(x+10,y-24),(x+60,y-36),(x+90,y-20),(x,y-12)]); fs(c,hx('#ee8f8a'),5); [ell(c,x-46+i*46,y-42,24,13,hx('#4a281a'),5) for i in range(3)]; poly(c,[(x-84,y-50),(x-60,y-92),(x,y-104),(x+60,y-92),(x+84,y-50)]); fs(c,hx('#e3ac58'),6)
def pastieri(c,x,y,t,n=6):
    dish(c,x,y,200)
    for a,b in((-108,-24),(0,-20),(108,-24),(-54,-72),(54,-72)):
        poly(c,[(x+a+(60+9*(-1)**i)*math.cos(i*.524),y+b+(36+6*(-1)**i)*math.sin(i*.524)) for i in range(12)]); fs(c,hx('#e8c078'),6); ell(c,x+a,y+b-3,36,19,hx('#8a5030'),5); [ell(c,x+a-18+i*12,y+b-4+(i%2)*5,5,4,hx('#c08050'),0) for i in range(4)]
# ---- things worn: f(c, headx, heady, s, t)
def w_doughhat(c,x,y,s,t):
    poly(c,[(x-150*s,y-20*s),(x-130*s,y-110*s),(x-50*s,y-170*s),(x+60*s,y-168*s),(x+136*s,y-104*s),(x+152*s,y-16*s),(x+120*s,y+50*s),(x+92*s,y-20*s),(x+30*s,y-56*s),(x-40*s,y-58*s),(x-92*s,y-14*s),(x-122*s,y+70*s)]); fs(c,DO,7); ell(c,x-40*s,y-128*s,40*s,14*s,(1,1,1),0,-.2,.7)
def w_shades(c,x,y,s,t):
    for k in(-1,1): rr(c,x+k*50*s-40*s,y-52*s,80*s,54*s,18*s); fs(c,hx('#17161c'),6); c.move_to(x+k*50*s-22*s,y-14*s); c.line_to(x+k*50*s+4*s,y-42*s); c.set_source_rgba(1,1,1,.4); c.set_line_width(8); c.stroke()
    c.move_to(x-14*s,y-36*s); c.line_to(x+14*s,y-36*s); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
def w_stache(c,x,y,s,t):
    for k in(-1,1): c.move_to(x,y+48*s); c.curve_to(x+k*40*s,y+30*s,x+k*70*s,y+64*s,x+k*96*s,y+30*s); c.curve_to(x+k*84*s,y+88*s,x+k*30*s,y+82*s,x,y+60*s); c.close_path(); fs(c,hx('#2c1a12'),5)
    c.move_to(x-150*s,y-92*s); c.curve_to(x-60*s,y-124*s,x+60*s,y-124*s,x+150*s,y-92*s); c.line_to(x+110*s,y-106*s); c.line_to(x+92*s,y-200*s); c.line_to(x-92*s,y-200*s); c.line_to(x-110*s,y-106*s); c.close_path(); fs(c,hx('#3b3f46'),7)
def w_pumpkin(c,x,y,s,t): pumpkin_(c,x-14*s,y-6*s,1.22*s)
def w_phone(c,x,y,s,t): rr(c,x+92*s,y-46*s,44*s,110*s,12); fs(c,hx('#2c2f36'),6)
def w_phoneb(c,x,y,s,t):
    rr(c,x+90*s,y-52*s,50*s,120*s,12); fs(c,hx('#d9973c'),6); r=random.Random(3); [(c.rectangle(x+r.uniform(92,134)*s,y+r.uniform(-48,60)*s,5,5),c.set_source_rgb(*hx('#8a5418')),c.fill()) for i in range(24)]
def w_cap(c,x,y,s,t): c.move_to(x-126*s,y-56*s); c.curve_to(x-110*s,y-190*s,x+20*s,y-220*s,x+150*s,y-150*s); c.curve_to(x+190*s,y-120*s,x+190*s,y-60*s,x+176*s,y-30*s); c.curve_to(x+150*s,y-100*s,x+120*s,y-90*s,x+112*s,y-56*s); c.close_path(); fs(c,hx('#5a78c0'),7); rr(c,x-134*s,y-76*s,256*s,34*s,16); fs(c,(1,1,1),6); ell(c,x+176*s,y-20*s,22*s,22*s,(1,1,1),6)
def w_mask(c,x,y,s,t,col='#c0306a'):
    for k in(-1,1): poly(c,[(x,y-40*s),(x+k*50*s,y-66*s),(x+k*124*s,y-76*s),(x+k*104*s,y-12*s),(x+k*56*s,y+14*s),(x+k*14*s,y-8*s)]); fs(c,hx(col),6)
    for k in(-1,1): ell(c,x+k*48*s,y-26*s,24*s,17*s,(1,1,1),5); ell(c,x+k*48*s-6*s,y-26*s,10*s,11*s,(.1,.05,.05),0)
    for i,q in enumerate((-.5,0,.5)): ell(c,x+math.sin(q)*70*s,y-120*s-10*math.cos(t*3+i),13*s,44*s,hx(('#f2c14e','#4fa3b8','#7fae5a')[i]),5,q)
def w_mask_c(c,x,y,s,t): w_mask(c,x,y,s,t)
def w_mask_s(c,x,y,s,t): w_mask(c,x+16*s,y+4*s,s*1.05,t,'#3f6fae')
def w_bow(c,x,y,s,t):
    yy=y+152*s
    for k in(-1,1): c.move_to(x-14*s,yy); c.line_to(x-14*s+k*56*s,yy-28*s); c.line_to(x-14*s+k*56*s,yy+28*s); c.close_path(); fs(c,hx('#b8344e'),6)
    ell(c,x-14*s,yy,13*s,13*s,hx('#b8344e'),6)
def w_helmet(c,x,y,s,t): c.move_to(x-140*s,y-56*s); c.curve_to(x-130*s,y-200*s,x+120*s,y-200*s,x+124*s,y-56*s); c.close_path(); fs(c,hx('#f4c542'),7); rr(c,x-160*s,y-72*s,320*s,26*s,12); fs(c,hx('#f4c542'),7); rr(c,x-34*s,y-182*s,40*s,112*s,14); fs(c,hx('#ffe08a'),6)
def w_wrap(c,x,y,s,t):
    X=x-17*s; Y=y+712*s; c.save(); c.translate(X,Y); c.scale(s,s); B=lambda:poly(c,[(-120,-590),(0,-604),(120,-590),(150,-450),(146,-300),(120,-180),(0,-170),(-120,-180),(-146,-300),(-150,-450)]); B(); fs(c,hx('#5a2f66'),8); c.save(); B(); c.clip()
    c.set_source_rgba(1,1,1,.3); c.set_line_width(12)
    for i in range(8): c.move_to(-170,-560+i*64); c.curve_to(-50,-530+i*64,60,-590+i*64,170,-540+i*64); c.stroke()
    c.restore(); c.restore()
