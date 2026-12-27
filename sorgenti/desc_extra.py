import subprocess as sp,re,sys
CR="Animazione e voci create con l'IA\nVoci: VoxCPM2 (Apache 2.0) e Pocket TTS di Kyutai (CC BY 4.0), con voci dal corpus VCTK (CC BY 4.0)\n"
LB='📖 Il libro "Le ricette di Miriam", 61 ricette, su Amazon: https://amzn.eu/d/037oww7X'
D=dict(
ladri=dict(t="La notte dei ladri di ricette 🔍 Quattro ricette siciliane dimenticate",s="Il quaderno della nonna Carmela perde una pagina ogni notte. L'ispettrice Stella interroga tutto il palazzo: a ogni piano un sospettato, un piatto siciliano antico e una bugia.",
 cap=[('a','La pagina che non c\'è'),('b','La guardia di notte'),('d','Zia Pina: macco di fave'),('f','Concetta: sarde a beccafico'),('r','I sospettati'),('g','La trappola'),('i','La mamma: pasta \'ncasciata'),('j','Totò confessa'),('k','La cantina'),('p','Il biancomangiare'),('q','L\'ultima pagina')],
 r="""🌿 MACCO DI FAVE (4 persone)
400 g di fave secche sgusciate, 1 mazzetto di finocchietto selvatico, olio, sale, pepe.
Fave a bagno per una notte. Poi circa 2 ore a fuoco basso, coperte d'acqua, schiacciandole finché diventano crema. Finocchietto, olio e pepe alla fine.

🐟 SARDE A BECCAFICO (4 persone)
600 g di sarde aperte a libro, 100 g di pangrattato tostato, 30 g di uvetta, 20 g di pinoli, aglio, prezzemolo, 1 arancia, alloro, olio, sale.
Farcire, arrotolare con la coda in su, mettere in teglia con le foglie di alloro, bagnare con il succo d'arancia. In forno a 180° per 15 minuti.

🍝 PASTA 'NCASCIATA (teglia grande, da festa)
600 g di pasta corta, 800 g di macinato, 750 ml di passata, 40 g di concentrato, 3 melanzane fritte, 4 uova sode, 200 g di caciocavallo, 150 g di salame, 150 g di piselli, 120 g di pecorino, pangrattato.
A strati, con il pangrattato sotto. 30 minuti in forno, coperta. Poi il grill, finché fa la crosticina.

🍮 BIANCOMANGIARE (4 persone)
500 ml di latte di mandorla, 100 g di zucchero, 50 g di amido di mais, buccia di limone.
Mescolare sul fuoco finché si addensa, versare nello stampo, in frigo almeno 3 ore.

⚠️ Il macco contiene fave: chi ha il favismo non deve mangiarlo.
⚠️ Allergeni nelle altre ricette: pesce, frutta a guscio, uova, latte, glutine. Controllate anche le etichette (il salame può contenerne altri).""",q="Quale ricetta di vostra nonna non volete perdere?",h="#ricettesiciliane #maccodifave #sardeabeccafico #biancomangiare"),
palazzo=dict(t="Il palazzo senza luce 🕯️ Tre ricette siciliane al buio",s="Salta la luce in tutto il palazzo. I frigoriferi si scongelano, la friggitrice è solo aria e la tavola finisce sul pianerottolo. Seby è convinto di essere stato lui. E non lo dice.",
 cap=[('a','Clic'),('b','Al buio'),('c','Il pianerottolo'),('n','L\'ascensore'),('f','Pane cunzato'),('g','Il segreto di Seby'),('h','Frascatula'),('i','Le storie'),('q','Il finale mancante'),('p','Le ombre'),('k','Pasta con le sarde a mare'),('l','La confessione'),('m','Torna la luce')],
 r="""🥖 PANE CUNZATO (2 persone)
1 filone di pane, 2 pomodori, 200 g di primosale, 8 filetti di acciuga, 4 cucchiai di olio, origano, sale.
Aprire il pane a metà, condire a crudo, chiudere e schiacciare un po'.

🌾 FRASCATULA (4 persone)
400 g di semola di grano duro, 1 mazzo di broccoletti, 1 mazzo di bietole, 1 mazzetto di finocchietto, olio, pecorino, pepe, sale.
Lessare le verdure in acqua salata. Nella stessa acqua versare la semola a pioggia, mescolando sempre, finché è densa. Olio, pepe e pecorino.

🍝 PASTA CON LE SARDE A MARE (cioè senza sarde)
2 mazzetti di finocchietto selvatico, 1 cipolla, 6 acciughe sott'olio, 1 bustina di zafferano, 1 manciata di pinoli, 1 di uvetta, mezzo bicchiere di vino bianco, 1 cucchiaio di concentrato, 40 ml di olio, 100 g di mollica tostata, pasta, sale, pepe.
Cuocere la pasta nell'acqua del finocchietto, condirla con il sugo e coprire di mollica.
Dosi dalla ricetta del Gambero Rosso: https://www.gamberorosso.it/notizie/ricette/pasta-con-le-sarde-senza-sarde-palermo/

⚠️ Allergeni: pesce, frutta a guscio, latte, glutine, solfiti (vino).""",q="Che cosa cucinereste se andasse via la luce?",h="#ricettesiciliane #panecunzato #frascatula #pastaconlesarde"))
for e in sys.argv[1:]:
    d=D[e]; o=eval(re.search(r'\[\(.*?\)\]',sp.run(['python3','lungo.py',e,'info'],capture_output=True,text=True).stdout).group(0)); T={x[0]:x[1] for x in o}
    C='\n'.join(f"{int(T[k])//60}:{int(T[k])%60:02d} {n}" for k,n in d['cap'])
    x=f"Titolo: {d['t']}\n\n{d['s']}\n\n{LB}\n\nCAPITOLI\n{C}\n\nLE RICETTE\n\n{d['r']}\n\n{d['q']} {'Scrivetela' if e=='ladri' else 'Scrivetelo'} nei commenti!\n\n{d['h']} #lericettedimiriam\n\n{CR}"
    assert len(d['t'])<=100 and len(x)<4990; open(f'lung/desc/descrizione_{e}.txt','w').write(x); print(C,len(x))
