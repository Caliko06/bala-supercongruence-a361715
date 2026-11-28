# Independent check: exact big integers via Apery recurrences (no p-adic tables, no binomial sums)
#  A361715: a(n) = (3 b(n) + b(n-1))/5 - C(2n-1,n),  b = A005258: (n+1)^2 b(n+1) = (11n^2+11n+3) b(n) + n^2 b(n-1)
#  A361713: a(n) = (u(n)+u(n-1))/3 - C(2n,n)^2/4,    u = A005259: (n+1)^3 u(n+1) = (34n^3+51n^2+27n+5) u(n) - n^3 u(n-1)
# formulas first validated against the defining sums for n<=150.
import sys
from math import comb
def seqs(N, which):
    b=[1, 3] if which==15 else [1,5]
    for n in range(1,N):
        if which==15: nxt=((11*n*n+11*n+3)*b[n]+n*n*b[n-1]); d=(n+1)**2
        else: nxt=((34*n**3+51*n*n+27*n+5)*b[n]-n**3*b[n-1]); d=(n+1)**3
        assert nxt%d==0; b.append(nxt//d)
    return b
def A15(n,b): x=3*b[n]+b[n-1]; assert x%5==0; return x//5-comb(2*n-1,n)
def A13(n,u): x=u[n]+u[n-1]; assert x%3==0; y=comb(2*n,n)**2; assert y%4==0; return x//3-y//4
b=seqs(151,15); u=seqs(151,13)
for n in range(1,151):
    assert A15(n,b)==sum(comb(n,k)**2*comb(n+k-1,k) for k in range(n))
    assert A13(n,u)==sum(comb(n,k)**2*comb(n+k-1,k)**2 for k in range(n))
print("Apery-recurrence formulas == defining sums for 1<=n<=150",flush=True)
def v(x,p):
    if x==0: return None
    c=0
    while x%p==0: x//=p; c+=1
    return c
for which,p,R in [(15,5,7),(15,7,5),(15,11,4),(15,13,4),(13,7,6),(13,11,5),(13,13,4)]:
    N=p**R; s=seqs(N+1,which); f=A15 if which==15 else A13
    vals=[f(p**r,s) for r in range(R+1)]
    for r in range(2,R+1):
        need = 3*r+3 if which==15 else 4*r+1
        print(f"A3617{which} p={p} r={r} v_p(a(p^r)-a(p^(r-1)))={v(vals[r]-vals[r-1],p)} need {need}",flush=True)
