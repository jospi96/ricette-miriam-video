# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
from sfondi import carta,confetti
AR=dict(L=(-130,-335),R=(110,-340)); AM=dict(L=(-130,-335),R=(130,-335)); SU=dict(L=(-150,-620),R=(150,-620)); T_=lambda *a:[('tick',x,.6) for x in a]
K3=dict(S=130,M=545,D=960); R4=dict(S=0,I=360,D=700); R5=dict(S=-70,M=210,I=500,K=800,D=1110)
SC=[
('a','kit',K3,'TAR',[
 b('S',"Miriam, stasera il salotto è un ristorante.",S=dict(HAP,R=(150,-560),on='bow'),nz=1),
 b('M',"Il nostro salotto?",M=dict(wide=1.3,mood=0)),
 b('S',"Un tavolo, due sedie, tre prenotazioni!",S=dict(mood=1)),
 b('M',"E chi ha prenotato?",M=dict(brows=(.5,0),wide=1)),
 b('S',"Concetta, Totò... e Achille Forchetta.",S=dict(lid=.2)),
 b('M',"Il critico?! Quello che ha fatto chiudere un ristorante con un sospiro?",M=SHK,nz=1,mus=None,fx=[('low',.2,.7)]),
 b('S',"Lui. Viene alle otto. In incognito.",S=dict(HAP,lid=0),mus='SNK'),
 b('M',"Alle otto viene anche l'idraulico. Perde il lavandino.",M=dict(mood=-.2,brows=(.4,-.2))),
 b('D',"Che cosa potrebbe mai andare storto.",D=dict(lid=.35)),
]),
('ttl',None,{},'VAL',[]),
('b','kit',K3,'TAR',[
 b('M',"Menù corto. Involtini di melanzana. Una melanzana a fettine, sotto sale per mezz'ora.",M=HAP,S=dict(on='bow'),it=dict(w=P('auberg',545,1238)),chip=[('1','melanzana',1.6),('30 min','sotto sale',3.6)],nz=1),
 b('M',"Si frigge. Poi formaggio spalmabile, prosciutto crudo e provola.",nc=1,M=OK,chip=[('100 g','spalmabile',1.0),('100 g','crudo',2.0),('100 g','provola',2.8)],nz=1),
 b('M',"Si arrotola, e un'ora in frigo.",nc=1,it=dict(w=P('rolls',545,1238)),chip=[('1 ora','in frigo',.9)]),
 b('S',"E di secondo?",S=dict(brows=(.5,0)),nochip=1),
 b('M',"Involtini.",M=dict(lid=.25),nochip=1),
 b('S',"E il dolce?",nochip=1),
 b('M',"Seby, abbiamo una melanzana.",M=dict(lid=.4,mood=-.1),nochip=1),
 b('-',1.3,big=('DIN DON!',1250,260,180),fx=[('ding',0,.7),('ding',.4,.6)],S=SHK,M=dict(SHK,lid=0),nochip=1,mus=None),
]),
('c','ris',R4,'VAL',[
 b('I',"Buonasera. Sono qui per il...",I=dict(mood=.5),S=dict(HAP,on='bow'),D=dict(on='bow'),nz=1),
 b('S',"Non dica altro! Lo so benissimo chi è lei.",S=dict(lid=.2,mood=1,R=(170,-480))),
 b('I',"Ah sì? Allora faccio presto, è solo una guarnizione.",I=dict(brows=(.4,0))),
 b('S',"Che finezza! Parla in codice.",S=dict(HAP,**AR)),
 b('D',"Ha scritto \"tubi\" sulla pancia.",D=dict(lid=.35)),
 b('S',"Prego, il tavolo migliore. Anche perché è l'unico.",S=dict(mood=1),it=dict(c=P('candele',360,1238),m=P('menuc',560,1238)),fx=[('harp',0,.5)],nz=1),
 b('I',"Mi sedevo volentieri, ma il lavandino...",I=dict(brows=(.5,-.2),mood=.1)),
 b('S',"Il lavandino può aspettare. L'arte no.",S=dict(lid=.25)),
 b('I',"Guardi che io prendo quaranta euro l'ora.",I=dict(wide=1.2)),
 b('S',"Anche per mangiare? Che professionista!",S=dict(wide=1.3,mood=.9)),
]),
('d','ris',dict(S=-20,K=360,D=720),'SNK',[
 b('K',"Buonasera.",S=dict(on='bow',mood=.2),D=dict(on='bow'),nz=1),
 b('S',"Ah, eccola! È in ritardo. Il lavandino è di là.",S=dict(FLAT)),
 b('K',"Prego?",K=dict(wide=1.3,brows=(.6,0))),
 b('S',"Perde da martedì. Sotto trova il secchio. Mi raccomando, si asciughi le scarpe.",S=dict(mood=.3),it=dict(t=P('tubo',560,1238)),nz=1),
 b('K',"Giovanotto, lei sa chi sono io?",K=dict(ANG)),
 b('S',"Certo! E l'altra volta ha lasciato tutto bagnato.",S=dict(lid=.3,mood=0)),
 b('-',1.5,K=dict(wide=1.5,mood=-.6),fx=T_(.2,.7,1.2),mus=None,z=(360,960,1.9)),
 b('D',"Io lo direi, che è quello famoso. Ma non mi ascolta nessuno.",D=dict(lid=.35)),
 b('K',"Interessante. Vediamo fin dove arriva.",K=dict(lid=.3,mood=.2),mus='SNK'),
]),
('e','ris',R5,'SNK',[
 b('M',"Seby! Perché c'è l'idraulico a tavola?",M=dict(SHK),S=dict(on='bow',mood=.8),K=dict(dy=900),D=dict(on='bow'),it=dict(r=P('rolls',500,1238,s=.8)),nz=1),
 b('S',"Shhh! Quello è il critico!",S=dict(lid=.2)),
 b('M',"Quello è Gino! Ci ha montato la doccia!",M=dict(ANG)),
 b('I',"Buonasera, signora! Ottimi, questi involtini.",I=dict(HAP)),
 b('S',"Ma allora... quello sotto il lavandino...",S=SHK,mus=None),
 b('-',1.6,big=('SPLASH!',1350,280,190),K=dict(dy=0,on='snork',mood=-.6),fx=[('low',0,.9),('whoosh',.1,.8)],shake=1,M=SHK,I=dict(wide=1.3),look=dict(S=(.9,0),M=(.9,0),I=(.9,0))),
 b('K',"Ho riparato la guarnizione.",K=dict(lid=.35),nz=1),
 b('S',"Signor Forchetta! Io... le preparo subito...",S=dict(SADD,sweat=1),nz=1),
 b('K',"Un asciugamano, prego. E da mangiare.",K=dict(on=None,mood=-.3)),
]),
('f','ris',R5,'VAL',[
 b('-',1.9,K=dict(chew=1,R=(60,-520)),S=dict(on='bow',sweat=1,wide=1.3),M=dict(wide=1.3),I=OK,D=dict(on='bow'),it=dict(r=P('rolls',780,1238,s=.8)),fx=[('munch',.2,.7),('munch',.6,.7),('munch',1.,.7)],mus=None,look=dict(S=(.9,0),M=(.9,0),I=(.9,0),D=(-.8,0))),
 b('K',"Sono trent'anni che faccio questo mestiere.",K=dict(chew=0,R=(110,-340),mood=-.2),mus='LUL'),
 b('K',"Mi hanno servito schiuma di niente e aria di pomodoro.",K=dict(lid=.35),nz=1),
 b('K',"Nessuno mi aveva mai fatto riparare un lavandino.",K=dict(mood=.1,lid=0,brows=(.4,-.2)),nz=1),
 b('S',"Mi dispiace!",S=SADD),
 b('K',"E poi mi avete dato un involtino. Fritto bene. Con la provola che fila. Come a casa.",K=dict(mood=.6,brows=(.6,-.4)),nz=1),
 b('M',"È una ricetta semplice.",M=dict(HAP,wide=1)),
 b('K',"Appunto. Cinque forchette.",K=dict(HAP),big=('5 FORCHETTE!',960,140,160),ink=confetti,fx=[('harp',0,.9),('ding',.3,.7)],mus='TAR',S=dict(SHK,sweat=0),M=dict(HAP,wide=1.3)),
 b('I',"E io?",I=dict(brows=(.5,-.2))),
 b('S',"Lei è il critico degli idraulici!",S=dict(HAP,wide=1)),
 b('I',"Allora, il lavandino: chi l'ha riparato, merita sei.",I=dict(lid=.25,mood=.4)),
 b('K',"Solo sei?",K=dict(wide=1.4,mood=-.4),mus=None),
 b('I',"Perde ancora.",I=dict(mood=.6),fx=[('pop',.3,.4),('pop',.7,.4)],mus='SNK'),
]),
('g','kit',K3,'SNK',[
 b('M',"Allora, chef, il ristorante riapre domani?",M=dict(HAP,lid=.1),S=dict(on='bow',lid=.4)),
 b('S',"No. Ho fatto i conti.",S=dict(mood=-.2)),
 b('M',"E quanto abbiamo guadagnato?",M=dict(brows=(.5,0))),
 b('S',"Meno centoventi. Gino ha mangiato per tre ore.",S=dict(SADD)),
 b('D',"Quaranta all'ora. Ho sbagliato mestiere.",D=dict(brows=.6)),
]),
('z',None,{},'TAR',[]),
]
OPT=dict(a=dict(noap=1),e=dict(st=dict(M=dict(apron=True))))
META=dict(cols=('#8a2f3a','#9a3a45'),who='SMKID',ttl=[('IL RISTORANTE',165,190),('DI SEBY',350,220)],rt='Il menù della serata',ric=['Involtini di melanzana'],next='Prossimo episodio: Festa della mamma',tm='VAL')
END="Gli involtini di melanzana sono nel mio libro, Le ricette di Miriam. L'idraulico non è compreso!"
V=dict(S=6,M=1,I=8,K=5)
