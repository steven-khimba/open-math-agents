#!/usr/bin/env python3
"""Generate exact Lucas certificates for the witness-prime lists."""

from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path

from sympy import factorint


HERE = Path(__file__).resolve().parent
SMALL_LIMIT = 1_000_000

WITNESS_ROOTS = [
    29078814248401,
    3421093417510114543,
    402488219476647465854701,
    12834296892228605022580847123,
    35610414405974739431643649,
    446552337332115313019790343,
]


def fifth_roots() -> list[int]:
    values = {
        int(fields[1])
        for line in (HERE / "fifth.log").read_text().splitlines()
        if len(fields := line.split()) >= 2 and int(fields[1]) > 10_000_000_000
    }
    return sorted(values)


def factors(p: int) -> dict[int, int]:
    return {int(q): int(e) for q, e in factorint(p - 1).items()}


def lucas_witness(p: int, fs: Iterable[int]) -> int:
    for a in range(2, 10_000):
        if pow(a, p - 1, p) == 1 and all(pow(a, (p - 1) // q, p) != 1 for q in fs):
            return a
    raise RuntimeError(f"No small Lucas witness found for {p}")


def certificate_nodes(roots: list[int]) -> list[int]:
    seen: set[int] = set()
    ordered: list[int] = []

    def visit(p: int) -> None:
        if p < SMALL_LIMIT or p in seen:
            return
        seen.add(p)
        for q in factors(p):
            visit(q)
        ordered.append(p)

    for root in roots:
        visit(root)
    return ordered


def disjunction_cases(count: int) -> str:
    return " | ".join("rfl" for _ in range(count))


def prime_branch(q: int) -> list[str]:
    if q < SMALL_LIMIT:
        return ["    · norm_num"]
    return [f"    · exact prime_{q}"]


def emit_prime(p: int) -> list[str]:
    fs = factors(p)
    repeated = [q for q, e in sorted(fs.items()) for _ in range(e)]
    a = lucas_witness(p, fs)
    lines = [
        f"private theorem prime_{p} : Nat.Prime {p} := by",
        f"  refine LucasCertificate.prime_of_factors (p := {p}) (a := {a})",
        f"    (qs := [{', '.join(map(str, repeated))}]) ?_ ?_ ?_ ?_",
        "  · norm_num",
        "  · intro q hq",
        "    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq",
        f"    rcases hq with {disjunction_cases(len(repeated))}",
    ]
    for q in repeated:
        lines.extend(prime_branch(q))
    lines.extend(
        [
            "  · apply LucasCertificate.pow_eq_one",
            "    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]",
            "  ·",
        ]
    )
    for q in sorted(fs):
        residue = pow(a, (p - 1) // q, p)
        lines.extend(
            [
                f"    have hne_{q} : ({a} : ZMod {p}) ^ (({p} - 1) / {q}) ≠ 1 := by",
                f"      apply LucasCertificate.pow_ne_one (r := {residue})",
                "      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]",
                "      · norm_num",
            ]
        )
    lines.extend(
        [
            "    intro q hq",
            "    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq",
            f"    rcases hq with {disjunction_cases(len(repeated))}",
        ]
    )
    for q in repeated:
        lines.append(f"    · exact hne_{q}")
    lines.append("")
    return lines


def emit_list_theorem(name: str, roots: list[int]) -> list[str]:
    lines = [
        f"theorem {name} : ∀ p ∈ ([{', '.join(map(str, roots))}] : List ℕ), Nat.Prime p := by",
        "  intro p hp",
        "  simp only [List.mem_cons, List.not_mem_nil, or_false] at hp",
        f"  rcases hp with {disjunction_cases(len(roots))}",
    ]
    for p in roots:
        lines.append(f"  · exact prime_{p}")
    return lines


INFRASTRUCTURE = """import Mathlib.NumberTheory.LucasPrimality
import Mathlib.Tactic

set_option maxRecDepth 100000

namespace Erdos939

namespace LucasCertificate

/-- Binary square-and-multiply in `Nat`, reducing after every multiplication. -/
def modPow (p a : ℕ) : ℕ → ℕ :=
  Nat.binaryRec' (1 % p) fun b _ _ r =>
    if b then (r * r * a) % p else (r * r) % p

private theorem modPow_bit (p a n : ℕ) (b : Bool) (h : n = 0 → b = true) :
    modPow p a (Nat.bit b n) =
      if b then (modPow p a n * modPow p a n * a) % p
      else (modPow p a n * modPow p a n) % p := by
  simpa only [modPow] using
    (Nat.binaryRec'_eq (motive := fun _ => ℕ) b n h
      (zero := 1 % p)
      (bit := fun b _ _ r => if b then (r * r * a) % p else (r * r) % p))

/-- The binary evaluator represents ordinary exponentiation in `ZMod p`. -/
theorem modPow_spec (p a n : ℕ) :
    ((modPow p a n : ℕ) : ZMod p) = (a : ZMod p) ^ n := by
  induction n using Nat.binaryRec' with
  | zero => simp [modPow, ZMod.natCast_mod]
  | bit b n h ih =>
      cases b with
      | false =>
          rw [modPow_bit p a n false h]
          simp only [Bool.false_eq_true, ↓reduceIte, Nat.bit_false_apply,
            ZMod.natCast_mod, Nat.cast_mul, ih]
          rw [← pow_two, ← pow_mul]
          congr 1
          omega
      | true =>
          rw [modPow_bit p a n true h]
          simp only [↓reduceIte, Nat.bit_true_apply, ZMod.natCast_mod,
            Nat.cast_mul, ih, pow_succ]
          congr 1
          rw [← pow_two, ← pow_mul]
          congr 1
          omega

theorem pow_eq_of_modPow_eq {p a n r : ℕ} (h : modPow p a n = r) :
    (a : ZMod p) ^ n = (r : ZMod p) :=
  (modPow_spec p a n).symm.trans (congrArg (fun x : ℕ => (x : ZMod p)) h)

theorem pow_eq_one {p a n : ℕ} (h : modPow p a n = 1) :
    (a : ZMod p) ^ n = 1 := by
  simpa using pow_eq_of_modPow_eq h

theorem pow_ne_one {p a n r : ℕ} (h : modPow p a n = r)
    (hr : r % p ≠ 1 % p) : (a : ZMod p) ^ n ≠ 1 := by
  rw [pow_eq_of_modPow_eq h]
  intro heq
  have heq' : ((r : ℕ) : ZMod p) = ((1 : ℕ) : ZMod p) := by simpa using heq
  exact hr ((ZMod.natCast_eq_natCast_iff' r 1 p).mp heq')

theorem prime_of_factors (p a : ℕ) (qs : List ℕ)
    (hprod : qs.prod = p - 1)
    (hprime : ∀ q ∈ qs, Nat.Prime q)
    (ha : (a : ZMod p) ^ (p - 1) = 1)
    (hneq : ∀ q ∈ qs, (a : ZMod p) ^ ((p - 1) / q) ≠ 1) : Nat.Prime p := by
  apply lucas_primality p (a : ZMod p) ha
  intro q hq hdiv
  apply hneq q
  apply mem_list_primes_of_dvd_prod hq.prime
  · intro r hr
    exact (hprime r hr).prime
  · rw [hprod]
    exact hdiv

end LucasCertificate

"""


def generate(path: Path, roots: list[int], theorem_name: str, include_infrastructure: bool) -> None:
    lines: list[str] = []
    if include_infrastructure:
        lines.extend(INFRASTRUCTURE.rstrip().splitlines())
    else:
        lines.extend([
            "import WitnessPrimes",
            "",
            "set_option maxRecDepth 100000",
            "",
            "namespace Erdos939",
            "",
        ])
    for p in certificate_nodes(roots):
        lines.extend(emit_prime(p))
    lines.extend(emit_list_theorem(theorem_name, roots))
    lines.extend(["", "end Erdos939", ""])
    path.write_text("\n".join(lines))


def main() -> None:
    generate(HERE / "WitnessPrimes.lean", WITNESS_ROOTS, "witnessPrimes", True)
    generate(HERE / "FifthPrimes.lean", fifth_roots(), "fifthPrimes", False)


if __name__ == "__main__":
    main()
