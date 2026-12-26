from props import *
PINK=hx('#f58a66'); GOLD=hx('#e0a03c')
def slicefish(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); poly(c,[(-52,0),(-30,-18),(6,-14),(38,-20),(56,-2),(34,14),(0,10),(-32,16)]); fs(c,PINK,5); c.set_source_rgb(1,.8,.7); c.set_line_width(4)
    for q in(-26,-4,18,36): c.move_to(q-4,-11); c.curve_to(q+5,-4,q+4,4,q-3,9); c.stroke()
    c.restore()
def dish(c,x,y,rx=150): ell(c,x,y+4,rx,30,hx('#d5dade'),7); ell(c,x,y,rx*.8,19,hx('#f4f7f8'),4,ink=hx('#a9b2b8'))
def potdisc(c,x,y,r=30,t=0): ell(c,x,y,r,r*.55,mix(hx('#f7e08a'),GOLD,t),5); ell(c,x-4,y-3,r*.5,r*.22,mix(hx('#fff0b0'),hx('#f0c060'),t),0)
def tray(c,x,y,lv):
    c.save(); c.translate(x,y); c.move_to(-200,-56); c.line_to(200,-56); c.line_to(232,12); c.line_to(-232,12); c.close_path(); fs(c,hx('#6d6966'),7); c.move_to(-184,-50); c.line_to(184,-50); c.line_to(210,4); c.line_to(-210,4); c.close_path(); fs(c,hx('#fbf5e6'),4)
    r=random.Random(3)
    for i in range(int(60*cl(lv))): a,b=r.uniform(-180,180),r.uniform(-44,-2); c.save(); c.translate(a,b); c.rotate(r.random()*3); c.rectangle(-9,-3,18,6); c.set_source_rgb(*(hx('#f3cf62') if i%3 else hx('#c98f3f'))); c.fill(); c.restore()
    for i in range(int(14*cl(lv-1))): potdisc(c,-162+(i%7)*54,-36+(i//7)*24,32)
    for i in range(int(9*cl(lv-2))): ell(c,-160+i*40,-24+8*math.sin(i*2.3),24,9,hx('#5f9a3c'),0)
    for i in range(int(5*cl(lv-3))): slicefish(c,-140+i*70,-24,.75,.1*math.sin(i))
    c.restore()
def roll(c,x,y,g=1,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,6,226,34,hx('#d5dade'),7); rr(c,-180,-92,350,96,46); fs(c,mix(hx('#f5dc8c'),GOLD,g),7); c.save(); rr(c,-180,-92,350,96,46); c.clip()
    for i in range(14): ell(c,-160+(i%7)*50,-66+(i//7)*38+4*math.sin(i),30,22,mix(hx('#f9e7a4'),hx('#eab54e'),g),4,ink=hx('#b9792c'))
    ell(c,0,10,190,22,hx('#8a4a1c'),0,a=.35*g); c.restore(); ell(c,150,-44,34,46,hx('#f7e08a'),6); ell(c,150,-44,22,31,PINK,4); ell(c,150,-44,11,16,hx('#6fa84a'),3); c.restore()
def pack(c):
    c.save(); c.translate(0,-50); c.rotate(-.1); rr(c,-74,-48,148,96,12); fs(c,hx('#2f7fa8'),6); rr(c,-56,-20,112,54,8); fs(c,(1,1,1),4); slicefish(c,0,8,.8); text(c,'SALMONE',0,-26,24,ow=0); c.restore()
def hat(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); T=hx('#a98352'); c.move_to(-86,6); c.curve_to(-88,-80,-40,-104,0,-104); c.curve_to(40,-104,88,-80,86,6); c.close_path(); fs(c,T,7)
    c.save(); c.move_to(-86,6); c.curve_to(-88,-80,-40,-104,0,-104); c.curve_to(40,-104,88,-80,86,6); c.close_path(); c.clip(); c.set_source_rgba(.35,.2,.1,.35); c.set_line_width(7)
    for q in range(-120,121,30): c.move_to(q,-120); c.line_to(q,20); c.move_to(-120,q); c.line_to(120,q); c.stroke()
    c.restore()
    for k in(-1,1): c.move_to(k*50,-2); c.curve_to(k*100,-14,k*142,10,k*140,26); c.curve_to(k*104,26,k*70,22,k*40,14); c.close_path(); fs(c,mix(T,INK,.2),6)
    ell(c,0,-106,12,9,T,5); c.restore()
def lens(c,x,y,r,rot=.6):
    c.save(); c.translate(x,y); c.rotate(rot); limb(c,[(0,r),(0,r*2.3)],r*.26,hx('#8a5530'),10); ell(c,0,0,r,r,(.8,.93,1),0,a=.35); ell(c,0,0,r,r); c.set_source_rgb(*INK); c.set_line_width(r*.34); c.stroke_preserve(); c.set_source_rgb(*hx('#e0b04a')); c.set_line_width(r*.2); c.stroke(); c.restore()
def fryer(c,x,y,s=1,on=0,t=0,open_=0):
    c.save(); c.translate(x+on*3*math.sin(t*50),y); c.scale(s,s); rr(c,-116,-262,232,262,56); fs(c,hx('#3b3f46'),8); ell(c,-84,-200,9,30,(.6,.65,.7),0,.15); ell(c,0,-204,38,38,hx('#e8e3d8'),6); a=t*1.2*on; c.move_to(0,-204); c.line_to(26*math.sin(a),-204-26*math.cos(a)); c.set_source_rgb(*hx('#c8372d')); c.set_line_width(8); c.stroke()
    d=open_*40; rr(c,-92,-140+d*.4,184,116,22); fs(c,hx('#555b64'),7); rr(c,-66,-122+d*.4,132,56,12); fs(c,mix(hx('#22252a'),hx('#ffab3d'),on*(.75+.25*math.sin(t*8))),5); rr(c,-34,-54+d,68,24,12); fs(c,hx('#c8372d'),6)
    c.restore()
def fry(c,x,y,rot,s=1,col='#f2c14e'): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-10,-48,20,92,5); fs(c,hx(col),5); c.rectangle(-5,-40,5,70); c.set_source_rgba(1,1,.8,.6); c.fill(); c.restore()
def fries(c,x,y,n):
    r=random.Random(7); ell(c,x,y-104,128,28,hx('#a93226'),7)
    L=[(r.uniform(-92,92),r.uniform(-60,20),r.uniform(-.7,.7)) for i in range(26)]
    for a,b,q in sorted(L[:n],key=lambda v:v[1]): fry(c,x+a,y-122+b*.9-(1-abs(a)/110)*26,q)
    c.move_to(x-128,y-104); c.curve_to(x-120,y-20,x-70,y+4,x-50,y+4); c.line_to(x+50,y+4); c.curve_to(x+70,y+4,x+120,y-20,x+128,y-104); c.curve_to(x+100,y-68,x-100,y-68,x-128,y-104); c.close_path(); fs(c,hx('#d9523c'),7)
def water(c,x,y,t,n,snork=0,bub=0):
    ell(c,x,y-120,160,36,hx('#7fb8d8'),7); ell(c,x,y-116,142,26,hx('#aadcf2'),0); r=random.Random(5)
    for i in range(n): fry(c,x+r.uniform(-110,110),y-116+r.uniform(-9,9)+3*math.sin(t*3+i),1.3+r.uniform(-.5,.5),.8,'#f8e9ae')
    if snork>0:
        c.save(); c.rectangle(x-200,y-500,400,390); c.clip(); limb(c,[(x+30,y-60),(x+30,y-116-130*snork)],24,hx('#ff8a2b')); c.restore()
        for i in range(4): u=(t*1.4+i/4)%1; ell(c,x+30+14*math.sin(i*3+t*5),y-150-130*snork-u*110,9+8*u,9+8*u,hx('#cfeefc'),4,a=1)
    for i in range(int(8*bub)): u=(t*2+i/8)%1; c.new_sub_path(); c.arc(x-90+i*26,y-118-u*24,6+8*u,0,7); c.set_source_rgba(1,1,1,1-u); c.set_line_width(4); c.stroke()
    c.move_to(x-160,y-120); c.curve_to(x-154,y-26,x-86,y,x-64,y); c.line_to(x+64,y); c.curve_to(x+86,y,x+154,y-26,x+160,y-120); c.curve_to(x+126,y-74,x-126,y-74,x-160,y-120); c.close_path(); fs(c,hx('#e9f1f4'),7); ell(c,x-90,y-56,12,28,(1,1,1),0,.3)
def mask(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); limb(c,[(118,20),(150,-60),(148,-170)],22,hx('#ff8a2b')); rr(c,-92,-62,190,104,44); c.set_source_rgba(.6,.88,1,.38); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*hx('#ff8a2b')); c.set_line_width(14); c.stroke(); c.restore()
def cake(c,x,y,cr=0):
    dish(c,x,y,190); r=random.Random(2)
    if cr<1: rr(c,x-140*(1-cr*.5),y-34,280*(1-cr*.5),32,10); fs(c,hx('#e3b25c'),6); rr(c,x-140*(1-cr*.5),y-38,280*(1-cr*.5),14,7); fs(c,hx('#b9742f'),5)
    for i in range(int(70*cr)): a=r.gauss(0,60); b=max(0,1-abs(a)/150)*r.random()*62; q=r.uniform(6,14); ell(c,x+cl(a,-150,150),y-6-b,q,q*.8,mix(hx('#e3b25c'),hx('#b9742f'),r.random()*.6),3)
def cup(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,2,58,13,(1,1,1),5); limb(c,[(34,-44),(62,-38),(34,-18)],8,(1,1,1),9); c.move_to(-40,-62); c.line_to(40,-62); c.curve_to(38,-14,24,0,0,0); c.curve_to(-24,0,-38,-14,-40,-62); c.close_path(); fs(c,(1,1,1),6); ell(c,0,-62,40,10,hx('#4a2a18'),5); c.restore()
def tub(c,x,y): c.save(); c.translate(x,y); c.move_to(-80,-110); c.line_to(80,-110); c.line_to(66,0); c.line_to(-66,0); c.close_path(); fs(c,hx('#dff0ee'),7); ell(c,0,-112,82,20,hx('#fffdf4'),6); poly(c,[(-46,-114),(-20,-142),(10,-128),(34,-146),(50,-114),(0,-106)]); fs(c,hx('#fffdf4'),5); text(c,'mascarpone',0,-46,24,hx('#3f7f78'),ow=0); c.restore()
CAC=hx('#6e3a22')
def truf(c,x,y,r=34,ball=0):
    if ball>=1: ell(c,x,y,r,r,hx('#c9dd3a'),6); c.save(); ell(c,x,y,r,r); c.clip(); c.set_source_rgb(1,1,1); c.set_line_width(6); c.new_sub_path(); c.arc(x-r*1.3,y,r*1.1,-1,1); c.stroke(); c.new_sub_path(); c.arc(x+r*1.3,y,r*1.1,2.1,4.2); c.stroke(); c.restore(); return
    ell(c,x,y,r,r*.95,CAC,6); R_=random.Random(int(x)); ell(c,x-r*.3,y-r*.35,r*.3,r*.18,mix(CAC,(1,1,1),.3),0,-.5)
    for i in range(12): a,b=R_.uniform(-.7,.7)*r,R_.uniform(-.7,.7)*r; ell(c,x+a,y+b,2.6,2.6,mix(CAC,(0,0,0),.4),0)
TP=[(-96,-22),(-32,-16),(34,-16),(98,-22),(-64,-70),(0,-66),(64,-70),(-32,-118),(34,-118),(0,-164)]
def truffles(c,x,y,n):
    dish(c,x,y,180)
    for i in range(n): truf(c,x+TP[i][0],y+TP[i][1])
def cocoa(c,x,y): ell(c,x,y-14,176,38,hx('#e9e4da'),7); ell(c,x,y-18,150,27,CAC,4); ell(c,x-40,y-26,60,10,mix(CAC,(1,1,1),.15),0)
def bone(c,x,y,rot=0,s=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); col=hx('#e2a85a')
    for ow in(1,0):
        for a in(-44,44):
            for b in(-13,13): ell(c,a,b,20+6*ow,17+6*ow,INK if ow else col,0)
        c.rectangle(-44,-13-6*ow,88,26+12*ow); c.set_source_rgb(*(INK if ow else col)); c.fill()
    c.restore()
_ph={}
def photo(c,n,x,y,w,rot):
    if n not in _ph: _ph[n]=C.ImageSurface.create_from_png(f'/home/claude/corto/src/r/{n}.png')
    h=w*.75; c.save(); c.translate(x,y); c.rotate(rot); rr(c,-w/2-20,-h/2-20,w+40,h+70,10); fs(c,(1,1,1),6); c.scale(w/800,w/800); c.set_source_surface(_ph[n],-400,-300); c.get_source().set_filter(C.FILTER_BILINEAR); c.rectangle(-400,-300,800,600); c.fill(); c.restore()
