M,S=1,6
EP={
'salmone':dict(
a1=(M,"Oggi facciamo il rotolo di patate e salmone!",1.05),a2=(S,"Il salmone?",.95),a3=(M,"Giù... le mani! Tutti e due!",.98),
b1=(M,"Due patate, a fettine sottilissime.",1.03),b2=(M,"Nella teglia: provola, pangrattato e grana padano.",1.05),b3=(M,"Poi le patate, il pesto di basilico, e adesso il salmone.",1.05),b4=(M,"Dov'è il salmone?!",1.05),
c1=(S,"È stata Stella!",1.08),c2=(S,"È la barba! Barba rosa. Va di moda.",1.03),c3=(M,"Seby!",1.0),c4=(S,"Va bene, confesso. Ne ho comprato un altro pacco.",1.05),
d1=(M,"Si arrotola tutto, e in forno a duecento gradi per mezz'ora.",1.05),d2=(M,"Ecco il rotolo! È buonissimo!",1.05),d3=(S,"Posso assaggiare?",1.0),d4=(M,"Chiediamo all'ispettrice.",1.0)),
'patatine':dict(
a1=(S,"Che bello! Un nuovo asciuga-capelli!",.95),a2=(M,"Seby... e tu, che te ne fai?",1.0),a3=(M,"È la friggitrice ad aria! Oggi facciamo le patatine.",.97),
b1=(M,"Sei patate a striscioline, in ammollo per quindici minuti.",1.05),b2=(S,"Quindici minuti? Io resisto dieci secondi!",1.05),b3=(M,"Le patate, Seby. Le patate!",1.0),b4=(M,"Si asciugano bene, un filo d'olio, e dentro a centottanta gradi per mezz'ora.",1.06),
c1=(S,"Sono pronte?",1.0),c2=(M,"No.",1.0),c3=(S,"E adesso?",1.0),c4=(M,"No!",1.0),
d1=(M,"Croccantissime! Un pizzico di sale, e a tavola!",1.05),d2=(S,"Faccio solo un assaggio di controllo.",1.03),d3=(M,"Seby! Quante ne hai controllate?",1.05),d4=(S,"Tutte. Sono tutte buone.",1.0),d5=(M,"Ne è rimasta una. A chi la do?",1.0),d6=(M,"E va bene. A Stella!",1.0)),
'tartufini':dict(
a1=(S,"Miriam! Il pan di Spagna è venuto un po' basso.",1.03),a2=(M,"Basso? Questo è un tappetino!",1.05),a3=(S,"È colpa di Stella! Ha abbaiato al lievito!",1.05),a4=(M,"Niente panico. Lo trasformiamo in tartufini!",1.05),
b1=(M,"Si sbriciola tutto.",1.0),b2=(M,"Due tazzine di caffè, e mezzo chilo di mascarpone.",1.05),b3=(S,"Due tazzine? Una è mia!",1.05),b4=(M,"Adesso si fanno le palline, e si rotolano nel cacao.",1.05),b5=(S,"Fatto! Fatto! Fatto! Fatto!",1.3),
c1=(M,"Stella, il cacao no! Ai cani fa male. Per te c'è il biscotto.",1.05),c2=(S,"Allora assaggio io!",1.05),c3=(S,"È un po' gommoso.",.95),c4=(M,"Seby... quella è la pallina di Stella.",1.0),
d1=(M,"Questi invece sono buonissimi!",1.05))}
OUT=(M,"Questa e altre sessanta ricette sono nel mio libro! Le ricette di Miriam.",1.05)
for e in EP: EP[e]['z1']=OUT
