from fractions import Fraction as Fr
from math import comb
def bern(m):
    B=[Fr(1)]
    for k in range(1,m+1): B.append(-sum(comb(k+1,j)*B[j] for j in range(k))/ (k+1))
    return B
Bs=bern(140)
def modp(x,p): return x.numerator*pow(x.denominator,-1,p)%p
def v(x,p):
    if x==0: return 99
    c=0
    while x%p==0: x//=p; c+=1
    return c
lam={5:4,7:6,11:7,13:8,17:5,19:17,23:12,29:22,31:17}
for p in lam:
    T=[comb(p,c)**2*comb(p+c-1,c) for c in range(p)]
    W0=sum(T[1:]); W1=sum(T[c]*c*(3*p-c) for c in range(1,p)); W2=sum(T[c]*c*c for c in range(1,p))
    b=modp(Bs[p-3],p)
    print(f"p={p} lambda={lam[p]} B_(p-3)={b} lam/B={lam[p]*pow(b,-1,p)%p} v(a(p)-1)={v(W0,p)} v(sum T c(3p-c))={v(W1,p)} v(sum T c^2)={v(W2,p)}")
