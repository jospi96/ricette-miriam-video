# -*- coding: utf-8 -*-
import math
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
from sfondi import flash,fumo
K4=dict(S=30,M=330,B=690,D=1080); K3=dict(S=130,M=545,D=960)
SC=[
('a','kitn',dict(S=60,M=360,B=720,D=1100),'LUL',[
 b('S',"Ecco. Questa è la mia calza.",S=dict(HAP,R=(150,-560)),it=dict(k=P('bigsock',560,1010,bk=1))),
 b('M',"Seby, quello è un sacco a pelo.",M=FLAT),
 b('S',"Sono stato bravo.",S=dict(mood=1,R=(110,-340),brows=(.3,0))),
 b('-',1.3,big=('TONF!',1330,300,200),shake=1,mus=None,fx=[('thud',0,1.),('low',0,.8),('bark',.6,.7)],S=SHK,M=SHK,D=dict(wide=1.5),look=dict(S=(.9,-.2),M=(.9,-.2),D=(-.8,-.2))),
 b('B',"Buonasera. Chi di voi è Sebastiano?",B=dict(dx=0,soot_=1),it=dict(q=P('scopa',890,1210,bk=1)),mus='SNK',nz=1),
 b('S',"Io!",S=dict(HAP,R=(150,-620))),
 b('B',"Carbone.",B=dict(mood=-.5,lid=.3),it=dict(c=P('carbone',540,1238)),fx=[('thud',.4,.9)]),
 b('S',"Ma come, carbone?!",S=dict(SHK,R=(110,-340))),
 b('B',"Ho la lista. Undici polpette, in una sera sola.",B=dict(lid=.2,brows=(.4,0)),it=dict(l=P('lista',800,1238))),
 b('M',"Le ho contate anch'io.",M=dict(lid=.3,mood=.2)),
 b('D',"Finalmente un documento ufficiale.",D=dict(wide=1,brows=.6),S=SADD),
]),
('b','kitn',dict(S=60,M=360,B=720,D=1060),'SNK',[
 b('B',"Giù dalla scopa, bestiaccia! È un modello d'epoca!",B=dict(ANG,L=(-160,-520),R=(170,-560),lid=0),D=dict(dx=-60,mouth_=.4),it=dict(q=P('scopa',880,1240)),fx=[('bark',.2,.5),('bark',1.1,.5)]),
 b('M',"Stella, lascia!",M=dict(ANG,R=(170,-560))),
 b('B',"Ci penso io. Scopa, scopetta, torna perfetta!",B=dict(mood=.3,brows=(.6,0),L=(-160,-620),R=(160,-620)),it=dict(q=P('scopa',880,1240,lv=1)),fx=[('harp',1.2,.6)],nz=1),
 b('-',2.0,ink=flash(),roll=lambda q:3.14159*(q/2.0)**2*3,mus=None,shake=1,S=SHK,M=SHK,B=SHK,D=dict(wide=1.6,mouth_=0),fx=[('low',0,1.),('whoosh',.1,.9),('whoosh',.7,.9),('whoosh',1.3,.9)],it=dict(q=P('scopa',880,1240,lv=2.4))),
 b('S',"Miriam? Perché siamo sul soffitto?",roll=lambda q:3.14159,S=dict(wide=1.3,mood=-.2),nz=1),
]),
('ttl',None,{},'TAR',[]),
('c','calze',K4,'VAL',[
 b('M',"Dove siamo?",M=dict(wide=1.3,brows=(.6,-.1),mood=0),nz=1),
 b('B',"A casa mia. Il Paese delle Calze Vuote. Bel lavoro, cane.",B=dict(lid=.35,mood=-.4),nz=1),
 b('D',"Ho fatto anche di peggio.",D=dict(lid=.3)),
 b('S',"E come si torna?",S=dict(mood=-.2,brows=(.4,-.2))),
 b('B',"La scopa va a dolci. Tre ricette, e devono piacermi.",it=dict(q=P('scopa',905,1240)),B=dict(lid=.1,R=(170,-520),mood=0),fx=[('ding',.3,.5)]),
 b('B',"Altrimenti restate qui, a rammendare calze.",B=dict(R=(130,-335),mood=.7,brows=(0,.4))),
 b('S',"Quante calze?",S=dict(wide=1.1)),
 b('-',2.0,z=(540,985,1.24),it=dict(m=P('mare',540,1230,bk=1),n=P('mare',540,1330,s=.9)),mus=None,fx=[('low',0,1.),('tick',1.2,.5)],S=SHK,M=SHK,D=dict(wide=1.5)),
 b('S',"Miriam, accendi il forno.",it=dict(m=None,n=None),S=dict(wide=1.2,mood=-.4),M=dict(wide=1),D=dict(wide=1),mus='TAR'),
]),
('d','calze',K4,'TAR',[
 b('M',"Prima prova: un dolce che sa di casa. Biscotti alla margarina!",M=HAP,it=dict(b=P('bowl_',340,1240,lvl=.7),q=P('scopa',905,1240)),fx=[('ding',0,.5)]),
 b('M',"Un chilo di farina, mezzo chilo di margarina morbida, zucchero a velo e due uova.",M=OK,chip=[('1 kg','farina',.2),('500 g','margarina morbida',1.4),('250 g','zucchero a velo',2.9),('2','uova',4.0)]),
 b('M',"Un'ora di riposo, poi si stendono. Quindici minuti a centottanta gradi.",nc=1,it=dict(b=None,c=P('cookies',340,1238)),chip=[('1 ora','di riposo',.2),('180°','per 15 minuti',2.4)]),
 b('S',"Io faccio le formine! Questa è la Befana.",nochip=1,S=HAP,it=dict(c=P('befcook',400,1238))),
 b('B',"Quel naso è mio?",nochip=1,B=dict(wide=1.3,mood=-.5,brows=(0,.4),lid=0),mus=None),
 b('S',"Ho finito la pasta, per farlo tutto.",nochip=1,S=dict(mood=.2,brows=(.4,-.3))),
 b('-',1.8,nochip=1,B=dict(chew=1,wide=1,R=(50,-560)),fx=[('munch',.1,.7),('munch',.45,.7),('munch',.8,.7),('tick',1.4,.5)],look=dict(S=(.8,0),M=(.8,0),D=(-.8,0)),z=(690,965,1.9)),
 b('B',"Uno.",nochip=1,B=dict(chew=0,mood=.1,R=(130,-335),lid=.2),it=dict(q=P('scopa',905,1240,lv=1)),fx=[('harp',.2,.6)],mus='VAL'),
]),
('e','calze',K4,'TAR',[
 b('B',"Seconda prova. Lo voglio nero come il carbone.",B=dict(mood=-.2,brows=(0,.3)),it=dict(q=P('scopa',905,1240,lv=1))),
 b('M',"Salame turco! Biscotti senza glutine tritati, cacao, burro, zucchero e una tazzina di caffè.",M=HAP,it=dict(q=P('scopa',905,1240,lv=1),b=P('salami',340,1238)),chip=[('200 g','biscotti s. glutine',.9),('50 g','cacao amaro',2.6),('50 g','burro e zucchero',3.4),('1','tazzina di caffè',4.6)]),
 b('M',"Due ore in congelatore, e si taglia a fette.",M=OK,nc=1,chip=[('2 ore','in congelatore',.2)],it=dict(b=P('salami',340,1238,n=4))),
 b('S',"Nel fiume di latte ci sta benissimo!",nochip=1,S=dict(HAP,R=(170,-560))),
 b('-',1.5,nochip=1,S=dict(dy=420,L=(-150,-620),R=(150,-620)),big=('SPLASH!',480,300,190),fx=[('whoosh',0,.8),('low',.2,.8),('pop',.4,.8)],shake=1,M=SHK,mus=None),
 b('S',"Buono, il latte.",nochip=1,S=dict(dy=0,on='milk',L=(-130,-335),R=(110,-340),mood=.8,wide=1),M=OK),
 b('D',"Io ci bevo.",D=dict(lid=.4),nochip=1),
 b('B',"Buono. Ma io ho chiesto nero. Questo è marrone.",B=dict(chew=0,mood=-.3,lid=.3),mus='SNK',nochip=1),
 b('M',"È cioccolato!",M=dict(ANG,wide=1.2),nochip=1),
 b('B',"Uno e mezzo.",B=dict(lid=.35),it=dict(q=P('scopa',905,1240,lv=1.5)),fx=[('harp',.2,.4)],nochip=1),
]),
('f','calze',K4,'LUL',[
 b('B',"Porto carbone da mille anni. A me, nessuno ne ha mai portato uno.",B=dict(SADD,L=(-50,-420),R=(50,-420)),it=dict(q=P('scopa',905,1240,lv=1.5)),z=(690,970,1.8)),
 b('M',"Vuole... del carbone?",M=dict(brows=(.5,-.2),mood=0)),
 b('-',1.7,look=dict(M=(-.9,0),B=(-.9,0),D=(-.9,0),S=(0,0)),mus=None,fx=[('tick',.3,.6),('tick',.8,.6),('tick',1.3,.6)]),
 b('S',"Perché guardate me?",S=dict(sweat=1,wide=1.2,mood=-.2)),
 b('M',"Amore, fai un toast.",M=dict(mood=.9,brows=(.3,0)),mus='SNK'),
 b('S',"Solo un toast?",S=dict(sweat=0,wide=1)),
 b('M',"Come lo fai tu.",M=dict(lid=.35)),
 b('-',2.6,ink=fumo,big=('BIP! BIP! BIP!',960,260,150),mus=None,shake=1,fx=[('ring',.2,.5),('ring',.9,.5),('ring',1.6,.5),('bark',1.2,.6)],M=SHK,B=dict(wide=1.3,L=(-130,-335),R=(130,-335)),D=dict(wide=1.4)),
 b('S',"Ecco. Ben cotto.",S=dict(mood=.7,soot=1),it=dict(q=P('scopa',905,1240,lv=1.5),o=P('toast',450,1238)),M=dict(OK),nz=1),
 b('B',"È... carbone vero.",B=dict(SADD,tear=1,wide=1.2,lid=0,L=(-50,-440),R=(50,-440)),mus='LUL',z=(690,965,2.0)),
 b('S',"È la mia specialità.",S=dict(mood=1,brows=(.4,0))),
 b('D',"Dieci anni di pratica.",D=dict(lid=.35,wide=1)),
 b('B',"Tre! Si torna a casa!",B=dict(HAP,tear=0,L=(-150,-620),R=(150,-620)),it=dict(q=P('scopa',905,1240,lv=3)),fx=[('harp',0,.8),('ding',.4,.6)],mus='TAR',nz=1),
 b('-',1.8,ink=flash(),roll=lambda q:3.14159*2*(q/1.8)**2,mus=None,shake=1,fx=[('low',0,1.),('whoosh',.1,.9),('whoosh',.8,.9)]),
]),
('g','kit',dict(S=130,M=545,D=960),'TAR',[
 b('S',"Dolci! Tutti dolci! Lo sapevo che...",S=dict(HAP,R=(150,-560)),it=dict(k=P('bigsock',330,1010,bk=1)),fx=[('ding',.1,.5)],nz=1),
 b('-',1.4,it=dict(k=None,z=P('calzini',330,1238)),big=('PLOF!',620,330,170),S=dict(SHK,R=(110,-340)),fx=[('thud',.1,.8),('scratch',.5,.5)],mus=None,look=dict(S=(.4,.8),M=(-.5,.6))),
 b('B',"Da rammendare entro Pasqua!",S=dict(look2=0),look=dict(S=(.2,-.9),M=(0,-.9),D=(0,-.9)),mus='SNK'),
 b('M',"E Stella che cosa ha avuto?",M=dict(brows=(.5,0)),S=SADD),
 b('-',1.5,it=dict(s=P('scopa',1150,1240,bow=1,h=.9)),D=dict(tongue=1,mouth_=.3,wide=1.2),fx=[('harp',.1,.7),('bark',.7,.6)],z=(1010,985,1.6),mus='VAL'),
 b('D',"Vale più di undici polpette.",D=dict(brows=.6)),
 b('S',"Miriam, mi insegni a cucire?",S=dict(mood=-.1,brows=(.4,-.3))),
 b('M',"Prima impara a fare il toast. Buona Befana a tutti!",M=HAP,look=dict(M=(0,0)),z=(545,975,1.6)),
]),
('z',None,{},'TAR',[]),
]
for n,_,_,_,L in SC:
    for x in L:
        for v in x.values():
            if isinstance(v,dict): v.pop('look2',0)
SC[0][4][0]['B']=dict(dx=900)
OPT=dict(b=dict(st=dict(B=dict(soot_=1))),c=dict(st=dict(B=dict(soot_=1))))
META=dict(cols=('#4b2f86','#57389a'),who='SMBD',ttl=[('IL PAESE DELLE',170,170),('CALZE VUOTE',360,230)],rt='Le ricette della Befana',ric=['Biscotti alla margarina','Salame turco senza glutine'],next='Prossimo episodio: 17 gennaio',tm='VAL')
END="I biscotti alla margarina e il salame turco sono nel mio libro, Le ricette di Miriam. Alla prossima!"
V=dict(S=6,M=1,B=4)
