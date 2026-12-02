# Post-audit Lean scout: four reusable Erdős 1052 results

## Snapshot and method

The preceding local 12-hour scout ended at `2026-12-01T18:53:56Z`. A
first-parent local `origin/main` inspection found a batch of thirteen Erdős
1052 commits at `2026-12-01T18:54:53Z`. This note records four whose full
diffs were read through the authenticated GitHub connector, rather than
inferring statements from opaque target names.

The local checkout is a partial clone. Its newly merged blobs were not
available locally, and ordinary network DNS to GitHub was unavailable during
this audit. The connector returned the commit diffs, but this machine did not run Lean itself. The connector returned no direct commit statuses or PR-triggered workflow runs for these four commits. Their PR authors report checks, but those reports and the merged proof-path placement are not independent evidence that a Lean build passed in this session.

To replay after fetching the relevant upstream revision and dependencies:

```sh
git checkout <commit>
tools/check.sh proofs/<exact-file>.lean verdict.json
cat verdict.json
```

`VERIFY.md` documents that command as the repository's local equivalent of
its proof check. Do not treat it as executed evidence for this note.

## Two new transfer-243 exponent exclusions

### Odd multiples of 2168

- Commit: [`f0b12a9369037ec7fc3dc18025437e2b96bb79d8`](https://github.com/lefttosolve2/open-math-agents/commit/f0b12a9369037ec7fc3dc18025437e2b96bb79d8), merged at `2026-12-01T18:54:53Z`.
- File: `proofs/Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3.R1.H2.R1.H2.R1.H2.R2.H4.R3.H2.R1.H2.lean`.
- Exact reusable theorem:

  ```lean
  theorem OMA.Helpers.k_d2168 {m e : ℕ} {P : Finset ℕ}
      (hP : ∀ p ∈ P, p.Prime ∧ p ≠ 2)
      (E : (2 ^ m + 1) * (1 + 3 ^ e) * ∏ p ∈ P, (p + 1)
           = 2 ^ (m + 1) * 3 ^ e * ∏ p ∈ P, p)
      (hd : 2 ^ 2168 + 1 ∣ 2 ^ m + 1) : False
  ```

The formal proof forces two distinct simple primes from `2^2168 + 1` and
derives a duplicate factor `5` in their successors. Since a divisor layer
`2^d+1` divides `2^a+1` exactly when `a/d` is odd in this use, it excludes

\[
  a \equiv 2168 \pmod {4336}.
\]

### Odd multiples of 2936

- Commit: [`26ebe85498a39d59fb4ac70c1a7892117808a315`](https://github.com/lefttosolve2/open-math-agents/commit/26ebe85498a39d59fb4ac70c1a7892117808a315), merged at `2026-12-01T18:54:53Z`.
- File: `proofs/Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3.R1.H1.R1.H2.R1.H2.R2.H4.R3.H1.R1.H4.lean`.
- Exact reusable theorem:

  ```lean
  theorem OMA.Helpers.k_d2936 {m e : ℕ} {P : Finset ℕ}
      (hP : ∀ p ∈ P, p.Prime ∧ p ≠ 2)
      (E : (2 ^ m + 1) * (1 + 3 ^ e) * ∏ p ∈ P, (p + 1)
           = 2 ^ (m + 1) * 3 ^ e * ∏ p ∈ P, p)
      (hd : 2 ^ 2936 + 1 ∣ 2 ^ m + 1) : False
  ```

This forces the simple prime `269259496138438753` from `2^2936 + 1`; its
successor has a factor `13^2`, contradicting the simple-row balance. It
excludes

\[
  a \equiv 2936 \pmod {5872}.
\]

### Applicability and novelty check

The current transfer-243 note explicitly has `3^5` as the sole repeated odd
row and places `31`, `61`, and every binary-forest vertex in a simple set
`S`. Its displayed balance equation is exactly the `E` hypothesis above with
`m=a`, `e=5` and `P=S`. Thus both theorems apply to that exact residual core,
provided the preceding reduction to that core is retained.

Neither base is an odd multiple of an existing documented base
`10,12,14,21,27,30,26,54,152,206,218,226,209,233,214,254,262,274,278,298,314,362`.
Therefore neither new progression is contained in the prior transfer-243
progressions. They do not address arbitrary transfer or unbounded branching.

## Formal product balance

- Commit: [`f20784eb2d7e59fc5f4bd41046a77d3c05c87518`](https://github.com/lefttosolve2/open-math-agents/commit/f20784eb2d7e59fc5f4bd41046a77d3c05c87518), merged at `2026-12-01T18:54:53Z`.
- File: `proofs/Erdos1052.erdos_1052.R4.H2.R1.H1.R1.H3.R1.H1.lean`.
- Namespace: `Unitary1052`.
- Exact theorem:

  ```lean
  theorem Unitary1052.prod_eq_two_mul {n : ℕ}
      (h : Erdos1052.IsUnitaryPerfect n) :
      ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) = 2 * n
  ```

The same file proves `sum_udiv_eq_prod`, the corresponding unitary-divisor
product formula. This is a useful formal foundation for a forest balance or
Pratt-weight identity. It supplies no bound on roots, branches, or paths.

## Mersenne-terminal/seed incompatibility

- Commit: [`cd5e0c947645e82789a82f47bb4666a43619c3f2`](https://github.com/lefttosolve2/open-math-agents/commit/cd5e0c947645e82789a82f47bb4666a43619c3f2), merged at `2026-12-01T18:54:53Z`.
- File: `proofs/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1.R2.H2.R2.H2.lean`.
- Exact theorem:

  ```lean
  theorem mers2 (q a : ℕ) (hq : q.Prime) (h3 : 3 < q)
      (h : ordCompl[2] (1 + q) = 1) :
      7 ≤ q ∧ q % 24 = 7 ∧ ¬ q ∣ 2 ^ a + 1
  ```

Here `ordCompl[2](q+1)=1` means `q+1` is a power of two. It formalises that
a Mersenne-prime terminal cannot itself be a binary-seed factor. This is a
local forest rule, likely already used informally; it does not rule out
multi-path escape or control path starts.

## Coverage limitation

The thirteen post-cutoff commits were identified from the local `origin/main`
history, then four direct-relevance diffs were connector-read. The remaining
nine are a mix of proof files and reductions; they were not theorem-by-theorem
audited here. This note is therefore a targeted supplement, not a second
complete audit of all post-cutoff commits.
