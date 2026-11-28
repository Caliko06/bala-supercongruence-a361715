# exact p-adic evaluation of S(n) = sum_{k=0}^{n-1} C(n,k)^A * C(n+k-1,k)^B  mod p^M
# via unit-part factorials (Legendre valuation + unit residue), one modular inverse total.
import sys
def fact_tables(N, p, M):
    q = p**M
    Fu = [1]*(N+1); Fv = [0]*(N+1)
    for m in range(1, N+1):
        x = m; v = 0
        while x % p == 0: x //= p; v += 1
        Fu[m] = Fu[m-1]*x % q; Fv[m] = Fv[m-1] + v
    iF = [1]*(N+1)
    iF[N] = pow(Fu[N], -1, q)
    for m in range(N, 0, -1):
        x = m
        while x % p == 0: x //= p
        iF[m-1] = iF[m]*x % q
    return Fu, Fv, iF, q
def S(n, p, M, A=2, B=1, T=None):
    # returns (S(n) mod p^M) ; C(n,k)=n!/(k!(n-k)!), C(n+k-1,k)=(n+k-1)!/(k!(n-1)!)
    if T is None: T = fact_tables(2*n, p, M)
    Fu, Fv, iF, q = T
    s = 0
    for k in range(n):
        e = A*(Fv[n]-Fv[k]-Fv[n-k]) + B*(Fv[n+k-1]-Fv[k]-Fv[n-1])
        if e >= M: continue
        u = pow(Fu[n]*iF[k]*iF[n-k] % q, A, q) * pow(Fu[n+k-1]*iF[k]*iF[n-1] % q, B, q) % q
        s = (s + u * p**e) % q
    return s
def val(x, p, M):
    if x == 0: return f">={M}"
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
