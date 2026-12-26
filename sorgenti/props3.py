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
def bowl_(c,x,y,t,lvl=.7,dome=0,face=0,col2='#f6e3b4'):
    c.save(); c.translate(x,y); c.scale(1.05,1.05); bowl(c,0,0,1,hx(col2),lvl,dome*(1+.02*math.sin(t*3)))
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
def rolls(c,x,y,t,chk=0):
    dish(c,x,y,195)
    for a,b in((-104,-26),(0,-22),(104,-26),(-52,-76),(52,-76)): rr(c,x+a-50,y+b-26,100,52,24); fs(c,hx('#d9973c' if chk else '#6b3f58'),6); ell(c,x+a+30,y+b,19,24,hx('#f3e6c0'),5); ell(c,x+a+30,y+b,9,12,hx('#e2796a'),3); c.move_to(x+a-30,y+b-12); c.line_to(x+a+4,y+b-12); c.set_source_rgba(1,1,1,.35); c.set_line_width(6); c.stroke()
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
# ================= second season
def cuddu(c,x,y,t):
    dish(c,x,y,205); r=random.Random(2)
    for a,b in((-104,-20),(4,-14),(108,-20),(-50,-58),(56,-58)):
        ell(c,x+a,y+b,66,30,hx('#e0ab5c'),6); ell(c,x+a,y+b-4,50,19,hx('#f0cc8a'),0)
        for i in range(9): ell(c,x+a+r.uniform(-40,40),y+b-4+r.uniform(-13,13),4,3,hx('#5f8a3a'),0)
def oring(c,x,y,s,rot=0): 
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); ell(c,0,0,50,40); c.set_source_rgb(*INK); c.set_line_width(38); c.stroke_preserve(); c.set_source_rgb(*hx('#d08a3a')); c.set_line_width(26); c.stroke()
    for i in range(16): q=i*.4; ell(c,50*math.cos(q)+4*math.sin(i*7),40*math.sin(q),3,3,(1,1,1),0)
    c.restore()
def flyring(c,x,y,t): oring(c,x,y,1,t*9)
def ravi(c,x,y,t,lock=0):
    dish(c,x,y,200)
    for a,b in((-100,-20),(6,-14),(108,-20),(-46,-66),(60,-66)):
        c.move_to(x+a-60,y+b+14); c.curve_to(x+a-60,y+b-52,x+a+60,y+b-52,x+a+60,y+b+14); c.close_path(); fs(c,hx('#e8bd70'),6)
        for i in range(6): c.move_to(x+a-46+i*18,y+b+12); c.line_to(x+a-46+i*18,y+b); c.set_source_rgb(*hx('#a86f2e')); c.set_line_width(4); c.stroke()
        for i in range(5): ell(c,x+a-26+i*13,y+b-18-(i%2)*6,3,3,(1,1,1),0)
        if lock: c.new_sub_path(); c.arc(x+a,y+b-12,13,math.pi,0); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke_preserve() if 0 else c.stroke(); c.new_sub_path(); c.arc(x+a,y+b-12,13,math.pi,0); c.set_source_rgb(*hx('#b9c0c8')); c.set_line_width(6); c.stroke(); rr(c,x+a-20,y+b-12,40,30,6); fs(c,hx('#e0b030'),5); ell(c,x+a,y+b,4,6,INK,0)
def saff(c,x,y,t):
    ell(c,x,y-2,90,20,hx('#d5dade'),6); rr(c,x-46,y-92,92,82,8); fs(c,hx('#f6d25a'),6); text(c,'ORO?',x,y-42,28,hx('#a8482f'),ow=0); star(c,x+44,y-92,18+8*math.sin(t*6),1); star(c,x-50,y-60,12+6*math.sin(t*5+1),1)
def puff(c,x,y,t,col='#f7c531'):
    r=random.Random(4); u=(t*1.2)%6
    for i in range(22): a=r.random()*6.3; d=r.uniform(20,300); ell(c,x+d*math.cos(a),y+d*.7*math.sin(a)+6*math.sin(t*5+i),r.uniform(30,80),r.uniform(26,64),hx(col),0,a=.62)
