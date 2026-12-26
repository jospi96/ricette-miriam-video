import sys; from run import *
if __name__=='__main__':
    ids=list(map(int,sys.argv[1:]))
    with Pool(2) as p:
        for j in p.imap_unordered(f,[J[i] for i in ids],chunksize=1): print(j,flush=True)
