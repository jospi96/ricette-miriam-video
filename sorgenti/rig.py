import cairocffi as C, math, random
INK=(.22,.13,.09)
PAL_={}
def hx(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def mix(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def ease(x): x=cl(x); return x*x*(3-2*x)
def back(x): x=cl(x); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def seg(t,a,b): return cl((t-a)/(b-a)) if b>a else float(t>=a)
SKIN=hx('#f0bd95'); SKIN2=hx('#f3c6a3'); FLOUR=hx('#fbf7ee')

def fs(c,fill,w=6,ink=INK):
    c.set_source_rgb(*fill); c.fill_preserve()
    c.set_source_rgb(*ink); c.set_line_width(w); c.stroke()
def ell(c,x,y,rx,ry,fill=None,w=6,rot=0,ink=INK,a=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.new_sub_path(); c.arc(0,0,1,0,2*math.pi); c.restore()
    if fill is None: return
    if w: fs(c,fill,w,ink)
    else: c.set_source_rgba(*fill,a); c.fill()
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def poly(c,p,close=True):
    """smooth closed/open catmull-rom"""
    n=len(p); c.move_to(*p[0])
    for i in range(n if close else n-1):
        g=(lambda k:p[k%n]) if close else (lambda k:p[max(0,min(n-1,k))])
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2)
        c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    if close: c.close_path()
def limb(c,pts,w,fill,ow=12):
    c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,col in ((w+ow,INK),(w,fill)):
        c.move_to(*pts[0])
        if len(pts)==3:
            a,b,d=pts; c.curve_to(a[0]+(b[0]-a[0])*.75,a[1]+(b[1]-a[1])*.75,d[0]+(b[0]-d[0])*.75,d[1]+(b[1]-d[1])*.75,*d)
        else:
            for q in pts[1:]: c.line_to(*q)
        c.set_source_rgb(*col); c.set_line_width(ww); c.stroke()
def ik(s,h,l1,l2,bend):
    dx,dy=h[0]-s[0],h[1]-s[1]; d=max(1,math.hypot(dx,dy)); m=l1+l2-2
    if d>m: h=(s[0]+dx*m/d,s[1]+dy*m/d); dx,dy=h[0]-s[0],h[1]-s[1]; d=m
    a=math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1)); b=math.atan2(dy,dx); k=-bend
    E=[(s[0]+l1*math.cos(b+q*a),s[1]+l1*math.sin(b+q*a)) for q in(-1,1)]
    return max(E,key=lambda e:e[1]+k*e[0]*.7),h

def eye(c,x,y,rx,ry,look,blink,wide=1.,iris=(.28,.17,.1),lid=0,lidc=SKIN):
    ry=ry*wide
    if blink>.85:
        c.move_to(x-rx,y); c.curve_to(x-rx*.5,y+ry*.45,x+rx*.5,y+ry*.45,x+rx,y); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); return
    c.save(); ell(c,x,y,rx,ry*(1-blink)); c.set_source_rgb(1,1,1); c.fill_preserve(); c.clip()
    px,py=x+look[0]*rx*.55,y+look[1]*ry*.5; r=rx*.55
    ell(c,px,py,r,r,iris,0); ell(c,px,py,r*.6,r*.6,(.06,.03,.02),0); ell(c,px+r*.3,py-r*.35,r*.24,r*.24,(1,1,1),0)
    if lid: c.rectangle(x-rx-4,y-ry-4,2*rx+8,(2*ry)*lid+4); c.set_source_rgb(*lidc); c.fill()
    c.restore()
    ell(c,x,y,rx,ry*(1-blink)); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if lid:
        yy=y-ry+2*ry*lid; k=math.sqrt(max(0,1-((yy-y)/ry)**2)); c.move_to(x-rx*k,yy); c.line_to(x+rx*k,yy); c.set_line_width(6); c.stroke()
