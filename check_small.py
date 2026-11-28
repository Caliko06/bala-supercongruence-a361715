from math import comb
from padic import S
def a(n): return sum(comb(n,k)**2*comb(n+k-1,k) for k in range(n))
oeis=[0,1,9,82,745,6876,64764,621860,6070761,60085720,601493134,6078225792]
assert [a(n) for n in range(12)]==oeis, "OEIS mismatch"
# cross-check padic routine vs exact for many n,p
for p in (5,7,11):
    for n in range(1,60):
        M=20; assert S(n,p,M)==a(n)%p**M,(n,p)
# A361713 check vs OEIS
o13=[0,1,17,406,10257,268126,7213166,198978074,5609330705,161095277710]
assert [sum(comb(n,k)**2*comb(n+k-1,k)**2 for k in range(n)) for n in range(10)]==o13
for n in range(1,40): assert S(n,7,15,2,2)==sum(comb(n,k)**2*comb(n+k-1,k)**2 for k in range(n))%7**15
print("OK: formula reproduces A361715/A361713 terms; p-adic routine == exact")
# exact valuations small cases
def v(x,p):
    c=0
    while x%p==0: x//=p; c+=1
    return c
for p in (5,7,11,13):
    for r in (1,2,3):
        n=p**r
        if n>2500: break
        d=a(n)-a(n//p); print(f"p={p} r={r} v_p(a(p^r)-a(p^(r-1)))={v(d,p)}  needed {3*r+3 if r>=2 else 5}")
