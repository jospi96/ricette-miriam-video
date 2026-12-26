# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
K3=dict(S=130,M=545,D=960); A=dict(U=-70,S=190,T=480,C=770,N=1060); B=dict(S=80,U=400,T=700,C=960,D=1210); CN=dict(S=230,N=640,D=1010)
LB=P('libroc',330,1238,s=.8)
SC=[
('a','kit',K3,'TAR',[
 b('S',"Miriam, mi sono iscritto a un corso di cucina.",S=dict(HAP,R=(150,-520))),
 b('M',"Davvero? Bravo! E non hai paura?",M=dict(HAP,wide=1.2)),
 b('S',"Io? Ho un metodo.",S=dict(lid=.25,mood=.9,R=(110,-340))),
 b('-',1.7,M=dict(blink=1,wide=1),S=dict(mood=.4,brows=(.5,.2),R=(0,-420)),it=dict(l=P('libroc',230,1200,s=.9)),fx=[('whoosh',.2,.5),('pop',.9,.4)],mus='SNK',look=dict(S=(.9,0)),z=(180,980,1.7)),
 b('D',"Io ho visto. Il mio silenzio costa due biscotti.",it=dict(l=None),M=dict(blink=None),D=dict(lid=.35)),
]),
('ttl',None,{},'SNK',[]),
('b','scu',A,'SNK',[
 b('U',"Silenzio. La cucina è disciplina. La cipolla è dolore. Il soffritto è vita.",U=dict(brows=(0,.35),mood=-.4,R=(150,-560)),z=(-20,945,1.55),lav=('LEZIONE 1','Pasta alla Norma','Silenzio!')),
 b('T',"Il bagno?",T=dict(R=(150,-620),mood=.3)),
 b('U',"In fondo a destra.",U=dict(lid=.35,R=(110,-340))),
 b('U',"Oggi, pasta alla Norma. Avete un'ora. Chi sbaglia lava le pentole. Tutte.",U=dict(lid=0),nz=1),
 b('-',1.9,it=dict(p=P('pentole',540,1238)),shake=1,fx=[('thud',0,.9),('scratch',.2,.7),('low',.1,.9)],mus=None,S=SHK,T=SHK,C=SHK,N=dict(mood=.6)),
 b('C',"Io ho già sbagliato una volta. Nel settantotto.",it=dict(p=None),C=dict(wide=1,mood=.5,brows=(.4,0),lid=.1),S=OK,T=OK,mus='SNK'),
]),
('c','scu',B,'SNK',[
 b('S',"Tre melanzane a fettine, sotto sale per mezz'ora.",S=dict(lid=.35,mood=.2),it=dict(l=P('libroc',80,1262,s=.8),a=P('auberg',300,1238)),chip=[('3','melanzane a fettine',.3),('30 min','sotto sale',1.7)],U=dict(blink=1),nz=1),
 b('U',"Che cosa fa, signor Seby?",U=dict(blink=None,brows=(.3,.2)),nochip=1),
 b('S',"Le lascio spurgare, maestro. Trenta minuti.",S=dict(lid=0,mood=.9),nochip=1),
 b('U',"Interessante.",U=dict(brows=(.6,0),mood=.1),nochip=1),
 b('T',"Maestro, ho impanato il cellulare.",T=dict(mood=-.1,sweat=1),it=dict(t=P('telpan',690,1238)),nochip=1,fx=[('ring',1.3,.4)]),
 b('C',"Squilla. Rispondi, che è croccante.",C=dict(lid=.2,mood=.9),nochip=1),
 b('S',"Aglio, passata, un bicchiere d'acqua. Quaranta minuti.",nc=1,S=dict(lid=.35,mood=.2),it=dict(a=P('potty',300,1240,col='#c8402a')),chip=[('2 spicchi','aglio',.1),('1 bottiglia','passata',.7),('1 bicchiere','acqua',1.4),('40 min','sul fuoco',2.6)]),
 b('U',"Lei ha talento.",U=dict(mood=.5,brows=(.6,-.1)),nochip=1),
 b('S',"È un dono.",S=dict(lid=.1,mood=1,brows=(.4,0)),nochip=1),
 b('D',"È a pagina quarantadue.",D=dict(lid=.35),nochip=1),
]),
('d','scu',CN,'SNK',[
 b('N',"Signore, perché parla con la pancia?",N=dict(brows=(.5,0)),it=dict(l=P('libroc',230,1262,s=.8),p=P('potty',430,1240,col='#c8402a'))),
 b('S',"Io? No.",S=dict(sweat=1,mood=.2,wide=1.2)),
 b('N',"La sua pancia ha le pagine.",N=dict(lid=.25)),
 b('S',"Quanto vuoi, per stare zitto?",S=dict(brows=(.3,.2))),
 b('N',"Niente. Però sta bruciando l'aglio.",N=dict(mood=.8,lid=0)),
 b('-',1.4,big=('FSSSS!',860,250,180),fx=[('scratch',0,.8),('whoosh',.3,.7)],S=SHK,shake=1,mus=None,look=dict(S=(.6,.6),N=(-.6,.4))),
 b('S',"E qui non c'è scritto!",S=dict(wide=1.3,mood=-.5)),
 b('N',"Si abbassa il fuoco. Ecco fatto.",N=dict(lid=.3,mood=.7,L=(-170,-430)),fx=[('ding',1.2,.5)],mus='TAR'),
 b('D',"Ha dieci anni. Seby ne ha di più.",D=dict(lid=.3)),
]),
('e','scu',dict(N=-70,T=200,C=480,U=790,S=1110),'VAL',[
 b('U',"È il momento dell'assaggio.",U=dict(mood=-.3,brows=(0,.3)),it=dict(n=P('pasta',-40,1238,s=.6),t=P('telpan',210,1238,s=.8),c=P('pasta',480,1238,s=.6),s=P('pasta',1080,1238,s=.75)),mus='SNK'),
 b('U',"Concetta. Coraggiosa.",look=dict(U=(-.8,.4)),C=HAP,U=dict(brows=(.5,-.2))),
 b('U',"Totò. È un telefono.",look=dict(U=(-.9,.4)),T=dict(sweat=1),U=dict(lid=.4)),
 b('U',"Nino. Molto bene.",look=dict(U=(-.9,.3)),N=HAP,U=dict(lid=0,mood=.5)),
 b('-',2.1,U=dict(chew=1,R=(60,-520),mood=0),look=dict(U=(.8,.3),S=(-.8,0),T=(.8,0),C=(.8,0),N=(.8,0)),fx=[('munch',.2,.7),('munch',.6,.7),('munch',1.,.7),('tick',1.6,.5)],mus=None,S=dict(sweat=1,wide=1.3),z=(900,935,1.6)),
 b('U',"Questa... è la Norma di mia nonna.",U=dict(chew=0,floscio=1,R=(110,-340),mood=.4,brows=(.7,-.5)),mus='LUL',z=(850,935,1.6),fx=[('whine',0,.3)]),
 b('S',"Grazie, maestro.",S=dict(sweat=0,wide=1,mood=1)),
 b('U',"Mi dica il segreto.",U=dict(brows=(.5,-.2))),
 b('S',"Il segreto è... il cuore.",S=dict(L=(-40,-440),brows=(.4,0),lid=.2)),
 b('-',1.4,it=dict(l=P('libroc',960,1240)),big=('TONF!',1180,300,200),shake=1,fx=[('thud',0,1.)],S=dict(SHK,L=(-130,-335)),U=dict(wide=1.3),mus=None),
 b('T',"Ti è caduto il cuore.",T=dict(sweat=0,lid=.2,mood=.6),mus='SNK'),
]),
('f','scu',dict(U=30,S=390,M=740,N=1060),'SNK',[
 b('U',"Le ricette di Miriam. E chi è, Miriam?",U=dict(brows=(.5,.2),floscio=.5),it=dict(l=P('libroc',210,1238)),S=dict(sweat=1,mood=-.4,wide=1.2),M=dict(dx=700)),
 b('M',"Sono io. Seby, ti eri dimenticato gli occhiali.",M=dict(dx=0,mood=.6),fx=[('whoosh',0,.5)],nz=1),
 b('S',"Miriam, posso spiegare.",S=dict(brows=(.6,-.4))),
 b('M',"Hai copiato le mie ricette?",M=dict(mood=-.3,brows=(0,.3))),
 b('S',"Volevo farti una sorpresa. Volevo imparare a cucinare come te.",S=dict(SADD,sweat=0,L=(-40,-430),R=(40,-430)),mus='LUL'),
 b('-',1.4,M=dict(mood=.5,brows=(.5,-.3)),look=dict(U=(.8,0),N=(-.8,0)),z=(740,970,1.8)),
 b('M',"Bastava chiedere, amore.",M=dict(mood=1,brows=(.3,-.1)),S=dict(mood=.6,L=(-130,-335),R=(110,-340))),
 b('U',"Signora, vuole la mia cattedra?",U=dict(mood=.6,brows=(.6,-.2)),mus='VAL'),
 b('M',"Solo se lui lava le pentole.",M=dict(lid=.25)),
 b('S',"Tutte?!",S=SHK,fx=[('thud',0,.6)]),
]),
('g','scu',dict(M=-40,U=300,S=860,N=1180),'TAR',[
 b('M',"Prima regola: le melanzane si friggono poche alla volta. E la ricotta salata alla fine!",M=dict(HAP,R=(160,-560)),U=dict(mood=.9),lav=('MAESTRA:','Miriam','Prendere appunti!'),it=dict(p=P('pentole',880,1240,s=.7,n=22)),S=dict(on='band',mood=-.5),chip=[('poche','alla volta',1.2),('alla fine','ricotta salata',3.)],nz=1),
 b('U',"Può ripetere, più lentamente?",nochip=1,U=dict(brows=(.6,-.1))),
 b('N',"Signore, vuole che le insegni io?",nochip=1,N=dict(mood=.9),nz=1),
 b('S',"Quanto costa?",nochip=1,S=dict(brows=(.4,-.2))),
 b('N',"Due biscotti.",nochip=1,N=dict(lid=.25)),
]),
('h','kit',K3,'SNK',[
 b('D',"Il mio stesso prezzo. Ragazzo sveglio.",D=dict(lid=.25),S=dict(lid=.4,mood=-.2),M=HAP),
 b('S',"Miriam, stasera cucino io. Senza libro!",S=dict(HAP)),
 b('M',"Io intanto chiamo la pizzeria.",M=dict(mood=.9,lid=.3,on='phone'),mus='TAR'),
]),
('z',None,{},'TAR',[]),
]
for x in [q for q in SC if q[0]=='g'][0][4]: x['lav']=('MAESTRA:','Miriam','Prendere appunti!')
OPT=dict(a=dict(noap=1),b=dict(st=dict(S=dict(apron=True),T=dict(apron=True))),c=dict(st=dict(S=dict(apron=True),T=dict(apron=True))),d=dict(st=dict(S=dict(apron=True))),e=dict(st=dict(S=dict(apron=True),T=dict(apron=True))),f=dict(noap=1,st=dict(S=dict(apron=True))),g=dict(st=dict(S=dict(apron=True))),h=dict(noap=1))
META=dict(cols=('#2f7a5a','#388a66'),who='USTCN',ttl=[('IL CORSO DI CUCINA DI SEBY',165,125),('IL PRIMO DELLA CLASSE',340,165)],rt='La ricetta del corso',ric=['Pasta alla Norma'],next='Iscriviti per i prossimi episodi!',tm='SNK')
END="La pasta alla Norma è nel mio libro, Le ricette di Miriam. Da studiare di nascosto, sotto il grembiule!"
V=dict(S=6,M=1,U=5,T=8,C=3,N=2)