def brow(c,x,y,w,ang,col,s):
    c.save(); c.translate(x,y); c.rotate(-ang*s); c.move_to(-w,3); c.curve_to(-w*.4,-9,w*.4,-9,w,3)
    c.set_source_rgb(*col); c.set_line_width(12); c.set_line_cap(1); c.stroke(); c.restore()
def mouth(c,x,y,w,m,mood):
    """mood -1 sad .. 1 smile ; m open"""
    if m<.07:
        c.move_to(x-w,y-mood*12); c.curve_to(x-w*.5,y+mood*16,x+w*.5,y+mood*16,x+w,y-mood*12)
        c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(1); c.stroke(); return
    h=10+m*48; ww=w*(1-.25*m)
    c.save(); c.move_to(x-ww,y-mood*8)
    c.curve_to(x-ww*.6,y-6-mood*2-8*m*(mood<0),x+ww*.6,y-6-mood*2-8*m*(mood<0),x+ww,y-mood*8)
    c.curve_to(x+ww*.95,y+h,x-ww*.95,y+h,x-ww,y-mood*8); c.close_path(); p=c.copy_path()
    c.set_source_rgb(.36,.08,.08); c.fill_preserve(); c.clip()
    ell(c,x,y+h*.95,ww*.7,h*.4,(.9,.42,.4),0); c.rectangle(x-ww,y-20,2*ww,20+min(12,h*.22)-mood*5); c.set_source_rgb(1,1,1); c.fill(); c.restore()
    c.append_path(p); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
def hand(c,x,y,skin,ang=0,point=False,r=27):
    c.save(); c.translate(x,y); c.rotate(ang)
    ell(c,-r*.65,-r*.55,r*.36,r*.55,skin,6,-.7)
    if point: limb(c,[(6,-10),(10,-52)],17,skin,11)
    ell(c,0,0,r,r*.95,skin,6); c.restore()

def powder(c,amt,box,seed=1):
    r=random.Random(seed); x0,y0,x1,y1=box
    for i in range(int(26*amt)):
        ell(c,r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(14,44),r.uniform(10,30),FLOUR,0,a=.8)

