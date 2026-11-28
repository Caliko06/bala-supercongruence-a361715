# Test the reduction: D_r = U_r + sum_K t_K(N)(exp(E(N,K))-1),  E cubic part = 3*g3*p^3*N*K*(3N-K)
# (A) v(U_r) ;  (B) v(S_w(N)) for N=p^m, S_w = sum_K t_K(N) K (3N-K) ; (C) v(D_r - U_r - 3 g3 p^3 N S_w(N))
import sys
from math import comb
from padic import fact_tables, val
def tf(n,p,M,T):
    Fu,Fv,iF,q=T
    def t(k):
        e=2*(Fv[n]-Fv[k]-Fv[n-k])+(Fv[n+k-1]-Fv[k]-Fv[n-1])
        if e>=M: return 0
        u=(Fu[n]*iF[k]*iF[n-k])**2*(Fu[n+k-1]*iF[k]*iF[n-1])%q
        return u*p**e%q
    return t
for p,R in [(5,6),(7,5),(11,4),(13,3),(17,3)]:
    M=6*R+10; q=p**M; T=fact_tables(2*p**R,p,M)
    # g3 mod p^M-ish: from log of C(2p^s,p^s)/C(2p^(s-1),p^(s-1)) is messy; use exact p-adic log of Gamma_p via ratio at level 1 is only mod p.
    x=comb(2*p,p)//2-1; g3=(x//p**3)*pow(6,-1,p)%p
    for r in range(2,R+1):
        n=p**r; N=n//p; th=tf(n,p,M,T); tl=tf(N,p,M,T)
        U=sum(th(k) for k in range(1,n) if k%p)%q
        D=(sum(th(k) for k in range(n))-sum(tl(k) for k in range(N)))%q
        Sw=sum(tl(K)*K*(3*N-K) for K in range(N))%q
        resid=(D-U-3*g3*p**3*N*Sw)%q
        print(f"p={p} r={r}: v(D)={val(D,p,M)} v(U_r)={val(U,p,M)} v(S_w(p^{r-1}))={val(Sw,p,M)} [need>={2*r+1}] v(D-U-3g3 p^3 N Sw)={val(resid,p,M)} [3r+3={3*r+3}]",flush=True)
