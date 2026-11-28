import sys, time
from padic import S, val
p=int(sys.argv[1]); rs=[int(x) for x in sys.argv[2].split(',')]; A=int(sys.argv[3]) if len(sys.argv)>3 else 2; B=int(sys.argv[4]) if len(sys.argv)>4 else 1
for r in rs:
    t=time.time(); M=3*r+12
    hi=S(p**r,p,M,A,B); lo=S(p**(r-1),p,M,A,B); d=(hi-lo)%p**M; v=val(d,p,M)
    lead = (d//p**(3*r)) % p**6 if isinstance(v,int) else 0
    print(f"A{A}B{B} p={p} r={r} v={v} need={3*r+3} D/p^3r mod p^6 digits(base p, low first)={[ (lead//p**i)%p for i in range(6)]} t={time.time()-t:.1f}s", flush=True)
