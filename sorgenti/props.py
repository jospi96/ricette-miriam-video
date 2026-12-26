from rig import *
W,H=1080,1920
def star(c,x,y,r,a=1,col=(1,.9,.45)):
    c.move_to(x,y-r)
    for i in range(1,8):
        q=r if i%2==0 else r*.3; an=-math.pi/2+i*math.pi/4; c.line_to(x+q*math.cos(an),y+q*math.sin(an))
    c.close_path(); c.set_source_rgba(*col,a); c.fill()
def cloth(c,x,y,w,h,seed=4):
    c.save(); c.rectangle(x,y,w,h); c.set_source_rgb(*hx('#c23a2e')); c.fill_preserve(); c.clip(); r=random.Random(seed)
    for i in range(int(w*h/16000)):
        a,b=x+r.random()*w,y+r.random()*h; q=r.uniform(.7,1.3); k=r.random()
        if 1335<b<1690 and 110<a<970: continue
        if k<.55:
            for j in range(5): ell(c,a+15*q*math.cos(j*1.257),b+15*q*math.sin(j*1.257),10*q,10*q,(1,.95,.88),0)
            ell(c,a,b,7*q,7*q,hx('#f2b83c'),0)
        else:
            c.set_source_rgb(*hx('#e59a35')); c.set_line_width(6); c.set_line_cap(1); c.move_to(a-26*q,b); c.curve_to(a-10*q,b-32*q,a+16*q,b+26*q,a+30*q,b-8*q); c.stroke()
    c.restore()
def panel(c,x,y,w,h,knob=None):
    rr(c,x,y,w,h,8); fs(c,hx('#f4ead2'),5,hx('#8a7558')); rr(c,x+22,y+22,w-44,h-44,26); fs(c,hx('#fbf4e2'),4,hx('#c9b48d'))
    if knob: ell(c,x+knob,y+h*.5,8,8,hx('#c79a4a'),4)
