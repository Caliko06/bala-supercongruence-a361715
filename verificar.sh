#!/bin/zsh
# Reproduce every computational claim (about 1 min; the full r=2 scan to p<1200 takes about 2 min more).
set -e; cd "$(dirname $0)"
python3 check_small.py          # formula == OEIS terms; p-adic evaluator == exact sums
python3 indep.py                # independent exact computation via Apery recurrences (A361715 and A361713)
python3 run.py 5 2,3,4,5,6,7,8  # p=5 up to r=8: valuations and stabilised digits of D/p^(3r)
python3 run.py 7 2,3,4,5,6
python3 reduce.py               # D == U + 3 g3 p^3 N S_w(N) mod p^(3r+4); v(U), v(S_w)
python3 lemmas.py               # (F2) to first order, moments M0..M2, harmonic sums
python3 check_lemmaA.py         # Lemma A termwise
python3 theta5.py               # theta_5 = 3 (p=5), 5 (p>=7)
python3 scan.py 5 1200 2 > scan_r2.txt && python3 sharp.py   # r=2 for all 5<=p<1200 + leading-digit formula
python3 scan.py 5 140 3; python3 scan.py 5 45 4
