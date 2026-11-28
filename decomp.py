import sys
from padic import fact_tables, val
def termf(n,p,M,A,B,T):
    Fu,Fv,iF,q=T
    def t(k):
        e=A*(Fv[n]-Fv[k]-Fv[n-k])+B*(Fv[n+k-1]-Fv[k]-Fv[n-1])
        if e>=M: return 0
        u=pow(Fu[n]*iF[k]*iF[n-k]%q,A,q)*pow(Fu[n+k-1]*iF[k]*iF[n-1]%q,B,q)%q
        return u*p**e%q
    return t
def vp(k,p):
    c=0
    while k%p==0: k//=p; c+=1
    return c
p=int(sys.argv[1]); r=int(sys.argv[2]); A=int(sys.argv[3]); B=int(sys.argv[4]); M=4*r+12
n=p**r; T=fact_tables(2*n,p,M); q=p**M
th=termf(n,p,M,A,B,T); tl=termf(n//p,p,M,A,B,T)
U=0; P=[0]*r
for k in range(1,n):
    if k%p: U=(U+th(k))%q
for k1 in range(1,n//p):
    P[vp(k1,p)]=(P[vp(k1,p)]+th(p*k1)-tl(k1))%q
tot=(U+sum(P))%q
print(f"A{A}B{B} p={p} r={r}: v(total)={val(tot,p,M)} v(U: p∤k)={val(U,p,M)} " + " ".join(f"v(P_j={j})={val(P[j],p,M)}" for j in range(r-1)), flush=True)
