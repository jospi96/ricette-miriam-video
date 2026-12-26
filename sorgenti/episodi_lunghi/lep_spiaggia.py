# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
from sfondi import carta,confetti
AR=dict(L=(-130,-335),R=(110,-340)); AM=dict(L=(-130,-335),R=(130,-335)); SU=dict(L=(-150,-620),R=(150,-620)); T_=lambda *a:[('tick',x,.6) for x in a]
K3=dict(S=130,M=545,D=960); K4=dict(S=-10,M=300,C=630,D=1010)
SC=[
('a','spi',K3,'SNK',[
 b('S',"Finalmente! Mare, sole, e niente cucina!",S=dict(HAP,on='shades',**SU),fx=[('whoosh',0,.5)],nz=1),
 b('M',"Seby, aiutami con la borsa. Pesa un po'.",M=dict(HAP,on='straw')),
 b('S',"Che c'è dentro, gli asciugamani?",S=dict(AR,brows=(.5,0))),
 b('-',1.6,it=dict(f=P('fryer_',760,1240)),big=('TUMP!',900,280,190),fx=[('thud',.1,1.)],shake=1,S=SHK,D=dict(wide=1.4),mus=None),
 b('S',"Hai portato la friggitrice al mare?!",S=dict(SHK)),
 b('M',"Quella piccola.",M=dict(lid=.2,mood=.6)),
 b('S',"E la corrente?",S=dict(brows=(.5,0),wide=1.1)),
 b('M',"Il bagnino ha una presa. E ha fame.",M=dict(HAP)),
 b('D',"Bagnino. Bella parola. Prendo servizio.",D=dict(brows=.7,on='straw'),mus='SNK'),
]),
('ttl',None,{},'TAR',[]),
('b','spi',K3,'TAR',[
 b('M',"Il piatto vero, però, è freddo. Insalata di riso venere!",M=dict(HAP,on='straw'),S=dict(on='shades'),D=dict(on='straw'),it=dict(r=P('riso',545,1238)),fx=[('ding',.2,.5)],nz=1),
 b('S',"È nero! Si è bruciato?",S=dict(wide=1.2,brows=(.5,-.2))),
 b('M',"È fatto così, Seby. Mezzo chilo di riso venere, bollito a casa per trenta minuti.",nc=1,M=OK,chip=[('500 g','riso venere',1.2),('25-30 min','di cottura',3.4)],nz=1),
 b('M',"Poi zucchine, carote e melanzane a cubetti. Tonno, pomodorini e uova sode.",nc=1,chip=[('5 e 5','zucchine e carote',.4),('3','melanzane',1.6),('3 scatole','di tonno',2.7),('4','uova sode',4.0)],nz=1),
 b('M',"E duecento grammi di grana. Tutto nella borsa frigo, sempre!",nc=1,it=dict(b=P('borsaf',850,1238)),chip=[('200 g','di grana',.4),('sempre','in borsa frigo',2.0)],nz=1),
 b('S',"E la friggitrice, a che cosa serve?",S=dict(brows=(.4,0)),nochip=1),
 b('M',"A te. Se no mi chiedi le patatine ogni cinque minuti.",M=dict(lid=.25),nochip=1),
 b('S',"Ogni quattro.",S=dict(mood=.7),nochip=1),
 b('-',1.8,nochip=1,big=('FFFFUUU!',960,260,190),fx=[('whoosh',0,1.),('whoosh',.6,1.)],shake=1,S=SHK,M=SHK,mus=None),
 b('S',"La sabbia!",S=dict(SHK),nochip=1),
 b('M',"Il coperchio, Seby! Il coperchio!",M=dict(SHK,**SU),nochip=1),
 b('S',"L'ho messo!",S=dict(HAP),nochip=1,mus='SNK'),
 b('M',"In testa!",M=dict(ANG,**AM),S=dict(on='colander'),nochip=1),
]),
('c','spi',K4,'SNK',[
 b('C',"Miriam! Anche voi qui? Che coincidenza!",C=dict(HAP,on='shades',R=(60,-560)),M=dict(on='straw'),S=dict(on='shades'),D=dict(on='straw'),nz=1),
 b('M',"Concetta, siamo a duecento chilometri da casa.",M=dict(wide=1.3,mood=0)),
 b('C',"Ho seguito il profumo.",C=dict(lid=.2,mood=.7)),
 b('-',1.7,it=dict(q=P('fila',560,1238,s=.9)),look=dict(S=(.7,.6),M=(.7,.6),C=(.2,.7),D=(-.8,.3)),fx=[('pop',.1,.4),('pop',.4,.4),('pop',.7,.4),('pop',1.,.4)],S=dict(wide=1.3),M=dict(wide=1.3),mus=None),
 b('S',"Miriam, c'è la fila. Fino alla boa.",S=dict(SHK),mus='TAR'),
 b('M',"Ma questo è il nostro pranzo!",M=SHK),
 b('C',"Ho preso il numero. Quarantasette.",C=dict(lid=.25)),
 b('S',"Signori, uno alla volta! Il primo piatto è gratis!",S=dict(HAP,**SU),nz=1),
 b('M',"E il secondo?",M=dict(lid=.35)),
 b('S',"Anche.",S=dict(AR,mood=.6)),
 b('D',"Un uomo d'affari nato.",D=dict(lid=.35)),
]),
('d','spi',K3,'SNK',[
 b('-',1.7,it=dict(g=P('granchio',760,1238)),D=dict(on='straw',brows=.7),S=dict(on='shades',R=(170,-430)),M=dict(on='straw'),fx=[('scratch',.2,.4),('scratch',.8,.4)],look=dict(D=(-.8,.5))),
 b('D',"Documenti, prego.",D=dict(brows=.8)),
 b('S',"Stella, è un granchio.",S=dict(brows=(.4,0))),
 b('D',"Cammina di lato. È sospetto.",D=dict(lid=.35)),
 b('S',"Ciao, piccolino. Vuoi una patatina?",S=dict(HAP,R=(190,-400)),mus='LUL'),
 b('-',1.4,big=('ZAC!',620,300,220),fx=[('scratch',0,.9),('pop',.1,.8)],S=dict(SHK,**SU),shake=1,mus=None),
 b('S',"Aaah! Il dito! Il dito!",S=dict(SHK,tear=1),mus='TAR'),
 b('M',"Ha preso anche lui il numero?",M=dict(lid=.25,mood=.5)),
 b('D',"Intervengo io. Bau.",D=dict(brows=.7,mouth_=.5),fx=[('bark',.6,.8)],it=dict(g=None)),
 b('S',"Mi ha salvato! Stella mi ha salvato!",S=dict(HAP,tear=0)),
 b('D',"Ho salvato le patatine. Tu eri lì vicino.",D=dict(lid=.3,mouth_=0)),
]),
('e','spi',K4,'LUL',[
 b('M',"È rimasta una sola porzione. Siamo in tre.",M=dict(on='straw',mood=.1),S=dict(on='shades'),C=dict(on='shades'),D=dict(on='straw'),it=dict(r=P('riso',480,1238)),nz=1),
 b('C',"Io sono il quarantasette.",C=dict(lid=.2)),
 b('S',"Mangiala tu, Miriam. Hai cucinato per tutta la spiaggia.",S=dict(mood=.5,brows=(.4,-.2)),nz=1),
 b('M',"Tu rinunci a un pranzo?",M=dict(wide=1.4,brows=(.6,-.2))),
 b('S',"Per te, sì.",S=dict(HAP,brows=(.4,-.2))),
 b('-',1.4,look=dict(S=(.6,0),M=(-.6,0),C=(-.9,0),D=(-.6,.3)),fx=T_(.3,.8),mus=None),
 b('M',"Seby. Hai della maionese sulla barba.",M=dict(lid=.35,wide=1)),
 b('S',"Ho assaggiato. Per sicurezza.",S=dict(SADD,sweat=1),mus='SNK'),
 b('M',"Quante volte?",M=dict(lid=.35)),
 b('S',"Quarantasei.",S=dict(mood=0)),
 b('C',"Ecco perché la fila non finiva mai!",C=dict(ANG)),
]),
('f','spi',K4,'VAL',[
 b('M',"Dai, quattro forchette. Dividiamo.",M=dict(HAP,on='straw'),S=dict(on='shades',sweat=0),C=dict(on='shades'),D=dict(on='straw'),it=dict(r=P('riso',480,1238))),
 b('*',"Buon appetito!",who='SMC',big=('BUONA ESTATE!',960,140,160),ink=confetti,S=dict(HAP,**SU),M=dict(HAP,**SU),C=dict(HAP,**SU),fx=[('harp',0,.8),('bark',.6,.5)],mus='TAR'),
 b('S',"Miriam, ma il bagno quando lo facciamo?",S=dict(AR),M=AM,C=AM),
 b('M',"Tra tre ore. Hai mangiato quarantasei volte.",M=dict(lid=.25,mood=.4)),
 b('-',1.7,big=('SPLASH!',1350,280,200),fx=[('whoosh',0,1.),('low',.2,.8)],shake=1,D=dict(on='snork'),S=SHK,M=SHK,C=SHK,mus=None),
 b('D',"Io ho mangiato solo tre volte. Regole diverse.",D=dict(lid=.25,tongue=1),mus='SNK'),
]),
('z',None,{},'TAR',[]),
]
OPT=dict(a=dict(noap=1))
META=dict(cols=('#1f8fb8','#2f9fc6'),who='SMCD',ttl=[('MIRIAM CUCINA',165,190),('IN SPIAGGIA',350,210)],rt='Il pranzo in spiaggia',ric=['Insalata fredda di riso venere'],next='Prossimo episodio: MasterSeby',tm='TAR')
END="L'insalata di riso venere è nel mio libro, Le ricette di Miriam. La friggitrice, lasciatela a casa!"
V=dict(S=6,M=1,C=3)
