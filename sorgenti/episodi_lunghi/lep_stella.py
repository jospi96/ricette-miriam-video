# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
from sfondi import carta,confetti
AR=dict(L=(-130,-335),R=(110,-340)); AM=dict(L=(-130,-335),R=(130,-335)); SU=dict(L=(-150,-620),R=(150,-620)); T_=lambda *a:[('tick',x,.6) for x in a]
K3=dict(S=130,M=545,D=960); K5=dict(S=-50,M=230,C=520,T=800,D=1100)
SC=[
('a','kit',K3,'SNK',[
 b('S',"Miriam! È arrivato! Il traduttore per cani. Diciannove e novanta.",S=dict(HAP,R=(150,-560)),it=dict(c=P('collare',330,1238)),fx=[('ding',0,.5)],nz=1),
 b('M',"Seby, è una truffa.",M=dict(lid=.35)),
 b('S',"Ha quattro stelle e mezzo!",S=dict(wide=1.2)),
 b('D',"Le recensioni le ha scritte un gatto.",D=dict(lid=.3)),
 b('S',"Glielo metto. Ecco... clic.",S=dict(R=(190,-440)),it=dict(c=None),fx=[('pop',.8,.7)]),
 b('-',1.6,fx=[('ring',.1,.4)]+T_(.7,1.1),D=dict(wide=1.4,brows=.6),look=dict(S=(.9,.1),M=(.9,.1)),mus=None,z=(960,985,1.8)),
 b('Y',"Prova. Prova. Uno, due, biscotto.",D=dict(brows=.7),nz=1),
 b('*',"Aaah!",who='SM',S=dict(SHK,**SU),M=dict(SHK,**SU),shake=1,fx=[('low',0,.8)]),
 b('Y',"Calma. Sono anni che vi parlo. Siete voi che non ascoltate.",D=dict(lid=.3,wide=1),nz=1,mus='SNK'),
]),
('ttl',None,{},'TAR',[]),
('b','kit',K3,'TAR',[
 b('S',"Stella! Dimmi qualcosa! Qualsiasi cosa!",S=dict(HAP,L=(-50,-440),R=(50,-440))),
 b('Y',"Il salmone, l'anno scorso, l'hai mangiato tu. Non io.",D=dict(lid=.35),nz=1),
 b('S',"Qualsiasi altra cosa.",S=dict(SHK,sweat=1,**AR)),
 b('M',"No no, continua. Mi interessa.",M=dict(lid=.2,mood=.7,brows=(.4,.1))),
 b('Y',"Le polpette. Il ciambellone. Il buco del ciambellone.",nz=1),
 b('M',"Seby!",M=ANG),
 b('S',"È programmata male!",S=dict(SADD)),
 b('Y',"La dieta di gennaio è durata undici minuti.",D=dict(brows=.5),nz=1),
 b('S',"Dodici!",S=dict(ANG)),
 b('M',"E di me, che cosa dici?",M=dict(HAP,brows=(.5,-.1))),
 b('Y',"Canti sotto la doccia. I vicini hanno chiesto il trasferimento.",D=dict(lid=.3),nz=1),
 b('S',"Ah ah! Brava Stella!",S=dict(HAP,sweat=0),M=FLAT),
]),
('c','kit',K3,'TAR',[
 b('M',"Va bene, basta segreti. Prepariamo il pranzo. Pollo allo spiedo, in friggitrice ad aria.",M=HAP,it=dict(p=P('chicken',545,1236,g=0)),nz=1),
 b('Y',"Finalmente un discorso serio.",D=dict(tongue=1,wide=1.2)),
 b('M',"Un pollo da un chilo: sale, burro, rosmarino, alloro e salvia. E un limone dentro.",M=OK,chip=[('1 kg','un pollo intero',.2),('1 pezzetto','di burro',2.0),('q.b.','rosmarino, alloro, salvia',2.8),('1','limone, dentro',4.6)],nz=1),
 b('Y',"Il limone toglilo dalla mia parte.",D=dict(lid=.3,tongue=0),nochip=1),
 b('M',"Un'ora a centottanta gradi, girandolo a metà.",nc=1,it=dict(p=P('fryer_',545,1240,on=1)),chip=[('180°','per un\'ora',.6)]),
 b('Y',"Un'ora umana, o un'ora di cane?",D=dict(brows=.6),nochip=1),
 b('S',"Che differenza c'è?",S=dict(brows=(.5,0)),nochip=1),
 b('Y',"Sette ore. Sette.",D=dict(lid=0,wide=1.4),nochip=1),
 b('-',1.3,big=('DIN DON!',560,260,180),fx=[('ding',0,.7),('ding',.4,.6)],mus=None,nochip=1),
]),
('d','kit',K5,'SNK',[
 b('C',"Buongiorno! Ho sentito che il cane parla.",C=dict(HAP,R=(60,-560)),nz=1),
 b('M',"Concetta, ma se è successo adesso!",M=dict(wide=1.3)),
 b('Y',"Ascolta dal bicchiere appoggiato al muro. Tutte le sere.",D=dict(lid=.35),nz=1),
 b('C',"È per l'acustica!",C=dict(SHK,**AM)),
 b('T',"Che forza! E di me che cosa sa?",T=dict(HAP,R=(150,-520))),
 b('Y',"Il regalo di Natale di Seby era suo. Gliel'avevi rubato a Pasqua.",nz=1),
 b('S',"Il mio frullatore!",S=ANG),
 b('T',"Era in offerta! Gratis!",T=dict(SHK,sweat=1,**AR)),
 b('C',"Bugiardi, tutti bugiardi. Per fortuna io non ho segreti.",C=dict(mood=.6,lid=.2),nz=1),
 b('Y',"I capelli non sono suoi.",D=dict(brows=.7),mus=None),
 b('-',1.4,C=SHK,fx=T_(.2,.6,1.),look=dict(S=(.8,-.2),M=(.8,-.2),T=(-.8,-.2),D=(-.8,-.2)),z=(520,955,1.9)),
 b('C',"Sono miei! Li ho pagati io!",C=dict(ANG),mus='SNK'),
 b('*',"Spegnetela!",who='SCT',S=dict(SHK,**SU),C=dict(SHK,**SU),T=dict(SHK,**SU),shake=1),
]),
('e','kit',K3,'LUL',[
 b('M',"Stella, perché non ce l'hai mai detto, che sentivi tutto?",M=dict(mood=.2,brows=(.4,-.2)),S=dict(mood=-.1),nz=1),
 b('Y',"Lo dicevo. A modo mio. Con le sopracciglia.",D=dict(brows=.9),nz=1),
 b('S',"E di noi due, che cosa pensi davvero?",S=dict(brows=(.5,-.3),mood=.2)),
 b('-',1.7,fx=T_(.4,1.),z=(960,985,1.8),D=dict(brows=.3),mus=None),
 b('Y',"Che fate rumore. Che bruciate le cose. Che russate.",D=dict(lid=.25),mus='LUL',nz=1),
 b('Y',"E che quando tornate a casa, io sono già dietro la porta da un'ora. Umana.",D=dict(lid=0,brows=.7),nz=1),
 b('M',"Oh, Stella...",M=dict(tear=1,mood=.5,brows=(.5,-.4),L=(-50,-440),R=(50,-440))),
 b('S',"Io non piango. È la cipolla.",S=dict(mood=-.2,brows=(.6,-.4),sweat=0)),
 b('Y',"Non c'è nessuna cipolla.",D=dict(lid=.35)),
 b('S',"Lo so.",S=dict(mood=.4)),
]),
('f','kit',K3,'TAR',[
 b('M',"È pronto il pollo!",M=dict(HAP,tear=0,**AM),it=dict(p=P('chicken',545,1236)),fx=[('ding',0,.6)]),
 b('Y',"Un'ultima cosa importantissima, che devo dirvi da anni...",D=dict(wide=1.2,brows=.7),nz=1),
 b('Y',"La password del telefono di Seby è...",nz=1),
 b('-',1.4,big=('BZZZT!',1150,260,190),fx=[('buzz',0,.6),('pop',.4,.7)],shake=1,D=dict(wide=1.5),S=SHK,mus=None),
 b('S',"Si è scaricata! Che peccato!",S=dict(HAP,sweat=1),mus='SNK'),
 b('M',"Dov'è il caricatore?",M=dict(lid=.3,brows=(.4,.1))),
 b('S',"L'ho... mangiato io.",S=dict(SADD)),
 b('D',"Tanto avete già capito tutto.",D=dict(wide=1,brows=.6)),
 b('M',"Tieni, Stella. La prima fetta è tua. Senza limone.",M=HAP,mus='VAL'),
 b('D',"Ecco. Così si parla.",D=dict(tongue=1,mouth_=.3)),
]),
('z',None,{},'TAR',[]),
]
OPT=dict(a=dict(noap=1),e=dict(noap=1))
META=dict(cols=('#3f8fa0','#4a9cae'),who='SMDCT',ttl=[('STELLA PARLA',175,210),('E DICE TUTTO',375,170)],rt='La ricetta di Stella',ric=['Pollo in friggitrice ad aria'],next='Prossimo episodio: Il matrimonio di Totò',tm='SNK')
END="Il pollo in friggitrice ad aria è nel mio libro, Le ricette di Miriam. Approvato da Stella!"
V=dict(S=6,M=1,Y=2,C=3,T=8)
