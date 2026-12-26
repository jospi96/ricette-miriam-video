import sys,json,datetime as dt,glob; sys.path.insert(0,'voice'); from eps2 import EPS
D=[(1,x) for x in(9,13,16,20,23,27,30)]+[(2,x) for x in(3,6,10,13,17,20,24,27)]+[(3,x) for x in(3,6,10,13,17)]+[(3,x) for x in(20,24,27)]+[(4,x) for x in(3,7,10,17,21,24)]+[(5,x) for x in(1,8,12,15,22,29)]+[(6,x) for x in(5,12,19,26,30)]
assert len(D)==len(EPS)==40
G=['lunedì','martedì','mercoledì','giovedì','venerdì','sabato','domenica']; out=[]
for (e,d),(m,g) in zip(EPS.items(),D):
    q=dt.date(2027,m,g); assert q.weekday() in(2,5)
    t=f"{d['desc']}\n\n📖 Questa e altre 60 ricette sono nel libro \"Le ricette di Miriam\", su Amazon: https://amzn.eu/d/037oww7X\n\n{d['emo']} {d['name']}: https://lericettedimiriam.altervista.org/{d['slug']}/\n\n{d['tags']} #lericettedimiriam\n\nAnimazione e voci create con l'IA"
    out.append(dict(n=d['i'],id=e,titolo=' '.join(d['title'][:2]).strip(),ricetta=d['name'],file=glob.glob(f'serie/*_{e}.mp4')[0].replace('serie/','video/'),data=f'{q}T18:30:00+0{2 if q>=dt.date(2027,3,28) else 1}:00',giorno=G[q.weekday()],testo=t))
json.dump(out,open('calendario.json','w'),ensure_ascii=False,indent=1)
md="# Le ricette di Miriam: video per la pagina Facebook\n\nCartoni animati con Miriam, Seby e Stella. Verticali 1080x1920, con sottotitoli.\n\n- `video/`: i 40 episodi della serie\n- `primi-video/`: i 4 video usciti per primi\n- `calendario.json`: date e didascalie\n- `sorgenti/`: il codice che disegna e monta gli episodi\n\nLa colonna Data è l'uscita prevista, sempre alle 18:30.\n\n| N. | Titolo | Ricetta | Data | File |\n|---|---|---|---|---|\n"
for o in out: md+=f"| {o['n']} | {o['titolo'].capitalize()} | {o['ricetta']} | {o['giorno']} {o['data'][8:10]}/{o['data'][5:7]}/2027 | [{o['file'][6:]}]({o['file']}) |\n"
md+="\n## Didascalie\n\n"+''.join(f"### {o['n']}. {o['titolo'].capitalize()}\n\n```\n{o['testo']}\n```\n\n" for o in out); open('README.md','w').write(md)
for o in out: print(o['n'],o['giorno'],o['data'][:10],o['titolo'],'|',o['testo'].split('\n')[0])
