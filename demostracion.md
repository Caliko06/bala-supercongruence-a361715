# Bala, A361715, Conjetura 2: demostración

**Enunciado.** t_k(n) = C(n,k)² C(n+k−1,k), a(n) = Σ_{k=0}^{n−1} t_k(n). Para todo primo p ≥ 5 y todo r ≥ 2:
a(p^r) ≡ a(p^{r−1}) (mod p^{3r+3}).

**Notación.** v = v_p. N = p^m con m = r−1 ≥ 1. Hay que mostrar que D := a(pN) − a(N) cumple v(D) ≥ 3m+6.
w_K(N) = C(N−1,K)² C(N+K,K). M_a(N) = Σ_{K<N} w_K(N) K^a. H^{(e)} = Σ_{c=1}^{p−1} c^{−e}.
Γ_p es la Gamma p-ádica de Morita. Λ(z) = −Γ_p(1+z) para z ∈ pZ_p; Λ ≡ 1 (mod p).

## 0. Herramientas citadas (no se reprueban aquí)

- (T1) Morita. Γ_p es 1-Lipschitz: |Γ_p(x) − Γ_p(y)| ≤ |x − y|. Para x unidad, Γ_p(x+1) = −x Γ_p(x); para x ∈ pZ_p, Γ_p(x+1) = −Γ_p(x). Además Γ_p(x)Γ_p(1−x) = (−1)^{x₀}, con x₀ ∈ {1..p} y x₀ ≡ x (mod p). Para un entero M ≥ 0: Π_{i≤M, p∤i} i = (−1)^{M+1} Γ_p(M+1).
- (T2) Long y Ramakrishna, Adv. Math. 290 (2016). Para p ≥ 5, a ∈ Z_p y z ∈ pZ_p, Thm. 14 (con t = 2, r = 1) da Γ_p(a+z) ≡ Γ_p(a)(1 + G₁(a)z + G₂(a)z²/2) (mod p³), y Prop. 13 da G₁(a), G₂(a)/2 ∈ Z_p, con G_k = Γ_p^{(k)}/Γ_p. NO se usa la serie completa: G_p(0) tiene valuación −1 (su Lema 11). Derivando (T1): G₁(x+1) = G₁(x) + 1/x para x unidad, y G₁(1−x) = G₁(x).
- (T3) Para p ≥ 5: H^{(1)} ≡ 0 (p²) y H^{(2)} ≡ 0 (p). Para p ≥ 7: H^{(3)} ≡ 0 (p²) y H^{(4)} ≡ 0 (p).
- (T4) Kummer y Lucas. Para 0 < K < N = p^m con s = v(K): v(t_K(N)) = 3(m−s). Para 0 ≤ K < N: w_K(N) ≡ 1 (mod p), porque C(N−1,K) ≡ ±1 y C(N+K,K) ≡ 1. Por tanto M_a(N) ≡ Σ_{K<N} K^a ≡ 0 (mod p) para a = 0, 1, 2.

## 1. Factorizaciones exactas (de T1)

Separamos los k divisibles entre p (k = pK, 0 ≤ K < N) de los que no lo son:

  D = U + Σ_{K=1}^{N−1} t_K(N)(ρ(N,K) − 1),  con U := Σ_{p∤k<pN} t_k(pN) y ρ := t_{pK}(pN)/t_K(N).

(F1) C(pA,pB)/C(A,B) = Λ(pA)/(Λ(pB)Λ(p(A−B))). Como C(pN+pK−1,pK)/C(N+K−1,K) = C(p(N+K),pK)/C(N+K,K), se obtiene
  ρ(N,K) = Λ(pN)Λ(p(N+K)) / (Λ(pK)³ Λ(p(N−K))²).

(F2) Para k = pK+c con 1 ≤ c ≤ p−1 (contando potencias de p con ⌊·/p⌋ y signos con T1):
  t_{pK+c}(pN) = −p³N³ w_K(N) R_c(pK,pN),
  R_c(x,y) = Γ_p(y+1)² Γ_p(y+x+c) / (Γ_p(x+c+1)³ Γ_p(y−x−c+1)² Γ_p(y)).

