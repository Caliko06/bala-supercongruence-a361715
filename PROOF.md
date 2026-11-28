# Proof of Bala's second supercongruence for OEIS A361715

**Theorem.** Let t_k(n) = C(n,k)² C(n+k−1,k) and a(n) = Σ_{k=0}^{n−1} t_k(n) (OEIS [A361715](https://oeis.org/A361715)). For every prime p ≥ 5 and every r ≥ 2,

  a(p^r) ≡ a(p^{r−1}) (mod p^{3r+3}).

This is Conjecture 2 of Peter Bala (March 23, 2023). The bound is sharp: the measured p-adic valuation is exactly 3r+3 in every tested case except (p,r) = (5,2), where it is 10.

**Notation.**
- v = v_p is the p-adic valuation.
- N = p^m with m = r−1 ≥ 1, and D := a(pN) − a(N). The goal is v(D) ≥ 3m+6.
- w_K(N) = C(N−1,K)² C(N+K,K) and M_a(N) = Σ_{K<N} w_K(N) K^a.
- H^{(e)} = Σ_{c=1}^{p−1} c^{−e}.
- Γ_p is Morita's p-adic Gamma function, and Λ(z) = −Γ_p(1+z) for z ∈ pZ_p, so Λ ≡ 1 (mod p).

## 0. Cited tools

- (T1) Morita.
  - Γ_p is 1-Lipschitz.
  - Γ_p(x+1) = −xΓ_p(x) for x a unit, and Γ_p(x+1) = −Γ_p(x) for x ∈ pZ_p.
  - Reflection: Γ_p(x)Γ_p(1−x) = (−1)^{x₀}, where x₀ ∈ {1..p} and x₀ ≡ x (mod p).
  - For an integer M ≥ 0, Π_{i≤M, p∤i} i = (−1)^{M+1}Γ_p(M+1).
- (T2) Long and Ramakrishna, Adv. Math. 290 (2016).
  - Thm. 14 with t = 2, r = 1: for p ≥ 5, a ∈ Z_p and z ∈ pZ_p, Γ_p(a+z) ≡ Γ_p(a)(1 + G₁(a)z + G₂(a)z²/2) (mod p³).
  - Prop. 13: G₁(a) and G₂(a)/2 lie in Z_p, where G_k = Γ_p^{(k)}/Γ_p.
  - The full Taylor series is **not** used, because G_p(0) has valuation −1 (their Lemma 11).
  - Differentiating T1 gives G₁(x+1) = G₁(x) + 1/x for x a unit, and G₁(1−x) = G₁(x).
- (T3) Wolstenholme and Glaisher.
  - For p ≥ 5: H^{(1)} ≡ 0 (mod p²) and H^{(2)} ≡ 0 (mod p).
  - For p ≥ 7: H^{(3)} ≡ 0 (mod p²) and H^{(4)} ≡ 0 (mod p).
- (T4) Kummer and Lucas.
  - For 0 < K < N = p^m with s = v(K), v(t_K(N)) = 3(m−s).
  - For 0 ≤ K < N, w_K(N) ≡ 1 (mod p). Hence M_a(N) ≡ Σ_{K<N} K^a ≡ 0 (mod p) for a = 0, 1, 2.
- (T5) λ(z) := log Λ(z) is odd on pZ_p, because Λ(z)Λ(−z) = 1 by T1. Write λ(z) = Σ_{j odd} λ_j z^j.
  - Kubota–Leopoldt: λ_j = −L_p(j, ω^{1−j})/j for odd j ≥ 3 (Washington, *Cyclotomic Fields*, Thm 5.11; Cohen, GTM 240, §11.5).
  - That L_p value is p-integral unless (p−1) | (j−1), in which case its valuation is ≥ −1 − v(j−1).
  - With θ_j := v(λ_j p^j) this gives: θ₃ ≥ 3; θ₅ ≥ 5 for p ≥ 7 and θ₅ ≥ 3 for p = 5; θ_j ≥ 5 for j ≥ 7.
  - Measured θ₅: 3 at p = 5, and 5 at p = 7, 11, 13, 17, 19 (`theta5.py`).
  - Elementary backup, from the Bernoulli-polynomial solution of λ(z+p) − λ(z) = log(−Π_{i<p}(z+i)): v(λ_j) ≥ −v(j(j−1)) − [(p−1) | (j−1)].

## 1. Exact factorizations (from T1)

Split k into multiples of p (k = pK, 0 ≤ K < N) and the rest:

  D = U + Σ_{K=1}^{N−1} t_K(N)(ρ(N,K) − 1),  with U := Σ_{p∤k<pN} t_k(pN) and ρ := t_{pK}(pN)/t_K(N).

(F1) C(pA,pB)/C(A,B) = Λ(pA)/(Λ(pB)Λ(p(A−B))). Since C(pN+pK−1,pK)/C(N+K−1,K) = C(p(N+K),pK)/C(N+K,K),
  ρ(N,K) = Λ(pN)Λ(p(N+K)) / (Λ(pK)³ Λ(p(N−K))²).

(F2) For k = pK+c with 1 ≤ c ≤ p−1:
  t_{pK+c}(pN) = −p³N³ w_K(N) R_c(pK,pN),
  R_c(x,y) = Γ_p(y+1)² Γ_p(y+x+c) / (Γ_p(x+c+1)³ Γ_p(y−x−c+1)² Γ_p(y)).

(F3) Self-similarity of w. For K = pK'+c' with 0 ≤ c' ≤ p−1:
  w_K(pN') = −w_{K'}(N') R'_{c'}(pK',pN'),
  R'_{c'}(x,y) = Γ_p(y)² Γ_p(y+x+c'+1) / (Γ_p(x+c'+1)³ Γ_p(y−x−c')² Γ_p(y+1)).
Also R'_{c'}(0,0) = −1.

## 2. Lemma A

By (F1), log ρ = Σ_{j≥3 odd} λ_j p^j Q_j(N,K), with Q_j := N^j + (N+K)^j − 3K^j − 2(N−K)^j.
- Q₁ = 0 and Q₃ = 3NK(3N−K).
- Since Q_j(N,0) = Q_j(0,K) = 0, NK divides Q_j, so v(Q_j) ≥ m + (j−1)s.
- p divides Q_p, because its coefficients are multiples of C(p,i). For example Q₅ = 5NK(3N³ − 2N²K + 6NK² − K³).

**Lemma A.** Let 0 < K < N and s = v(K).
1. v(log ρ) ≥ m + 3 + 2s, for every p ≥ 5 and m ≥ 1.
2. ρ − 1 ≡ λ₃p³Q₃(N,K) (mod p^{6+3s}), for p ≥ 7 with m ≥ 1, and for p = 5 with m ≥ 2.

*Proof.*
- The j = 3 term has valuation ≥ 3 + m + 2s, since v(3N−K) = s.
- j = 5, p ≥ 7: 5 + m + 4s ≥ 6 + 3s.
- j = 5, p = 5: Q₅ supplies one extra factor 5, so the bound is 3 + 1 + m + 4s. That is ≥ m + 3 + 2s always, and ≥ 6 + 3s once m ≥ 2.
- j ≥ 7: 5 + m + 6s.
- Finally v(e^E − 1 − E) ≥ 2(m+3+2s) ≥ 6 + 3s. ∎

`check_lemmaA.py` confirms that bound 2 really fails at p = 5, m = 1: four pairs (N,K) have valuation 5 < 6. That case is r = 2, and it is closed by direct computation: v₅(a(25) − a(5)) = 10 ≥ 9. This is certified in Lean as `t_5_2`.

## 3. Reduction

Since v(t_K(N)) = 3m − 3s, Lemma A(2) gives

  Σ_K t_K(N)(ρ−1) ≡ 3λ₃ p³ N · S_w(N) (mod p^{3m+6}),  with S_w(N) := Σ_{K<N} t_K(N) K(3N−K).

So D ≡ 0 (mod p^{3m+6}) follows from:
- (A) U ≡ 0 (mod p^{3m+6});
- (B) S_w(p^m) ≡ 0 (mod p^{2m+3}) for all m ≥ 1.

## 4. Proof of (B), by induction on m

**Base m = 1.** For 1 ≤ c ≤ p−1, t_c(p) = (p³/c³) Π_{i<c}(1−p/i)²(1+p/i) = (p³/c³)(1 − pH_{c−1} + O(p²)). Hence
  S_w(p)/p³ ≡ 3pH^{(2)} − H^{(1)} + p((H^{(1)})² − H^{(2)})/2 ≡ 0 (mod p²)
by T3.

**Step m → m+1.** With N = p^m, split k as before:
  S_w(pN) = U^w + p² S_w(N) + p² Σ_K t_K(N)(ρ−1)K(3N−K),  with U^w := Σ_{p∤k<pN} t_k(pN) k(3pN−k).
- The last sum has valuation ≥ 2 + 3(m−s) + (m+3+2s) + 2s ≥ 2m+5, by Lemma A(1).
- The middle term has valuation ≥ 2m+5, by the induction hypothesis.
- By (F2), U^w = −p³N³ Σ_K w_K Σ_c R_c(pK,pN)(pK+c)(3pN−pK−c), and v(p³N³) = 3m+3. That is ≥ 2m+5 when m ≥ 2.
- When m = 1, the inner sum mod p is Σ_c(−c^{−3})(−c²) = H^{(1)} ≡ 0, so the valuation is ≥ 7. ∎

## 5. Proof of (A)

By (F2), U = −p^{3m+3} Σ_{K<N} w_K(N) F(pK,pN), with F := Σ_{c=1}^{p−1} R_c. It suffices to show Σ_K w_K F ≡ 0 (mod p³).

Apply T2 to each Γ_p factor of R_c. Each argument is a + z with z ∈ pZ_p and Γ_p(a) a unit. This gives F(x,y) ≡ Σ_{a+b≤2} f_{ab} x^a y^b (mod p³), with f_{ab} ∈ Z_p.
- By T1, R_c(0,0) = −c^{−3}.
- By T2, ∂_x log R_c(0,0) = G₁(c) − 3G₁(c+1) + 2G₁(1−c) = −3/c.
- Hence f₀₀ = −H^{(3)} and f₁₀ = 3H^{(4)}.
- With y = pN = p^{m+1}, the y² and xy terms vanish mod p³, so
  Σ_K w_K F ≡ f₀₀M₀ + p f₁₀ M₁ + p² f₂₀ M₂ + pN f₀₁ M₀ (mod p³).

**p ≥ 7.** v(f₀₀) ≥ 2 and v(f₁₀) ≥ 1 by T3, and M₀, M₁, M₂ ≡ 0 (mod p) by T4. Every term is ≡ 0 (mod p³).

**p = 5.** H₄^{(3)} ≡ 20 (mod 25), so v(f₀₀) ≥ 1, and f₁₀ ∈ Z₅. It is enough that M₀(5^m) ≡ M₁(5^m) ≡ 0 (mod 25).
- m = 1: M₀(5) = 1875 = 3·5⁴ and M₁(5) = 4800 = 192·5².
- m ≥ 2: by (F3), mod p²,
  M₀(pN') ≡ −[A₀M₀(N') + pA₁M₁(N') + pN'A₂M₀(N')], where A₀ = Σ_{c'} R'_{c'}(0,0) = −p;
  M₁(pN') ≡ −[B₀M₀(N') + pB₁M₁(N') + pN'B₂M₀(N')], where B₀ = Σ_{c'} c'R'_{c'}(0,0) = −p(p−1)/2.
  Here A_i, B_i ∈ Z_p and M₀(N') ≡ M₁(N') ≡ 0 (mod p), so both are ≡ 0 (mod p²). ∎

Together, (A) and (B) give D ≡ 0 (mod p^{3r+3}) for every p ≥ 5 and r ≥ 2. ∎

## 6. Leading term and sharpness (experimental)

- D ≡ U + 3λ₃p^{r+2}S_w(p^{r−1}) (mod p^{3r+4}) (`reduce.py`). Lemma A proves this only mod p^{3r+3}.
- For 7 ≤ p < 1200 (r = 2), p < 140 (r = 3) and p < 45 (r = 4), v(D) = 3r+3 exactly. The leading digit is
  D/p^{3r+3} ≡ 3λ₃ · S_w(p)/p⁵ (mod p),  with λ₃ ≡ (C(2p,p)/2 − 1)/(6p³) ≡ −B_{p−3}/9 (mod p).
  This matched 193 of 193 primes (`sharp.py`).
- Prediction, not tested: at the Wolstenholme primes 16843 and 2124679, v(D) ≥ 3r+4.

## 7. Why A361713 fails and A361715 does not

In both sequences the digits of D/p^{3r} stabilize, so a(p^r) − a(p^{r−1}) ≈ p^{3r} L_p for a p-adic limit L_p. The true growth rate is 3 per step in r.
- [A361713](https://oeis.org/A361713) asked for p^{4r+1}, which holds only while 4r+1 ≤ 3r + v(L_p).
  - It fails at (7,6) with v = 24 < 25 (Adamczewski).
  - It also fails at (11,5) with v = 20 < 21. This was computed two independent ways (`indep.txt`).
- A361715 asks for exactly rate 3 with offset 3. The offset 3 is the level-1 Wolstenholme cancellation S_w(p) ≡ 0 (mod p⁵), carried upward by the Jacobsthal cubic form 3NK(3N−K).

## 8. Audit

An independent referee checked every section with exact computations of its own (`audit/`).
- It found no mathematical error.
- It re-derived (F1)–(F3), R_c(0,0), ∂_x log R_c, f₀₀, f₁₀, and the inductions for (B) and for p = 5 by hand.
- It found three citation and side-claim issues, all fixed in this version: T2 overstated as a full series, the Lipschitz property unlisted, and an error in §6.
- It derived T5 independently and checked it against λ computed directly, to p¹².
- Not checked: the exact wording of Cohen GTM 240 §11.5.