def kitchen(c,night=False):
    c.set_source_rgb(*hx('#f7dfae')); c.paint()
    c.set_source_rgb(*hx('#f2d398'))
    for i in range(0,W,90): c.rectangle(i,0,45,1180); c.fill()
    # window
    rr(c,60,330,300,330,12); fs(c,hx('#fffaf0'),6,hx('#8a7558')); g=C.LinearGradient(0,350,0,640); g.add_color_stop_rgb(0,*((.09,.12,.3) if night else (.98,.62,.42))); g.add_color_stop_rgb(1,*((.25,.3,.52) if night else (1,.86,.6)))
    rr(c,82,352,256,286,6); c.set_source(g); c.fill(); ell(c,250,430 if night else 560,38,38,(1,.95,.75),0); night and [ell(c,x_,y_,3,3,(1,1,.9),0) for x_,y_ in((110,390),(160,440),(120,520),(180,590),(290,540),(310,380))]
    c.save(); rr(c,82,352,256,286,6); c.clip(); ell(c,130,660,140,80,hx('#2f4a4a' if night else '#8fae6a'),0); ell(c,310,670,120,70,hx('#28403f' if night else '#7a9c5c'),0); c.restore()
    c.set_source_rgb(*hx('#fffaf0')); c.rectangle(202,350,16,290); c.rectangle(80,486,260,14); c.fill()
    for k,x in((1,50),(-1,370)):
        c.move_to(x,310); c.curve_to(x+k*90,360,x+k*70,520,x+k*6,600); c.line_to(x-k*22,600); c.line_to(x-k*22,310); c.close_path(); fs(c,hx('#d9523c'),5)
    # upper cabinets, hood
    panel(c,700,300,180,320,150); panel(c,890,300,200,320,28)
    c.move_to(440,520); c.line_to(500,300); c.line_to(620,300); c.line_to(680,520); c.close_path(); fs(c,hx('#d9d3c7'),6); rr(c,420,516,280,44,10); fs(c,hx('#b9b2a5'),6)
    # tiles
    c.set_source_rgb(*hx('#fdf8ea')); c.rectangle(0,700,W,200); c.fill(); c.set_source_rgb(*hx('#dccba6')); c.set_line_width(3)
    for i in range(0,W+1,60): c.move_to(i,700); c.line_to(i,900); c.stroke()
    for j in(700,766,833,900): c.move_to(0,j); c.line_to(W,j); c.stroke()
    for i in range(30,W,120): 
        c.move_to(i,776); c.line_to(i+18,799); c.line_to(i,822); c.line_to(i-18,799); c.close_path(); c.set_source_rgb(*hx('#5f9bb8')); c.fill()
    # hanging tools
    c.set_source_rgb(*hx('#8a7558')); c.set_line_width(9); c.move_to(730,672); c.line_to(1040,672); c.stroke()
    for i,x in enumerate((770,850,930,1010)):
        c.move_to(x,672); c.line_to(x,770); c.set_source_rgb(*hx('#77706a')); c.set_line_width(9); c.stroke(); ell(c,x,792,20+4*(i%2),26,hx('#a39b92'),5)
    # lower cabinets
    c.rectangle(0,900,W,46); fs(c,hx('#b98552'),6)
    for i in range(6): panel(c,i*180,946,180,234,150 if i%2==0 else 30)
    rr(c,440,946,240,234,6); fs(c,hx('#e6e1d6'),5); rr(c,468,1010,184,120,14); fs(c,hx('#4a4240'),5); c.rectangle(468,976,184,10); c.set_source_rgb(*hx('#8b837a')); c.fill()
    ell(c,500,890,46,9,hx('#4a4240'),4); ell(c,620,890,46,9,hx('#4a4240'),4)
    rr(c,770,830,70,72,12); fs(c,hx('#e08b3c'),5); rr(c,860,808,80,94,12); fs(c,hx('#6fae9c'),5); rr(c,90,820,60,82,8); fs(c,hx('#cf5a48'),5)
    for q in(-26,0,26): ell(c,120+q,800-abs(q)*.4,14,34,hx('#5f9448'),4,q*.02)
    # floor
    c.rectangle(0,1180,W,H-1180); c.set_source_rgb(*hx('#f1ede6')); c.fill(); c.set_source_rgb(*hx('#e6e0d6'))
    ys=[1180,1222,1280,1360,1470,1620,1820,2090]
    def X(u,y): return 540+u*(150+(y-1180)*.36)
    for j in range(7):
        for u in range(-9,9):
            y0,y1=ys[j],ys[j+1]; m=(y0+y1)/2-3*(j*.5); 
            c.move_to(X(u+.5,y0),y0); c.line_to(X(u+1,m),m); c.line_to(X(u+.5,y1),y1); c.line_to(X(u,m),m); c.close_path(); c.fill()
    c.set_source_rgb(*hx('#b9b0a3')); c.set_line_width(3)
    for y in ys: c.move_to(0,y); c.line_to(W,y); c.stroke()
    for u in range(-9,10): c.move_to(X(u,1180),1180); c.line_to(X(u,H),H); c.stroke()
    c.rectangle(0,1168,W,16); c.set_source_rgb(*hx('#8a7558')); c.fill()
def counter(c):
    c.rectangle(-200,1206,W+400,74); fs(c,hx('#f6ecd6'),7); cloth(c,-200,1284,W+400,760)
    c.set_source_rgba(0,0,0,.14); c.rectangle(-200,1284,W+400,22); c.fill()
    c.set_source_rgb(1,.95,.88)
    for i in range(-200,W+200,60): c.arc(i+30,1284,30,0,math.pi); c.fill()
    c.set_source_rgb(*hx('#e2d2b0')); c.rectangle(-200,1264,W+400,12); c.fill()
def night(c):
    c.set_source_rgb(*hx('#2f3a63')); c.paint(); c.set_source_rgb(*hx('#364272'))
    for i in range(0,W,120): c.rectangle(i,0,60,1250); c.fill()
    rr(c,90,360,330,380,14); fs(c,hx('#d9cfe6'),7); rr(c,114,384,282,332,6); c.set_source_rgb(*hx('#131a3a')); c.fill(); ell(c,310,470,46,46,(1,.96,.78),0); ell(c,290,458,42,42,hx('#131a3a'),0)
    r=random.Random(1)
    for i in range(16): ell(c,r.uniform(130,385),r.uniform(400,700),3,3,(1,1,.9),0)
    c.set_source_rgb(*hx('#d9cfe6')); c.rectangle(247,384,14,332); c.rectangle(114,540,282,14); c.fill()
    # lamp
    g=C.RadialGradient(930,700,20,930,700,420); g.add_color_stop_rgba(0,1,.85,.5,.55); g.add_color_stop_rgba(1,1,.85,.5,0); c.set_source(g); c.paint()
    c.rectangle(922,780,16,560); fs(c,hx('#8a6a4a'),5); c.move_to(870,640); c.line_to(990,640); c.line_to(1030,790); c.line_to(830,790); c.close_path(); fs(c,hx('#ffd98a'),7)
    c.rectangle(0,1340,W,600); c.set_source_rgb(*hx('#5a4466')); c.fill()
    # sofa
    rr(c,60,860,900,560,90); fs(c,hx('#c4574a'),8); rr(c,120,900,380,400,50); fs(c,hx('#d4675a'),6); rr(c,520,900,380,400,50); fs(c,hx('#d4675a'),6)