def seby(c,x,y,s=1.,t=0,face=.35,look=(0,0),m=0,mood=.6,brows=(0,0),blink=None,wide=1.,L=(-150,-330),R=(150,-330),
         tilt=0,bob=0,flour=0,apron=False,lid=0,soot=0,rot=0,sweat=0,propL=None,propR=None,point=None,front=None,flip=1,squash=1):
    if blink is None: blink=1. if (t*1.0)%3.7<.11 else 0
    br=math.sin(t*2.4)*3
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*flip/ math.sqrt(squash),s*squash)
    J=hx('#3f618f'); T=hx(PAL_.get('T','#3f9c8f')); sk=mix(SKIN,FLOUR,flour*.55)
    T=mix(T,FLOUR,flour*.35)
    for k in(-1,1):   # legs, shoes
        limb(c,[(k*48,-310),(k*58,-160),(k*62,-34)],76,J)
        c.move_to(k*62-46,0); c.curve_to(k*62-56,-52,k*62-20,-58,k*62+8,-52); c.curve_to(k*62+40,-46,k*62+66,-34,k*62+62,0); c.close_path(); fs(c,hx('#76808a'))
        c.set_source_rgb(*hx('#e8803a')); c.set_line_width(6)
        for q in (0,14): c.move_to(k*62-16+q,-44+q*.4); c.line_to(k*62+10+q,-34+q*.4); c.stroke()
    c.translate(0,bob+br*.5)
    # torso
    poly(c,[(-92,-560),(0,-582),(92,-560),(116,-470),(112,-340),(86,-285),(0,-276),(-86,-285),(-112,-340),(-116,-470)]); fs(c,T,7)
    c.save(); poly(c,[(-92,-560),(0,-582),(92,-560),(116,-470),(112,-340),(86,-285),(0,-276),(-86,-285),(-112,-340),(-116,-470)]); c.clip()
    ell(c,120,-420,60,190,mix(T,INK,.35),0,a=.35)
    if flour: powder(c,flour,(-110,-560,110,-290),3)
    c.restore()
    if apron:
        A=mix(hx('#c8372d'),FLOUR,flour*.3)
        c.move_to(-58,-520); c.line_to(58,-520); c.curve_to(70,-440,100,-440,108,-420); c.line_to(100,-210); c.curve_to(50,-190,-50,-190,-100,-210); c.line_to(-108,-420); c.curve_to(-100,-440,-70,-440,-58,-520); c.close_path(); fs(c,A,6)
        for k in(-1,1): c.move_to(k*52,-520); c.line_to(k*40,-575); c.set_line_width(10); c.set_source_rgb(*A); c.stroke()
        rr(c,-50,-350,100,72,14); fs(c,mix(A,(1,1,1),.18),5)
    limb(c,[(0,-590),(0,-610)],58,sk)
    # head
    c.save(); c.translate(0,-600); c.rotate(tilt); c.translate(0,-112); f=face*34
    for k in(-1,1): ell(c,k*122-f*.4,14,25,34,sk,6); ell(c,k*122-f*.4,16,11,18,mix(sk,(.7,.3,.2),.35),0)
    hd=[(0,-140),(82,-118),(124,-44),(120,40),(88,104),(0,134),(-88,104),(-120,40),(-124,-44),(-82,-118)]
    poly(c,hd); fs(c,sk,7)
    c.save(); poly(c,hd); c.clip()
    ell(c,128,20,54,170,mix(sk,(.75,.35,.2),.5),0,a=.28)
    # beard: soft fill + stubble
    NB=PAL_.get('nobeard'); B=mix(hx(PAL_.get('B','#6b4a35')),FLOUR,flour*.7)
    c.move_to(-140,20); c.curve_to(-96,52,-88,74,-62+f,58); c.curve_to(-40+f,38,40+f,38,62+f,58); c.curve_to(88,74,96,52,140,20); c.line_to(140,160); c.line_to(-140,160); c.close_path()
    c.set_source_rgba(*B,0 if NB else .5); c.fill()
    r=random.Random(5); c.set_source_rgba(*mix(B,INK,.4),.75); c.set_line_width(3.2)
    for i in range(0 if NB else 130):
        px,py=r.uniform(-120,120),r.uniform(48,132)
        if abs(px-f)<62 and py<98 : continue
        if abs(px)<62 and py<58: continue
        c.move_to(px,py); c.line_to(px+r.uniform(-2,2),py+8); c.stroke()
    ell(c,-46,-104,30,16,(1,1,1),0,-.4,a=.6)
    if soot:
        for (a,b,q) in((-60,-60,46),(70,10,40),(10,-100,36),(-80,50,34)): ell(c,a,b,q,q*.7,(.16,.14,.14),0,.5,a=.6*soot)
    if flour: powder(c,flour,(-110,-130,110,120),9)
    c.restore()
    for k in(-1,1):
        eye(c,k*44+f,-18,29,35,look,blink,wide,lid=lid,lidc=sk)
        brow(c,k*46+f,-72-14*(wide-1)-brows[0]*16,31,brows[1],mix(hx('#6b4a35'),FLOUR,flour*.25),k)
    ell(c,f*1.35,28,21,17,mix(sk,(.85,.4,.3),.22),5)
    for k in(-1,1): ell(c,k*84+f*.7,34,20,12,(.93,.45,.38),0,a=.35)
    mouth(c,f*1.15,76,34,m,mood)
    if sweat:
        for k in range(2):
            u=(t*1.1+k*.5)%1; c.save(); c.translate(-118-k*20,-60+u*80); c.move_to(0,-20); c.curve_to(16,4,10,16,0,16); c.curve_to(-10,16,-16,4,0,-20); c.set_source_rgba(.45,.75,.95,1-u); c.fill(); c.restore()
    if soot>.3:
        c.set_source_rgba(.4,.4,.42,.5)
        for k in range(3): u=(t*.6+k/3)%1; ell(c,-30+k*30+8*math.sin(t*4+k),-150-u*90,12+u*20,12+u*18,(.45,.45,.47),0,a=.45*(1-u))
    c.restore()
    if front: front(c)
    for k,h,pr in((-1,L,propL),(1,R,propR)):
        if h is None: continue
        sh=(k*96,-528); e,h=ik(sh,h,140,140,-k)
        mid=((sh[0]+e[0])/2,(sh[1]+e[1])/2)
        if pr and not getattr(pr,'over',False): c.save(); c.translate(*h); pr(c); c.restore()
        limb(c,[sh,e,h],46,sk); limb(c,[sh,(sh[0]+(e[0]-sh[0])*.6,sh[1]+(e[1]-sh[1])*.6)],60,T)
        hand(c,h[0],h[1],sk,k*.2,point==k)
        if pr and getattr(pr,'over',False): c.save(); c.translate(*h); pr(c); c.restore()
    c.restore()