(F3) Para K = pK'+c' con 0 ≤ c' ≤ p−1, la familia w es autosemejante:
  w_K(pN') = −w_{K'}(N') R'_{c'}(pK',pN'),
  R'_{c'}(x,y) = Γ_p(y)² Γ_p(y+x+c'+1) / (Γ_p(x+c'+1)³ Γ_p(y−x−c')² Γ_p(y+1)).
Además −R'_{c'}(0,0) ≡ w_{c'}(p) ≡ 1 (mod p).

## 2. La función λ = log Λ

Λ(z)Λ(−z) = 1 para z ∈ pZ_p (por la reflexión y T1), así que λ(z) := log Λ(z) = Σ_{j impar} λ_j z^j es impar.
(T5) Desarrollo de Kubota y Leopoldt (Cohen, *Number Theory II*, GTM 240, §11.5): para j ≥ 3 impar, λ_j = −L_p(j, ω^{1−j})/j. Ese valor de L_p está en Z_p salvo cuando (p−1) | (j−1), y entonces v ≥ −1 − v(j−1).
Con θ_j := v(λ_j p^j) esto da:
- θ₃ ≥ 3;
- θ₅ ≥ 5 si p ≥ 7, y θ₅ ≥ 3 si p = 5;
- θ_j ≥ 5 para j ≥ 7.
Medido (theta5.py): θ₅ = 3 en p = 5 y θ₅ = 5 en p = 7, 11, 13, 17, 19.
Errata. Una versión anterior derivaba θ₅ ≥ 4 en p = 5 a partir de T2. La medición lo refutó, porque T2 solo se usa truncada en t ≤ 2.

Por (F1), log ρ = Σ_{j≥3 impar} λ_j p^j Q_j(N,K), con Q_j := N^j + (N+K)^j − 3K^j − 2(N−K)^j.
- Q₁ = 0 y Q₃ = 3NK(3N−K).
- Como Q_j(N,0) = Q_j(0,K) = 0, NK divide a Q_j, y v(Q_j) ≥ m + (j−1)s.
- p | Q_p, porque sus coeficientes son múltiplos de C(p,i).

**Lema A.** Para 0 < K < N y s = v(K):
- v(log ρ) ≥ m + 3 + 2s;
- ρ − 1 ≡ λ₃p³Q₃(N,K) (mod p^{6+3s}).

Prueba. El término j = 3 tiene valuación ≥ 3 + m + 2s (pues v(3N−K) = s).
- Para j = 5 y p ≥ 7: θ₅ + m + 4s ≥ 5 + m + 4s ≥ 6 + 3s.
- Para j = 5 y p = 5: Q₅ = 5NK(3N³ − 2N²K + 6NK² − K³) aporta un 5 más, y queda 3 + 1 + m + 4s ≥ 6 + 3s, que exige m ≥ 2. El caso p = 5, r = 2 (m = 1) se cierra aparte, por cálculo directo: v₅(a(25) − a(5)) = 10 ≥ 9 (padic.py, indep.py y el certificado Lean). check_lemmaA.py confirma que la segunda cota del Lema A falla de verdad en p = 5, m = 1 (4 pares con valuación 5 < 6) y vale en m = 2, 3. La primera cota vale siempre: 4 + m + 4s ≥ m + 3 + 2s.
- Para j ≥ 7: 5 + m + 6s ≥ 6 + 3s.
- e^E − 1 − E tiene valuación ≥ 2(m+3+2s) ≥ 6 + 3s. ∎

## 3. Reducción

Como v(t_K(N)) = 3m − 3s, el Lema A da
  Σ_K t_K(N)(ρ−1) ≡ 3λ₃ p³ N · S_w(N) (mod p^{3m+6}),  S_w(N) := Σ_{K<N} t_K(N) K(3N−K).
Esto vale para p ≥ 7 y m ≥ 1, y para p = 5 y m ≥ 2. Así, en esos casos, D ≡ 0 (mod p^{3m+6}) se sigue de:
- (A) U ≡ 0 (mod p^{3m+6});
- (B) S_w(p^m) ≡ 0 (mod p^{2m+3}) para todo m ≥ 1.

## 4. Prueba de (B), por inducción en m

**Base m = 1.** Para 1 ≤ c ≤ p−1, t_c(p) = (p³/c³) Π_{i<c} (1 − p/i)² (1 + p/i) = (p³/c³)(1 − pH_{c−1} + O(p²)). Entonces
  S_w(p)/p³ ≡ 3pH^{(2)} − H^{(1)} + p((H^{(1)})² − H^{(2)})/2 ≡ 0 (mod p²)
por T3. Luego v(S_w(p)) ≥ 5.

**Paso m → m+1.** Partimos los k del mismo modo:
  S_w(pN) = U^w + p² S_w(N) + p² Σ_K t_K(N)(ρ−1) K(3N−K),  con U^w := Σ_{p∤k<pN} t_k(pN) k(3pN−k).
- El tercer sumando tiene valuación ≥ 2 + 3(m−s) + (m+3+2s) + 2s ≥ 2m+5 (Lema A).
- El segundo tiene valuación ≥ 2m+5 por la hipótesis de inducción.
- Por (F2), U^w = −p³N³ Σ_K w_K Σ_c R_c(pK,pN)(pK+c)(3pN−pK−c), y v(p³N³) = 3m+3. Si m ≥ 2, eso ya es ≥ 2m+5. Si m = 1, módulo p la suma interior vale Σ_c (−c^{−3})(−c²) = H^{(1)} ≡ 0, y la valuación es ≥ 7 = 2m+5. ∎

## 5. Prueba de (A)

Por (F2), U = −p^{3m+3} Σ_{K<N} w_K(N) F(pK,pN), con F := Σ_{c=1}^{p−1} R_c. Basta ver que Σ_K w_K F ≡ 0 (mod p³).

Aplicando T2 a cada factor Γ_p de R_c (los argumentos son a + z con z ∈ pZ_p y Γ_p(a) unidad), F(x,y) ≡ Σ_{a+b≤2} f_{ab} x^a y^b (mod p³) con f_{ab} ∈ Z_p.
- Con T1: R_c(0,0) = −c^{−3}. Por T2, ∂_x log R_c(0,0) = G₁(c) − 3G₁(c+1) + 2G₁(1−c) = −3/c.
- Por tanto f₀₀ = −H^{(3)} y f₁₀ = 3H^{(4)}.
- Con y = pN = p^{m+1} (m ≥ 1), los términos en y² y en xy son ≡ 0 (mod p³). Queda:
  Σ_K w_K F ≡ f₀₀M₀ + p f₁₀ M₁ + p² f₂₀ M₂ + pN f₀₁ M₀ (mod p³).

**p ≥ 7.** Por T3, v(f₀₀) ≥ 2 y v(f₁₀) ≥ 1. Por T4, M₀, M₁ y M₂ son ≡ 0 (mod p). Cada sumando es ≡ 0 (mod p³).

**p = 5.** H^{(3)}_4 ≡ 20 (mod 25), así que v(f₀₀) ≥ 1 y f₁₀ ∈ Z₅. Basta M₀(5^m) ≡ M₁(5^m) ≡ 0 (mod 25):
- m = 1: M₀(5) = 1875 = 3·5⁴ y M₁(5) = 4800 = 192·5².
- m ≥ 2: por (F3), módulo p²,
  M₀(pN') ≡ −[A₀M₀(N') + pA₁M₁(N') + pN'A₂M₀(N')], con A₀ = Σ_{c'} R'_{c'}(0,0) ≡ −p ≡ 0 (mod p);
  M₁(pN') ≡ −[B₀M₀(N') + pB₁M₁(N') + pN'B₂M₀(N')], con B₀ = Σ_{c'} c' R'_{c'}(0,0) ≡ −p(p−1)/2 ≡ 0 (mod p).
  Los coeficientes A_i y B_i están en Z_p, y M₀(N') ≡ M₁(N') ≡ 0 (mod p) por T4 (N' ≥ p). Luego ambos son ≡ 0 (mod p²). ∎

Con (A) y (B), D ≡ 0 (mod p^{3r+3}). ∎

## 6. Corolario: el término principal (justificado; nitidez experimental)

Experimental: D ≡ U + 3λ₃p^{r+2} S_w(p^{r−1}) (mod p^{3r+4}) (reduce.py). El Lema A solo lo da módulo p^{3r+3}.
Para p ≥ 7, 6λ₃p³ ≡ log(C(2p,p)/2) (mod p⁵); en p = 5 la valuación es solo 4, por el término 30λ₅p⁵. Para p ≥ 7 de ahí sale λ₃ ≡ −B_{p−3}/9 (mod p); medido también en p = 5.

Experimental: para 7 ≤ p < 1200 (r = 2), p < 140 (r = 3) y p < 45 (r = 4), v(D) = 3r+3 exactamente y
  D/p^{3r+3} ≡ 3λ₃ · S_w(p)/p⁵ (mod p)  (193 de 193 primos).
Así la cota 3r+3 es óptima. Predicción no comprobada: en los primos de Wolstenholme (16843, 2124679), v(D) ≥ 3r+4.

## 7. Por qué A361713 cae y A361715 no

Con el mismo esquema, a(p^r) − a(p^{r−1}) ≈ p^{3r} L_p, con L_p un límite p-ádico (los dígitos de D/p^{3r} se estabilizan en r). La pendiente real es 3 en las dos sucesiones.
- A361713 pedía pendiente 4 (p^{4r+1}). Solo vale mientras 4r+1 ≤ 3r + v(L_p), con v(L₇) = 6 y v(L₁₁) = 5. Cae en (7,6), con v = 24 < 25 (Adamczewski), y también en (11,5), con v = 20 < 21 (recurrencia exacta, indep.txt).
- A361715 pide pendiente 3 y constante 3. La constante sale de la cancelación de Wolstenholme al nivel 1 (S_w(p) ≡ 0 mod p⁵), que se propaga por la forma cúbica de Jacobsthal 3NK(3N−K).

## 8. Auditoría

Un árbitro independiente (Opus, scripts propios en audit/) revisó todas las secciones. No encontró errores matemáticos. Rehízo a mano (F1)-(F3), R_c(0,0), ∂ₓ log R_c, f₀₀ y f₁₀, y las inducciones de (B) y de p = 5.
- Detectó dos problemas de cita que ya están corregidos: T2 se citaba como serie completa y la propiedad Lipschitz no estaba listada.
- Detectó un error en §6 (no usado por la prueba), también corregido.
- Derivó T5 de forma independiente: λ_j = −L_p(j, ω^{1−j})/j para j impar (Washington, Thm 5.11), coincide con λ calculada directamente hasta p¹².
- Da también una cota elemental de respaldo: v(λ_j) ≥ −v(j(j−1)) − [(p−1) | (j−1)].
- Pendiente: no se consultó la redacción exacta de Cohen GTM 240 §11.5.