def sofafront(c):
    rr(c,100,1290,820,170,46); fs(c,hx('#d4675a'),8)
    for x in(-10,850): rr(c,x,1060,170,460,70); fs(c,hx('#c4574a'),8)
    rr(c,30,1450,960,90,30); fs(c,hx('#b04a3f'),8)
_cov=None
def book(c,x,y,h=300,rot=0,glow=0,opened=False):
    global _cov
    if _cov is None: _cov=C.ImageSurface.create_from_png('/home/claude/corto/src/cov.png')
    w=h*2/3; c.save(); c.translate(x,y); c.rotate(rot)
    if glow:
        g=C.RadialGradient(0,0,h*.3,0,0,h*1.15); g.add_color_stop_rgba(0,1,.88,.4,.85*glow); g.add_color_stop_rgba(1,1,.88,.4,0); c.set_source(g); ell(c,0,0,h*1.15,h*1.15); c.fill()
    if opened: rr(c,-w*1.04,-h/2,w,h,6); fs(c,hx('#7a3b22'),6); rr(c,-w*.98,-h/2+8,w*.96,h-16,4); fs(c,hx('#fff8e8'),3)
    rr(c,-w/2+9,-h/2+9,w,h,6); fs(c,hx('#efe6d2'),6)
    c.save(); rr(c,-w/2,-h/2,w,h,6); c.clip(); c.scale(w/600,h/900); c.translate(-300,-450)
    c.set_source_surface(_cov,0,0); c.get_source().set_filter(C.FILTER_BILINEAR); c.paint()
    g=C.LinearGradient(0,0,0,900); 
    for p,a in((0,.92),(.2,.8),(.4,0),(.62,0),(.8,.8),(1,.92)): g.add_color_stop_rgba(p,.1,.06,.04,a)
    c.set_source(g); c.paint(); G=hx('#f5e2be')
    def tt(s,yy,sz,col,it=0,b=0):
        c.select_font_face('DejaVu Serif' if it or b else 'DejaVu Sans',C.FONT_SLANT_ITALIC if it else 0,1 if b else 0); c.set_font_size(sz); e=c.text_extents(s); c.move_to(300-e[4]/2,yy); c.set_source_rgb(*col); c.show_text(s)
    tt('LE RICETTE',115,56,G); tt('di Miriam',190,72,(1,1,1),1); c.set_source_rgb(*G); c.rectangle(200,214,200,3); c.fill()
    tt('61 ricette dolci e salate',762,31,G); tt('Miriam Pizzo',822,46,(1,1,1),0,1)
    c.restore(); rr(c,-w/2,-h/2,w,h,6); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.restore()
def bowl(c,x,y,s=1,fill=None,lvl=0,dome=0,col='#5f9bb8'):
    c.save(); c.translate(x,y); c.scale(s,s)
    ell(c,0,-120,150,34,mix(hx(col),INK,.25),7)
    if fill and lvl: c.save(); ell(c,0,-120,146,30); c.clip(); ell(c,0,-120+30*(1-lvl),132,26,fill,4); c.restore()
    if dome: c.save(); c.rectangle(-200,-400,400,284); c.clip(); ell(c,0,-120,132,20+110*dome,fill); ell(c,-40,-150-60*dome,30,14,(1,1,1),0,-.3,.6); c.restore()
    c.move_to(-150,-120); c.curve_to(-146,-30,-80,0,-60,0); c.line_to(60,0); c.curve_to(80,0,146,-30,150,-120); c.curve_to(120,-78,-120,-78,-150,-120); c.close_path(); fs(c,hx(col),7)
    for i in(-1,0,1): ell(c,i*62,-46+abs(i)*-8,11,11,(1,1,1),0)
    c.restore()
