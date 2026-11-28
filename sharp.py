# Sharpness formula check on every scanned prime: lambda_p := D_2/p^9 mod p  vs  3*g3*w1,
# g3 = (C(2p,p)/2-1)/(6p^3) mod p,  w1 = S_w(p)/p^5 mod p,  S_w(p)=sum_c C(p,c)^2 C(p+c-1,c) c(3p-c)
from math import comb
ok=bad=0; zero=[]
for line in open("scan_r2.txt"):
    p,r,v,lam=line.split()[:4]; p=int(p)
    if p==5: continue
    x=comb(2*p,p)//2-1; g3=(x//p**3)*pow(6,-1,p)%p
    W=sum(comb(p,c)**2*comb(p+c-1,c)*c*(3*p-c) for c in range(1,p)); assert W%p**5==0
    pred=3*g3*(W//p**5)%p
    if pred==int(lam): ok+=1
    else: bad+=1
    if pred==0: zero.append(p)
print(f"r=2 leading digit = 3*g3*w1 mod p: agree {ok}, disagree {bad}; primes with predicted digit 0: {zero}")
