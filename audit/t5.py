# Independent check of T5: lambda_j = -L_p(j, omega^{1-j})/j, with L_p(j,.) approximated by Kummer:
# L_p(1-n, omega^{1-j}) = -(1-p^{n-1}) B_n / n  for n = (p-1)p^e - (j-1)  (n == 1-j mod (p-1)p^e).
from fractions import Fraction as Fr
from math import comb
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lam import mus, v, plog
def bern_list(n):   # Akiyama-Tanigawa-free: standard recursion, cached
    B=[Fr(1)]
    for m in range(1,n+1): B.append(-sum(comb(m+1,k)*B[k] for k in range(m))/(m+1))
    return B
B=bern_list(300)
def modp(x,p,e):   # rational -> residue of x*p^{-v} ... return x mod p^e assuming v(x)>=0
    return x.numerator*pow(x.denominator,-1,p**e)%p**e
for p,e in ((5,2),(7,2)):
    mu=mus(p)
    for j in (3,5,7):
        n=(p-1)*p**e-(j-1)
        L=-(1-Fr(p)**(n-1))*B[n]/n
        lamj=mu[j]/Fr(p)**j
        d=lamj-(-L/j)
        print(f"p={p} j={j}: n={n}  v(lambda_j)={v(lamj,p)}  v(L_p)={v(L,p)}  v(lambda_j + L_p/j)={v(d,p)} (Kummer approx precision ~{e})")
# Section 6 side claims
for p in (5,7,11,13):
    mu=mus(p); l3=mu[3]/Fr(p)**3
    lhs=plog(Fr(comb(2*p,p),2),p,30)
    Bp3=B[p-3]
    print(f"p={p}: v(6 lam3 p^3 - log(C(2p,p)/2)) = {v(6*mu[3]-lhs,p)} (claimed >=5);  v(lam3 + B_(p-3)/9) = {v(l3+Bp3/9,p)} (claimed >=1)")