def pastag(c,x,y,t):
    dish(c,x,y,190); r=random.Random(5); poly(c,[(x-140,y-10),(x-110,y-60),(x,y-96),(x+110,y-60),(x+140,y-10),(x,y+6)]); fs(c,hx('#f0b428'),7)
    for i in range(20): a,b=r.uniform(-105,105),r.uniform(-70,-10); c.save(); c.translate(x+a,y+b); c.rotate(r.random()*3); rr(c,-25,-8,50,16,7); fs(c,hx('#ffd968'),4); c.restore()
    for i in range(10): ell(c,x+r.uniform(-90,90),y-r.uniform(14,74),11,10,hx('#e8cf98'),4)
def sprout(c,x,y,t,h=0):
    if h>.02:
        H=330*h; limb(c,[(x,y-90),(x-20,y-90-H*.6),(x+6,y-90-H)],12,hx('#5f9448'),9)
        for i in range(int(7*h)+1): q=(i+1)/8; k=1 if i%2 else -1; ell(c,x+k*34,y-90-H*q,34,20,hx('#7fbf5a'),6,-k*.5)
        for k in(-1,0,1): ell(c,x+6+k*24,y-100-H-(k==0)*16,24,22,hx('#6fae4a'),6)
    c.move_to(x-70,y-96); c.line_to(x+70,y-96); c.line_to(x+52,y); c.line_to(x-52,y); c.close_path(); fs(c,hx('#cf6a48'),7); rr(c,x-78,y-112,156,28,8); fs(c,hx('#e07c58'),6)
def polpf(c,x,y,t):
    dish(c,x,y,205); rr(c,x-150,y-84,250,86,42); fs(c,hx('#d9b070'),7); r=random.Random(3)
    for i in range(16): ell(c,x+r.uniform(-130,70),y-42+r.uniform(-30,30),7,5,hx('#a8743a'),0)
    for k in(0,1): ell(c,x+84+k*50,y-42,34,42,hx('#d9b070'),6); ell(c,x+84+k*50,y-42,22,29,hx('#efe0b8'),4); ell(c,x+84+k*50,y-42,10,14,hx('#fff3b0'),3)
    ell(c,x-60,y-90,28,10,hx('#6f9a5a'),5,-.3)
def ycake(c,x,y,t,n=1):
    dish(c,x,y,205); W_=300*n; rr(c,x-150,y-92,max(40,W_),88,14); fs(c,hx('#fff0c4'),7); rr(c,x-152,y-104,max(44,W_+4),30,14); fs(c,hx('#e8b25a'),7); c.move_to(x-120,y-46); c.line_to(x-150+max(40,W_)-24,y-46); c.set_source_rgba(1,1,1,.8); c.set_line_width(7); c.stroke()
def rod(c,x,y,t): limb(c,[(x-14,y+30),(x+150,y-260)],10,hx('#a8743a'),8); c.move_to(x+150,y-260); c.curve_to(x+190,y-200,x+200+10*math.sin(t*3),y-60,x+196+14*math.sin(t*3),y+190); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); ell(c,x+22,y-34,15,15,hx('#c8504a'),6)
def slipper(c,x,y,t):
    c.save(); c.translate(x,y); c.rotate(-.5+.12*math.sin(t*6)); rr(c,-90,-20,190,40,20); fs(c,hx('#8a5a3a'),7); c.move_to(-10,-18); c.curve_to(0,-92,96,-80,98,-14); c.close_path(); fs(c,hx('#4f6fa8'),7); c.restore()
    for i in range(6): ell(c,x-70+i*28,y+60+((t*2+i*.3)%1)*150,8,12,hx('#8fd0ee'),3)
def spag(c,x,y,t):
    dish(c,x,y,195); r=random.Random(5); poly(c,[(x-140,y-8),(x-110,y-60),(x,y-96),(x+110,y-60),(x+140,y-8),(x,y+6)]); fs(c,hx('#f2cf72'),7); c.set_source_rgb(*hx('#c9983a')); c.set_line_width(4)
    for i in range(12): c.move_to(x-120+i*20,y-14); c.curve_to(x-90+i*16,y-70,x-60+i*12,y-50,x-20+i*8,y-86); c.stroke()
    for a,b in((-80,-46),(-10,-78),(62,-52),(20,-34)): ell(c,x+a,y+b,30,16,hx('#2f3350'),5,.5); ell(c,x+a,y+b,17,8,hx('#f0a050'),3,.5)
    for i in range(9): rr(c,x+r.uniform(-100,80),y-r.uniform(20,70),16,14,3); fs(c,hx('#8fbf5a'),4)
    for a,b in((-46,-30),(90,-26),(-108,-20)): ell(c,x+a,y+b,13,11,hx('#d9422f'),4)