def pan(c,x,y,rot=0,egg=True):
    c.save(); c.translate(x,y); c.rotate(rot); limb(c,[(110,-14),(250,-30)],20,hx('#3a3432')); ell(c,0,0,128,30,hx('#58504d'),7); ell(c,0,-4,106,20,hx('#2c2726'),0)
    if egg: poly(c,[(-40,-4),(-46,-30),(-20,-62),(10,-66),(40,-40),(44,-8),(4,4)]); fs(c,hx('#1e1a1a'),6,(0,0,0)); 
    if egg:
        c.set_source_rgb(*hx('#e8602c')); c.set_line_width(4); c.move_to(-22,-28); c.line_to(-6,-38); c.line_to(6,-20); c.line_to(26,-32); c.stroke()
    c.restore()
def smoke(c,x,y,t,n=9,h=620,a=.75,dark=.35):
    for i in range(n):
        u=(t*.32+i/n)%1; r=40+u*150; ell(c,x+math.sin(i*2.1+t*1.3)*(30+u*150),y-u*h,r,r*.86,(dark+.15*(i%3)/2,)*3,0,a=a*(1-u)*min(1,u*6))
def bag(c,x,y,rot=0,s=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); poly(c,[(-72,-190),(0,-198),(72,-190),(80,-100),(76,-6),(0,0),(-76,-6),(-80,-100)]); fs(c,hx('#f3e6cb'),7)
    ell(c,0,-192,70,14,FLOUR,6); text(c,'FARINA',0,-104,38,hx('#a8482f'),ow=0); text(c,'senza glutine',0,-68,23,hx('#a8482f'),ow=0); ell(c,0,-34,16,16,hx('#7fae5a'),0); c.restore()
def jug(c,x,y,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); limb(c,[(56,-110),(100,-80),(56,-40)],12,(1,1,1)); c.move_to(-60,-140); c.line_to(54,-140); c.line_to(66,0); c.line_to(-66,0); c.close_path(); fs(c,hx('#eaf4fa'),7); text(c,'LATTE',0,-56,30,hx('#4a83a8'),ow=0); c.restore()
def jar(c,x,y,rot=0,lab='ZUCCHERO'):
    c.save(); c.translate(x,y); c.rotate(rot); rr(c,-58,-120,116,120,18); fs(c,(1,1,1),7); rr(c,-50,-150,100,34,10); fs(c,hx('#e08b3c'),6); text(c,lab,0,-52,21,hx('#a8482f'),ow=0); c.restore()
def whisk(c):
    limb(c,[(0,-40),(0,30)],16,hx('#b98552'),10); c.set_source_rgb(*hx('#8d8880')); c.set_line_width(6)
    for q in(-34,-12,12,34): c.move_to(0,30); c.curve_to(q*1.6,70,q*1.3,130,0,140); c.stroke()
def sfincia(c,x,y,s=1,gold=1,sug=0,seed=0):
    r=random.Random(seed); c.save(); c.translate(x,y); c.scale(s,s); c.rotate(r.uniform(-.5,.5)); a=mix(hx('#fbeec8'),hx('#dc8f35'),gold)
    p=[((44+r.uniform(-7,8))*math.cos(i*.785),(36+r.uniform(-6,8))*math.sin(i*.785)) for i in range(8)]; p[1]=(p[1][0]*1.25,p[1][1]*1.2)
    poly(c,p); fs(c,a,5,mix(INK,hx('#8a4a1c'),.4)); c.save(); poly(c,p); c.clip(); ell(c,10,24,40,18,mix(a,hx('#8a4a1c'),.45*gold),0,a=.7); ell(c,-14,-14,17,9,(1,.93,.72),0,-.5,.7)
    if sug:
        for i in range(int(46*sug)): c.rectangle(r.uniform(-46,46),r.uniform(-38,34),4.5,4.5); c.set_source_rgb(1,1,1); c.fill()
    c.restore(); c.restore()
SP=[(-92,-14),(-34,-8),(30,-6),(90,-14),(-62,-58),(-4,-54),(56,-58),(-32,-98),(28,-98),(0,-136)]
def plate(c,x,y,n=10,sug=1,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,4,176,38,hx('#d5dade'),7); ell(c,0,0,140,24,hx('#f4f7f8'),4,ink=hx('#a9b2b8'))
    for i in range(n): sfincia(c,SP[i][0],SP[i][1],.92,1,sug,i)
    if n==0:
        r=random.Random(4)
        for i in range(26): c.rectangle(r.uniform(-110,110),r.uniform(-12,14),5,5); c.set_source_rgb(*hx('#d9a45a')); c.fill()
    c.restore()
