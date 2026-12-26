import sys; from series import *
src=open('audio.py').read(); src=src[src.index('N=int('):]
i=src.index("play(SNK,0,"); j=src.index("# sfx"); k=src.index("F(scratch(),A('s1'"); l=src.index("for n,s,D,T in TL:\n    for k,(a,b)")
from scipy.signal import butter,sosfilt,lfilter
bubble_=bubble
exec(src[:i]); exec(src[j:k])
def bubs(d): o=np.zeros(int(d*SR)); [o.__setitem__(slice(p,p+len(b)),o[p:p+len(b)]+b) for p in rng.integers(0,int((d-.12)*SR),int(d*14)) for b in [pop()*rng.uniform(.3,.9)]]; return o
def splash(): d=.7; t=tt(d); return bp(nz(d),500,6000)*np.exp(-t*6)*1.4
def squeak(): d=.34; t=tt(d); f=1500+900*np.sin(np.pi*t/d)**.7; ph=2*np.pi*np.cumsum(f)/SR; return (np.sin(ph)+.5*np.sin(2*ph)+.2*np.sin(3*ph))*np.minimum(1,t*60)*np.minimum(1,(d-t)*30)
def siren(d): t=tt(d); f=np.where((t*3).astype(int)%2==0,960,720); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,(d-t)*3)*np.minimum(1,t*8)
def hum(d): t=tt(d); return (lp(nz(d),900)*1.5+.25*np.sin(2*np.pi*110*t))*np.minimum(1,t*4)*np.minimum(1,(d-t)*4)
def sting(t): F(pluck(33,1.6,.9),t,1.2); F(pluck(27,1.6,.9),t+.32,1.3)
play(TAR,S('ttl'),E('ttl'),1.05); F(whoosh(),S('ttl')-.15,.8); F(thud(),S('ttl')+.15,.8); F(thud(),S('ttl')+.35,.8); F(bark(),S('ttl')+1.1,.5); F(bark(1.08),S('ttl')+1.4,.5)
play(TAR,S('z'),TOTAL,1.05); F(whoosh(),S('z')-.12,.8); F(pop(),S('z')+.1,.5); F(pop(),S('z')+.3,.5); F(harp(),S('z')+.3,.4); F(pop(),A('z','hold'),.5); F(bark(),A('z','hold',.9),.5); F(bark(1.08),A('z','hold',1.2),.5)
def chips_(L): [F(pop(),A('k',q,d),.4) for q,d in L]
if EPN=='salmone':
    play(TAR,0,A('o','a2',-.15),.7); F(boing(),A('o','a2',-.18),.5,-.4); F(whoosh(.3),A('o','a2',-.35),.5,.4); F(pop(),A('o','a3',-.1),.4)
    play(SNK,S('k'),A('k','b4',-.15),.85); chips_([('b1',.2),('b2',.6),('b2',1.7),('b3',1.0)])
    for q,d in(('b1',.9),('b2',.2),('b2',1.7),('b3',.2),('b3',1.6)): F(whoosh(.2),A('k',q,d),.35,-.5); [F(munch(),A('k',q,d+.45+i*.18),.4,-.5) for i in range(3)]
    for i in range(8): F(tick(),A('k','b1',.6+i*.17),.5)
    F(scratch(),A('k','b4',-.4),.7); sting(S('sc')+.1); F(pop(),S('sc')+.75,.5)
    play(SNK,A('inv','det'),A('inv','c2'),.95); F(pop(),A('inv','det',.1),.5,.4); F(pop(),A('inv','det',.5),.5); F(whoosh(.4),A('inv','det',1.5),.7); F(ding(),A('inv','det',2.2),.5); F(thud(),A('inv','det',2.2),.7); F(thud(),A('inv','c3',-.02),.6); F(pop(),A('inv','c4',1.1),.5); play(TAR,A('inv','c4',1.2),E('inv'),.8)
    play(TAR,S('fin'),A('fin','d4',-.1),.9); F(sizzle(1.5),A('fin','bake'),.12); F(ding(),A('fin','d2',-.2),.45); F(harp(),A('fin','d2',-.15),.35); F(scratch(),A('fin','arr'),.5); F(siren(2.4),A('fin','arr',.25),.13); F(pop(),A('fin','arr',.2),.5); play(SNK,A('fin','arr',.3),E('fin'),.7)
