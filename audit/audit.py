# Independent exact checks of (F1)(F2)(F3), Lemma A, (A), (B), T3, section 5 moments, main claim.
from math import comb, factorial
from fractions import Fraction as Fr
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lam import mus, v, plog, BB
t=lambda k,n: comb(n,k)**2*comb(n+k-1,k)
w=lambda K,N: comb(N-1,K)**2*comb(N+K,K)
def Gp(n,p):                       # Morita Gamma_p at positive integer n
    r=1
    for i in range(1,n):
        if i%p: r*=i
    return (-1)**n*r
def Lam(z,p): return -Gp(z+1,p)
out=[]
# ---- (F1),(F2),(F3) exact
for p in (5,7):
    for N in (p,p*p):
        for K in range(1,N):
            rho=Fr(t(p*K,p*N),t(K,N))
            assert rho==Fr(Lam(p*N,p)*Lam(p*(N+K),p),Lam(p*K,p)**3*Lam(p*(N-K),p)**2)
        for K in range(N):
            for c in range(1,p):
                x,y=p*K,p*N
                R=Fr(Gp(y+1,p)**2*Gp(y+x+c,p),Gp(x+c+1,p)**3*Gp(y-x-c+1,p)**2*Gp(y,p))
                assert t(p*K+c,p*N)==-p**3*N**3*w(K,N)*R
                if K==0: assert v(R+Fr(1,c**3),p)>=1
            for c in range(p):
                x,y=p*K,p*N
                R=Fr(Gp(y,p)**2*Gp(y+x+c+1,p),Gp(x+c+1,p)**3*Gp(y-x-c,p)**2*Gp(y+1,p))
                assert w(p*K+c,p*N)==-w(K,N)*R
                if K==0: assert v(R+1,p)>=1
out.append("F1,F2,F3 exact identities: OK (p=5,7; N=p,p^2); R_c(0,pN)=-1/c^3, R'_c(0,pN)=-1 mod p")
# ---- T3
for p in (5,7,11,13,17,19,23,29,31):
    H=lambda e: sum(Fr(1,c**e) for c in range(1,p))
    out.append(f"T3 p={p}: v(H1)={v(H(1),p)} v(H2)={v(H(2),p)} v(H3)={v(H(3),p)} v(H4)={v(H(4),p)}"+(f"  H3 mod 25 = {H(3).numerator*pow(H(3).denominator,-1,25)%25}" if p==5 else ""))
# ---- Lemma A termwise with exact mu_j
for p,ms in ((5,(1,2,3)),(7,(1,2)),(11,(1,)),(13,(1,))):
    mu=mus(p); m3=mu[3]
    for m in ms:
        N=p**m; f1=f2=0; worst=[]
        for K in range(1,N):
            s=v(K,p); rho=Fr(t(p*K,p*N),t(K,N))
            E=plog(rho,p,40)
            if v(E,p)<m+3+2*s: f1+=1
            e2=v(rho-1-m3*3*N*K*(3*N-K),p)
            if e2<6+3*s: f2+=1; worst.append((K,e2,6+3*s))
        out.append(f"LemmaA p={p} m={m}: bound1 failures {f1}, bound2 failures {f2} {worst[:4]}")
    # aggregate p, m=1: sum_K t_K(N)(rho-1) - 3 mu3 N S_w(N)  mod p^{3m+6}
    N=p; Sw=sum(t(K,N)*K*(3*N-K) for K in range(N))
    agg=sum(t(K,N)*(Fr(t(p*K,p*N),t(K,N))-1) for K in range(1,N)) - 3*m3*N*Sw
    out.append(f"   aggregate m=1: v(sum t_K(rho-1) - 3 lam3 p^3 N S_w) = {v(agg,p)} (need >= 9)")
# ---- (A), (B), moments, main
for p,ms in ((5,(1,2,3)),(7,(1,2)),(11,(1,2)),(13,(1,))):
    for m in ms:
        N=p**m; n=p*N
        U=sum(t(k,n) for k in range(1,n) if k%p)
        Sw=sum(t(K,N)*K*(3*N-K) for K in range(N))
        D=sum(t(k,n) for k in range(n))-sum(t(k,N) for k in range(N))
        M=[sum(w(K,N)*K**a for K in range(N)) for a in range(3)]
        out.append(f"p={p} m={m}: v(U)={v(U,p)} [A needs {3*m+6}]  v(S_w)={v(Sw,p)} [B needs {2*m+3}]  v(M0,M1,M2)={[v(x,p) for x in M]}  v(D)={v(D,p)} [need {3*m+6}]")
print("\n".join(out))
