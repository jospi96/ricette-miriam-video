# -*- coding: utf-8 -*-
from cen_t import P,b,HAP,FLAT,ANG,SHK,OK,SADD
K4=dict(S=-10,M=310,T=640,D=1010); K5=dict(S=-60,M=215,G=510,T=800,D=1110)
FE=P('festone',540,1130,bk=1); PA=lambda x=1010:P('pallon',x,1210,bk=1)
SC=[
('a','sal',K4,'SNK',[
 b('M',"Piano, piano. Mamma torna alle sei. Abbiamo quattro ore per torta, festoni e palloncini.",M=dict(HAP),S=dict(lid=.1),nz=1),
 b('S',"E se torna prima?",S=dict(brows=(.5,-.2),mood=0)),
 b('M',"Mia mamma non torna mai prima.",M=dict(mood=.8,lid=.2)),
 b('D',"Segnatevi questa frase.",D=dict(lid=.35)),
 b('T',"Io ho portato i palloncini. Ventidue. Tutti con scritto: Buon viaggio.",T=dict(HAP,R=(150,-560)),it=dict(p=PA(840)),fx=[('pop',.8,.5),('pop',1.2,.5)],nz=1),
 b('M',"Totò!",M=ANG),
 b('T',"Erano in offerta.",T=dict(mood=.2,brows=(.4,-.3),R=(110,-340))),
]),
('ttl',None,{},'TAR',[]),
('b','sal',K4,'TAR',[
 b('M',"Pan di Spagna. Sei uova: prima gli albumi a neve, poi i tuorli.",M=HAP,it=dict(p=PA(1240),b=P('bowl_',330,1240,lvl=.8)),chip=[('6','uova',.8),('prima','gli albumi a neve',1.7)]),
 b('M',"Un bicchiere e mezzo di zucchero, due di farina, dal basso verso l'alto.",M=OK,nc=1,chip=[('1 e 1/2','bicchieri di zucchero',.3),('2','bicchieri di farina',1.9)]),
 b('M',"E in forno a centottanta gradi, per mezz'ora abbondante.",nc=1,chip=[('180°','oltre 30 minuti',.9)],it=dict(b=P('oven',330,1240))),
 b('S',"Io monto i festoni!",nochip=1,S=dict(HAP,L=(-150,-620),R=(150,-620))),
 b('-',1.6,nochip=1,S=dict(on='mummy',wide=1.3,mood=-.2,L=None,R=None),fx=[('whoosh',0,.8),('scratch',.5,.6),('thud',1.0,.6)],big=('FRRRR!',560,300,170),mus=None),
 b('D',"È venuto bene, il pacco.",nochip=1,D=dict(brows=.6)),
 b('-',1.2,nochip=1,fx=[('tick',.1,.6),('tick',.3,.6),('tick',.5,.6)],big=('CLIC CLAC',1330,260,150),M=SHK,T=SHK,S=dict(wide=1.5),look=dict(S=(.9,0),M=(.9,0),T=(.9,0),D=(.9,0))),
]),
('c','sal',K5,'SNK',[
 b('G',"Ma chi BIIP ha lasciato la porta aperta?",G=dict(ANG,R=(170,-520)),S=dict(on='mummy',L=None,R=None,wide=1.4),M=SHK,T=SHK,it=dict(o=P('torta',215,1238,s=.8),p=PA(1290)),nz=1),
 b('-',1.3,cucu=1,mus=None,fx=[('tick',.2,.6),('ding',.5,.4)],look=dict(M=(0,0),T=(0,0))),
 b('D',"Lei mi piace.",D=dict(brows=.7)),
 b('G',"Che cosa ci fate, a casa mia?",G=dict(mood=-.2,brows=(.4,.1),R=(130,-335)),mus='SNK'),
 b('M',"Mamma! Noi... stavamo...",M=dict(sweat=1,mood=-.2,brows=(.5,-.3))),
 b('S',"Aggiustiamo il gas!",S=dict(mood=.8,wide=1.2)),
 b('G',"Vestito da uovo di Pasqua?",G=dict(lid=.35,mood=0)),
 b('T',"È la divisa nuova.",T=dict(OK,sweat=1)),
 b('G',"E questa torta?",G=dict(lid=.1),look=dict(G=(-.7,.7))),
 b('M',"È per... una signora. Che compie gli anni."),
 b('G',"Poveretta. E gliela fate così? Spostati, va', che la crema la faccio io.",G=dict(mood=.7,brows=(.3,0),lid=0,L=(-150,-520))),
]),
('d','sal',K5,'TAR',[
 b('G',"Mezzo litro di latte, con la buccia di limone. Tre tuorli, quattro cucchiai di zucchero, tre di amido.",G=HAP,M=dict(sweat=0,**OK),it=dict(k=P('crema',520,1240),o=P('torta',215,1238,s=.8),p=PA(1290)),chip=[('1/2 litro','latte e limone',.3),('3','tuorli',2.4),('4 cucchiai','di zucchero',3.2),('3 cucchiai','di amido di mais',4.6)]),
 b('G',"E si gira, si gira, si gira!",G=dict(R=(170,-430)),nochip=1),
 b('S',"Quanto si gira?",S=dict(brows=(.4,0)),nochip=1),
 b('G',"Finché non ti cade il braccio. E poi con l'altro, BIIP!",G=dict(ANG,mood=.4),nochip=1),
 b('M',"Mamma! C'è il cane.",M=dict(SHK),nochip=1),
 b('G',"Il cane ha sentito di peggio. Vive con Seby.",G=dict(mood=.8,lid=.3,brows=(0,0)),M=OK,nochip=1),
 b('D',"Confermo.",D=dict(lid=.3),nochip=1),
 b('G',"E quanti anni fa, questa signora?",G=dict(lid=0,brows=(.5,0)),nochip=1),
 b('S',"Settan...",S=dict(mood=.6),nochip=1,mus=None),
 b('M',"Pochissimi!",M=dict(SHK,mood=.6),nochip=1,fx=[('thud',0,.4)]),
 b('G',"Allora scrivici sopra trentanove. Fa sempre piacere.",G=dict(mood=1),it=dict(o=P('torta',215,1238,s=.8,cr=1,num='39')),fx=[('ding',1.1,.5)],nochip=1,mus='TAR'),
]),
('e','sof',dict(S=-60,M=250,T=560,D=860,G=1150),'SNK',[
 b('-',1.7,S=dict(on='party',dy=330),M=dict(dy=300),T=dict(on='party',dy=330),D=dict(dy=300,on='party'),G=dict(wide=1.1,brows=(.5,0)),it=dict(f=FE),fx=[('tick',.2,.5),('tick',.7,.5),('ding',1.1,.4)]),
 b('G',"Perché state dietro il divano?",G=dict(mood=0)),
 b('*',"Sorpresa!",who='SMT',big=('SORPRESA!',960,150,190),S=dict(HAP,dy=0,L=(-150,-620),R=(150,-620)),M=dict(HAP,dy=0,L=(-150,-600),R=(150,-600)),T=dict(HAP,dy=0,L=(-150,-620),R=(150,-620)),D=dict(dy=0,tongue=1,mouth_=.3),fx=[('harp',0,.8),('bark',.5,.6),('pop',.2,.7),('pop',.4,.7)],mus='TAR'),
 b('-',1.6,mus=None,look=dict(G=(-.9,.2)),fx=[('tick',.3,.5),('tick',.8,.5),('tick',1.3,.5)],S=dict(L=(-130,-335),R=(110,-340)),M=dict(L=(-130,-335),R=(130,-335)),T=dict(L=(-130,-335),R=(110,-340))),
 b('G',"Io lo sapevo.",G=dict(lid=.3,mood=.5)),
 b('M',"Da quando?",M=SHK),
 b('G',"Da lunedì. Me l'ha detto Concetta.",G=dict(lid=.1,mood=.8),mus='SNK'),
 b('M',"E hai fatto finta di niente? E ti sei fatta la torta da sola?",M=dict(wide=1.2,mood=-.2,brows=(.5,-.3))),
 b('G',"Tesoro. Cucinare con te è il regalo.",G=dict(mood=.8,brows=(.4,-.2),lid=0),mus='LUL',z=(1080,975,1.8)),
 b('-',1.7,M=dict(mood=.6,brows=(.5,-.3),tear=1),z=(250,970,1.8)),
 b('G',"E poi la crema tu la fai liquida.",G=dict(lid=.35,mood=.6),M=dict(tear=0,mood=0,lid=.3),mus='SNK'),
]),
('f','sal',K5,'VAL',[
 b('T',"Esprimi un desiderio!",T=dict(HAP,on='party'),S=dict(on='party'),D=dict(on='party'),G=HAP,M=HAP,it=dict(f=FE,o=P('torta',510,1238,cr=1,cand=1,num='39'),p=PA(1290))),
 b('-',1.2,G=dict(m=.4,blink=1),fx=[('whoosh',.2,.8)],it=dict(o=P('torta',510,1238,cr=1,cand=1,fire=0,num='39'))),
 b('-',1.2,it=dict(o=P('torta',510,1238,cr=1,cand=1,num='39')),G=dict(blink=None,wide=1.3,mood=0),fx=[('pop',0,.6),('pop',.1,.6),('pop',.2,.6)],mus=None),
 b('-',1.2,G=dict(blink=1,wide=1),fx=[('whoosh',.2,.9)],it=dict(o=P('torta',510,1238,cr=1,cand=1,fire=0,num='39'))),
 b('-',1.2,it=dict(o=P('torta',510,1238,cr=1,cand=1,num='39')),G=dict(blink=None,wide=1.4,mood=-.4,brows=(0,.4)),fx=[('pop',0,.6),('pop',.1,.6),('pop',.2,.6)],S=dict(sweat=1,mood=.3)),
 b('S',"Sono quelle dello scherzo. Le ho comprate io.",S=dict(mood=.9)),
 b('G',"Ma porca BIIP di una BIIP BIIP!",G=dict(ANG,wide=1.2,L=(-150,-600),R=(150,-600)),cucu=1,S=SHK,M=SHK,T=SHK,D=dict(wide=1.5),shake=1,nz=1),
 b('S',"Quello era il desiderio?",S=dict(sweat=1,mood=-.2)),
 b('G',"No, tesoro. Quello era per te.",G=dict(mood=1,lid=.25,L=(-130,-335),R=(130,-335),brows=(0,0)),mus='SNK'),
 b('D',"Quando compie gli anni, di nuovo?",D=dict(wide=1,brows=.7)),
 b('*',"Auguri, mamma!",who='SMT',big=('AUGURI!',960,130,170),S=dict(HAP,sweat=0),M=dict(HAP,L=(-150,-600),R=(150,-600)),T=HAP,G=HAP,fx=[('harp',0,.7),('bark',.7,.5)],mus='VAL'),
]),
('z',None,{},'TAR',[]),
]
SC[0][4][0]['T']=dict(mood=.6)
OPT=dict(a=dict(noap=1),c=dict(),e=dict(noap=1),f=dict(noap=1))
META=dict(cols=('#b0437a','#bd5088'),who='SMGTD',ttl=[('IL COMPLEANNO DI MAMMA',170,140),('SORPRESA!',350,230)],rt='Le ricette della festa',ric=['Pan di Spagna','Crema pasticcera'],next='Prossimo episodio: 14 febbraio',tm='TAR')
END="Il pan di Spagna e la crema sono nel mio libro, Le ricette di Miriam. Per le parolacce, chiedete a mia mamma!"
V=dict(S=6,M=1,G=3,T=8)