def pot(c,x,y,t,sf=(),bub=0,stick=None):
    """sf: list of (dx,dy,gold,scale)"""
    c.save(); c.translate(x,y)
    for k in(-1,1): limb(c,[(k*200,-120),(k*250,-116),(k*204,-80)],16,hx('#4c4744'))
    ell(c,0,-160,210,62,hx('#8f8882'),8); c.save(); ell(c,0,-156,190,50); c.clip(); c.set_source_rgb(*hx('#edb63f')); c.paint(); ell(c,-50,-176,90,14,(1,.9,.55),0,a=.7)
    r=random.Random(8)
    for i in range(int(34*bub)):
        u=(t*1.7+r.random())%1; a,b=r.uniform(-165,165),r.uniform(-36,36); q=3+9*u
        c.new_sub_path(); c.arc(a,-156+b,q,0,7); c.set_source_rgba(1,.97,.8,1-u); c.set_line_width(4); c.stroke()
    c.restore()
    for i,(a,b,g,s) in enumerate(sf):
        if s>0: sfincia(c,a,-160+b+3*math.sin(t*6+i*2),s,g,0,i+20)
    if stick is not None:
        c.move_to(-6,-150); c.line_to(40,-330); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke_preserve(); c.set_source_rgb(*hx('#e8c088')); c.set_line_width(7); c.stroke()
        for i in range(9):
            u=(t*1.9+i/9)%1; c.new_sub_path(); c.arc(-6+math.cos(i*2.4)*(12+34*u),-150+math.sin(i*2.4)*(5+13*u),5+7*u,0,7); c.set_source_rgba(1,1,.9,(1-u)*stick); c.set_line_width(4); c.stroke()
    c.move_to(-210,-160); c.line_to(-196,-20); c.curve_to(-190,4,190,4,196,-20); c.line_to(210,-160); c.curve_to(200,-76,-200,-76,-210,-160); c.close_path(); fs(c,hx('#c8504a'),8); ell(c,-120,-60,16,38,(1,1,1),0,.1,.35)
    c.restore()
def plaid(c,pts):
    poly(c,pts); fs(c,hx('#3f78a8'),7); c.save(); poly(c,pts); c.clip()
    for i in range(-10,30): 
        c.set_source_rgba(.75,.88,.97,.28); c.rectangle(i*70,0,16,1920); c.fill(); c.set_source_rgba(.1,.2,.4,.2); c.rectangle(0,i*70+500,1080,18); c.fill()
    c.restore()
def burst(c,t,a='#ffd166',b='#ffbf3f',cx=540,cy=820):
    c.set_source_rgb(*hx(a)); c.paint(); c.set_source_rgb(*hx(b))
    for i in range(16): q=i*math.pi/8+t*.18; c.move_to(cx,cy); c.line_to(cx+2200*math.cos(q),cy+2200*math.sin(q)); c.line_to(cx+2200*math.cos(q+.196),cy+2200*math.sin(q+.196)); c.close_path(); c.fill()
def bubble(c,x,y,lines,u,tail,size=54,shout=False):
    """thought bubble centred x,y ; tail (x,y); u 0..1 pop"""
    if u<=0: return
    c.save(); k=back(u); c.translate(x,y); c.scale(k,k); c.translate(-x,-y)
    c.select_font_face('Fredoka Light'); c.set_font_size(size); w=max(c.text_extents(l)[4] for l in lines)/2+52; h=len(lines)*size*.62+38
    for q,r in((.55,20),(.8,12)): ell(c,x+(tail[0]-x)*q,y+(tail[1]-y)*q,r*1.15,r,(1,1,1),6)
    if shout:
        for i in range(24):
            q=i*math.pi/12; m=1.42 if i%2 else 1.05; (c.move_to if i==0 else c.line_to)(x+w*m*math.cos(q),y+h*m*math.sin(q))
        c.close_path(); fs(c,(1,1,1),7)
    else:
        n=10; P=[(x+(w+6)*math.cos(i*2*math.pi/n),y+(h+4)*math.sin(i*2*math.pi/n)) for i in range(n)]
        for ink in(1,0):
            for a,b in P: ell(c,a,b,h*.42+ (7 if ink else 0),h*.36+(7 if ink else 0),INK if ink else (1,1,1),0)
            ell(c,x,y,w+(7 if ink else 0),h+(7 if ink else 0),INK if ink else (1,1,1),0)
    for i,l in enumerate(lines): text(c,l,x,y+size*.34+(i-(len(lines)-1)/2)*size*1.12,size,INK,ow=0)
    c.restore()