def parasol(c,x,y,t): limb(c,[(x,y),(x,y-640)],14,(1,1,1),10); c.move_to(x-250,y-560); c.curve_to(x-210,y-760,x+210,y-760,x+250,y-560); c.close_path(); fs(c,hx('#e2583c'),7); [ (c.move_to(x,y-708),c.curve_to(x+k*60,y-690,x+k*90,y-620,x+k*92,y-560),c.line_to(x+k*170,y-560),c.curve_to(x+k*150,y-640,x+k*90,y-700,x,y-708),c.close_path(),fs(c,(1,1,1),5)) for k in(-1,1)]
def wrolls(c,x,y,t,n=5):
    dish(c,x,y,195)
    for a,b in[(-104,-26),(0,-22),(104,-26),(-52,-76),(52,-76)][:int(round(n))]: rr(c,x+a-50,y+b-26,100,52,24); fs(c,hx('#fbf0d8'),6); ell(c,x+a+30,y+b,19,24,hx('#fff8ea'),5); ell(c,x+a+30,y+b,12,15,hx('#f2a0a0'),3); ell(c,x+a+30,y+b,5,7,hx('#7fae5a'),2)
def cookies(c,x,y,t,n=3):
    dish(c,x,y,225); K=hx('#e6b566')
    if n>2.5:
        ell(c,x-126,y-56,46,56,K,6); [ell(c,x-126+k*15,y-64,5,6,INK,0) for k in(-1,1)]; c.move_to(x-142,y-40); c.curve_to(x-134,y-30,x-118,y-30,x-110,y-40); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    poly(c,[(x-34,y-70),(x-20,y-112),(x+20,y-112),(x+34,y-70),(x+44,y-10),(x,y-4),(x-44,y-10)]); fs(c,K,6); ell(c,x,y-76,25,28,mix(K,(1,1,1),.25),4); [ell(c,x+k*10,y-80,4,5,INK,0) for k in(-1,1)]; c.move_to(x-10,y-64); c.curve_to(x-5,y-58,x+5,y-58,x+10,y-64); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    for k in(-1,1): c.move_to(x+132+k*20,y-80); c.line_to(x+132+k*46,y-124); c.line_to(x+132+k*48,y-68); c.close_path(); fs(c,K,6)
    ell(c,x+132,y-50,56,44,K,6); [ell(c,x+132+k*18,y-58,5,6,INK,0) for k in(-1,1)]; ell(c,x+132,y-40,10,7,INK,0)
def ring2(c,x,y,t):
    ring(c,x,y,t,1); c.save(); c.rectangle(x,y-200,260,260); c.clip(); ell(c,x,y-54,172,70,hx('#5a2f1c'),7); ell(c,x,y-72,170,62,hx('#7a452a'),6); ell(c,x,y-78,52,17,hx('#3a1c10'),6); r=random.Random(4)
    for i in range(40): q=r.uniform(-1.5,1.5); d=r.uniform(.45,.95); ell(c,x+160*d*math.cos(q),y-74+54*d*math.sin(q),4,3,(1,1,1),0)
    c.restore()
def flood(c,x,y,t):
    c.move_to(-300,1000); c.line_to(-300,0)
    for i in range(0,1700,60): c.curve_to(-280+i,-26+10*math.sin(t*4+i*.02),-260+i,26+10*math.sin(t*4+i*.02),-240+i,0)
    c.line_to(1500,1000); c.close_path(); c.set_source_rgba(.45,.75,.62,.62); c.fill_preserve(); c.set_source_rgba(.9,1,.95,.9); c.set_line_width(9); c.stroke()
    for i in range(14): rr(c,40+i*78,60+30*math.sin(t*2+i),34,22,5); fs(c,hx('#8fbf5a'),4)
