# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
from sfondi import carta,confetti,zzz,onde,flash
AR=dict(L=(-130,-335),R=(110,-340)); AM=dict(L=(-130,-335),R=(130,-335)); SU=dict(L=(-150,-620),R=(150,-620)); T_=lambda *a:[('tick',x,.6) for x in a]
K3=dict(S=130,M=545,D=960); KS=dict(S=230,D=760); KX=dict(S=60,D=440,X=960)
SC=[
('a','kitn',K3,'LUL',[
 b('M',"Seby, vieni a letto. È mezzanotte.",it=dict(l=P('libroc',330,1238)),S=dict(lid=.35)),
 b('S',"Studio. Domani la pizza la faccio io, da solo, senza guardare.",S=dict(mood=.4,lid=.45),nz=1),
 b('M',"Allora imparala bene. Buonanotte!",M=dict(HAP)),
 b('S',"Seicento grammi di mix... quattrocento di acqua... sette di...",S=dict(lid=.7,mood=.1),M=dict(dy=900),nz=1),
 b('-',2.0,ink=zzz,S=dict(blink=1,tilt=.25),mus='LUL'),
 b('D',"Ha la faccia sulla farina. Quella stampata.",D=dict(lid=.3)),
 b('-',2.0,ink=flash('#ffe08a'),it=dict(l=P('libroc',330,1238,s=1.5)),fx=[('harp',0,.9),('whoosh',.5,.9),('whoosh',1.1,.9)],shake=1,mus=None,D=dict(wide=1.6)),
]),
('ttl',None,{},'LUL',[]),
('b','pag',KS,'SNK',[
 b('S',"Miriam? Hai cambiato la carta da parati?",S=dict(wide=1.3,brows=(.6,-.1),mood=0),nz=1),
 b('D',"Siamo a pagina quarantadue. Dentro.",D=dict(brows=.6)),
 b('S',"Stella! Ti sento pensare!",S=SHK),
 b('D',"E io ti vedo le righe addosso.",D=dict(lid=.3)),
 b('S',"Sono nel libro! Sono nel libro di Miriam!",S=dict(HAP,**SU)),
 b('D',"Bene. E come si esce?",D=dict(lid=0,wide=1.1)),
 b('S',"Dalla copertina?",S=dict(AR,brows=(.5,0),mood=.4)),
 b('-',1.4,big=('BLOB!',1300,300,200),fx=[('low',0,.9),('pop',.3,.8)],shake=1,S=SHK,D=dict(wide=1.5),look=dict(S=(.9,0),D=(.9,0)),mus=None),
]),
('c','pag',KX,'SNK',[
 b('X',"Chi osa camminare sulle mie pagine?",nz=1),
 b('S',"Io! Seby! E tu chi sei?",S=dict(SHK)),
 b('X',"Io sono Refuso. L'errore di stampa. Cambio le dosi, e rovino le cene.",X=dict(mood=1),nz=1),
 b('S',"Allora sei stato tu! Il sale nella torta!",S=dict(ANG)),
 b('X',"No. Quello eri tu.",X=dict(wide=.7)),
 b('D',"Confermo.",D=dict(lid=.35)),
 b('X',"Per uscire dovete completare la ricetta. Ma io mescolo i numeri!",X=dict(wide=1.2),nz=1),
 b('-',1.6,big=('SWIIISH!',960,250,180),fx=[('whoosh',0,.9),('whoosh',.4,.9),('whoosh',.8,.9)],shake=1,mus=None),
]),
('d','pag',KX,'TAR',[
 b('X',"Pizza senza glutine. Seimila grammi di farina!",chip=[('6000 g','mix per pizza',1.6)],nz=1),
 b('S',"Seimila... no! Sono seicento! Me lo ricordo!",S=dict(ANG,R=(150,-560)),nc=1,chip=[('600 g','mix per pizza',1.4)],fx=[('ding',1.4,.6)]),
 b('X',"Uffa. Quattrocento litri d'acqua!",nc=1,X=dict(wide=.7),chip=[('400 l','acqua',.8)]),
 b('D',"Io so nuotare. Tu no.",D=dict(brows=.6),nochip=1),
 b('S',"Millilitri! E tiepida!",S=dict(HAP,R=(150,-560)),nc=1,chip=[('400-450 ml','acqua tiepida',.3)],fx=[('ding',.3,.6)]),
 b('X',"Sette chili di lievito!",nc=1,X=dict(wide=1.2),chip=[('7 kg','lievito fresco',.3)]),
 b('S',"Sette grammi! Se no la pizza arriva al quinto piano!",S=dict(HAP),nc=1,chip=[('7 g','lievito fresco',.3)],fx=[('ding',.3,.6)],nz=1),
 b('X',"Impossibile. Hai studiato!",X=dict(wide=1.5),nochip=1,mus='SNK'),
 b('S',"Una pagina sola. Ma quella la so!",S=dict(mood=1,lid=.15),nochip=1),
 b('X',"Allora dimmi: quanto deve lievitare? Cinque minuti!",X=dict(wide=.8),nochip=1),
 b('S',"Quattro ore! Sotto il plaid!",S=dict(HAP,**SU),nc=1,chip=[('4 ore','sotto il plaid',.2)],fx=[('ding',.2,.6)]),
 b('-',2.0,it=dict(p=P('pizza',440,1238)),nochip=1,big=('PIZZA!',960,250,220),fx=[('harp',0,.9),('pop',.3,.7)],S=AR,X=dict(wide=1.6),mus='TAR'),
]),
('e','pag',KX,'LUL',[
 b('X',"Ho perso. Adesso cancellami pure.",X=dict(wide=.6,mood=-1),it=dict(p=P('pizza',440,1238)),nz=1),
 b('S',"Perché sei così cattivo?",S=dict(brows=(.5,-.2),mood=.1)),
 b('X',"Tutti mi correggono. Nessuno mi invita mai a cena.",X=dict(wide=.7),nz=1),
 b('S',"Io sbaglio tutti i giorni. E mi invitano lo stesso.",S=dict(mood=.6)),
 b('D',"È vero. Non si capisce perché.",D=dict(lid=.3)),
 b('S',"Tieni. Una fetta.",S=dict(HAP,R=(190,-480))),
 b('-',1.7,X=dict(wide=1.3),fx=[('munch',.2,.7),('munch',.6,.7),('munch',1.,.7)],mus=None),
 b('X',"È... corretta.",X=dict(wide=1.4),mus='VAL'),
 b('X',"Va bene, ti faccio uscire. Però ogni tanto fai ancora un errore. Per me.",nz=1),
 b('S',"Su questo puoi contarci.",S=dict(HAP)),
 b('-',1.9,ink=onde,fx=[('harp',0,.9),('whoosh',.5,.8)],mus=None),
]),
('f','kit',K3,'TAR',[
 b('M',"Seby! Hai dormito sul libro?",S=dict(blink=1,tilt=.2),it=dict(l=P('libroc',330,1238)),M=dict(wide=1.2)),
 b('S',"Miriam! Seicento, quattrocento, sette, quattro ore!",S=dict(SHK,blink=None,tilt=0,**SU),nz=1),
 b('M',"È la pizza! La sai a memoria!",M=dict(HAP,wide=1.3)),
 b('S',"L'ho imparata da dentro.",S=dict(AR,mood=.9,lid=.2,wide=1)),
 b('-',1.5,ink=carta('Quattro ore dopo'),mus=None,fx=T_(.2,.7)),
 b('M',"È buonissima! Non hai sbagliato niente!",M=HAP,it=dict(l=None,p=P('pizza',545,1238)),mus='VAL'),
 b('S',"Un errore l'ho fatto. L'avevo promesso.",S=dict(mood=.8,brows=(.4,-.2))),
 b('M',"Quale?",M=dict(brows=(.5,0))),
 b('S',"Ho invitato un amico.",S=HAP),
 b('-',1.5,big=('BLOB!',1300,300,190),fx=[('pop',0,.9),('low',.2,.6)],M=SHK,D=dict(wide=1.4),mus=None),
 b('D',"C'è una macchia di inchiostro sulla tovaglia. E sta masticando.",D=dict(lid=.3),mus='SNK'),
]),
('z',None,{},'TAR',[]),
]
OPT=dict(a=dict(noap=1),f=dict(noap=1))
META=dict(cols=('#c98a3a','#d59848'),who='SMXD',ttl=[('SEBY NEL LIBRO',170,190),('A PAGINA QUARANTADUE',360,150)],rt='La ricetta di oggi',ric=['Pizza senza glutine'],next='Prossimo episodio: Il ristorante di Seby',tm='LUL')
END="La pizza senza glutine è nel mio libro, Le ricette di Miriam. Non serve entrarci dentro: basta aprirlo!"
V=dict(S=6,M=1,X=5)
