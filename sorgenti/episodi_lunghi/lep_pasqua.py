# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
from sfondi import carta,confetti
AR=dict(L=(-130,-335),R=(110,-340)); AM=dict(L=(-130,-335),R=(130,-335)); SU=dict(L=(-150,-620),R=(150,-620)); T_=lambda *a:[('tick',x,.6) for x in a]
K3=dict(S=130,M=545,D=960); K5=dict(S=-60,M=215,T=490,C=770,D=1090)
SC=[
('a','kit',K3,'TAR',[
 b('M',"Eccolo! L'uovo di Pasqua. Quattro chili di cioccolato.",M=dict(HAP,R=(170,-520)),it=dict(u=P('uovo',800,1238,s=.95)),fx=[('harp',0,.6)],nz=1),
 b('S',"È più alto di me.",S=dict(wide=1.3,mood=.6)),
 b('M',"Si apre domani, a pranzo, con tutti. Fino a domani nessuno lo tocca.",M=dict(ANG,mood=.1,R=(130,-335)),nz=1),
 b('S',"Nemmeno una carezza?",S=dict(brows=(.5,-.3),mood=.2)),
 b('M',"Seby.",M=dict(lid=.4)),
 b('D',"Io non lo tocco. Il cioccolato mi fa male. Voi non avete scuse.",D=dict(lid=.3)),
 b('S',"Buonanotte, uovo.",S=dict(mood=.9,R=(170,-430)),mus='LUL'),
]),
('b','kitn',K3,None,[
 b('-',1.7,ink=carta('Ore tre di notte'),mus=None),
 b('-',1.6,big=('CRAC!',1100,280,220),it=dict(u=P('uovo',800,1238,s=.95)),fx=[('thud',.2,1.),('scratch',.5,.6)],S=dict(dy=900),M=dict(dy=900),D=dict(dy=700),shake=1),
 b('-',1.5,it=dict(u=P('briciole',800,1238)),fx=[('whoosh',0,.6)]+T_(.6,1.1),S=dict(dy=900),M=dict(dy=900),D=dict(dy=700)),
]),
('ttl',None,{},'SNK',[]),
('c','kit',K3,'SNK',[
 b('M',"L'uovo! È sparito!",M=dict(SHK,**SU),it=dict(u=P('briciole',800,1238)),S=dict(on='notte'),shake=1,fx=[('low',0,.8)]),
 b('S',"Non sono stato io.",S=dict(SHK)),
 b('M',"Non ti ho ancora accusato.",M=dict(lid=.35,**AM)),
 b('S',"Mi porto avanti.",S=dict(mood=.4,wide=1,sweat=1)),
 b('M',"Tra due ore arrivano tutti. Serve un investigatore.",M=dict(wide=1.1,lid=0,mood=-.1)),
 b('-',1.5,D=dict(on='detective',brows=.7),it=dict(l=P('lente',1090,1238)),fx=[('harp',0,.6),('bark',.5,.6)],z=(960,985,1.7),mus=None),
 b('D',"Ispettrice Stella. Nessuno esca dalla cucina.",D=dict(lid=.3),mus='SNK'),
]),
('d','kit',K5,'SNK',[
 b('C',"Buona Pasqua! Ho saputo dell'uovo.",C=dict(HAP,R=(60,-560)),D=dict(on='detective'),it=dict(u=P('briciole',500,1238)),nz=1),
 b('M',"Concetta, è successo dieci minuti fa.",M=dict(wide=1.2,mood=0)),
 b('C',"Appunto. Ormai lo sanno anche al terzo piano.",C=dict(lid=.25,R=(130,-335))),
 b('D',"Sospettata numero uno. Sa troppo.",D=dict(brows=.5)),
 b('T',"Buona Pasqua! Io ho portato una colomba. Di gesso.",T=dict(HAP,R=(150,-520)),nz=1),
 b('M',"Totò, è un soprammobile.",M=FLAT),
 b('T',"Era in offerta.",T=dict(mood=.3,**AR)),
 b('D',"Sospettato numero due. Compra qualsiasi cosa. Potrebbe averlo rivenduto.",D=dict(lid=.3)),
 b('M',"Dove eravate, alle tre di notte?",M=dict(ANG)),
 b('T',"A letto.",T=OK),
 b('C',"Alla finestra.",C=dict(lid=.3)),
 b('S',"In piedi davanti al... cioè, a letto!",S=dict(SHK,sweat=1),look=dict(M=(-.9,0),T=(-.9,0),C=(-.9,0),D=(-.9,0))),
 b('-',1.3,mus=None,fx=T_(.2,.6,1.0),look=dict(S=(0,0),M=(-.9,0),T=(-.9,0),C=(-.9,0),D=(-.9,0)),z=(-40,965,1.9)),
 b('S',"Perché guardate tutti me?",S=dict(brows=(.6,-.4))),
]),
('e','kit',K5,'TAR',[
 b('M',"Intanto un dolce ci vuole lo stesso. Facciamo le ciambelle!",M=HAP,D=dict(on='detective'),S=dict(sweat=0),it=dict(w=P('bowl_',215,1240,lvl=.7)),fx=[('ding',.6,.5)],nz=1),
 b('M',"Quattrocento grammi di farina, mezzo chilo di patate lesse, due uova.",M=OK,chip=[('400 g','farina',.2),('500 g','patate lesse',1.4),('2','uova',2.8)],nz=1),
 b('M',"Zucchero, olio, limone e lievito. Due ore di riposo, poi si friggono.",nc=1,chip=[('100 g','zucchero',.2),('100 ml','olio',.8),('1 cubetto','lievito di birra',1.6),('2 ore','di riposo',2.3)],nz=1),
 b('-',1.4,it=dict(w=P('ring',215,1238,n=5)),fx=[('ding',.2,.6)],nochip=1),
 b('C',"Io le facevo più grandi.",C=dict(lid=.3),nochip=1),
 b('D',"Trovato un indizio. Impronta di pantofola. Quarantatré.",D=dict(brows=.6),nochip=1,mus='SNK'),
 b('S',"Mezza Italia porta il quarantatré!",S=dict(sweat=1,wide=1.3),nochip=1),
 b('D',"Con un coniglietto disegnato sopra?",D=dict(lid=.35),nochip=1),
 b('M',"Seby. Fammi vedere le pantofole.",M=dict(ANG,lid=.2),nochip=1,mus=None),
]),
('f','kit',K5,'SNK',[
 b('S',"Va bene, confesso! L'ho preso io! Ma non l'ho mangiato!",S=dict(SADD,**SU),D=dict(on='detective'),it=dict(w=P('ring',215,1238,n=5)),nz=1),
 b('M',"E allora dov'è?",M=dict(ANG)),
 b('S',"Alle tre avevo sete. Sono venuto a bere, l'ho visto e l'ho abbracciato.",S=dict(brows=(.6,-.4),L=(-60,-430),R=(60,-430),mood=.1),nz=1),
 b('T',"Hai abbracciato un uovo?",T=dict(wide=1.3,mood=.2)),
 b('S',"Era Pasqua! E lui... si è rotto.",S=dict(SADD),mus='LUL'),
 b('C',"Anche mio marito, quando l'ho abbracciato.",C=dict(lid=.25,mood=.8)),
 b('S',"Allora l'ho nascosto per ripararlo. Ho usato la colla.",S=dict(AR,brows=(.4,-.2))),
 b('M',"La colla?!",M=SHK,mus=None),
 b('S',"Quella di zucchero! L'ho letta nel tuo libro.",S=dict(mood=.6)),
 b('-',1.8,it=dict(u=P('uovo',640,1238,s=.8,wr=0),n=P('festone',540,1180,bk=1)),fx=[('harp',0,.8),('pop',.3,.6)],look=dict(M=(.8,.2),T=(.4,.3),C=(-.6,.3)),mus='VAL'),
 b('M',"Seby... è storto. È pieno di crepe.",M=dict(mood=.2,wide=1.2,brows=(.4,-.2))),
 b('S',"Ci ho messo tutta la notte.",S=dict(SADD)),
 b('M',"È bellissimo.",M=dict(HAP,brows=(.4,-.2))),
]),
('g','kit',K5,'TAR',[
 b('T',"E la sorpresa? Dentro c'era una sorpresa!",T=dict(HAP,R=(150,-560)),D=dict(on='detective'),it=dict(u=P('uovo',640,1238,s=.8,wr=0),w=P('ring',215,1238,n=5)),nz=1),
 b('S',"Ah. Quella non l'ho trovata.",S=dict(brows=(.5,-.3),mood=0)),
 b('-',1.4,look=dict(S=(.9,.1),M=(.9,.1),T=(.9,.1),C=(.9,.1),D=(0,0)),fx=T_(.3,.8),mus=None,z=(1060,985,1.7)),
 b('D',"Io indago. Non ho detto che sono innocente.",D=dict(lid=.35)),
 b('-',1.5,D=dict(on='crown',tongue=1,mouth_=.3),big=('TA-DÀ!',620,260,190),fx=[('harp',0,.8),('bark',.5,.6)],mus='TAR',S=SHK,M=SHK),
 b('M',"La coroncina! Era per te, Stella!",M=HAP,S=OK),
 b('D',"Caso chiuso.",D=dict(brows=.6)),
 b('*',"Buona Pasqua!",who='SMTC',big=('BUONA PASQUA!',960,130,150),ink=confetti,S=dict(HAP,**SU),M=dict(HAP,**SU),T=dict(HAP,**SU),C=dict(HAP,**SU),fx=[('harp',0,.8),('bark',.6,.5)]),
 b('S',"E se lo abbraccio ancora una volta?",S=dict(AR,brows=(.5,-.2),mood=.8),M=AM,T=AR,C=AM),
 b('*',"No!",who='MTC',M=ANG,T=SHK,C=SHK,shake=1,mus=None),
 b('-',1.4,big=('CRAC!',960,300,230),it=dict(u=P('uovo',640,1238,rotto=1)),fx=[('thud',.1,1.),('scratch',.3,.7)],shake=1,S=SHK,M=SHK),
 b('S',"Buona Pasqua...",S=dict(SADD),mus='SNK'),
]),
('z',None,{},'TAR',[]),
]
OPT=dict(a=dict(noap=1),c=dict(noap=1),b=dict(nocam=1))
META=dict(cols=('#7a5aa0','#8868b0'),who='SMTCD',ttl=[('PASQUA IN GIALLO',165,160),("IL FURTO DELL'UOVO",345,175)],rt='La ricetta di Pasqua',ric=['Ciambelle fritte'],next='Prossimo episodio: Seby nel libro',tm='SNK')
END="Le ciambelle fritte sono nel mio libro, Le ricette di Miriam. L'uovo abbracciatelo piano!"
V=dict(S=6,M=1,T=8,C=3)
