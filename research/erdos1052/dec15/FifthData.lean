import Std

/-! A compilable copy of Mathlib's minFacAux recursion (Mathlib.Data.Nat.Prime.Defs,
Apache 2.0, Microsoft Corporation, de Moura, Avigad and Carneiro).
Equality to Mathlib's function is proved in FifthSound. -/
namespace Erdos939.Fifth

def trial (n k : Nat) : Nat :=
  if n < k*k then n else if k ∣ n then k else trial n (k+2)
termination_by n + 2 - k
decreasing_by have := Nat.le_mul_self k; omega

def least (n : Nat) : Nat := if 2 ∣ n then 2 else trial n 3

def low (n q : Nat) : Bool := decide (q ∣ n) && !decide (q^3 ∣ n)

def scan (n : Nat) : Nat → Nat → Bool
  | 0, _ => false
  | k+1, d => if d ≤ 1 then false else
      let q := least d
      low n q || scan n k (d/q)

def small : List Nat :=
  [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89,
  97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191,
  193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293,
  307, 311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419,
  421, 431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499, 503, 509, 541, 601, 631,
  701, 761, 941, 971, 1031, 1361, 1511, 1621, 2081, 2161, 3181, 3221, 3251, 3331, 4561, 4721,
  4931, 5641, 7451, 8641, 10391, 12541, 12841, 13151, 19961, 20261, 24971, 28591, 28921, 30911,
  42101, 50021, 52981, 85381, 107671, 120091, 241061, 401981, 1026251, 1432681, 3482231,
  24362431, 28248401, 87468841, 114514451, 124732651, 312079601, 7453280411]

def large : List Nat :=
  [12318477961, 815490382061, 2155423127411, 6440927505281, 9257375211911,
  150929537548434757056551, 488279296878124997500001, 3162859330309718607834341,
  45701921727694361080224001, 1516281215783438201960217601, 15443702344465804616358740401,
  38444883251934144754095623861, 50534431948278626456085548341, 332025496759579002018518932421,
  1063453667496939003840703960001, 15694333640948256254427461041601]

def test (i : Nat) : Bool :=
  let p := 8*i+7
  let n := p^5+1
  scan n 28 (i+1) || (least p != p) || (small ++ large).any (low n)

def sweep : Bool :=
  (List.range 4096).all fun j => (List.range 4096).all fun i => test (4096*j+i)


end Erdos939.Fifth
