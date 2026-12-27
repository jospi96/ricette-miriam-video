# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
from sfondi import carta
K3=dict(S=130,M=545,D=960); PA=dict(M=20,S=330,D=1080); PG=dict(M=80,S=420,J=760,D=1110)
SC=[
('a','kit',K3,'VAL',[
 b('S',"Miriam, prepara la valigia. Per San Valentino andiamo a cena fuori.",S=dict(HAP,R=(150,-520)),nz=1),
 b('M',"In pizzeria?",M=dict(mood=.8,brows=(.4,0))),
 b('S',"Un po' più lontano.",S=dict(lid=.25,mood=.9),it=dict(b=P('biglietti',340,1238)),fx=[('harp',.5,.6)]),
 b('M',"Parigi?! Seby!",M=dict(HAP,wide=1.4,L=(-50,-440),R=(50,-440)),fx=[('ding',0,.5)]),
 b('D',"Due biglietti. Io so contare fino a tre.",D=dict(lid=.35)),
 b('S',"Tranquilla, Stella. Il tuo l'ho messo nella ciotola.",S=dict(lid=0,R=(110,-340)),M=dict(wide=1,L=(-130,-335),R=(130,-335)),it=dict(k=P('kibble',830,1238,s=.85)),fx=[('pop',1.4,.5)]),
 b('D',"L'ho mangiato.",D=dict(wide=1.4,lid=0),mus=None),
]),
('ttl',None,{},'VAL',[]),
('b','con',dict(M=-20,S=250,H=1010),'SNK',[
 b('H',"Signore, che cosa sono, questi?",H=dict(lid=.2,mood=.1,brows=(.4,0)),it=dict(r=P('raggi',620,1212,s=.86)),fx=[('ding',0,.4)],nz=1),
 b('S',"Effetti personali.",S=dict(mood=.9)),
 b('H',"Una pentola, una frusta, un mattarello... e una zucca?",H=dict(wide=1.3,lid=0,mood=-.1),nz=1),
 b('S',"La zucca è per il viaggio.",S=dict(brows=(.5,-.2),sweat=1)),
 b('M',"Io non lo conosco.",M=dict(lid=.4,mood=-.1)),
]),
('c','aer',dict(S=210,M=560,D=930,H=1240),'SNK',[
 b('-',1.6,ink=carta('Diecimila metri dopo'),mus=None),
 b('M',"Hai paura?",M=dict(mood=.6,brows=(.4,0)),S=dict(sweat=1,wide=1.5,mood=-.6,L=(-160,-330),R=(160,-330)),D=dict(on='beret'),H=dict(dx=400)),
 b('S',"Io? No. Stavo solo salutando i miei cari.",S=dict(brows=(.5,-.4))),
 b('-',1.3,shake=1,big=('TREMA TUTTO!',860,240,150),fx=[('low',0,1.),('thud',.3,.7)],S=dict(blink=1),M=dict(wide=1.2)),
 b('H',"Desidera qualcosa da mangiare?",H=dict(dx=0,mood=.9),S=dict(blink=None,wide=1.2,mood=.1,sweat=0),nz=1),
 b('S',"Che cosa c'è?",S=dict(mood=.8,brows=(.5,0))),
 b('H',"Un cracker.",it=dict(c=P('cracker',210,1196)),fx=[('pop',.2,.5)],mus=None),
 b('S',"E di secondo?",S=dict(mood=.2),mus='SNK'),
 b('D',"Prima classe. Finalmente mi capiscono.",D=dict(brows=.4,tongue=1,mouth_=.2)),
]),
('d','par',PA,'VAL',[
 b('M',"Seby... è bellissimo!",M=dict(HAP,L=(-50,-440),R=(50,-440)),eif=1,look=dict(M=(.7,-.3)),D=dict(on='beret'),fx=[('harp',0,.6)],z=(430,960,1.45)),
 b('M',"E dove mangiamo?",eif=1,M=dict(L=(-130,-335),R=(130,-335),brows=(.4,0))),
 b('S',"Proprio qui. Cucino io!",eif=1,S=dict(HAP,R=(60,-560),on='band')),
 b('-',1.7,eif=0,fx=[('low',0,.9),('tick',.6,.5)],mus=None,S=dict(wide=1.3,mood=0),M=dict(wide=1.3),D=dict(wide=1.4),z=(560,930,1.6)),
 b('M',"Hai visto? Si è spaventata anche lei.",M=dict(wide=1,lid=.2,mood=.8),mus='SNK',eif=0),
 b('S',"Tu siediti, e guarda il panorama. È una sorpresa. Non puoi aiutare.",S=dict(wide=1,mood=.6),eif=0),
 b('M',"Neanche un consiglio?",M=dict(lid=0,brows=(.5,-.2)),eif=0),
 b('S',"Neanche uno!",S=dict(ANG,mood=.5),eif=0),
]),
('e','par',PA,'SNK',[
 b('S',"Mousse ai tre cioccolati. Bianco, al latte e fondente. Centocinquanta grammi per uno.",S=dict(OK,on='band',lid=.2),D=dict(on='beret'),it=dict(l=P('libroc',440,1238,s=1.1),b=P('bowl_',830,1240,lvl=.8,col2='#fff6e6')),chip=[('150 g','cioccolato bianco',1.6),('150 g','al latte',2.4),('150 g','fondente',3.1)],M=dict(blink=1,mood=.1),nz=1),
 b('S',"Panna semimontata. Semi. Montata a metà. Quale metà?",S=dict(lid=0,brows=(.6,-.3),mood=-.1),nochip=1),
 b('M',"Non dire niente. Non dire niente.",M=dict(blink=1,mood=-.4,brows=(.3,-.4),L=(-60,-400),R=(60,-400)),nochip=1),
 b('-',1.8,nochip=1,shake=1,S=dict(SHK,on='choco'),it=dict(q=P('splat',330,900,bk=1),w=P('splat',940,860,bk=1,s=.8)),big=('BRRRRRZ!',1200,240,190),fx=[('scratch',0,.9),('scratch',.4,.9),('low',.6,1.),('whoosh',1.0,.8)],mus=None,M=dict(wide=1.3)),
 b('D',"Io non lecco niente. È cioccolato.",nochip=1,D=dict(lid=.3)),
 b('-',1.1,nochip=1,big=('TOC TOC!',700,250,170),fx=[('thud',0,.8),('thud',.3,.8)],look=dict(S=(.9,0),D=(.8,0))),
]),
('f','par',PG,'SNK',[
 b('J',"Bonsoir. Sono il portiere. Sento un rumore terribile.",J=dict(mood=-.3,brows=(.2,.2)),S=dict(on='choco',wide=1.2),M=dict(blink=1,mood=-.2),D=dict(on='beret'),it=dict(q=P('splat',330,900,bk=1))),
 b('S',"È la panna.",S=dict(mood=.7,sweat=1)),
 b('J',"In Francia, monsieur, la panna non urla.",J=dict(lid=.35)),
 b('S',"Ho fatto un disastro.",S=dict(SADD),mus='LUL'),
 b('M',"Posso girarmi?",M=dict(mood=.3,brows=(.5,-.2))),
 b('S',"No. Sì. Aiuto.",S=dict(brows=(.6,-.4))),
 b('-',1.4,M=dict(blink=None,wide=1.4,mood=0),fx=[('tick',.4,.5),('tick',.8,.5)],mus=None),
 b('M',"La mousse è venuta perfetta. Peccato che sei tu.",M=dict(wide=1,mood=.9,lid=.15,brows=(.2,0),L=(-130,-335),R=(130,-335)),mus='VAL'),
]),
('g','par',PG,'VAL',[
 b('M',"Allora, insieme. La panna si ferma quando è morbida. Così.",M=dict(HAP,R=(160,-430)),S=dict(on='band',mood=.8),it=dict(b=P('bowl_',255,1240,lvl=.9,col2='#ffffff')),chip=[('190 ml','panna per ogni strato',.8),('morbida','non montata del tutto',2.2)],sera=1,D=dict(on='beret'),nz=1),
 b('M',"Prima lo strato fondente, poi il latte, poi il bianco. E tanta pazienza, in frigo.",nc=1,M=dict(R=(130,-335)),it=dict(b=P('mousse',255,1238)),chip=[('1','fondente',.6),('2','al latte',1.7),('3','bianco',2.5),('in frigo','tra uno strato e l\'altro',3.7)],sera=1),
 b('S',"La pazienza dove si compra?",nochip=1,S=dict(brows=(.5,-.2)),sera=1),
 b('J',"Posso aspettare anch'io?",nochip=1,J=dict(mood=.8,brows=(.6,-.2)),sera=1),
 b('D',"Si è seduto. Non se ne va più.",nochip=1,D=dict(lid=.35),sera=1),
]),
('h','bal',dict(M=60,S=400,J=735,D=1010),'VAL',[
 b('J',"Madame. Io vivo a Parigi da sessant'anni. Questa è la cosa più buona che ho mai mangiato.",J=dict(mood=.5,tear=0,brows=(.6,-.4)),it=dict(c=P('candele',230,1238),m=P('mousse',560,1238,s=.8)),D=dict(on='beret'),fx=[('harp',0,.5)],M=HAP,S=HAP,tx=1130),
 b('M',"È una ricetta di casa mia.",M=dict(mood=1),tx=1130),
 b('S',"Miriam, volevo una serata perfetta. Ho bruciato la sorpresa.",S=dict(SADD),mus='LUL',tx=1130),
 b('M',"Amore, mi hai portata fino a Parigi per cucinare insieme. Come a casa.",M=dict(mood=.9,brows=(.4,-.1)),S=dict(mood=.3),tx=1130),
 b('S',"Però con la torre.",S=dict(mood=.9,brows=(.3,0)),tx=1130),
 b('M',"Però con la torre.",tx=1130),
 b('-',2.0,S=dict(blink=1,dx=-45,tilt=-.12),M=dict(blink=1,dx=45,tilt=.12),it=dict(h=P('cuore',230,860)),fx=[('harp',.1,.8),('pop',.4,.5),('pop',.8,.5)],mus='VAL',z=(230,960,1.7),tx=1130,J=dict(blink=1)),
 b('D',"Un po' di riservatezza.",D=dict(blink=1),J=dict(blink=None),S=dict(blink=None,dx=0,tilt=0),M=dict(blink=None,dx=0,tilt=0),it=dict(h=None),tx=1130),
 b('S',"Miriam... c'è solo un problema.",S=dict(sweat=1,mood=.1,brows=(.6,-.3)),D=dict(blink=None),mus=None,tx=1130),
 b('M',"Quale?",M=dict(brows=(.5,0),mood=.3),tx=1130),
 b('S',"Per il ritorno ho preso il treno. Sono ventisei ore.",S=dict(mood=.7),tx=1130),
 b('M',"Ventisei ore?! Ma Seby!",M=dict(ANG,wide=1.3),shake=1,fx=[('thud',0,.7)],mus='SNK',tx=1130),
 b('J',"Allora resto, a finire la mousse.",J=dict(mood=1,lid=.2),tx=1130),
]),
('z',None,{},'VAL',[]),
]
OPT=dict(a=dict(noap=1),b=dict(noap=1),c=dict(noap=1),d=dict(noap=1),e=dict(noap=1),f=dict(noap=1),h=dict(noap=1))
META=dict(cols=('#c8375a','#d3486a'),who='SMJD',ttl=[('SAN VALENTINO A PARIGI',170,140),('BONJOUR, SEBY!',350,200)],rt='La ricetta di San Valentino',ric=['Mousse ai tre cioccolati'],next='Prossimo episodio: 28 febbraio',tm='VAL')
END="La mousse ai tre cioccolati è nel mio libro, Le ricette di Miriam. Buon San Valentino!"
V=dict(S=6,M=1,H=2,J=5)
