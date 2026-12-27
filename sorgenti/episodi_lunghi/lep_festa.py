# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
from sfondi import carta,confetti
AR=dict(L=(-130,-335),R=(110,-340)); AM=dict(L=(-130,-335),R=(130,-335)); SU=dict(L=(-150,-600),R=(150,-600)); T_=lambda *a:[('tick',x,.6) for x in a]
K3=dict(S=130,M=545,D=960); K5=dict(G=-60,S=220,M=500,E=790,D=1100)
SC=[
('a','kit',K3,'TAR',[
 b('M',"Seby, domani è la Festa della mamma. Ho invitato la mia.",M=HAP,it=dict(r=P('rose',830,1238)),nz=1),
 b('S',"Ah. Io ho invitato la mia.",S=dict(brows=(.5,-.3),mood=.1)),
 b('-',1.4,look=dict(S=(.8,0),M=(-.8,0)),fx=T_(.2,.7),mus=None,S=dict(wide=1.3),M=dict(wide=1.3)),
 b('M',"Insieme?",M=dict(mood=-.3)),
 b('S',"Nella stessa cucina.",S=dict(mood=-.4,sweat=1)),
 b('D',"Io domani dormo dai vicini.",D=dict(lid=.35),mus='SNK'),
]),
('ttl',None,{},'TAR',[]),
('b','kit',K5,'SNK',[
 b('G',"Auguri a me! Dov'è la torta, BIIP?",G=dict(HAP,**SU),S=dict(on='bow',sweat=1),nz=1),
 b('E',"Buongiorno. Io ho portato il dolce. Quello vero.",E=dict(lid=.3,mood=.1),nz=1),
 b('G',"Quello vero? E gli altri che cosa sono, di plastica?",G=dict(AM,brows=(.5,.2),mood=.2),nz=1),
 b('E',"Dipende da chi li fa.",E=dict(lid=.45)),
 b('S',"Un caffè? Qualcuno vuole un caffè?",S=dict(HAP,wide=1.3)),
 b('*',"No!",who='GE',G=ANG,E=ANG,shake=1,mus=None,fx=[('thud',0,.7)]),
 b('M',"Facciamo così. Una gara! Un ciambellone a testa. Vince chi convince il giudice.",M=dict(HAP),G=dict(brows=(.3,.2),mood=.3),E=dict(brows=(.2,.2),mood=0),mus='TAR',nz=1),
 b('E',"E chi è il giudice?",E=dict(lid=.2)),
 b('-',1.4,D=dict(on='bow',brows=.7),fx=[('harp',0,.6),('bark',.4,.6)],z=(1060,985,1.7),mus=None,S=dict(sweat=0)),
 b('D',"Accetto. Con anticipo in biscotti.",D=dict(lid=.25),mus='SNK'),
]),
('c','kit',K5,'TAR',[
 b('G',"Ciambellone bicolore. Cinque uova: gli albumi a neve, i tuorli con lo zucchero.",G=dict(HAP,R=(160,-430)),D=dict(on='bow'),it=dict(w=P('bowl_',-60,1240,lvl=.7,s=.85),v=P('bowl_',790,1240,lvl=.4,s=.85,col2='#f6e3b4')),chip=[('5','uova',1.6),('2 bicchieri','di zucchero',4.0)],nz=1),
 b('E',"Io la farina la peso con lo sguardo.",E=dict(lid=.3),nochip=1),
 b('G',"E si vede.",G=dict(AM,lid=.35),nochip=1),
 b('M',"Due bicchieri e mezzo di farina, uno di latte, un po' d'olio e il lievito.",M=OK,nc=1,chip=[('2 e 1/2','bicchieri di farina',.3),('1 bicchiere','di latte',1.9),('1/4','di olio',2.7),('1 bustina','di lievito',3.3)],nz=1),
 b('G',"Metà nello stampo. E nell'altra metà, il cacao. Due cucchiai!",G=HAP,nc=1,chip=[('2 cucchiai','cacao amaro',2.4)],nz=1),
 b('E',"Io ne metto tre.",E=dict(brows=(.4,.1)),nochip=1),
 b('G',"Io quattro!",G=dict(ANG,mood=.3),nochip=1,mus='SNK'),
 b('E',"Cinque.",E=ANG,nochip=1),
 b('S',"Signore, è un ciambellone, non un'asta!",S=dict(SHK,**dict(L=(-150,-600),R=(150,-600))),nochip=1),
 b('-',1.7,nochip=1,big=('PUFFF!',960,260,220),shake=1,fx=[('whoosh',0,.9),('low',.1,.9)],S=dict(on='choco',wide=1.4,**AR),M=SHK,G=SHK,E=SHK,mus=None),
 b('S',"Il cacao è arrivato.",S=dict(mood=0),nochip=1,mus='SNK'),
]),
('d','kit',K5,'SNK',[
 b('M',"Quaranta minuti a centottanta gradi. In silenzio.",M=dict(ANG),S=dict(on='choco'),it=dict(w=P('oven',-60,1240,s=.9),v=P('oven',790,1240,s=.9)),chip=[('180°','per 40 minuti',.4)],D=dict(on='bow'),nz=1),
 b('G',"Mio nipote...",G=dict(mood=.6),nochip=1),
 b('E',"Quale nipote? Non ne abbiamo.",E=dict(lid=.35),nochip=1),
 b('G',"Appunto! E di chi è la colpa?",G=dict(ANG,mood=.4),nochip=1),
 b('E',"Su questo ha ragione.",E=dict(lid=.2,mood=.3),nochip=1),
 b('*',"Quando ci fate un nipotino?",who='GE',G=dict(HAP),E=dict(mood=.5,brows=(.4,0)),look=dict(G=(.8,0),E=(-.8,0),S=(0,0),M=(0,0)),nochip=1,mus=None),
 b('S',"Il forno! Controllo il forno!",S=dict(SHK,sweat=1),nochip=1,mus='SNK'),
 b('D',"Io valgo per due, comunque.",D=dict(lid=.3),nochip=1),
 b('G',"Lo sa che parla bene, per essere una suocera?",G=dict(mood=.8,lid=.2),nochip=1,nz=1),
 b('E',"Lei cucina quasi bene, per essere una consuocera.",E=dict(mood=.4,lid=.25),nochip=1,nz=1),
]),
('e','kit',K5,'TAR',[
 b('M',"Pronti! Stella, a te.",M=HAP,S=OK,G=HAP,D=dict(on='bow'),it=dict(w=P('ring',-60,1238),v=P('ring',790,1238)),fx=[('ding',0,.6)]),
 b('-',2.0,fx=[('munch',.2,.7),('munch',.6,.7),('munch',1.1,.7)],D=dict(mouth_=.4,tongue=1),mus=None,look=dict(S=(.9,0),M=(.9,0),G=(.9,0),E=(.9,0)),z=(1010,985,1.6)),
 b('D',"Il primo è buonissimo. Il secondo è buonissimo.",D=dict(mouth_=0,brows=.6)),
 b('D',"Senza cacao, spero. Io mangio solo la parte bianca.",D=dict(lid=.3)),
 b('S',"Allora, chi è che vince?",S=dict(wide=1.3)),
 b('D',"Decido domani. E dopodomani. E anche lunedì.",D=dict(tongue=1),mus='SNK'),
 b('M',"Aspettate. Sono uguali!",M=dict(wide=1.3,brows=(.5,0))),
 b('G',"Uguali?",G=dict(wide=1.3,mood=0)),
 b('E',"Identici.",E=dict(wide=1.3)),
 b('G',"Dove l'ha presa, la ricetta?",G=dict(lid=.2,brows=(.4,.2))),
 b('E',"Da un libro. E lei?",E=dict(lid=.2)),
 b('-',1.6,it=dict(l=P('libroc',60,1238,s=.8),k=P('libroc',930,1238,s=.8)),fx=[('thud',0,.6),('thud',.4,.6),('harp',.8,.6)],mus='LUL',S=SHK,M=SHK),
 b('M',"È il mio libro. Ce l'avete tutte e due?",M=dict(HAP,brows=(.5,-.3),tear=1),nz=1),
 b('G',"Certo. L'ha scritto mia figlia.",G=dict(mood=.9,brows=(.4,-.2))),
 b('E',"L'ha scritto mia nuora.",E=dict(mood=.6,brows=(.4,-.1))),
 b('S',"Mamma! L'hai detto con orgoglio!",S=dict(HAP,wide=1.3)),
 b('E',"Avevo un po' di cacao in gola.",E=dict(lid=.4,mood=.1),mus='SNK'),
]),
('f','kit',K5,'VAL',[
 b('G',"Consuocera, un brindisi. Alle mamme!",G=dict(HAP,R=(150,-560)),E=dict(mood=.5),S=HAP,M=dict(HAP,tear=0),D=dict(on='bow'),it=dict(w=P('ring',-60,1238),v=P('ring',790,1238),r=P('rose',480,1238)),nz=1),
 b('E',"Alle mamme. E a chi le sopporta.",E=dict(mood=.6,R=(150,-560)),nz=1),
 b('*',"Buona Festa della mamma!",who='SMGE',big=('AUGURI MAMME!',960,130,150),ink=confetti,S=dict(HAP,**SU),M=dict(HAP,**SU),fx=[('harp',0,.8),('bark',.6,.5)],mus='TAR'),
 b('E',"Però manca un po' di sale.",E=dict(lid=.35,mood=-.1,**AM),mus=None),
 b('G',"Nel ciambellone?! Ma BIIP!",G=dict(ANG,wide=1.3),shake=1,mus='SNK',M=dict(FLAT,**AM),S=dict(FLAT,**AR)),
]),
('z',None,{},'TAR',[]),
]
OPT=dict(a=dict(noap=1))
META=dict(cols=('#d0567a','#dc6a8c'),who='GSMED',ttl=[('MAMMA CONTRO SUOCERA',165,140),('LA GARA DEI DOLCI',345,175)],rt='La ricetta della gara',ric=['Ciambellone bicolore'],next='Prossimo episodio: Stella parla',tm='TAR')
END="Il ciambellone bicolore è nel mio libro, Le ricette di Miriam. Auguri a tutte le mamme!"
V=dict(S=6,M=1,G=3,E=4)
