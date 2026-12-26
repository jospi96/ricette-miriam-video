import sys,time; from film import *; from PIL import Image
def q(n,cue,d): 
    s=[x for x in TL if x[0]==n][0]; return s[1]+s[3][cue][0]+d
S=eval(open('shots.txt').read()); ims=[]; t0=time.time()
for a in S: still(q(*a),'st/x.png'); ims.append(Image.open('st/x.png').convert('RGB').resize((432,768)))
print((time.time()-t0)/len(S))
for p in range(0,len(ims),8):
    g=Image.new('RGB',(432*4,768*2)); [g.paste(im,((i%4)*432,(i//4)*768)) for i,im in enumerate(ims[p:p+8])]; g.save(f'st/g{p//8}.jpg',quality=88)
