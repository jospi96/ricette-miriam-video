# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
from sfondi import carta
ML=dict(M=230,S=880,D=1180); SICK=dict(lid=.35,mood=-.4,brows=(.3,-.3),wide=1.,L=(-60,-400),R=(60,-400))
K3=dict(S=130,D=960); KC=dict(S=60,C=700,D=1090)
BL=lambda on:P('bell',470,1170,on=on)
SC=[
('a','cam',ML,'LUL',[
 b('M',"Etciù! Trentotto e due.",M=dict(SICK),it=dict(t=P('termo',430,1090)),fx=[('whoosh',0,.6)],nz=1),
 b('S',"Tranquilla. Oggi alla cucina penso io.",S=dict(HAP,R=(60,-560))),
 b('M',"Adesso mi è salita a trentanove.",it=dict(t=P('termo',430,1090,s_='39,0')),fx=[('ding',1.0,.5)],M=dict(wide=1.2)),
 b('S',"Che cosa ti preparo?",S=dict(R=(110,-340))),
 b('M',"Una crema di zucca. È facile. Se hai bisogno, io suono il campanello.",it=dict(t=None,b=BL(0)),fx=[('pop',2.6,.5)],M=dict(wide=1.)),
 b('S',"E se hai bisogno tu?",S=dict(brows=(.5,0))),
 b('M',"Suono più forte.",it=dict(b=BL(1)),M=dict(mood=.3),fx=[('ring',.2,.6),('ring',.8,.6)]),
 b('D',"Io vado a nascondermi.",D=dict(lid=.35),it=dict(b=BL(0))),
]),
('ttl',None,{},'TAR',[]),
('b','kit',K3,'SNK',[
 b('S',"Allora. Un chilo di zucca pulita. Come si pulisce, una zucca?",S=dict(mood=.2,brows=(.5,-.2)),it=dict(z=P('zuccona',545,1238)),look=dict(S=(.7,.5))),
 b('S',"Ci sono! Con la spugna.",S=dict(HAP,R=(170,-520)),it=dict(s=P('sapone',300,1238)),fx=[('ding',0,.5),('pop',.9,.5)]),
 b('M',"Non con il sapone!",big=('DRIIIN!',1250,260,210),shake=1,fx=[('ring',0,.9),('ring',.6,.9)],S=dict(SHK,R=(110,-340)),look=dict(S=(0,-.9),D=(0,-.9)),mus=None),
 b('S',"Ma come fa?!",S=dict(wide=1.3),it=dict(s=None)),
 b('D',"Ti conosce.",D=dict(lid=.35)),
 b('-',1.2,big=('TOC TOC!',620,260,170),fx=[('thud',0,.8),('thud',.3,.8)],look=dict(S=(.9,0),D=(.8,0))),
]),
('c','kit',KC,'SNK',[
 b('C',"Buongiorno! Passavo per caso. Con le pantofole.",C=dict(HAP,R=(60,-560)),it=dict(z=P('zuccona',380,1238,s=.8))),
 b('S',"Signora Concetta, Miriam ha la febbre.",S=dict(mood=-.1)),
 b('C',"Lo so. Trentotto e due.",C=dict(lid=.3,R=(130,-335))),
 b('S',"Ma l'abbiamo misurata adesso!",S=SHK),
 b('C',"Appunto. Sono arrivata tardi.",C=dict(lid=0,brows=(.4,0))),
 b('D',"Lei sì che ha fiuto.",D=dict(brows=.6)),
]),
('d','kit',KC,'TAR',[
 b('M',"Olio, due spicchi d'aglio, e la zucca a dadini. Falla rosolare!",it=dict(p=P('potty',380,1240,col='#e8963c')),chip=[('1 kg','zucca a dadini',1.6),('2','spicchi d\'aglio',.7),('q.b.','olio',.2)],S=dict(OK,sweat=1),look=dict(S=(0,-.9),C=(0,-.9),D=(0,-.9)),fx=[('ring',0,.3)]),
 b('C',"Io ci metto la cannella.",C=dict(mood=.9,R=(60,-520)),nochip=1),
 b('M',"Niente cannella!",nochip=1,big=('DRIIIN!',1250,260,190),shake=1,fx=[('ring',0,.8),('ring',.5,.8)],S=SHK,C=dict(wide=1.4,mood=-.3)),
 b('C',"Ha pure l'udito buono, con la febbre.",nochip=1,C=dict(wide=1,lid=.35,R=(130,-335)),S=dict(wide=1)),
 b('M',"Poi acqua, sale, e venti minuti sul fuoco!",nc=1,chip=[('q.b.','acqua e sale',.3),('20 min','sul fuoco',1.6)],look=dict(S=(0,-.9),C=(0,-.9),D=(0,-.9)),fx=[('ring',0,.3)]),
 b('S',"Venti minuti. Che cosa può succedere, in venti minuti?",nochip=1,S=dict(HAP,sweat=0)),
 b('-',1.7,ink=carta('Tre minuti dopo'),mus=None,nochip=1,fx=[('tick',.2,.6),('tick',.7,.6),('tick',1.2,.6)]),
 b('-',2.6,nochip=1,it=dict(f=P('schiuma',120,1240),g=P('schiuma',1000,1250,s=.8)),S=dict(SHK,L=(-60,-690),R=(70,-690)),C=dict(on='phone',mood=1),D=dict(on='colander',wide=1.4),shake=1,big=('SPLASH!',800,200,170),fx=[('whoosh',0,.8),('low',.1,.8),('ring',.6,.6),('ring',1.4,.6),('bark',1.1,.6),('scratch',1.8,.5)],mus='SNK'),
 b('S',"La lavatrice! Il telefono! La zucca!",nochip=1,S=dict(sweat=1),nz=1),
 b('C',"Pronto? No, niente di grave. Sta solo allagando.",nochip=1,C=dict(lid=.2)),
 b('D',"Io non ho toccato niente. È caduto lui su di me.",nochip=1,D=dict(wide=1)),
]),
('e','kit',KC,None,[
 b('-',1.6,fx=[('tick',.3,.6),('tick',.8,.6),('tick',1.3,.6)],D=dict(on='colander'),it=dict(p=P('potty',380,1240)),S=dict(mood=-.1,brows=(.5,-.2)),look=dict(S=(0,-.9),C=(0,-.9),D=(0,-.9))),
 b('S',"Da quanto non suona?",mus=None,S=dict(wide=1.2)),
 b('C',"Da otto minuti.",mus=None,C=dict(mood=-.2)),
 b('S',"Miriam?",mus=None,S=dict(SADD,wide=1.3),z=(60,965,2.0)),
]),
('f','cam',dict(M=230,S=760,D=1160),'LUL',[
 b('-',2.0,M=dict(lid=1,mood=.4,blink=1,L=(-60,-400),R=(60,-400),tilt=.1),it=dict(b=BL(0)),S=dict(mood=-.2,brows=(.5,-.3)),D=dict(on='colander')),
 b('S',"Dorme.",S=dict(mood=.6,brows=(.2,0))),
 b('-',1.6,S=dict(dx=-130,L=(-170,-420)),it=dict(b=None),fx=[('pop',.6,.3)]),
 b('S',"Adesso, Stella, facciamo sul serio.",S=dict(dx=0,L=(-130,-335),mood=.5,brows=(0,.25))),
 b('D',"Agli ordini.",D=dict(brows=.5)),
]),
('g','kit',KC,'VAL',[
 b('-',1.9,S=dict(on='band',mood=.8,R=(150,-520)),it=dict(p=P('potty',380,1240)),chip=[('1','fuoco spento',.2)],D=dict(on='colander'),fx=[('ding',.1,.5)]),
 b('-',1.9,S=dict(dx=150,stir=1,mood=.9),chip=[('2','frulla la crema',.2)],fx=[('scratch',.2,.4),('scratch',.8,.4)]),
 b('-',1.7,S=dict(dx=0,stir=0,R=(110,-340)),it=dict(p=P('vassoio',400,1238)),chip=[('3','pulisci tutto',.2)],fx=[('harp',.2,.6)]),
 b('C',"Però. Bravo.",nochip=1,C=dict(brows=(.5,0),mood=.6)),
 b('S',"Non lo dica a nessuno.",nochip=1,S=dict(mood=.7,brows=(.4,-.2))),
 b('C',"E a chi vuole che lo dica?",nochip=1,C=dict(on='phone',lid=.25,mood=1),fx=[('ring',1.2,.3)]),
 b('D',"A tutto il palazzo.",nochip=1,D=dict(lid=.35)),
]),
('h','cam',ML,'LUL',[
 b('M',"Hai fatto tutto da solo?",M=dict(SICK,lid=.15,mood=.3),it=dict(v=P('vassoio',330,1130,s=.85)),S=dict(mood=.8),D=dict(on='colander')),
 b('S',"Io e Stella. Lei ha tenuto il colapasta.",S=dict(brows=(.3,0))),
 b('-',1.9,M=dict(chew=1,R=(50,-520)),fx=[('munch',.2,.5),('munch',.7,.5),('tick',1.3,.5)],mus=None,look=dict(S=(-.9,.1),D=(-.9,0)),z=(230,960,1.8)),
 b('M',"Seby... è buona.",M=dict(chew=0,mood=.8,lid=0,wide=1.2,R=(60,-400)),mus='LUL'),
 b('S',"Davvero?",S=dict(wide=1.3,mood=.8)),
 b('M',"Davvero. Manca solo un filo d'olio, a crudo.",M=dict(wide=1)),
 b('S',"Ce l'ho in tasca.",S=dict(wide=1,mood=1,R=(110,-460)),it=dict(v=P('vassoio',330,1130,s=.85,olio=1),o=P('oliera',610,1130,s=.8)),fx=[('ding',.6,.5)]),
 b('M',"Adesso sì che sono guarita.",M=dict(HAP)),
 b('S',"Et... et... etciù!",S=dict(blink=1,mood=-.3,brows=(.5,-.3)),mus=None,shake=1,fx=[('whoosh',1.0,.8)],M=SHK,D=dict(wide=1.4)),
]),
('i','cam',dict(S=230,M=880,D=1180),'SNK',[
 b('-',1.5,ink=carta('Il giorno dopo'),mus=None),
 b('-',1.4,S=dict(on='scarf',**SICK),it=dict(b=BL(1),t=P('termo',420,1090,s_='36,9')),big=('DRIIIN!',1250,250,190),fx=[('ring',0,.8),('ring',.6,.8)],M=dict(mood=.2,lid=.3)),
 b('S',"Miriam! Sto malissimo! Ho trentasei e nove!",S=dict(wide=1.2,brows=(.5,-.4)),fx=[('ring',2.4,.5)],nz=1),
 b('M',"Trentasei e nove è normale, amore.",M=dict(FLAT)),
 b('S',"Normale per te! Io sono delicato!",S=dict(mood=-.7)),
 b('D',"Agli uomini succede. Coraggio, Miriam.",D=dict(lid=.3)),
 b('M',"Ti preparo una crema di zucca. E niente campanello.",M=dict(HAP),it=dict(b=None),fx=[('pop',2.2,.5)],mus='TAR'),
]),
('z',None,{},'TAR',[]),
]
OPT=dict(a=dict(noap=1),f=dict(noap=1),h=dict(noap=1),i=dict(nocam=0))
META=dict(cols=('#4f8fb8','#5a9bc4'),who='SMCD',ttl=[('MIRIAM HA LA FEBBRE',170,150),('TRENTOTTO E DUE',350,200)],rt='La ricetta di oggi',ric=['Crema di zucca'],next='Prossimo episodio: 31 gennaio',tm='SNK')
END="La crema di zucca è nel mio libro, Le ricette di Miriam. Così facile che ci riesce perfino Seby!"
V=dict(S=6,M=1,C=3)