elif EPN=='patatine':
    play(TAR,0,A('o','a2'),.7); F(hum(A('o','a2',.4)-A('o','a1',1.4)),A('o','a1',1.4),.5,-.2); F(scratch(),A('o','a2',-.1),.6); F(harp(),A('o','shine',.05),.45); F(ding(2093),A('o','shine',.35),.4); F(pop(),A('o','shine',.5),.5); play(TAR,A('o','a3'),E('o'),.7)
    play(TAR,S('k'),A('k','dive',.1),.8); chips_([('b1',.2),('b1',1.8),('b4',1.),('b4',2.8)]); [F(pop(),A('k','b1',.75+i*.25),.25,-.3) for i in range(6)]
    F(squeak()[:int(.12*SR)],A('k','b2',-.1),.2); F(sw(300,90,.35)*.6,A('k','dive',.1),.4,-.3); F(splash(),A('k','dive',.4),.8,-.3); F(bubs(1.5),A('k','dive',.6),.7,-.2); F(splash(),A('k','b3',-.35),.7,-.3); play(TAR,A('k','b4'),E('k'),.85); F(whoosh(),A('k','b4',-.2),.5,.4); [F(pop(),A('k','b4',2.1+i*.14),.25,.3) for i in range(8)]; F(thud(),A('k','b4',3.2),.4); F(hum(E('k')-A('k','b4',3.6)),A('k','b4',3.6),.25)
    F(hum(A('w','st',1.9)-S('w')),S('w'),.22); [F(tick(),S('w')+i*.5,.6) for i in range(int((A('w','st',1.9)-S('w'))/.5))]; F(whine(.6),A('w','st',.15),.3,.4); F(pop(),A('w','st',.2),.4); F(ding(),A('w','st',1.9),.7); F(ding(2093),A('w','st',2.05),.4)
    play(TAR,S('e'),A('e','d3',-.2),.85); [F(tick(),A('e','d1',1.4+i*.12),.3) for i in range(12)]; [F(munch(),A('e','d2',1.65+i*.13),.9,-.3) for i in range(int((A('e','munch',2.0)-A('e','d2',1.65))/.13))]; F(scratch(),A('e','d3',-.2),.6); F(boing(),A('e','d4',.9),.25)
    play(LUL,S('beg'),E('beg'),1.1,'soft'); F(thud(),S('beg')+.2,.6); F(whine(.8),S('beg')+.6,.3,.4); F(whine(1.),S('beg')+1.7,.3,.4)
    F(whoosh(),A('g','d6',.8),.4); [F(munch(),A('g','give',.3+i*.2),.7,.3) for i in range(5)]; F(pop(),A('g','give',1.),.5); play(SNK,A('g','give',.9),E('g'),.7); F(bark(),A('g','give',-.1),.4,.4)
else:
    play(SAD,0,A('o','a2'),.9); F(whoosh(.3),A('o','a1',2.6),.4); F(boing(),A('o','a2',-.1),.35); [F(snore(),t_,.22,.5) for t_ in(1.0,3.2,5.4)]; F(whoosh(.3),A('o','st',.05),.5); F(pop(),A('o','st',.3),.5); F(pluck(33,1.4,.9),A('o','st',.4),1.); play(TAR,A('o','a4',.9),E('o'),.8)
    play(TAR,S('k'),A('k','drink',.45),.85); chips_([('b1',.2),('b2',.2),('b2',1.2),('b4',1.4)]); [F(munch(),A('k','b1',.4+i*.15),.5) for i in range(12)]; F(sw(300,500,.4)*np.sin(np.pi*tt(.4)/.4),A('k','b3',1.0),.3,-.4); F(pop(),A('k','drink',.45),.5,-.4)
    d=.9; F(np.sign(np.sin(2*np.pi*150*tt(d)))*.4*np.sin(np.pi*tt(d)/d),A('k','drink',.55),.35,-.4); T2=dict(TAR); play(TAR,A('k','b4'),A('k','b5'),.8); T2['bpm']=132*3*1.55; play(T2,A('k','b5'),A('k','roll',.5),1.)
    [F(pop(),A('k','b5',.1+i*.3),.35,-.4) for i in range(9)]; [F(thud(),A('k','b5',1.2+i*.4),.35,.4-i*.2) for i in range(4)]; F(boing(),A('k','roll',.45),.45); F(tick(),A('k','roll',.5),.5)
    F(scratch(),A('t','c1',-.1),.4); F(whoosh(),A('t','c1',2.4),.4); [F(munch(),A('t','c1',3.1+i*.17),.6,.4) for i in range(5)]; [F(squeak(),A('t','sq',.2+i*.75),.55,-.2) for i in range(2)]; F(squeak(),A('t','c3',1.0),.4,-.2); play(TAR,A('t','c1',.2),A('t','sq',.1),.6)
    sting(S('sc')+.1); F(pop(),S('sc')+.7,.5); F(bark(1.1),S('sc')+.75,.9); F(bark(1.2),S('sc')+1.05,.9); F(bark(1.15),S('sc')+1.5,.9)
    play(TAR,S('f'),E('f'),.85); F(munch(),S('f')+.1,.6); F(harp(),A('f','ok',.3),.4); F(squeak(),A('f','ok',1.3),.3,.3); F(pop(),A('f','ok',.4),.5)
exec(src[l:].replace("'mix.wav'","f'mix_{EPN}.wav'"))
