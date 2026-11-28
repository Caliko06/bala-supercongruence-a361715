# Numerical checks of the proof's ingredients (exact integers / Fractions)
from math import comb
from fractions import Fraction as Fr
def v(x,p):
    if x==0: return 99
    if isinstance(x,Fr): return v(x.numerator,p)-v(x.denominator,p)
    c=0
    while x%p==0: x//=p; c+=1
    return c
t=lambda k,n: comb(n,k)**2*comb(n+k-1,k)
w=lambda K,N: comb(N-1,K)**2*comb(N+K,K)
bad=0
# (L1) factorization: c^3 * t_{pK+c}(pN) / (p^3 N^3 w_K(N)) == 1 - 3pK/c  (mod p^2)  [first-order Gamma_p expansion]
for p in (5,7,11,13):
    for N in (p,p*p):
        for K in range(N):
            for c in range(1,p):
                x=Fr(c**3*t(p*K+c,p*N), p**3*N**3*w(K,N)) - (1-Fr(3*p*K,c))
                if v(x,p)<2: bad+=1
print("L1 factorization+first-order expansion failures:",bad)
# (L2) moments M_a(p^m)=sum_{K<N} w_K(N) K^a : valuations
for p in (5,7,11,13):
    for m in (1,2,3):
        N=p**m
        if N>3000: continue
        print(f"p={p} m={m}: v(M0)={v(sum(w(K,N) for K in range(N)),p)} v(M1)={v(sum(w(K,N)*K for K in range(N)),p)} v(M2)={v(sum(w(K,N)*K*K for K in range(N)),p)}")
# (L3) harmonic facts
for p in (5,7,11,13,17):
    H=lambda e: sum(Fr(1,c**e) for c in range(1,p))
    print(f"p={p}: v(H1)={v(H(1),p)} v(H2)={v(H(2),p)} v(H3)={v(H(3),p)} v(H4)={v(H(4),p)}")