def miriam(c,x,y,s=1.,t=0,face=-.35,look=(0,0),m=0,mood=.7,brows=(0,0),blink=None,wide=1.,L=(-140,-330),R=(140,-330),
           tilt=0,bob=0,lid=0,propL=None,propR=None,point=None,flip=1,chew=0,apron=False,granny=False,tear=0):
    if blink is None: blink=1. if (t+1.3)%3.3<.11 else 0
    br=math.sin(t*2.1)*3; H=hx(PAL_.get('H','#b9b4b8' if granny else '#6a3d22')); H2=hx(PAL_.get('H2','#dcd8dc' if granny else '#8a5530')); sk=SKIN2; CA=hx(PAL_.get('CA','#7d5a96' if granny else '#e2683c')); TOP=hx('#fdf1dc'); SK=hx(PAL_.get('SK','#3b4a8c'))
    c.save(); c.translate(x,y); c.scale(s*flip,s)
    for k in(-1,1):
        limb(c,[(k*56,-230),(k*56,-36)],62,hx('#46352f'))
        c.move_to(k*58-46,0); c.curve_to(k*58-52,-44,k*58+48,-44,k*58+56,0); c.close_path(); fs(c,hx('#d8512f'))
        for q in(-14,8,30): ell(c,k*58+q,-17,3.5,3.5,(1,1,1),0)
    c.translate(0,bob+br*.5); sw=math.sin(t*2.2)*6
    # hair behind
    poly(c,[(-60,-850),(60,-850),(150,-770),(162,-640),(176+sw,-500),(150+sw,-395),(90,-420),(0,-440),(-90,-420),(-150+sw,-395),(-176+sw,-500),(-162,-640),(-150,-770)]); fs(c,H,7)
    # skirt + torso
    poly(c,[(-120,-380),(0,-390),(120,-380),(172,-260),(184,-150),(100,-134),(0,-128),(-100,-134),(-184,-150),(-172,-260)]); fs(c,SK,7)
    r=random.Random(2)
    for i in range(16):
        a,b=r.uniform(-140,140),r.uniform(-290,-165); ell(c,a,b,7,7,hx('#f4d9a0'),0)
    B=[(-96,-548),(0,-566),(96,-548),(140,-462),(150,-370),(142,-292),(60,-276),(0,-274),(-60,-276),(-142,-292),(-150,-370),(-140,-462)]
    poly(c,B); fs(c,CA,7); c.save(); poly(c,B); c.clip()
    c.move_to(-46,-580); c.curve_to(-60,-460,-40,-360,-30,-260); c.line_to(30,-260); c.curve_to(40,-360,60,-460,46,-580); c.close_path(); fs(c,TOP,6)
    ell(c,150,-400,56,190,mix(CA,INK,.4),0,a=.3); c.restore()
    if apron:
        A=hx('#f0b93a'); c.move_to(-60,-500); c.line_to(60,-500); c.curve_to(74,-430,118,-420,126,-400); c.line_to(120,-190); c.curve_to(60,-172,-60,-172,-120,-190); c.line_to(-126,-400); c.curve_to(-118,-420,-74,-430,-60,-500); c.close_path(); fs(c,A,6)
        for k in(-1,1): c.move_to(k*54,-500); c.line_to(k*42,-556); c.set_line_width(10); c.set_source_rgb(*A); c.stroke()
        rr(c,-50,-330,100,70,14); fs(c,mix(A,(1,1,1),.3),5)
    limb(c,[(0,-566),(0,-596)],54,sk)
    ell(c,0,-528,12,12,hx('#f2c14e'),4)
    c.save(); c.translate(0,-590); c.rotate(tilt); c.translate(0,-108); f=face*32
    hd=[(0,-128),(84,-104),(122,-30),(122,46),(84,102),(0,122),(-84,102),(-122,46),(-122,-30),(-84,-104)]
    poly(c,hd); fs(c,sk,7)
    for k in(-1,1):
        ell(c,k*78+f*.6,40,24,15,(.95,.45,.42),0,a=.4)
        eye(c,k*44+f,-10,29,34,look,blink,wide,iris=(.3,.36,.16),lid=lid,lidc=sk)
        if blink<.8:
            c.set_source_rgb(*INK); c.set_line_width(6)
            for q in(0,1): c.move_to(k*(68+q*4)+f,-28+q*14); c.line_to(k*(84+q*4)+f,-40+q*16); c.stroke()
        brow(c,k*46+f,-62-14*(wide-1)-brows[0]*16,28,brows[1],H,k)
    ell(c,f*1.3,28,15,12,mix(sk,(.85,.4,.3),.25),5)
    if chew: mouth(c,f*1.15+5*math.sin(t*14),72,24,0,.3+.3*math.sin(t*14)); ell(c,f+56,56,24,20+4*math.sin(t*14),mix(sk,(.95,.45,.42),.25),0)
    else: mouth(c,f*1.15,68,32,m,mood)
    if granny:
        for k in(-1,1): ell(c,k*44+f,-8,41,41); c.set_source_rgba(.8,.92,1,.22); c.fill_preserve(); c.set_source_rgb(*hx('#c79a2a')); c.set_line_width(8); c.stroke()
        c.move_to(f-6,-12); c.line_to(f+6,-12); c.stroke()
        if tear: q=(t*.7)%1; ell(c,-58+f,34+q*70,9,13,(.5,.8,.98),0,a=1-q*.6)
    # fringe & side locks
    c.move_to(-128,30); c.curve_to(-150,-70,-120,-160,0,-160); c.curve_to(120,-160,150,-70,128,30); c.curve_to(122,-30,104,-66,60,-84); c.curve_to(10,-100,-50+f,-96,-70,-74); c.curve_to(-104,-54,-120,-20,-128,30); c.close_path(); fs(c,H,7)
    c.set_source_rgb(*H2); c.set_line_width(8)
    for q in(0,24,48): c.move_to(-60+q,-140+q*.05); c.curve_to(-90+q,-126,-104+q,-100,-108+q*1.2,-76); c.stroke()
    c.restore()
    for k in(-1,1):   # long front locks
        poly(c,[(k*112,-690),(k*142,-620),(k*(128)+sw,-520),(k*146+sw,-430),(k*112+sw,-392),(k*88+sw,-470),(k*98,-570),(k*96,-640)]); fs(c,H,6)
        c.move_to(k*118,-650); c.curve_to(k*126,-590,k*104+sw,-530,k*118+sw,-440); c.set_source_rgb(*H2); c.set_line_width(7); c.stroke()
    for k,h,pr in((-1,L,propL),(1,R,propR)):
        if h is None: continue
        sh=(k*112,-508); e,h=ik(sh,h,132,132,-k)
        if pr and not getattr(pr,'over',False): c.save(); c.translate(*h); pr(c); c.restore()
        limb(c,[sh,e,h],50,sk); limb(c,[sh,e,(e[0]+(h[0]-e[0])*.6,e[1]+(h[1]-e[1])*.6)],60,CA)
        hand(c,h[0],h[1],sk,k*.2,point==k,26)
        if pr and getattr(pr,'over',False): c.save(); c.translate(*h); pr(c); c.restore()
    c.restore()

