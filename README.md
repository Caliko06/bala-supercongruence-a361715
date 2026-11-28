# Proof of Peter Bala's supercongruence conjecture for OEIS A361715 (Apéry-like numbers)

This repository contains a proof of **Conjecture 2 of [OEIS A361715](https://oeis.org/A361715)**, a supercongruence stated by Peter Bala on March 23, 2023. The proof uses Morita's **p-adic Gamma function**. Instances are certified in **Lean 4 / Mathlib**, and exact computations show that the bound is attained.

**Authors:** Angel Miranda and Don Zama.

**Paper:** [`paper/a361715.pdf`](paper/a361715.pdf), 9 pages, with arXiv-ready LaTeX source in [`paper/`](paper/). The files are frozen by a SHA-256 manifest timestamped in Bitcoin; see [COMMITMENT.md](COMMITMENT.md).

## Statement

For a(n) = Σ_{k=0}^{n−1} C(n,k)² · C(n+k−1,k), the sequence 0, 1, 9, 82, 745, 6876, 64764, …:

> For every prime p ≥ 5 and every integer r ≥ 2,  **a(p^r) ≡ a(p^(r−1)) (mod p^(3r+3))**.

For comparison, Coster (1988) proved the classical congruence mod p^(3r) for the Apéry numbers [A005259](https://oeis.org/A005259). This one asks for three more powers of p.

## Status

| Claim | Status |
|---|---|
| The theorem, for all p ≥ 5 and r ≥ 2 | **Mathematical proof**, independently audited ([PROOF.md](PROOF.md), [paper](paper/a361715.pdf)). Not formalized in Lean, because Mathlib has no p-adic Gamma function |
| 7 instances: (5,2), (7,2), (11,2), (13,2), (5,3), (7,3), (5,4) | **Formally verified**: Lean 4.36, Mathlib `fc4f59e`, `decide +kernel`, axioms `propext, Classical.choice, Quot.sound` only |
| The bound is attained: v_p(a(p^r) − a(p^(r−1))) = 3r+3 exactly | Experimental. Tested for r=2, 7 ≤ p < 1200 (193 primes); r=3, p < 140; r=4, p < 45; p=5 up to r=8; p=7 up to r=6. Only (5,2) differs, with valuation 10 |
| Closed form of the leading p-adic digit | Experimental, 193/193 primes |
| A361713 Conjecture 2 also fails at (p,r) = (11,5): valuation 20 < 21 | Exact computation, done two independent ways. Not reported in OEIS or in arXiv:2608.11941, which gives (7,6) |

## Prior work (checked 2026-11-28)

- **OEIS A361715.** Conjecture 1, a(p) ≡ 1 (mod p^5), is marked correct and cites Bala's note [*A congruence for A361715*](https://oeis.org/A361715/a361715.pdf) (Aug 13, 2026). That note proves only Conjecture 1. Conjecture 2 is still listed without proof.
- **[arXiv:2608.11941](https://arxiv.org/abs/2608.11941)** (T. Adamczewski, *OEIS Open*). It disproves the A361713 conjecture at (7,6) and proves the analogous p^(3r+3) congruence for [A357569](https://oeis.org/A357569). It does not mention A361715.

## Main idea

Split the sum by whether p divides k.

- **Terms k = pK.** These relate to level p^(r−1) through a ratio of p-adic Gamma values. Its logarithm is odd, and its leading term is the **Jacobsthal-type cubic form** 3NK(3N−K).
  - This reduces everything to a self-similar weighted moment S_w(N) = Σ_K t_K(N)·K(3N−K), which must be ≡ 0 mod N²p³.
  - That is proved by induction from the level-1 **Wolstenholme** cancellation (H_{p−1} ≡ 0 mod p²).
- **Terms with p ∤ k.** These vanish by **Lucas**-type moment congruences and by the Glaisher congruences for H^(3), H^(4).
- **Why the bound is 3r+3.** The difference grows like p^(3r)·L_p, where L_p is a p-adic limit with v_p(L_p) = 3.
  - The related conjecture A361713 asked for growth rate 4, and that is why it fails.

## Reproduce

```sh
./verificar.sh                      # all computations: Python 3 standard library only, a few minutes
cd lean && lake exe cache get && lake env lean A361715.lean   # Lean certificates
cd paper && tectonic a361715.tex    # or pdflatex; single file, no .bib
shasum -a 256 -c HASHES.sha256      # every file matches the commitment
```

## Files

| File | Content |
|---|---|
| `paper/a361715.pdf`, `paper/a361715.tex` | The paper, plus its LaTeX source. `paper/arxiv-source.tar.gz` is the arXiv upload |
| `PROOF.md` | Full proof (English). `demostracion.md` is the original in Spanish |
| `RESULTADO.md` | Claims classified by evidence level (Spanish) |
| `padic.py` | Exact evaluation mod p^M using p-adic unit factorials (one modular inverse in total) |
| `indep.py` | Independent check by exact big integers through the Apéry recurrences |
| `check_small.py` | Check against the OEIS terms |
| `scan.py`, `run.py` | Valuation scans: `scan_r*.txt`, `val_*.txt` |
| `reduce.py`, `lemmas.py`, `check_lemmaA.py`, `theta5.py`, `sharp.py` | Numerical checks of each lemma of the proof |
| `audit/` | The independent referee's own scripts |
| `lean/A361715.lean` | Kernel-checked instance certificates |
| `HASHES.sha256`, `HASHES.sha256.ots`, `COMMITMENT.md` | SHA-256 manifest of every file, its OpenTimestamps proof, and how to verify them |

## How to cite

```bibtex
@misc{caliko06_a361715,
  author = {Angel Miranda and Don Zama},
  title  = {A proof of {B}ala's supercongruence for the {A}p\'ery-like sequence {OEIS} {A361715}},
  year   = {2026},
  howpublished = {\url{https://github.com/Caliko06/bala-supercongruence-a361715}},
  note   = {Version 1.1}
}
```

## Related OEIS sequences

[A361715](https://oeis.org/A361715) · [A361713](https://oeis.org/A361713) · [A357569](https://oeis.org/A357569) · [A005258](https://oeis.org/A005258) (Apéry numbers for ζ(2)) · [A005259](https://oeis.org/A005259) (Apéry numbers for ζ(3)) · [A103882](https://oeis.org/A103882)

**Keywords:** supercongruence, Apéry numbers, Apéry-like sequences, OEIS, p-adic Gamma function, Morita, Jacobsthal–Kazandzidis congruence, Wolstenholme's theorem, Glaisher, Lucas' theorem, binomial sums, number theory, Lean 4, Mathlib, AI-assisted mathematics.
