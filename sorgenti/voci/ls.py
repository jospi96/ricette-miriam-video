"""python ls.py gruppo seme [rifai] -> lista per gv.py"""
import json,sys; g=int(sys.argv[1]); R=set(json.load(open('rifai.json'))) if len(sys.argv)>3 else None
json.dump([[f"N/{o['e']}_{o['k']}",o['x'].replace('Seby','Sebi') if (R is not None or g==1) else o['x']] for o in json.load(open('coda.json')) if o['w']=='M' and o['g']==g and (R is None or f"{o['e']}_{o['k']}" in R)],open(f'q{g}.json','w'),ensure_ascii=False)
