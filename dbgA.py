exec(open("check_lemmaA.py").read().split("for p in (5,7,11):")[0])
p=5; L=14; A=p**3
lam3p3 = plog(comb(2*p*A,p*A), comb(2*A,A), p, L+9)*pow(6,-1,p**(L+9))%p**(L+9); lam3p3//=p**9
for m in (1,2,3):
    N=p**m
    for K in range(1,N):
        s=v(K,p); rho=Fr(t(p*K,p*N),t(K,N)); q=p**L
        lr=plog(rho.numerator,rho.denominator,p,L); Q3=3*N*K*(3*N-K)
        r1=(rho.numerator*pow(rho.denominator,-1,q)-1-lam3p3*Q3)%q
        r5=(lr-lam3p3*Q3)%q
        if v(lr,p)<m+3+2*s or v(r1,p)<min(6+3*s,L):
            print(f"m={m} K={K} s={s}: v(log rho)={v(lr,p)} need {m+3+2*s}; v(rho-1-l3Q3)={v(r1,p)} need {6+3*s}; v(log rho - l3Q3)={v(r5,p)}; v(Q5)={v(N**5+(N+K)**5-3*K**5-2*(N-K)**5,p)}")
