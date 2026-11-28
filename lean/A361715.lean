import Mathlib

def a (n : ℕ) : ℕ := ∑ k ∈ Finset.range n, (n.choose k)^2 * (n + k - 1).choose k

/-- fast term: choose via descFactorial / factorial -/
def term (n k : ℕ) : ℕ :=
  (n.descFactorial k / k.factorial)^2 * ((n + k - 1).descFactorial k / k.factorial)

def S (n : ℕ) : ℕ → ℕ
  | 0 => 0
  | m+1 => S n m + term n m

theorem choose_fast (n k : ℕ) : n.choose k = n.descFactorial k / k.factorial := by
  rw [Nat.descFactorial_eq_factorial_mul_choose]
  rw [Nat.mul_div_cancel_left _ (Nat.factorial_pos k)]

theorem S_eq (n m : ℕ) : S n m = ∑ k ∈ Finset.range m, (n.choose k)^2 * (n + k - 1).choose k := by
  induction m with
  | zero => simp [S]
  | succ m ih => rw [Finset.sum_range_succ, ← ih, S, term, choose_fast, choose_fast]

theorem a_eq (n : ℕ) : a n = S n n := (S_eq n n).symm

theorem sanity : [a 0, a 1, a 2, a 3, a 4, a 5, a 6, a 7, a 8, a 9, a 10, a 11] =
    [0,1,9,82,745,6876,64764,621860,6070761,60085720,601493134,6078225792] := by
  simp only [a_eq]; decide +kernel

theorem t_5_2 : a (5^2) % 5^9 = a (5^1) % 5^9 := by simp only [a_eq]; decide +kernel
theorem t_7_2 : a (7^2) % 7^9 = a (7^1) % 7^9 := by simp only [a_eq]; decide +kernel
theorem t_11_2 : a (11^2) % 11^9 = a (11^1) % 11^9 := by simp only [a_eq]; decide +kernel
theorem t_13_2 : a (13^2) % 13^9 = a (13^1) % 13^9 := by simp only [a_eq]; decide +kernel
theorem t_5_3 : a (5^3) % 5^12 = a (5^2) % 5^12 := by simp only [a_eq]; decide +kernel
theorem t_7_3 : a (7^3) % 7^12 = a (7^2) % 7^12 := by simp only [a_eq]; decide +kernel
theorem t_5_4 : a (5^4) % 5^15 = a (5^3) % 5^15 := by simp only [a_eq]; decide +kernel

#print axioms sanity
#print axioms t_5_2
#print axioms t_7_2
#print axioms t_11_2
#print axioms t_13_2
#print axioms t_5_3
#print axioms t_7_3
#print axioms t_5_4
