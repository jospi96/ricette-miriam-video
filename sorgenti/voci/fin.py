"""Controllo finale: python fin.py lista.json  [[file,testo],...]  (venv vx). Segnala frasi tagliate o parole mangiate."""
import sys,json,re,difflib
from ph import seq
S=[('gli','ʎi'),('gn','ɲ'),('sci','ʃi'),('sce','ʃe'),('cchi','ki'),('chi','ki'),('che','ke'),('ghi','ɡi'),('ghe','ɡe'),('qu','kw'),('ci','tʃi'),('ce','tʃe'),('gi','dʒi'),('ge','dʒe'),('c','k'),('g','ɡ'),('z','ts'),('h','')]
def g2p(w):
    w=re.sub('[àá]','a',re.sub('[èé]','e',w.lower())).replace('ì','i').replace('ò','o').replace('ù','u'); w=re.sub(r'[^a-z]','',w)
    for a,b in S: w=w.replace(a,b)
    return re.sub(r'(.)\1+',r'\1',w)
E_={'ɐ':'a','ɑ':'a','ɨ':'i','ɹ':'r','ʲ':'','ʕ':'','̃':'','ʌ':'a','ʃ':'ʃ','ɛ':'e','ɔ':'o','æ':'e','ɪ':'i','ʊ':'u','ɾ':'r','ː':'','u':'o','ə':'e','g':'ɡ','j':'i','w':'u'}
nz=lambda s:re.sub(r'(.)\1+',r'\1',''.join(E_.get(c,c) for c in s).replace('dz','ts'))
def check(f,x):
    h=nz(''.join(p for p,_ in seq(f)[0])); W=[nz(g2p(w)) for w in re.findall(r"[\w']+",x)]; t=''.join(W); r=difflib.SequenceMatcher(None,t,h,autojunk=False).ratio(); l=W[-1] if len(W[-1])>3 else ''.join(W[-2:])
    e=difflib.SequenceMatcher(None,l,h[-len(l):],autojunk=False).ratio(); v=h[-1:]==t[-1:] or (h[-1:] in 'aeio' and t[-1:] in 'aeio') or (e>=.85 and r>=.8)
    return r,e,v and e>=.6 and r>=.7,h
if __name__=='__main__':
    for f,x in json.load(open(sys.argv[1])):
        r,e,ok,h=check(f,x); 
        if not ok or '-v' in sys.argv: print('OK ' if ok else 'NO ',f,round(r,2),round(e,2),x[-30:],'|',h[-24:],flush=True)
    print('fine')
