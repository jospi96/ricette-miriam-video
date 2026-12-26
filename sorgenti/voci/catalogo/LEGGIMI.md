# Catalogo voci

Voci italiane inventate con VoxCPM2 a partire da una descrizione: non sono di persone reali.
Il modello ha licenza Apache 2.0, che permette l'uso commerciale. Nei video va scritto che la voce è generata con l'IA.

| File | Voce | Altezza misurata |
|---|---|---|
| donna-a | bassa | 171 Hz |
| donna-b | bassa, ritmo medio | 189 Hz |
| donna-c | bassa, lenta | 190 Hz |
| donna-i | medio-bassa, lenta | 201 Hz |
| donna-m | media, lenta | 214 Hz |
| donna-l | media | 218 Hz |
| donna-d | chiara e decisa. **Scelta per 21 News Calcio**: qui meglio non usarla per un personaggio | 229 Hz |
| donna-h | descritta come intensa e un po' roca | 244 Hz |
| donna-e | giovane | 246 Hz |
| donna-n | medio-acuta | 247 Hz |
| donna-o | acuta, veloce | 253 Hz |
| donna-g | descritta come profonda, ma è uscita acuta | 255 Hz |
| donna-f | descritta come narratrice calda, ma è uscita acuta | 257 Hz |
| uomo-documentario | narratore, dalla demo di VoxCPM2 | 112 Hz |
| uomo-seby-e | uomo maturo, rilassato | non misurata |

Le ha ascoltate solo Josuè, e non tutte: A, B, C, D, E e i due uomini.

## Come si usano

Servono Python, circa 8 GB di memoria più 8 GB di swap, e huggingface.co e *.hf.co sbloccati.

```
fallocate -l 8G /sw && chmod 600 /sw && mkswap /sw && swapon /sw
python3 -m venv vx && . vx/bin/activate
pip install torch==2.9.1 torchaudio==2.9.1 voxcpm soundfile
HF_HUB_DISABLE_XET=1 python -c "from huggingface_hub import snapshot_download as s; s('openbmb/VoxCPM2', local_dir='vxm')"
python parla.py donna-a "Seby! Stasera cucini tu!" prova.wav
```

- Tempo: circa 5-6 secondi di calcolo per ogni secondo di audio, più il caricamento del modello.
- Il seme (ultimo numero) cambia l'interpretazione: conviene provarne 2 o 3 e tenere la migliore.
- `testi.json` contiene ciò che dice ogni campione: serve al modello per imitarlo bene.
- Per molte battute è meglio caricare il modello una volta sola e ripetere `generate`.
- `leggero.py` carica il modello in poca memoria: senza, il processo viene chiuso.

## Ultima parola tagliata

VoxCPM2 a volte si ferma prima della fine della frase ("fortu...", "dist..."). `parla.py` lo evita da solo: fa leggere "Va bene." dopo la frase e lo toglie nella pausa (`intera.py`). Chi usa il modello da un altro programma può fare lo stesso:

```
from intera import con_coda, taglia
w = taglia(m.generate(text=con_coda(testo), ...), m.tts_model.sample_rate)   # None = pausa non trovata: cambia seme
```
