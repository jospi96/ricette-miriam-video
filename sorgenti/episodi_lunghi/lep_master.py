# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
from sfondi import carta,confetti
AR=dict(L=(-130,-335),R=(110,-340)); AM=dict(L=(-130,-335),R=(130,-335)); SU=dict(L=(-150,-620),R=(150,-620)); T_=lambda *a:[('tick',x,.6) for x in a]
K3=dict(S=130,M=545,D=960); G5=dict(S=-70,M=200,H=495,U=790,D=1110); G4=dict(S=0,H=350,U=680,D=1030)
SC=[
('a','kit',K3,'TAR',[
 b('S',"Miriam! Mi hanno preso! Vado in televisione!",S=dict(HAP,**SU),fx=[('harp',0,.7)],nz=1),
 b('M',"In televisione? A fare che cosa?",M=dict(wide=1.3,brows=(.5,0))),
 b('S',"MasterSeby! La gara di cucina!",S=dict(HAP,**AR)),
 b('M',"Si chiama come te?",M=dict(brows=(.5,0))),
 b('S',"L'ho inventata io. Ho scritto una mail molto lunga.",S=dict(lid=.2,mood=.9),nz=1),
 b('M',"E chi gareggia?",M=dict(wide=1)),
 b('S',"Io. Contro di te.",S=dict(brows=(.4,-.2),mood=.6)),
 b('-',1.4,look=dict(S=(.8,0),M=(-.8,0)),fx=T_(.2,.7),mus=None,M=dict(lid=.35)),
 b('D',"È stato bello conoscerlo.",D=dict(lid=.35),mus='SNK'),
]),
('ttl',None,{},'TAR',[]),
('b','stu',G5,'TAR',[
 b('H',"Good evening, amici! Benvenuti a MasterSeby!",H=dict(HAP,on='mic',R=(150,-600)),S=dict(on='chef'),M=dict(on='chef'),U=dict(lid=.35),D=dict(on='bow'),fx=[('harp',0,.8)],nz=1),
 b('H',"In giuria, il grande maestro Ubaldo!",H=dict(HAP,R=(170,-430))),
 b('U',"Io non sorrido. Mai. È una scelta di vita.",U=dict(lid=.4,mood=-.4),nz=1),
 b('S',"Buonasera maestro! Si ricorda di me?",S=dict(HAP,R=(150,-560))),
 b('U',"Purtroppo.",U=dict(lid=.5)),
 b('H',"Oh my God, che tensione! La prova di stasera: pasta con zucchine e cozze!",H=dict(HAP,wide=1.3),big=('COZZE E ZUCCHINE',960,140,120),fx=[('ding',1.6,.7)],nz=1),
 b('S',"Le cozze sono quelle nere?",S=dict(brows=(.5,-.2),mood=.2)),
 b('M',"Seby, vuoi una mano?",M=dict(mood=.4,brows=(.4,-.1))),
 b('S',"No, grazie. Siamo rivali.",S=dict(lid=.2,mood=.3)),
 b('H',"Trenta minuti. Three, two, one... go!",H=dict(HAP,R=(150,-600)),fx=[('ding',2.6,.8)],nz=1),
]),
('c','stu',K3,'TAR',[
 b('M',"Io faccio soffriggere due spicchi d'aglio, poi quattro zucchine a rondelle.",M=dict(HAP,on='chef'),S=dict(on='chef'),D=dict(on='bow'),it=dict(p=P('pentola',700,1238)),chip=[('2 spicchi','di aglio',1.0),('4','zucchine',2.6)],nz=1),
 b('S',"Anch'io! Dov'è l'aglio? Questo è l'aglio?",S=dict(wide=1.3,R=(130,-480)),nochip=1),
 b('M',"È il microfono.",M=dict(lid=.35),nochip=1),
 b('M',"Le cozze, un bicchiere di vino bianco, e i pomodorini.",nc=1,M=OK,chip=[('250 g','cozze sgusciate',.1),('1 bicchiere','di vino bianco',.9),('8','pomodorini',2.4)],nz=1),
 b('S',"Un bicchiere per le cozze, e uno per lo chef!",S=dict(HAP),nochip=1),
 b('D',"Lo chef è già allegro di suo.",D=dict(lid=.35),nochip=1),
 b('M',"E trecentocinquanta grammi di spaghetti, scolati al dente.",nc=1,chip=[('350 g','spaghetti',.2),('q.b.','prezzemolo',2.2)],nz=1),
 b('-',1.7,nochip=1,big=('BOOM!',560,280,230),shake=1,fx=[('low',0,1.),('thud',.05,1.),('whoosh',.2,.8)],S=dict(on='colander',soot_=1,wide=1.4),M=SHK,D=dict(wide=1.6),mus=None),
 b('S',"Ho messo la pentola a pressione. Senza la pressione.",S=dict(mood=0),nochip=1,mus='SNK'),
 b('M',"Seby... manca poco. Che cosa ti è rimasto?",M=dict(mood=-.1,brows=(.4,-.3)),nochip=1),
 b('S',"Una zucchina. E la dignità. No, solo la zucchina.",S=dict(SADD),nochip=1,nz=1),
]),
('d','stu',G4,'SNK',[
 b('H',"Time is over! Mani in alto!",H=dict(HAP,on='mic',**SU),S=dict(on='colander',**SU),U=dict(lid=.4),D=dict(on='bow'),fx=[('buzz',0,.6)]),
 b('U',"Il primo piatto. È di Miriam.",U=dict(lid=.3),S=AR,H=AM,it=dict(w=P('cozze',680,1238)),nz=1),
 b('-',1.7,U=dict(chew=1),fx=[('munch',.2,.7),('munch',.6,.7),('munch',1.,.7)],mus=None,z=(680,965,1.7)),
 b('U',"Sento il mare. Sento l'orto. Sento... una lacrima.",U=dict(chew=0,tear=1,brows=(.5,-.4),mood=.1),mus='LUL',nz=1),
 b('H',"Oh! Il maestro sta piangendo!",H=dict(wide=1.5,brows=(.6,-.2))),
 b('U',"È il prezzemolo.",U=dict(lid=.35,tear=0)),
 b('H',"E adesso il piatto di Seby!",H=HAP,it=dict(w=None),mus='SNK'),
 b('S',"Si chiama: zucchina, da sola, che pensa.",S=dict(lid=.2,mood=.6),nz=1),
 b('U',"È cruda.",U=dict(ANG)),
 b('S',"Sta ancora pensando.",S=dict(brows=(.5,-.2),mood=.4)),
 b('D',"Io gliela darei, la stellina. Per il coraggio.",D=dict(lid=.25)),
]),
('e','stu',G5,'SNK',[
 b('H',"And the winner is...",H=dict(on='mic',lid=.2,R=(150,-560)),S=dict(on='chef'),M=dict(on='chef'),U=dict(lid=.35),D=dict(on='bow'),fx=T_(.4,.8,1.2,1.6),mus=None),
 b('-',1.6,look=dict(S=(.9,0),M=(.9,0),U=(0,0),D=(-.8,0)),fx=T_(.0,.3,.6,.9,1.2),S=dict(wide=1.3,sweat=1),M=dict(wide=1.2)),
 b('H',"Miriam!",H=dict(HAP,**SU),M=dict(HAP,wide=1.3,**SU),S=dict(HAP,sweat=0,**SU),it=dict(c=P('coppa',340,1238)),ink=confetti,fx=[('harp',0,.9),('bark',.4,.6)],mus='TAR'),
 b('S',"Brava! Lo sapevo! Quella è mia moglie!",S=dict(HAP,wide=1.2),nz=1),
 b('U',"Ma lei ha perso, giovanotto. Perché esulta?",U=dict(brows=(.6,.1),lid=.1)),
 b('S',"Perché così stasera mangio io le cozze.",S=dict(HAP,**AR),M=AM,H=AM),
 b('-',1.4,look=dict(S=(.8,0),M=(-.8,0),H=(.6,0),D=(-.8,0)),fx=T_(.3,.8),mus=None,z=(790,965,1.7)),
 b('U',"Questa... è la risposta di un vero intenditore.",U=dict(lid=0,mood=.2),mus='LUL',nz=1),
 b('H',"Maestro! Lei sta sorridendo!",H=dict(SHK)),
 b('U',"È un crampo.",U=dict(HAP),mus='SNK'),
]),
('f','kit',K3,'VAL',[
 b('S',"Miriam, ma l'hai scritta tu la gara, o io?",S=dict(brows=(.5,0)),it=dict(c=P('coppa',340,1238),w=P('cozze',700,1238))),
 b('M',"Tu. E il premio qual è?",M=dict(HAP)),
 b('S',"Non ci avevo pensato. Un mese senza lavare i piatti?",S=dict(sweat=1,mood=.2)),
 b('M',"Accetto!",M=dict(HAP,**SU),fx=[('ding',0,.6)]),
 b('S',"Un attimo. Se tu non li lavi... chi li lava?",S=dict(brows=(.5,-.3),wide=1.3)),
 b('-',1.4,look=dict(S=(0,0),M=(-.8,0),D=(-.8,0)),fx=T_(.3,.8),mus=None,M=dict(AM,lid=.2)),
 b('D',"MasterSpugna. Prima puntata.",D=dict(brows=.6),mus='SNK'),
]),
('z',None,{},'TAR',[]),
]
OPT=dict(a=dict(noap=1),f=dict(noap=1))
META=dict(cols=('#3a2a78','#4a3890'),who='SMHUD',ttl=[('MASTERSEBY',175,230),('MIRIAM CONTRO SEBY',375,150)],rt='La ricetta in gara',ric=['Pasta con zucchine e cozze'],next='Prossimo episodio: La gita in camper',tm='TAR')
END="La pasta con zucchine e cozze è nel mio libro, Le ricette di Miriam. Il maestro ha chiesto il bis!"
V=dict(S=6,M=1,H=9,U=9)
