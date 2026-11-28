# A361715, Conjetura 2 de Bala: resultado

**Estado.** PROBADO como demostración matemática. Un árbitro independiente la auditó sin hallar errores, tras corregir dos citas. NO está certificada formalmente: Lean certifica solo instancias finitas, porque Mathlib no tiene la Γ_p de Morita.

**Enunciado.** a(n) = Σ_{k=0}^{n−1} C(n,k)² C(n+k−1,k). Para todo primo p ≥ 5 y todo r ≥ 2, a(p^r) ≡ a(p^{r−1}) (mod p^{3r+3}).

## Idea central

Se separan los k divisibles entre p de los que no lo son:

  a(p^r) − a(p^{r−1}) = U + Σ_K t_K(N)(ρ − 1),  con N = p^{r−1}.

- ρ es un cociente de Gammas p-ádicas. Su logaritmo es impar, y su primer término es la forma cúbica de Jacobsthal λ₃p³·3NK(3N−K).
- Todo se reduce a un momento ponderado autosemejante, S_w(N) = Σ t_K(N)K(3N−K) ≡ 0 (mod N²p³). Este se prueba por inducción desde el nivel 1, donde es la cancelación de Wolstenholme (H₁ ≡ 0 mod p², H₂ ≡ 0 mod p).
- La parte U, la de los p ∤ k, cae por los momentos de Lucas y por H₃, H₄.

Prueba completa en `demostracion.md`.

## Afirmaciones, clasificadas

| Afirmación | Estado | Evidencia |
|---|---|---|
| La conjetura, para todo p ≥ 5 y r ≥ 2 | Justificada matemáticamente (cita T2, Long y Ramakrishna Thm 14, y T5, Kubota y Leopoldt) | demostracion.md |
| Instancias (5,2), (7,2), (11,2), (13,2), (5,3), (7,3), (5,4) | Establecida formalmente: Lean 4.36, Mathlib fc4f59e, `decide +kernel`, axiomas propext, Classical.choice, Quot.sound | lean/A361715.lean, lean/compile.log |
| v(a(p^r) − a(p^{r−1})) = 3r+3 **exacta** (la cota es óptima), salvo (5,2), donde vale 10 | Experimental: r=2 para 7 ≤ p < 1200 (193 primos), r=3 para p < 140, r=4 para p < 45, p=5 hasta r=8, p=7 hasta r=6 | scan_r2/3/4.txt, val_p*.txt |
| Dígito principal: D/p^{3r+3} ≡ 3λ₃·S_w(p)/p⁵ (mod p), con λ₃ ≡ (C(2p,p)/2 − 1)/(6p³) | Experimental, 193/193 primos (r=2); justificado al orden principal | sharp.py, reduce.py |
| D/p^{3r} converge p-ádicamente a un L_p con v(L_p) = 3 | Experimental (los dígitos se estabilizan) | val_p*.txt |
| A361713: también falla en (p,r) = (11,5), con v = 20 < 21 = 4r+1; se reproduce el (7,6) publicado, v = 24 | Establecida por cálculo exacto en dos vías (tablas p-ádicas y recurrencia de Apéry). No aparece en OEIS ni en arXiv:2608.11941, que solo da (7,6) | indep.txt, val_A361713_*.txt |
| Mecanismo de la caída de A361713: la pendiente real es 3 (v = 3r + v(L_p)) y no 4 | Experimental | val_A361713_*.txt |
| θ₅ ≥ 4 en p = 5 | REFUTADA (medido θ₅ = 3). Se corrigió la prueba: p=5, r=2 se cierra por cálculo directo | theta5.py, check_lemmaA.py |

## Dependencias externas de la prueba (no verificadas aquí)

- T1: Morita (ecuación funcional, reflexión y propiedad 1-Lipschitz de Γ_p).
- T2: Long y Ramakrishna, Adv. Math. 290 (2016), Thm. 14 (t ≤ 2, r = 1) y Prop. 13 (G₁, G₂/2 ∈ Z_p).
- T3: congruencias de Wolstenholme y de Glaisher para H^{(e)}_{p−1}.
- T4: Kummer y Lucas.
- T5: desarrollo de log Γ_p en pZ_p con valores de L_p de Kubota y Leopoldt. Lo apoya la medición de θ₅.

## Reproducción

`./verificar.sh` (Python 3, sin dependencias). Lean: `cd $MATHLIB_DIR && lake env lean <repo>/bala/lean/A361715.lean`.

## Novedad (revisada el 2026-11-28)

- **Ficha OEIS A361715.** La Conjetura 1, a(p) ≡ 1 (mod p⁵), aparece marcada como correcta con la nota de Bala *A congruence for A361715* (13 de agosto de 2026). Esa nota prueba solo la Conjetura 1. La Conjetura 2 sigue sin prueba.
- **arXiv:2608.11941** (T. Adamczewski, *OEIS Open*). Refuta A361713 en (7,6) y prueba la congruencia análoga mod p^{3r+3} para A357569. No menciona A361715 ni el caso (11,5).
- El método (Γ_p de Morita y momentos de Lucas) es estándar. Lo nuevo es la reducción al momento autosemejante S_w y su inducción.

## Artículo

`paper/a361715.tex` y `paper/a361715.pdf` (8 páginas, listo para arXiv: un solo archivo, sin .bib). `paper/arxiv-source.tar.gz` es lo que se sube a arXiv. El compromiso criptográfico está en `COMMITMENT.md`.
