import ThmAChecker

/-!
# Finite classification step: the checker (no Mathlib; core `Nat`/`List` only)

Setting: `n = 2^a z^e m` unitary perfect, `m` odd squarefree, `z` an odd prime not dividing `m`,
`Q` = primes of `m`.  Then `cA a * (z^e + 1) * ∏_{p∈Q} (p+1) = 2^(a+1) z^e ∏_{p∈Q} p` with `cA 0 = 1`,
`cA a = 2^a + 1` (`a ≥ 1`).  For each `a ≤ A` a chase `F` lists primes forced into `Q` (each divides
the running product `acc`), and ends with
* `X q` : an odd prime `q ≠ z` with `q² ∣ acc` (impossible),
* `Z`   : `z^(e+1) ∣ acc` (impossible),
* `C u v` : `acc = 2^u z^v ∏ F`; then `Q = F`, and if `2^u z^v = 2^(a+1) z^e` the number
  `2^a z^e ∏ F` must be in the list `sols`.
Primality: trial division (`isPrimeT`) below `2^20`, Pratt certificates (`prattOk`) for larger primes.
-/

namespace Classify

open ThmA (lprod)

def rbound (q : Nat) : Nat := 2 ^ (Nat.log2 q / 2 + 1)

def isPrimeT (q : Nat) : Bool :=
  decide (2 ≤ q) && (List.range (rbound q)).all (fun d => decide (d < 2) || (q % d != 0))

/-- `pmAux k b e m = b^e % m` whenever `e < 2^k` -/
def pmAux : Nat → Nat → Nat → Nat → Nat
  | 0, _, _, m => 1 % m
  | k + 1, b, e, m =>
      if e = 0 then 1 % m else
      if e % 2 = 1 then pmAux k (b * b % m) (e / 2) m * b % m else pmAux k (b * b % m) (e / 2) m

def powMod (b e m : Nat) : Nat := pmAux (Nat.log2 e + 1) b e m

/-- Pratt certificates, checked in order; a factor `q` of `p - 1` must be certified earlier or pass
trial division. -/
def prattOk : List Nat → List (Nat × Nat × List (Nat × Nat)) → Bool
  | _, [] => true
  | known, (p, a, fs) :: rest =>
      decide (2 ≤ p) && (p - 1 == lprod (fs.map fun x => x.1 ^ x.2)) &&
      fs.all (fun x => known.contains x.1 || (decide (x.1 < 2 ^ 20) && isPrimeT x.1)) &&
      (powMod a (p - 1) p == 1) && fs.all (fun x => powMod a ((p - 1) / x.1) p != 1) &&
      prattOk (p :: known) rest

def primeOk (big : List Nat) (q : Nat) : Bool :=
  big.contains q || (decide (q < 2 ^ 20) && isPrimeT q)

inductive Kind where
  | X (q : Nat) : Kind
  | Z : Kind
  | C (u v : Nat) : Kind

def cA (a : Nat) : Nat := if a = 0 then 1 else 2 ^ a + 1

def chaseZ (big : List Nat) (z : Nat) : Nat → List Nat → List Nat → Bool
  | _, _, [] => true
  | acc, P, q :: rest =>
      primeOk big q && (q != 2) && (q != z) && (acc % q == 0) && !P.contains q &&
      chaseZ big z (acc * (q + 1)) (q :: P) rest

def entryOk (big : List Nat) (z e a : Nat) (sols : List Nat) (F : List Nat) : Kind → Bool
  | .X q => chaseZ big z (cA a * (z ^ e + 1)) [] F && primeOk big q && (q != 2) && (q != z) &&
      ((cA a * (z ^ e + 1) * lprod (F.map (· + 1))) % (q * q) == 0)
  | .Z => chaseZ big z (cA a * (z ^ e + 1)) [] F &&
      ((cA a * (z ^ e + 1) * lprod (F.map (· + 1))) % z ^ (e + 1) == 0)
  | .C u v => chaseZ big z (cA a * (z ^ e + 1)) [] F &&
      (cA a * (z ^ e + 1) * lprod (F.map (· + 1)) == 2 ^ u * z ^ v * lprod F) &&
      ((2 ^ u * z ^ v != 2 ^ (a + 1) * z ^ e) || sols.contains (2 ^ a * z ^ e * lprod F))

def caseOk (big : List Nat) (z e A : Nat) (sols : List Nat)
    (cert : List (Nat × List Nat × Kind)) : Bool :=
  (List.range (A + 1)).all fun a =>
    match cert.lookup a with
    | some (F, k) => entryOk big z e a sols F k
    | none => false

end Classify
