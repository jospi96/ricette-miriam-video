# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
from sfondi import carta,confetti
AR=dict(L=(-130,-335),R=(110,-340)); AM=dict(L=(-130,-335),R=(130,-335)); SU=dict(L=(-150,-620),R=(150,-620)); T_=lambda *a:[('tick',x,.6) for x in a]
K4=dict(S=-10,M=310,T=640,D=1010); G5=dict(S=-70,M=205,T=490,A=780,D=1100)
SC=[
('a','kit',K4,'VAL',[
 b('T',"Ragazzi, mi sposo!",T=dict(HAP,**SU),fx=[('harp',0,.8)]),
 b('M',"Totò! Che bello! E con chi?",M=dict(HAP,wide=1.3)),
 b('T',"Con Rosalia. L'ho conosciuta al supermercato. Volevamo lo stesso yogurt.",T=dict(mood=1,**AR),nz=1),
 b('S',"E chi l'ha preso?",S=dict(brows=(.5,0))),
 b('T',"Lei. È lì che ho capito.",T=dict(brows=(.4,-.2),mood=.9)),
 b('M',"E quando vi sposate?",M=dict(wide=1.1)),
 b('T',"Sabato. La sala era in offerta.",T=dict(lid=.2)),
 b('D',"L'amore vero ha lo sconto.",D=dict(lid=.3)),
 b('T',"Miriam, la torta la fai tu? Tre piani!",T=dict(HAP,L=(-50,-440),R=(50,-440))),
 b('M',"Certo! E Seby la porta.",M=HAP),
 b('-',1.4,look=dict(S=(0,0),M=(-.8,0),T=(-.8,0),D=(-.8,0)),fx=T_(.2,.7),mus=None,S=dict(wide=1.3,mood=.2)),
 b('D',"Ecco il problema.",D=dict(lid=.4),mus='SNK'),
]),
('ttl',None,{},'VAL',[]),
('b','noz',dict(S=130,M=450,D=1000),'VAL',[
 b('M',"Seby, piano. È l'unica cosa che ti ho chiesto.",M=dict(wide=1.2,mood=-.1),S=dict(on='bow',L=(-60,-430),R=(170,-430)),D=dict(on='bow'),it=dict(t=P('tnozze',760,1238,s=.95)),nz=1),
 b('S',"Tranquilla. Ho le mani di un chirurgo.",S=dict(HAP)),
 b('D',"C'è un gradino.",D=dict(wide=1.3)),
 b('S',"Quale grad...",S=dict(brows=(.5,0)),mus=None),
 b('-',1.9,big=('PATAPUM!',960,280,230),it=dict(t=P('tnozze',760,1238,giu=1)),shake=1,fx=[('whoosh',0,.8),('thud',.3,1.),('low',.3,.9),('scratch',.6,.6)],S=dict(SHK,**SU),M=dict(SHK,**SU),D=dict(wide=1.6)),
 b('-',1.4,fx=T_(.2,.7,1.1),look=dict(S=(.8,.5),M=(.8,.5),D=(-.8,.4)),S=AR,M=AM),
 b('S',"Il piano terra si è salvato.",S=dict(mood=.2,brows=(.5,-.3))),
 b('M',"Seby. La cerimonia è tra un'ora.",M=dict(lid=.4,mood=-.6),mus='SNK'),
]),
('c','kit',K4,'TAR',[
 b('M',"Una torta in meno di un'ora. Serve qualcosa di velocissimo.",M=dict(ANG,mood=0),S=dict(on='bow',sweat=1),T=dict(dy=900),D=dict(on='bow'),nz=1),
 b('S',"Una torta di croccantini?",S=dict(brows=(.5,-.2))),
 b('M',"Lo yogurt! Come quando si sono conosciuti. Torta allo yogurt!",M=dict(HAP,wide=1.3,**SU),fx=[('ding',0,.6),('harp',.2,.5)],nz=1),
 b('M',"Quattro uova, quattro vasetti di yogurt, quattro cucchiai di zucchero e quattro di fecola.",M=dict(OK,**AM),it=dict(w=P('bowl_',470,1240,lvl=.7)),chip=[('4','uova',.2),('4 vasetti','yogurt alla vaniglia',1.0),('4 cucchiai','di zucchero',2.6),('4 cucchiai','di fecola di patate',3.8)],nz=1),
 b('S',"Quattro, quattro, quattro e quattro. Questa la so anche io!",S=dict(HAP,sweat=0),nochip=1,nz=1),
 b('M',"Mezz'ora a centottanta gradi. Forza!",nc=1,it=dict(w=P('oven',470,1240)),chip=[('180°','30-40 minuti',.2)]),
 b('S',"E i tre piani?",S=dict(brows=(.5,0)),nochip=1),
 b('M',"Tre teglie. Una grande, una media, una piccola.",nochip=1),
 b('D',"E la quarta per il cane.",D=dict(brows=.7),nochip=1),
]),
('d','noz',dict(S=-70,T=210,A=500,E=790,D=1100),'SNK',[
 b('T',"Ma dove sono? La torta non arriva!",T=dict(SHK,on='bow',sweat=1),S=dict(dy=900),E=dict(lid=.3),D=dict(on='bow'),A=dict(L=(-40,-430),R=(40,-430))),
 b('A',"Tranquillo, amore. Io ti sposo anche senza torta.",A=dict(mood=.9),nz=1),
 b('E',"Io no.",E=dict(lid=.4)),
 b('T',"Lei è l'invitata, signora!",T=dict(brows=(.5,.1))),
 b('E',"Appunto. Vengo per la torta.",E=dict(mood=.1)),
 b('D',"Una donna coerente.",D=dict(brows=.5)),
 b('T',"Rosalia, devo dirti una cosa. L'abito l'ho preso a noleggio. Scade alle sei.",T=dict(sweat=1,mood=0),nz=1),
 b('A',"Anche il mio.",A=dict(HAP)),
 b('T',"Ti amo.",T=dict(HAP,sweat=0,L=(-50,-440),R=(50,-440)),mus='LUL'),
]),
('e','noz',G5,'TAR',[
 b('S',"Eccola! Fermi tutti! Arriva la torta!",S=dict(HAP,on='bow'),M=dict(HAP,on='flower'),T=dict(on='bow'),D=dict(on='bow'),it=dict(t=P('ycake',490,1238,n=1)),fx=[('harp',0,.8)],nz=1),
 b('M',"Seby, ferm... il gradino!",M=dict(SHK,R=(-170,-560))),
 b('-',1.5,S=dict(wide=1.4,L=(-150,-560),R=(150,-560),tilt=.15),fx=[('whoosh',0,.8)]+T_(.6,1.0),mus=None,z=(-40,965,1.7)),
 b('S',"Visto. Scavalcato.",S=dict(HAP,tilt=0,lid=.2,**AR),fx=[('ding',.3,.6)],mus='TAR'),
 b('*',"Bravo!",who='MTA',M=dict(HAP,**SU),T=dict(HAP,**SU),A=dict(HAP,**SU)),
 b('A',"Ma questa... è allo yogurt!",A=dict(AM,wide=1.4,brows=(.6,-.2)),T=AR,M=AM),
 b('T',"Alla vaniglia. Come il primo giorno.",T=dict(brows=(.5,-.3),mood=.9),mus='LUL'),
 b('A',"Quel giorno te l'avevo rubato, lo yogurt.",A=dict(mood=.6,lid=.1)),
 b('T',"Lo so. Era scaduto. Non volevo dirtelo.",T=dict(mood=.8)),
 b('A',"Totò!",A=dict(SHK),mus='SNK'),
 b('T',"Però sei ancora viva! È destino!",T=HAP),
]),
('f','noz',G5,'VAL',[
 b('T',"Rosalia, vuoi tu dividere con me tutti gli yogurt della vita?",T=dict(HAP,on='bow',L=(-50,-440),R=(50,-440)),S=dict(on='bow'),M=dict(on='flower'),D=dict(on='bow'),it=dict(t=P('ycake',490,1238,n=1)),nz=1),
 b('A',"Sì. Ma il cucchiaino lo tengo io.",A=dict(HAP,brows=(.4,-.1))),
 b('*',"Viva gli sposi!",who='SMTA',big=('VIVA GLI SPOSI!',960,130,150),ink=confetti,S=dict(HAP,**SU),M=dict(HAP,**SU),T=dict(HAP,**SU),A=dict(HAP,**SU),fx=[('harp',0,.9),('bark',.6,.5)],mus='TAR'),
 b('M',"Il bouquet! Chi lo prende?",M=dict(AM,mood=1),S=AR,T=AR,A=dict(R=(160,-600))),
 b('-',1.5,big=('FIUUU!',960,260,190),fx=[('whoosh',0,.8),('munch',.8,.8)],look=dict(S=(.9,-.5),M=(.9,-.5),T=(.9,-.5),A=(.9,-.5)),D=dict(mouth_=.5),mus=None),
 b('D',"Rose. Un po' secche.",D=dict(mouth_=.1,tongue=1,on='flower'),mus='SNK'),
 b('S',"Miriam, tu mi risposeresti?",S=dict(brows=(.5,-.3),mood=.5),mus='LUL'),
 b('M',"Certo, amore. Ma la torta la porto io.",M=dict(HAP,lid=.15)),
]),
('z',None,{},'VAL',[]),
]
OPT=dict(a=dict(noap=1),b=dict(noap=1),e=dict(noap=1),f=dict(noap=1),c=dict())
META=dict(cols=('#d98aa8','#e39ab6'),who='SMTAD',ttl=[('IL MATRIMONIO',165,190),('DI TOTÒ',350,230)],rt='La torta degli sposi',ric=['Torta allo yogurt'],next='Prossimo episodio: Miriam cucina in spiaggia',tm='VAL')
END="La torta allo yogurt è nel mio libro, Le ricette di Miriam. Quattro, quattro, quattro e quattro!"
V=dict(S=6,M=1,T=8,A=2,E=4)