def umbrella(c,x,y,t): limb(c,[(x,y+440),(x,y)],12,hx('#6a4630'),9); c.move_to(x-230,y+40); c.curve_to(x-200,y-150,x+200,y-150,x+230,y+40); 
def _umb(c,x,y,t): pass
def umbrella(c,x,y,t):
    limb(c,[(x+60,y+470),(x,y-60)],12,hx('#6a4630'),9); c.move_to(x-250,y+46); c.curve_to(x-220,y-170,x+220,y-170,x+250,y+46); c.curve_to(x+200,y+6,x+140,y+6,x+84,y+46); c.curve_to(x+50,y+6,x-50,y+6,x-84,y+46); c.curve_to(x-140,y+6,x-200,y+6,x-250,y+46); c.close_path(); fs(c,hx('#f0b93a'),7)
def splats(c,x,y,t):
    r=random.Random(9)
    for i in range(24):
        a,b=r.uniform(20,1060),r.uniform(180,1240); q=r.uniform(22,64); k=hx('#b9b27a') if i%3 else hx('#8a7a9a'); ell(c,a,b,q,q*.8,k,0); [ell(c,a+q*1.2*math.cos(j*1.1+i),b+q*math.sin(j*1.1+i),q*.24,q*.24,k,0) for j in range(6)]; ell(c,a,b+q*.9+18*min(1,(t%50)),q*.2,q*.7,k,0)
def tart2(c,x,y,t):
    tart(c,x,y,t,1); c.save(); ell(c,x,y-40,160,36); c.clip(); c.rectangle(x,y-90,200,120); c.set_source_rgba(.32,.16,.09,.82); c.fill(); c.restore()
    c.save(); ell(c,x,y-40,160,36); c.clip()
    for i in range(-3,4): c.move_to(x+i*56-40,y-90); c.line_to(x+i*56+40,y+10); c.set_source_rgb(*INK); c.set_line_width(18); c.stroke_preserve(); c.set_source_rgb(*hx('#e0a550')); c.set_line_width(11); c.stroke()
    c.restore()
def swiss(c,x,y,t,spin=0):
    if spin<.5: dish(c,x,y,220); rr(c,x-180,y-100,320,104,50); fs(c,hx('#eab860'),7); ell(c,x-60,y-84,80,8,(1,1,1),0,a=.4)
    c.save(); c.translate(x+(130 if spin<.5 else 0),y-(48 if spin<.5 else 76)); c.rotate(t*11 if spin>.5 else 0); s=1 if spin<.5 else 1.5; c.scale(s,s); ell(c,0,0,44,51,hx('#eab860'),6); ell(c,0,0,33,39,hx('#fffaf0'),0); c.set_source_rgb(*hx('#d99a45')); c.set_line_width(8)
    for i in range(26): q=i*.42; d=30*(1-i/27); (c.move_to if i==0 else c.line_to)(d*math.cos(q),d*1.15*math.sin(q))
    c.stroke(); [ell(c,20*math.cos(i*1.7),22*math.sin(i*1.7),4,4,hx('#4a281a'),0) for i in range(6)]; c.restore()
def ycard(c,x,y,t): c.save(); c.translate(x,y); c.rotate(.12*math.sin(t*4)); rr(c,-44,-64,88,128,10); fs(c,hx('#ffd83a'),7); c.restore(); hand(c,x,y+80,SKIN2,0)
def megaball(c,x,y,t,r=150):
    ell(c,x,y-r,r,r*.97,hx('#d9973c'),8); q=random.Random(6)
    for i in range(int(r*1.1)): a=q.random()*6.3; d=q.random()**.5*.93*r; c.rectangle(x+d*math.cos(a),y-r+d*math.sin(a),8,8); c.set_source_rgb(*(hx('#f0c070') if i%2 else hx('#a86a22'))); c.fill()
    ell(c,x-r*.36,y-r*1.45,r*.24,r*.13,(1,1,1),0,-.5,.35)
