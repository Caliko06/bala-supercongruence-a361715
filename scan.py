# r=2 (and r=3) scan over many primes, parallel; prints p r v(D) and lambda=D/p^(3r+3) mod p
import sys
from multiprocessing import Pool
from padic import S, val
def primes(a,b):
    return [q for q in range(a,b) if q>1 and all(q%d for d in range(2,int(q**.5)+1))]
def job(pr):
    p,r=pr; M=3*r+6
    d=(S(p**r,p,M)-S(p**(r-1),p,M))%p**M; v=val(d,p,M)
    lam=(d//p**(3*r+3))%p if isinstance(v,int) and v>=3*r+3 else None
    return p,r,v,lam
if __name__=="__main__":
    lo,hi,r=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
    with Pool(8) as P:
        for p,r,v,lam in P.imap(job,[(q,r) for q in primes(lo,hi)]):
            flag="" if (isinstance(v,int) and v>=3*r+3) or not isinstance(v,int) else "  <<< FAIL"
            print(p,r,v,lam,flag,flush=True)
