from math import comb
lam={5:4,7:6,11:7,13:8,17:5,19:17,23:12,29:22,31:17}
for p in lam:
    q=p**8
    x=(comb(2*p,p)//2-1); assert x%p**3==0
    g3=(x//p**3)*pow(6,-1,p)%p
    W1=sum(comb(p,c)**2*comb(p+c-1,c)*c*(3*p-c) for c in range(1,p)); w1=(W1//p**5)%p
    pred=3*g3*w1%p
    print(p, "lambda",lam[p],"pred 3*g3*w1",pred, "ratio",lam[p]*pow(pred,-1,p)%p if pred else None)