def rice(c,x,y,t):
    c.move_to(x-190,y-70); c.curve_to(x-160,y+4,x-80,y+6,x,y+6); c.curve_to(x+80,y+6,x+160,y+4,x+190,y-70); c.close_path(); fs(c,(1,1,1),7); poly(c,[(x-176,y-68),(x-120,y-120),(x,y-146),(x+120,y-120),(x+176,y-68),(x,y-56)]); fs(c,hx('#2c2436'),7); r=random.Random(3)
    for i in range(60): a=r.uniform(-140,140); b=r.uniform(-118+abs(a)*.3,-66); ell(c,x+a,y+b,8,4,hx('#4a3f58'),0,r.random()*3)
    for i in range(22): a=r.uniform(-125,125); b=r.uniform(-114+abs(a)*.3,-70); rr(c,x+a,y+b,15,13,3); fs(c,hx(('#f08a3a','#8fbf5a','#d9422f')[i%3]),3)
    for a,b in((-60,-112),(40,-122)): ell(c,x+a,y+b,24,18,(1,1,1),4); ell(c,x+a,y+b,11,9,hx('#f7c531'),0)
def veg(c,x,y,t,g=0):
    dish(c,x,y,200); r=random.Random(3); L=[(-124,-14),(-66,-8),(-6,-14),(54,-8),(116,-14),(-94,-50),(-34,-48),(26,-50),(86,-48),(-60,-86),(0,-86),(56,-84),(0,-120)]
    for i,(a,b) in enumerate(L):
        k=hx(('#8fbf5a','#f08a3a','#f5dc82')[i%3]); k=mix(k,hx('#c98a3a'),.35*g); c.save(); c.translate(x+a,y+b); c.rotate(r.uniform(-.5,.5)); rr(c,-25,-21,50,41,9); fs(c,k,5); [(c.rectangle(r.uniform(-20,16),r.uniform(-17,12),6,5),c.set_source_rgb(*hx('#e8c070')),c.fill()) for j in range(int(9*g))]; c.restore()
def tuna(c,x,y,t): ell(c,x,y-6,86,24,hx('#9aa4ae'),7); c.rectangle(x-86,y-54,172,48); c.set_source_rgb(*hx('#3f8fc0')); c.fill(); c.move_to(x-86,y-56); c.line_to(x-86,y-6); c.move_to(x+86,y-56); c.line_to(x+86,y-6); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); ell(c,x,y-56,86,24,hx('#cfd6dc'),7); ell(c,x,y-56,68,16,hx('#eab7a0'),4); text(c,'TONNO',x,y-12,34,ow=0)
def bookp(c,x,y,t): book(c,x,y,250,-.06+.02*math.sin(t*3)); hand(c,x-74,y+40,SKIN); 
# ---- wear
def w_band(c,x,y,s,t): c.move_to(x-124*s,y-66*s); c.curve_to(x-60*s,y-96*s,x+60*s,y-96*s,x+112*s,y-66*s); c.line_to(x+108*s,y-100*s); c.curve_to(x+60*s,y-128*s,x-60*s,y-128*s,x-110*s,y-100*s); c.close_path(); fs(c,hx('#e2583c'),6)
def w_earring(c,x,y,s,t): oring(c,x-104*s,y-120*s,.92*s,-.1)
def w_nosering(c,x,y,s,t): oring(c,x+4*s,y+30*s,.82*s,.05)
def _hat(c,x,y,s,col,band): rr(c,x-170*s,y-92*s,330*s,30*s,14); fs(c,hx(col),7); rr(c,x-100*s,y-250*s,196*s,164*s,16); fs(c,hx(col),7); c.rectangle(x-97*s,y-126*s,190*s,30*s); c.set_source_rgb(*hx(band)); c.fill()
def w_tophat(c,x,y,s,t): _hat(c,x-6*s,y,s,'#3b3f5a','#e2583c')
def w_tarthat(c,x,y,s,t):
    c.save(); c.translate(x-6*s,y-96*s); c.scale(.74*s,.74*s); ell(c,0,-10,196,46,hx('#c98a3e'),7); ell(c,0,-24,188,40,hx('#e8b765'),6); ell(c,0,-26,158,31,hx('#fff3d6'),4); [ell(c,130*math.cos(i*.9),-26+22*math.sin(i*.9),9,6,hx('#4a281a'),0) for i in range(7)]; [ell(c,60*math.cos(i*1.6),-26+12*math.sin(i*1.6),9,6,hx('#4a281a'),0) for i in range(4)]; c.restore()
