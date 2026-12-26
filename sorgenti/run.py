from film import *; from multiprocessing import Pool
J=[(round(s*FPS),round((s+D)*FPS),f'out/{i:02d}.mp4') for i,(n,s,D,T) in enumerate(TL)]
def f(j): render(*j); return j
if __name__=='__main__':
    with Pool(2) as p:
        for j in p.imap_unordered(f,sorted(J,key=lambda j:j[0]-j[1]),chunksize=1): print(j,flush=True)
    open('out/l.txt','w').write(''.join(f"file '{j[2][4:]}'\n" for j in J))