def stella(c,x,y,s=1.,t=0,look=(-.8,-.2),tilt=0,mouth_=0,tongue=0,brows=0,blink=None,wide=1.,ear=0,wag=0,flour=0,sugar=0,paw=None,flip=1,body=True,sq=1.,hy=0,lid=0,shake=0):
    """ears/mask/paws follow the photo: fawn coat, grey-black muzzle, one ear up, one sideways, white paws"""
    if blink is None: blink=1. if (t+.7)%4.1<.1 else 0
    F=mix(hx('#d3a467'),FLOUR,flour*.75); FL=mix(hx('#ecd3a6'),FLOUR,flour*.7); FD=mix(hx('#a87b46'),FLOUR,flour*.6)
    MK=mix(hx('#4b413d'),FLOUR,flour*.62); MG=mix(hx('#83776f'),FLOUR,flour*.6); W=hx('#fdf8ee')
    c.save(); c.translate(x+shake*9*math.sin(t*50),y); c.scale(s*flip/math.sqrt(sq),s*sq)
    if body:
        w=math.sin(t*13)*.28*wag; c.save(); c.translate(-92,-50); c.rotate(w)
        poly(c,[(20,-34),(-50,-22),(-116,22),(-164,60),(-150,76),(-96,66),(-30,36),(26,18)]); fs(c,F)
        c.save(); poly(c,[(20,-34),(-50,-22),(-116,22),(-164,60),(-150,76),(-96,66),(-30,36),(26,18)]); c.clip(); ell(c,-160,70,44,34,MK,0); c.restore()
        poly(c,[(20,-34),(-50,-22),(-116,22),(-164,60),(-150,76),(-96,66),(-30,36),(26,18)]); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.restore()
        for k in(-1,1): ell(c,k*92,-58,56,66,F,6); ell(c,k*108,-10,42,21,W,6)
        bd=[(-70,-330),(0,-346),(70,-330),(110,-220),(112,-110),(74,-36),(0,-26),(-74,-36),(-112,-110),(-110,-220)]
        poly(c,bd); fs(c,F,7); c.save(); poly(c,bd); c.clip(); ell(c,110,-150,44,170,FD,0,a=.55); ell(c,0,-206,64,120,FL,0)
        if flour: powder(c,flour,(-100,-330,100,-40),4)
        c.restore()
        c.set_source_rgb(*FD); c.set_line_width(5)
        for a,b in((-34,-190),(0,-170),(34,-190),(-18,-225),(18,-225)): c.move_to(a-9,b-9); c.line_to(a,b+7); c.line_to(a+9,b-9); c.stroke()
        for k in(-1,1):
            if paw and k==paw[2]: continue
            limb(c,[(k*48,-180),(k*50,-26)],46,F); ell(c,k*52,-14,38,23,W,6)
            c.set_source_rgb(*INK); c.set_line_width(4)
            for q in(-11,11): c.move_to(k*52+q,-20); c.line_to(k*52+q,-4); c.stroke()
    c.save(); c.translate(0,-330+hy); c.rotate(tilt); c.translate(0,-86)
    # ears: left upright, right sideways
    c.save(); c.translate(-76,-70); c.rotate(-.12-ear*.5); c.move_to(-38,34); c.curve_to(-52,-40,-38,-100,-22,-122); c.curve_to(14,-90,40,-40,44,10); c.close_path(); fs(c,MK,7)
    c.move_to(-18,18); c.curve_to(-28,-30,-20,-66,-14,-82); c.curve_to(6,-56,18,-24,20,4); c.close_path(); c.set_source_rgb(*mix(hx('#b98a78'),FLOUR,flour*.5)); c.fill(); c.restore()
    c.save(); c.translate(82,-56); c.rotate(1.0+ear*.5); c.move_to(-44,20); c.curve_to(-38,-44,-14,-100,18,-128); c.curve_to(42,-84,48,-30,34,32); c.close_path(); fs(c,MK,7)
    c.move_to(-20,8); c.curve_to(-16,-36,0,-70,14,-88); c.curve_to(26,-56,28,-22,20,14); c.close_path(); c.set_source_rgb(*mix(hx('#b98a78'),FLOUR,flour*.5)); c.fill(); c.restore()
    hd=[(0,-112),(72,-98),(116,-36),(112,30),(74,78),(0,96),(-74,78),(-112,30),(-116,-36),(-72,-98)]
    poly(c,hd); fs(c,F,7); c.save(); poly(c,hd); c.clip()
    ell(c,0,-96,72,64,MG,0); ell(c,0,10,86,92,MG,0); ell(c,0,40,70,72,MK,0); ell(c,-50,-14,44,40,MK,0,.3); ell(c,50,-14,44,40,MK,0,-.3)
    for k in(-1,1): ell(c,k*100,46,30,44,FL,0)
    if flour: powder(c,flour,(-100,-100,100,80),8)
    c.restore()
    for k in(-1,1):
        eye(c,k*46,-22,25,27,look,blink,wide,iris=hx('#a8662a'),lid=lid,lidc=MK)
        ell(c,k*44,-68-brows*10,17,9,FL,0,k*(.25+brows*.25))
    # muzzle
    if mouth_>.05:
        h=mouth_*52; c.move_to(-46,62); c.curve_to(-44,72+h,44,72+h,46,62); c.close_path(); fs(c,(.4,.1,.1),6)
    if tongue: ell(c,4,86+mouth_*30,19,32*tongue,(.94,.5,.52),5)
    mz=[(0,-4),(44,8),(68,42),(50,72),(0,78),(-50,72),(-68,42),(-44,8)]
    poly(c,mz); fs(c,mix(MK,MG,.35),6)
    c.save(); poly(c,mz); c.clip(); ell(c,0,82,60,20,mix(MG,W,.4),0)
    if sugar: ell(c,0,60,58,24,W,0,a=.95*sugar)
    c.restore()
    c.move_to(0,34); c.line_to(0,56); c.curve_to(-12,70,-32,68,-40,58); c.move_to(0,56); c.curve_to(12,70,32,68,40,58); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    ell(c,0,18,25,18,(.09,.07,.07),5); ell(c,-7,11,8,5,(1,1,1),0,a=.75)
    if sugar:
        r=random.Random(3)
        for i in range(40): c.rectangle(r.uniform(-62,62),r.uniform(30,82),6,6); c.set_source_rgb(1,1,1); c.fill()
    c.restore()
    if paw:
        k=paw[2]; limb(c,[(k*54,-190),(k*110,-210),(paw[0],paw[1])],44,F); ell(c,paw[0],paw[1],36,29,W,6)
    c.restore()

def text(c,s,x,y,size,col=(1,1,1),ink=INK,ow=14,font='Fredoka Light',align=.5,a=1):
    c.select_font_face(font); c.set_font_size(size); w=c.text_extents(s)[4]; c.move_to(x-w*align,y); c.text_path(s)
    c.set_line_join(1)
    if ow: c.set_source_rgba(*ink,a); c.set_line_width(ow); c.stroke_preserve()
    c.set_source_rgba(*col,a); c.fill(); return w