def w_gold(c,x,y,s,t):
    c.save(); poly(c,[(x-17*s+a*s,y+b*s) for a,b in[(0,-140),(82,-118),(124,-44),(120,40),(88,104),(0,134),(-88,104),(-120,40),(-124,-44),(-82,-118)]]); c.set_source_rgba(1,.78,.1,.42); c.fill(); c.restore()
    for i in range(5): star(c,x+150*s*math.cos(i*1.3+t*.6),y-20*s+150*s*math.sin(i*1.3+t*.6),20+9*math.sin(t*6+i),1)
def w_fishhat(c,x,y,s,t): c.move_to(x-160*s,y-60*s); c.curve_to(x-120*s,y-90*s,x-96*s,y-190*s,x-10*s,y-190*s); c.curve_to(x+80*s,y-190*s,x+110*s,y-90*s,x+150*s,y-60*s); c.curve_to(x+60*s,y-86*s,x-60*s,y-86*s,x-160*s,y-60*s); c.close_path(); fs(c,hx('#8a9a5a'),7); ell(c,x+44*s,y-122*s,20*s,10*s,hx('#f0a050'),5,-.4)
def w_straw(c,x,y,s,t): ell(c,x-6*s,y-84*s,190*s,34*s,hx('#f0d083'),7); c.move_to(x-104*s,y-88*s); c.curve_to(x-96*s,y-210*s,x+84*s,y-210*s,x+94*s,y-88*s); c.curve_to(x+40*s,y-72*s,x-50*s,y-72*s,x-104*s,y-88*s); c.close_path(); fs(c,hx('#f7dc98'),7); c.move_to(x-102*s,y-104*s); c.curve_to(x-50*s,y-86*s,x+40*s,y-86*s,x+94*s,y-104*s); c.set_source_rgb(*hx('#d9523c')); c.set_line_width(18*s); c.stroke()
def w_slime(c,x,y,s,t):
    k=hx('#b9b27a'); poly(c,[(x-140*s,y-30*s),(x-120*s,y-124*s),(x-20*s,y-156*s),(x+90*s,y-124*s),(x+110*s,y-30*s),(x+84*s,y+20*s),(x+66*s,y-60*s),(x+10*s,y-74*s),(x-40*s,y-58*s),(x-66*s,y-70*s),(x-100*s,y-10*s),(x-118*s,y+60*s)]); fs(c,k,6); ell(c,x-50*s,y+84*s,26*s,18*s,k,5); ell(c,x+60*s,y+190*s,44*s,34*s,k,5); ell(c,x-70*s,y+230*s,34*s,26*s,k,5)
def w_longbeard(c,x,y,s,t):
    w=8*math.sin(t*1.6)*s; poly(c,[(x-120*s,y+20*s),(x-60*s,y+66*s),(x,y+50*s),(x+44*s,y+66*s),(x+96*s,y+20*s),(x+92*s,y+150*s),(x+50*s+w,y+300*s),(x-10*s+w,y+390*s),(x-70*s+w,y+300*s),(x-122*s,y+150*s)]); fs(c,hx('#eceaf0'),7); c.set_source_rgb(*hx('#c4c0cc')); c.set_line_width(6)
    for k in(-50,-10,30): c.move_to(x+k*s,y+130*s); c.curve_to(x+k*s,y+190*s,x+k*s+w,y+230*s,x+(k*.6)*s+w,y+300*s); c.stroke()
    ell(c,x-2*s,y+84*s,30*s,11*s,(.36,.08,.08),5)
