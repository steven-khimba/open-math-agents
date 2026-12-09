# R49.H2 assessment: DeBoer 1993 and the one-repeated-prime target (2026-12-09)

## The target on disk

`reductions/Erdos1052.erdos_1052.R49.lean` (upstream main):

```lean
def H2 : Prop :=
  {n : ℕ | Erdos1052.IsUnitaryPerfect n ∧ ∃ z : ℕ, ∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z}.Finite
```

(exactly one repeated odd prime `z`).  Its reduction
`reductions/Erdos1052.erdos_1052.R49.H2.R1.lean` (credit @masonhargrave,
after Hargrave 2026 §5, Theorem 5.7) splits by the size of `z`:

| step | statement | status |
|---|---|---|
| H1 | `z >= 1269` forces `(z, t) = (65537, 4)` or `(167772161, 23)` | open PR #208990 |
| H2 | phantom case `z = 65537`, `t = 4` does not occur | open PR #208229 |
| H3 | phantom case `z = 167772161`, `t = 23` does not occur | open PR #207605 |
| H4 | `z < 1269`: finitely many `n` | **open, no PR** |

(`t = v2(v2 n)`.)  The note itself says H4's next reduction splits by the
exponent of `z`.

## Where DeBoer 1993 fits

DeBoer (Zbl 0805.11006): **90 is the only unitary perfect number of the
form `2^m * 3^2 * s` with `s` squarefree and coprime to 6.**

Inside H4 this is exactly the branch `z = 3` with exponent of 3 equal to 2
(H4's hypothesis makes every other odd row simple, so `s` is squarefree and
coprime to 6).  So DeBoer is a proved subcase of H4 -- not of H1, H2 or H3.

Bounded re-check here (exact ILP, box `a <= 40`, odd components `<= 10^6`,
`3^2` forced, exactly one repeated odd base, all others simple and coprime
to 6): the only unitary perfect number found is 90.  Consistent with
DeBoer, but a box is not a proof.

## Can it be formalized or used to split?

- **Formalized?** Only with the paper's proof, which is not available
  locally (zbMATH record only; no text).  Re-proving it from scratch is a
  research task comparable to the other one-repeat arguments.
- **Used to split?** Yes in principle: H4 by the exponent of `z` (as the
  authors plan), with DeBoer closing `(z, e_z) = (3, 2)` inside the
  exponent-2 branch.  It does not touch the other 1267 values of `z`.
- **Duplication check:** H1, H2 and H3 each have an open PR right now, so
  work there would duplicate.  H4 is untaken.

## Recommendation

Do not duplicate H1-H3.  The productive DeBoer-shaped step is a further
reduction of H4 split by the exponent of `z`, with the `(z, e) = (3, 2)`
branch cited to DeBoer (and, if pursued, re-proved or formalized).  Note
that even a complete H4 leaves H2/H3 pending their certified searches.

## Draft of H4.R1 (not filed, not yet checked)

The desk refused a lease on H4 on 2026-12-09 (`not_found_or_solved`) even
though its page shows it unleased, unblocked and unsolved, so nothing was
submitted.  The intended content:

```lean
namespace OMA.R_Erdos1052_erdos_1052_R49_H2_R1_H4_R1

/-- One repeated odd prime z < 1269, with the exponent of z equal to two. -/
def H1 : Prop :=
  {n : ℕ | Erdos1052.IsUnitaryPerfect n ∧
    ∃ z : ℕ, z < 1269 ∧ (∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z) ∧
      n.factorization z = 2}.Finite

/-- One repeated odd prime z < 1269, with the exponent of z at least three. -/
def H2 : Prop :=
  {n : ℕ | Erdos1052.IsUnitaryPerfect n ∧
    ∃ z : ℕ, z < 1269 ∧ (∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z) ∧
      3 ≤ n.factorization z}.Finite

theorem main : H1 → H2 → OMA.R_Erdos1052_erdos_1052_R49_H2_R1.H4 := by
  intro h1 h2
  refine Set.Finite.subset (h1.union h2) ?_
  rintro n ⟨hn, z, hz, honly⟩
  have h2le : 2 ≤ n.factorization z :=
    (Nat.prime_iff.mpr ?_).pow_dvd_iff_le_factorization ?_ |>.mp ?_  -- skeleton
  rcases Nat.lt_or_ge n.factorization z 3 with hlt | hge
  · exact Or.inl ⟨hn, z, hz, honly, by omega⟩
  · exact Or.inr ⟨hn, z, hz, honly, hge⟩

end OMA.R_Erdos1052_erdos_1052_R49_H2_R1_H4_R1
```

The `main` proof needs `z` prime (it is: `p ^ 2 ∣ n` for a prime `p = z`
plus `z ≠ 0`) and `z ^ 2 ∣ n` from `honly z`, giving
`2 ≤ n.factorization z` by `Nat.Prime.pow_dvd_iff_le_factorization`.
The file needs a local `tools/oma.sh check` before it may be filed.

## Reproducibility note

The local partial clone's `git fetch` of main hangs in this environment
(negotiation timeout), so upstream files were read through the GitHub API
at main `9ef1a679`; `raw.githubusercontent.com` was rate limited.
