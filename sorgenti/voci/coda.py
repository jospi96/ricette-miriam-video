"""Prepara le liste di battute: N/<serie>_<ep>_<chiave>"""
import json; from eps2 import EPS; from lines import LINES; import lines2
F=['salmone','tartufini','fornelli']+list(EPS)[:7]; O=[]
def add(e,k,w,x): O.append(dict(e=e,k=k,w=w,x=x,g=0 if e in F else 1))
for e in ('salmone','tartufini'):
    for k,v in lines2.EP[e].items():
        if not(e=='tartufini' and k=='z1'): add(e,k,'M' if v[0]==1 else 'S',v[1])
for k,v in LINES.items(): add('fornelli',k,'M' if v[0]==1 else 'S',v[1])
for e,d in EPS.items():
    for sh in d['shots']:
        for j,x in enumerate(sh[3]):
            if x['w'] in 'SME': add(e,f'{sh[0]}{j}',x['w'],x['x'])
json.dump(O,open('coda.json','w'),ensure_ascii=False,indent=0)
from collections import Counter; print(Counter((o['w'],o['g']) for o in O)); [print(o) for o in O if o['w']!='M' and 'glutine' in o['x']]