def w_doc(c,x,y,s,t):
    c.move_to(x-112*s,y-66*s); c.curve_to(x-50*s,y-100*s,x+50*s,y-100*s,x+112*s,y-66*s); c.set_source_rgb(*INK); c.set_line_width(24*s); c.stroke(); c.move_to(x-112*s,y-66*s); c.curve_to(x-50*s,y-100*s,x+50*s,y-100*s,x+112*s,y-66*s); c.set_source_rgb(1,1,1); c.set_line_width(12*s); c.stroke(); ell(c,x,y-112*s,38*s,38*s,hx('#dfe8ee'),7); ell(c,x,y-112*s,10*s,10*s,INK,0)
    for k in(-1,1): ell(c,x+k*46*s,y-22*s,35*s,35*s); c.set_source_rgb(*hx('#2f6f9a')); c.set_line_width(8); c.stroke()
def w_cat(c,x,y,s,t):
    c.move_to(x-120*s,y-60*s); c.curve_to(x-70*s,y-130*s,x+70*s,y-130*s,x+120*s,y-60*s); c.set_source_rgb(*INK); c.set_line_width(14*s); c.stroke()
    for k in(-1,1): c.move_to(x+k*20*s,y-108*s); c.line_to(x+k*66*s,y-196*s); c.line_to(x+k*96*s,y-88*s); c.close_path(); fs(c,hx('#f0a050'),7); c.move_to(x+k*40*s,y-112*s); c.line_to(x+k*64*s,y-164*s); c.line_to(x+k*80*s,y-102*s); c.close_path(); c.set_source_rgb(*hx('#f7c9c0')); c.fill()
    c.set_source_rgb(1,1,1); c.set_line_width(5)
    for k in(-1,1):
        for j in(-1,0,1): c.move_to(x+k*52*s,y+(38+j*12)*s); c.line_to(x+k*132*s,y+(32+j*24)*s); c.stroke()
def w_chef(c,x,y,s,t):
    for a,b,q in((-62,-196,56),(40,-204,60),(-12,-226,62)): ell(c,x+a*s,y+b*s,q*s,q*.86*s,(1,1,1),7)
    rr(c,x-104*s,y-176*s,190*s,96*s,12); fs(c,(1,1,1),7); ell(c,x-12*s,y-188*s,90*s,26*s,(1,1,1),0); [(c.move_to(x+k*s,y-150*s),c.line_to(x+k*s,y-96*s),c.set_source_rgba(.6,.6,.66,.5),c.set_line_width(5),c.stroke()) for k in(-60,-20,20,60)]
def terrace(c):
    g=C.LinearGradient(0,0,0,900); g.add_color_stop_rgb(0,.42,.72,.92); g.add_color_stop_rgb(1,.86,.95,.98); c.set_source(g); c.paint(); ell(c,850,260,80,80,(1,.95,.65),0)
    for x,y,s in((180,230,1),(560,160,.8),(760,420,.7)): [ell(c,x+a*s,y+b*s,q*s,q*.62*s,(1,1,1),0,a=.9) for a,b,q in((-70,10,60),(0,-14,80),(76,8,62))]
    for y,k,a in((760,'#a8c48a',60),(860,'#8fb36a',46),(960,'#74a052',40)):
        c.move_to(0,1300); c.line_to(0,y); 
        for i in range(0,1081,30): c.line_to(i,y+a*math.sin(i*.006+y)+a*.4*math.sin(i*.017+y*2))
        c.line_to(1080,1300); c.close_path(); c.set_source_rgb(*hx(k)); c.fill()
    r=random.Random(5); [ell(c,r.uniform(0,1080),r.uniform(900,1100),r.uniform(16,34),r.uniform(14,28),hx('#5f8a42'),0) for i in range(26)]
    limb(c,[(960,1240),(930,900),(966,560)],34,hx('#9a7048'),10)
    for i in range(9): q=-2.9+i*.72; c.move_to(966,556); c.curve_to(966+120*math.cos(q),556+90*math.sin(q)-60,966+190*math.cos(q),556+130*math.sin(q)-20,966+230*math.cos(q),556+170*math.sin(q)+60); c.curve_to(966+170*math.cos(q),556+120*math.sin(q)+20,966+100*math.cos(q),556+70*math.sin(q),966,566); c.close_path(); fs(c,hx('#4f8f45'),5)
    c.rectangle(0,1050,1080,26); fs(c,(1,.98,.94),6); [ (rr(c,i,1076,26,140,8),fs(c,(1,.98,.94),5)) for i in range(10,1080,72)]
