# Termwise check of Lemma A:  rho(N,K) - 1 == lambda3*p^3*Q3(N,K)  (mod p^(6+3s)),  v(log rho) >= m+3+2s
# rho = t_{pK}(pN)/t_K(N) exact; lambda3*p^3 from log(C(2pA,pA)/C(2A,A))/(6A^3), A=p^3 (error <= p^(theta5+6)).
from math import comb
from fractions import Fraction as Fr
def v(x,p):
    if x==0: return 10**9
    c=0
    while x%p==0: x//=p; c+=1
    return c
def plog(num,den,p,L):   # p-adic log of num/den (== 1 mod p), returned mod p^L as integer
    q=p**(L+8); x=num*pow(den,-1,q)%q; y=(x-1)%q; assert y%p==0
    s=0; yi=1
    for i in range(1,4*L+40):
        yi=yi*y%q
        if v(yi,p)-v(i,p) > L+2 and i>2: break
        s=(s+(-1)**(i+1)*yi*pow(i//p**v(i,p),-1,q)//1 * 1) % q if v(i,p)==0 else (s+(-1)**(i+1)*(yi//p**v(i,p))*pow(i//p**v(i,p),-1,q))%q
    return s%p**L
t=lambda k,n: comb(n,k)**2*comb(n+k-1,k)
for p in (5,7,11):
    L=14; A=p**3
    lam3p3 = plog(comb(2*p*A,p*A), comb(2*A,A), p, L+9)*pow(6,-1,p**(L+9))%p**(L+9)
    assert lam3p3%p**(9)==0; lam3p3//=p**9   # divide by A^3=p^9, now mod p^L
    bad=0; tot=0
    for m in (1,2) if p>5 else (1,2,3):
        N=p**m
        for K in range(1,N):
            s=v(K,p); rho=Fr(t(p*K,p*N),t(K,N)); q=p**L
            lr=plog(rho.numerator,rho.denominator,p,L)
            Q3=3*N*K*(3*N-K)
            ok1 = v(lr,p) >= m+3+2*s
            r1=(rho.numerator*pow(rho.denominator,-1,q)-1-lam3p3*Q3)%q
            ok2 = v(r1,p) >= min(6+3*s, L)
            tot+=1; bad+= (not ok1) or (not ok2)
    print(f"p={p}: Lemma A checked on {tot} pairs (N,K), failures {bad}; lambda3 mod p = {lam3p3*pow(1,1,p)%p} ; (-B_(p-3)/9 check below)")
