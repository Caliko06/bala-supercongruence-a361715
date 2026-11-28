# theta_5 = v(lambda_5 p^5):  X(A)=log(C(2pA,pA)/C(2A,A)) = sum_j lambda_j p^j (2^j-2) A^j
# X(p)-p^3 X(1) = 30 lambda_5 p^5 (p^5-p^3) + O(p^{theta_7+3})  =>  theta_5 = v(X(p)-p^3X(1)) - 3 - v(30)
from math import comb
exec(open("check_lemmaA.py").read().split("t=lambda")[0])
for p in (5,7,11,13,17,19):
    L=16
    X1=plog(comb(2*p,p),2,p,L); Xp=plog(comb(2*p*p,p*p),comb(2*p,p),p,L)
    d=(Xp-p**3*X1)%p**L
    print(f"p={p}: theta5 = {v(d,p)-3-v(30,p)}  (Kubota-Leopoldt prediction: 3 if p=5 else >=5)")
