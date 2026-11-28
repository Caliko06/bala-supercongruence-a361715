# Exact Taylor coefficients mu_j = lambda_j p^j of lambda(p t) = log(-Gamma_p(1+p t)), via the
# difference equation lambda(z+p)-lambda(z) = log(-prod_{i=1}^{p-1}(z+i)) solved with Bernoulli polys:
#   mu_j = (1/j) sum_{k>=j-1} b_k C(k,j-1) B_{k+1-j},  b_0=log(-(p-1)!), b_k=(-1)^{k+1} H^{(k)} p^k / k.
# Cross-checked against direct lambda(pn) = log((-1)^n prod_{i<=pn,p!|i} i) mod p^M.
from fractions import Fraction as Fr
from math import comb, factorial
import sys
def v(x,p):
    x=Fr(x)
    if x==0: return 10**9
    a,b=x.numerator,x.denominator; c=0
    while a%p==0: a//=p; c+=1
    while b%p==0: b//=p; c-=1
    return c
def bern(n):
    B=[Fr(0)]*(n+1); B[0]=Fr(1)
    for m in range(1,n+1):
        B[m]=-sum(comb(m+1,k)*B[k] for k in range(m))/(m+1)
    return B
BB=bern(80)
def plog(x,p,M):  # p-adic log of rational 1-unit x, returned as Fraction accurate mod p^M
    u=Fr(x)-1; assert v(u,p)>=1
    s=Fr(0); i=1; ui=u
    while i - v(i,p) < M+3:
        s+=(-1)**(i+1)*ui/i; i+=1; ui*=u
    return s
def mus(p,J=15,KMAX=45,M=30):
    H={k:sum(Fr(1,i**k) for i in range(1,p)) for k in range(1,KMAX+1)}
    b={0:plog(-factorial(p-1),p,M)}
    for k in range(1,KMAX+1): b[k]=(-1)**(k+1)*H[k]*Fr(p**k,k)
    mu={}
    for j in range(1,J+1):
        mu[j]=sum(b[k]*comb(k,j-1)*BB[k+1-j] for k in range(max(j-1,0),KMAX+1))/j
    return mu
def lam_direct(n,p,M):
    L=1
    for i in range(1,p*n+1):
        if i%p: L*=i
    L*=(-1)**n
    return plog(L,p,M)
if __name__=="__main__":
    for p in (5,7,11,13):
        mu=mus(p)
        # cross-check: sum_j mu_j n^j == lambda(pn) mod p^20
        for n in range(1,7):
            d=sum(mu[j]*n**j for j in mu)-lam_direct(n,p,25)
            assert v(d,p)>=12, (p,n,v(d,p))
        print(f"p={p}: theta_j=v(mu_j): "+" ".join(f"{j}:{v(mu[j],p) if v(mu[j],p)<10**8 else 'inf'}" for j in mu))
        # G_k(1) = k! [z^k] Lambda(z);  Lambda(pt)=exp(sum mu_j t^j) -> coeff c_k of t^k, G_k(1)=k! c_k / p^k
        K=12; c=[Fr(0)]*(K+1); c[0]=Fr(1)
        # exp via c' = mu' c  =>  k c_k = sum_{j} j mu_j c_{k-j}
        for k in range(1,K+1): c[k]=sum(j*mu[j]*c[k-j] for j in range(1,k+1))/k
        print("     v(G_k(1)), k=1..12:", [v(factorial(k)*c[k]/p**k,p) for k in range(1,K+1)])
