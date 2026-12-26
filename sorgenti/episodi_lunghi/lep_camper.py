# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
from sfondi import carta,confetti
AR=dict(L=(-130,-335),R=(110,-340)); AM=dict(L=(-130,-335),R=(130,-335)); SU=dict(L=(-150,-620),R=(150,-620)); T_=lambda *a:[('tick',x,.6) for x in a]
K4=dict(S=-10,M=310,T=640,D=1010); K3=dict(S=130,M=545,D=960)
SC=[
('a','cmp',K4,'TAR',[
 b('S',"Si parte! Camper, montagna e libertà!",S=dict(HAP,on='visiera',**SU),sole=1,va=1,fx=[('low',0,.4)],nz=1),
 b('M',"Seby, quanto è grande la cucina?",M=dict(brows=(.5,0)),va=1,sole=1),
 b('S',"Ci sei dentro.",S=dict(mood=.6,**AR),va=1,sole=1),
 b('M',"E il bagno?",M=dict(wide=1.3,mood=-.2),va=1,sole=1),
 b('T',"Ci sono seduto sopra io.",T=dict(mood=.8),va=1,sole=1),
 b('M',"Totò! Ma tu che ci fai qui?",M=SHK,va=1,sole=1),
 b('T',"Rosalia ha detto: vai a prendere un po' d'aria. Lontana.",T=dict(brows=(.4,-.1)),va=1,sole=1,nz=1),
 b('D',"Quattro anime in nove metri. Con un solo finestrino.",D=dict(lid=.35),va=1,sole=1),
]),
('ttl',None,{},'TAR',[]),
('b','cmp',K4,'SNK',[
 b('S',"Eccoci! Il bosco, il silenzio, il sole...",S=dict(HAP,on='visiera'),sole=1,nz=1),
 b('-',1.7,big=('CRA-BUM!',960,280,210),fx=[('low',0,1.),('thud',.1,.9),('whoosh',.6,.7)],shake=1,S=SHK,M=SHK,T=SHK,D=dict(wide=1.5),mus=None),
 b('S',"Il sole l'abbiamo visto. Adesso c'è anche la pioggia.",S=dict(mood=.1)),
 b('M',"E la spesa dov'è?",M=dict(brows=(.5,0))),
 b('S',"Sul tetto. Legata benissimo.",S=dict(HAP),mus='SNK'),
 b('-',1.7,big=('FIUUU... SPLAT!',960,280,150),fx=[('whoosh',0,.9),('pop',.9,.9),('thud',1.,.8)],look=dict(S=(.2,-.9),M=(.2,-.9),T=(-.2,-.9),D=(-.4,-.8)),mus=None),
 b('D',"C'era una mozzarella. Adesso è un lago.",D=dict(lid=.3)),
 b('T',"Ci penso io! Vado a cercare un negozio!",T=dict(HAP,R=(150,-560)),mus='TAR'),
 b('M',"In mezzo al bosco?",M=dict(wide=1.4)),
 b('T',"Ho un ottimo senso dell'orientamento. Il negozio è a nord. Cioè, di là. O di là.",T=dict(brows=(.5,0),L=(-170,-430)),nz=1),
]),
('c','cmp',K3,'TAR',[
 b('M',"Va bene, vediamo che cosa abbiamo. Pancarrè, una zucchina, prosciutto cotto.",M=dict(HAP),S=dict(on='visiera'),nz=1),
 b('S',"Siamo salvi?",S=dict(brows=(.5,-.3),mood=.1)),
 b('M',"Siamo a cena! Rotolini di pancarrè. Non serve nemmeno il forno.",M=dict(HAP,R=(150,-520)),fx=[('ding',.4,.6)],nz=1),
 b('M',"Due fette lunghe di pancarrè, stese col mattarello. Zucchina a striscioline.",nc=1,M=OK,chip=[('2 fette','pancarrè lungo',.2),('1','zucchina',2.9)],nz=1),
 b('S',"Il mattarello non c'è. Uso la bottiglia. Permesso. Scusa. Ahi!",S=dict(HAP,L=(-160,-560)),nochip=1,fx=[('thud',2.6,.7)],nz=1),
 b('M',"Seby, il gomito!",M=dict(SHK),nochip=1),
 b('S',"È la cucina che è entrata nel mio gomito.",S=dict(brows=(.4,-.2),mood=.2),nochip=1),
 b('M',"Formaggio spalmabile, quattro fette di cotto, si arrotola e un'ora in frigo.",nc=1,it=dict(r=P('rotol',330,1238)),chip=[('50 g','spalmabile',.1),('4 fette','di cotto',1.2),('1 ora','in frigo',2.9)],M=HAP,nz=1),
 b('S',"Il frigo è pieno.",S=dict(brows=(.4,0)),nochip=1),
 b('M',"Pieno di che cosa?",M=dict(lid=.25),nochip=1),
 b('S',"Birre e un cuscino. Qui dentro fa caldo, di notte.",S=dict(mood=.5,sweat=1),nochip=1),
 b('D',"Il cuscino è mio.",D=dict(lid=.35),nochip=1),
]),
('d','cmp',K3,'SNK',[
 b('-',1.6,ink=carta('Due ore dopo'),mus=None,fx=T_(.2,.7),S=dict(on='visiera')),
 b('M',"Seby, Totò non è ancora tornato.",M=dict(mood=-.4,brows=(.5,-.4)),it=dict(r=P('rotol',330,1238))),
 b('S',"Lo chiamo. Totò! Dove sei?",S=dict(on='phone',brows=(.4,0),mood=0),fx=[('ring',0,.4)]),
 b('T',"Sono in un posto bellissimo! C'è un orso!",S=dict(wide=1.3),look=dict(S=(.4,-.3),M=(-.8,0)),nz=1),
 b('*',"Un orso?!",who='SM',S=SHK,M=SHK,shake=1,mus=None,fx=[('low',0,.8)]),
 b('T',"Sì! È gentilissimo. Sta fermo e tiene un cartello.",S=dict(brows=(.5,-.2)),mus='SNK',nz=1),
 b('M',"E che cosa c'è scritto?",M=dict(brows=(.5,-.1),wide=1.1)),
 b('T',"Parco giochi. Ingresso libero.",S=FLAT,M=FLAT),
 b('S',"Totò, è un orso di legno.",S=dict(lid=.35)),
 b('T',"Ah. Ecco perché non mi rispondeva.",look=dict(S=(.6,0),M=(-.6,0))),
 b('D',"Vado io. Ho il naso.",D=dict(brows=.7)),
 b('-',1.6,D=dict(dy=700),fx=[('bark',.1,.8),('whoosh',.5,.6)],look=dict(S=(.9,0),M=(.9,0)),S=dict(on='visiera')),
 b('-',1.5,ink=carta('Sette minuti dopo'),mus=None,fx=T_(.2,.7)),
]),
('e','cmp',K4,'TAR',[
 b('T',"Sono tornato! Stella mi ha trovato!",T=dict(HAP,sweat=1,**SU),S=dict(on='visiera',mood=.9),M=dict(HAP),it=dict(r=P('rotol',300,1238)),fx=[('bark',.2,.6)],nz=1),
 b('D',"Era dietro il camper. Dall'inizio.",D=dict(lid=.35)),
 b('T',"Però il negozio l'ho trovato!",T=dict(HAP,**AR)),
 b('M',"E che cosa hai comprato?",M=dict(wide=1.3)),
 b('T',"Un ombrello. Bucato. Era in offerta.",T=dict(mood=.5,sweat=0)),
 b('M',"Venite, che è pronto. Stretti stretti!",M=dict(HAP,**SU),mus='VAL'),
 b('-',1.7,S=dict(chew=1),T=dict(chew=1),M=dict(AM,mood=.8),fx=[('munch',.2,.7),('munch',.6,.7),('munch',1.,.7)],mus=None),
 b('S',"Miriam, sono la cosa più buona che ho mangiato in nove metri.",S=dict(HAP,chew=0),T=dict(chew=0),mus='VAL',nz=1),
 b('M',"Sai che c'è? Piove, siamo stretti, e il bagno è sotto Totò. Ma si sta bene.",M=dict(mood=.8,brows=(.4,-.2)),nz=1),
 b('S',"È perché ci siamo tutti.",S=dict(mood=.8,brows=(.4,-.2))),
 b('D',"È perché il cuscino è mio.",D=dict(lid=.3)),
]),
('f','cmp',K4,'LUL',[
 b('-',1.7,S=dict(blink=1,on='notte'),M=dict(blink=1),T=dict(blink=1),D=dict(lid=.5),big=('RONF... RONF...',900,300,120),fx=[('low',.1,.3),('low',.9,.3)],nochip=1),
 b('S',"Miriam. Il freno a mano, l'hai messo tu?",S=dict(blink=None,wide=1.4,mood=-.1),mus=None),
 b('M',"No. Pensavo l'avessi messo tu.",M=dict(blink=None,wide=1.4,mood=-.1)),
 b('T',"Io ho sentito un clic. Però era la birra.",T=dict(blink=None,wide=1.3)),
 b('-',1.8,va=1,big=('CIGOLIIIO...',960,280,170),fx=[('whine',.1,.7),('low',.4,.8)],look=dict(S=(0,-.2),M=(0,-.2),T=(0,-.2),D=(0,-.2)),S=dict(wide=1.5),M=dict(wide=1.5),T=dict(wide=1.5),D=dict(wide=1.6)),
 b('*',"Aaah!",who='SMT',va=1,shake=1,S=dict(SHK,**SU),M=dict(SHK,**SU),T=dict(SHK,**SU),fx=[('whoosh',0,1.),('whoosh',.6,1.)]),
 b('D',"Finalmente un po' d'aria.",D=dict(brows=.6,tongue=1),va=1,mus='SNK'),
]),
('z',None,{},'TAR',[]),
]
OPT=dict(a=dict(noap=1),b=dict(noap=1),d=dict(noap=1),f=dict(noap=1))
META=dict(cols=('#4f8a5a','#5c9a68'),who='SMTD',ttl=[('LA GITA',165,200),('IN CAMPER',350,220)],rt='La cena in camper',ric=['Rotolini di pancarrè'],next='Al prossimo episodio!',tm='TAR')
END="I rotolini di pancarrè sono nel mio libro, Le ricette di Miriam. Ci stanno anche in un camper!"
V=dict(S=6,M=1,T=8)
