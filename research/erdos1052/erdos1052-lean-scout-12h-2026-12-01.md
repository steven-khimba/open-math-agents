# Erdős 1052 Lean scout — 12-hour audit (2026-12-01)

## Bottom line

The strongest newly merged Lean result is a genuine one-path finiteness theorem for a **fixed rational reciprocal product**, not a complete fixed-transfer theorem and not a solution of Erdős 1052. A second merged proof constructs an unconditional completely additive Pratt-tree weight. Together they isolate useful structural work—bound the number of roots and rule out two arbitrarily long disjoint binary chains—but an additional abundance bridge is still required because the binary abundance occurring in the transfer problem varies with the exponent.

No cross-problem commit whose theorem diff was reviewed supplied a new primitive-divisor, multiplicative-order, Zsigmondy, Matveev, Mateev, Bugeaud–Laurent, or comparable theorem that closes that gap. The bulk-sync and moving-snapshot limitations are detailed below.

## Audit interval and coverage

- Exact UTC interval: **2026-12-01 06:53:56 through 2026-12-01 18:53:56**.
- Main repository: `lefttosolve2/open-math-agents`, default branch (`main`).
- The interval was partitioned into 48 adjacent 15-minute `committer-date` searches for commit metadata matching `Erdos`/`erdos`. No slice reached the connector's 100-result cap. Results were deduplicated at slice boundaries.
- Result: **1,006 unique merged/default-branch commits** across 107 apparent Erdős problem identifiers.
- **441/441 exact Erdős 1052 commits** were fetched with their diffs; zero fetch errors.
- **565/565 other Erdős commits** were fetched with their diffs; zero fetch errors.
- A separate `google-deepmind/formal-conjectures` default-branch scan fetched the latest 100 commits, whose range extended back to 2026-11-28. This fully covered all **25 commits** in the requested interval, including **9 commits touching 11 Erdős problem files**. None contained a transferable 1052 arithmetic lemma; they were proof-link, problem-entry, or unrelated results.

A second, subject-independent audit completed after a blob-filtered shallow fetch of the same repository. On the fetched `origin/main` snapshot there were **2,934 reachable commits** whose committer timestamps lay in the exact interval. Of these, **1,929** had subjects containing none of ASCII `Erdos`, lowercase `erdos`, or accented `Erdős`. Every one of those 1,929 commits was compared with its **first parent** for changed paths matching `Erdos*`/`erdos-*`: **9** touched such paths and **2** touched Erdős 1052 paths. One of the two was a genuine hidden 1052 proof (`80aac69...`, documented below); the other was a large upstream-sync merge (`ddffd856...`, discussed under limitations). The shallow 5,000-commit history reached back to commit `01494810...` at `2026-11-30T18:26:23Z`, safely before the lower endpoint of the requested interval.

An earlier live REST inventory, taken while the branch history was moving, returned **2,952 unique in-window commits**, 18 more than the later fetched `origin/main` snapshot. The earlier 2,952-SHA set was not retained as a standalone artefact, so those 18 identities cannot now be reconstructed by subtracting the later set. They are therefore **not** claimed as individually changed-path-audited. The authoritative exhaustive statement in this report is for the later 2,934-commit reachable `origin/main` snapshot; the separate 1,006 title-matched diffs were all fetched at search time.

The three key open-math-agents commits below have equal Git author and committer timestamps according to GitHub's commit API. The time filter itself was applied to committer/default-branch indexing.

## 1. One-path fixed-rational-product finiteness (highest-value result)

- Commit: [`254d3acd39660b44fc75f86d9b5f08c17075a4a5`](https://github.com/lefttosolve2/open-math-agents/commit/254d3acd39660b44fc75f86d9b5f08c17075a4a5)
- Author time: `2026-12-01T18:30:47Z`
- Committer time: `2026-12-01T18:30:47Z`
- GitHub status: unsigned merge commit; this is not the same thing as Lean proof validity.
- The commit **added** the 1,027-line file [`reductions/Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H2.R1.H4.R2.H1.R1.H1.R3.lean`](https://github.com/lefttosolve2/open-math-agents/blob/254d3acd39660b44fc75f86d9b5f08c17075a4a5/reductions/Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H2.R1.H4.R2.H1.R1.H1.R3.lean). Therefore `finiteOnePathSupports` was introduced by this commit, not merely encountered in a pre-existing changed file.

The public theorem is unconditional apart from its displayed elementary parameters:

```lean
theorem finiteOnePathSupports (m N D : ℕ) (n0 : 0<N) (d0 : 0<D) :
    {X : Finset ℕ | (∀p∈X,0<p) ∧ (∏p∈X,(1+(p:ℝ)⁻¹))=(N:ℝ)/D ∧
      ∃ (r : ℕ) (p s : ℕ→ℕ), (∀i≤r,(p i).Prime ∧ Odd (p i)) ∧
        (∀i<r,0<s i) ∧ (∀i<r,p (i+1)+1=2^(s i)*p i) ∧
        (range r).image (fun i => p (i+1))⊆X ∧
        (X\(range r).image (fun i => p (i+1))).card ≤ m}.Finite
```

Meaning: for fixed positive rational abundance `N/D`, there are only finitely many supports that differ by at most `m` vertices from one simple binary chain. This is not yet the transfer conclusion: the relevant binary abundance has the form `W / (1 + 2^-a)` and therefore varies with `a` unless a further argument fixes or controls it.

The same added file proves the structural bridge:

```lean
theorem coverFromStarts {X : Finset ℕ} {M D : ℕ}
    (pr : ∀p∈X,p.Prime ∧ Odd p)
    (unique : ∀c∈X,∀p∈X,∀q∈X,c∣p+1 → c∣q+1 → p=q)
    (hstart : (X.filter (fun q => ∀p∈X,¬∃s : ℕ,
      0<s ∧ q+1=2^s*p)).card ≤ M)
    (second : ... → Disjoint ... → min r u≤D) :
    ∃ (r : ℕ) (p s : ℕ→ℕ), ... ∧
      (X\(range r).image (fun i => p (i+1))).card ≤ (D+1)*(M+1)+1
```

It also proves:

- `componentAbundance`: for unitary-perfect `n`, its distinct prime-power components have reciprocal product `2` and ordinary product `n`.
- `distinctSuppliers`: among simple odd components, a component can divide `p+1` for at most one simple supplier.

These are machine-checked Lean theorem bodies in the added file. The file and its immediate imported reduction file contain no textual `sorry`, `admit`, or `axiom`. I did **not** run a full transitive `#print axioms` audit of every imported Mathlib/OMA declaration, so the precise claim is “accepted Lean proof with no local or immediate-import placeholder found”, not an independently certified axiom-free closure. The file's final `main` theorem remains conditional (`H1 → H2 → ...`); that conditional wrapper must not be confused with the unconditional helper theorems above.

### Fit to the remaining 1052 gap

This does not prove arbitrary fixed-transfer finiteness. It proves the one-path-plus-bounded-exceptions case only **after the reciprocal product is fixed to one rational `N/D`**. The remaining obligations are:

1. uniformly bound the number of roots/starting vertices; and
2. uniformly bound the shorter of any two disjoint binary chains.
3. bridge the varying abundance `W / (1 + 2^-a)` to a fixed-rational-product theorem—by proving only finitely many relevant abundance values, stratifying into finitely many fixed values, or adapting the one-path proof uniformly in `a`.

The first two items let `coverFromStarts` give bounded distance from one chain. `finiteOnePathSupports` then gives finiteness only once item 3 has supplied the fixed-`N/D` bridge.

## 2. Completely additive Pratt-tree weight

- Commit: [`94f5b8fcbf08423f43719791f55666dbe39236bc`](https://github.com/lefttosolve2/open-math-agents/commit/94f5b8fcbf08423f43719791f55666dbe39236bc)
- Author time: `2026-12-01T18:22:10Z`
- Committer time: `2026-12-01T18:22:10Z`
- The commit **added** the 125-line proof file [`proofs/Erdos1052.erdos_1052.R2.H2.R4.H2.R3.H1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/94f5b8fcbf08423f43719791f55666dbe39236bc/proofs/Erdos1052.erdos_1052.R2.H2.R4.H2.R3.H1.lean).

It exposes:

```lean
theorem OMA.solution :
  OMA.R_Erdos1052_erdos_1052_R2_H2_R4_H2_R3.H1
```

where `H1` is exactly:

```lean
∃ W : ℕ → ℕ → ℕ,
  (∀ r, W r 1 = 0) ∧
  (∀ r a b, 0 < a → 0 < b → W r (a*b) = W r a + W r b) ∧
  (∀ r, W r 2 = if r = 2 then 1 else 0) ∧
  (∀ r p, Nat.Prime p → 3 ≤ p →
    W r p = (if p = r then 1 else 0) + W r (1+p)) ∧
  (∀ n, n ≤ 2 ^ W 2 n)
```

Internal theorem/definition names include `wp`, `W`, `W_one`, `W_mul`, `W_prime`, `W_eq_sum_primeFactors`, `W_two`, `W_odd_prime`, `expansion_dominates`, `dom_W_two`, and `main_h1`; most are private. The proof file and its immediate imported reduction file contain no textual `sorry`, `admit`, or `axiom`; again, no complete transitive `#print axioms` audit was run.

This is useful for terminal-two counts and tree-count lower bounds. It does **not** itself prove the proposed exact fixed-transfer cancellation identity

`W 2 (2^a + 1) - a = W 2 D - floor(log2 D)`.

That identity has since been derived informally and saved by the main investigation, but it is not Lean-proved. The commit audited here does not establish it, so formalising it (or an equivalent exact forest-balance statement) remains a separate Lean obligation.

## 3. Shifted-power dyadic congruence

- Commit: [`3b9d2df5440971bf195f5b521ef07860728436e6`](https://github.com/lefttosolve2/open-math-agents/commit/3b9d2df5440971bf195f5b521ef07860728436e6)
- Author time: `2026-12-01T18:22:10Z`
- Committer time: `2026-12-01T18:22:10Z`
- The commit **added** [`reductions/Erdos1052.erdos_1052.R3.H2.R14.H3.R1.H1.R2.lean`](https://github.com/lefttosolve2/open-math-agents/blob/3b9d2df5440971bf195f5b521ef07860728436e6/reductions/Erdos1052.erdos_1052.R3.H2.R14.H3.R1.H1.R2.lean).

The useful local lemma is unconditional but private:

```lean
private lemma shifted_power_congruence {b e q : ℕ} (hq : q.Prime)
    (hq2 : q ≠ 2) (hd : q ∣ b ^ e + 1) :
    2 ^ (padicValNat 2 e + 1) ∣ q - 1 := by
```

It is proved using existing Mathlib machinery (`Nat.pow_pow_add_primeFactors_one_lt`) and then used inside a conditional reduction. It is directly relevant to dyadic congruence layers, but because it is private it would need to be reproved or extracted for reuse.

## 4. Hidden generic-title 1052 proof: divisibility by 3

- Commit: [`80aac69de78b571bb3e606dbbf29fcd8d536fd3e`](https://github.com/lefttosolve2/open-math-agents/commit/80aac69de78b571bb3e606dbbf29fcd8d536fd3e)
- Subject: `Prove when 1 + p^e is divisible by 3. (#119683)`
- Author time: `2026-12-01T07:28:40Z`
- Committer time: `2026-12-01T07:28:40Z`
- Added proof file: [`proofs/Erdos1052.erdos_1052.R2.H1.R1.H1.R1.H1.R2.H3.R3.H1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/80aac69de78b571bb3e606dbbf29fcd8d536fd3e/proofs/Erdos1052.erdos_1052.R2.H1.R1.H1.R1.H1.R2.H3.R3.H1.lean)

Its public theorem `OMA.solution` proves the reduction hypothesis `H1`:

```lean
∀ p e : ℕ,
  (p % 3 = 2 ∧ Odd e → 3 ∣ 1 + p ^ e) ∧
  ((p % 3 = 1 ∨ (p % 3 = 2 ∧ Even e)) → ¬ 3 ∣ 1 + p ^ e)
```

The proof uses `ZMod 3`. It is a useful exact three-adic ledger fact, but elementary and does not address the fixed-transfer/forest gap.

This is a proof of **H1 only**, not the parent reduction. The parent file defines `main : H1 → H2 → H3 → H4 → ...`; its comment labels H1, H2 and H3 “proved” and H4 open, but the exact sibling tree on the audited snapshot contains proof files only for H1 and H2, not H3. H2 predates this interval. Therefore this audit treats H1 as machine-proved by `80aac69...`, does not infer a merged proof of H3 from the comment alone, and does not treat the conditional parent `main` as solved.

## Cross-problem findings

The full 565-commit non-1052 diff scan found no recent cross-problem theorem that materially advances the general-transfer gap. The nearest utilities were standard p-adic subtraction/factorial lemmas in Erdős 396 proofs, such as a valuation comparison under `p^L ∣ n+1`; they do not supply root bounds, disjoint-chain bounds, exact forest cancellation, or a new primitive-divisor theorem. They are therefore not promoted as a strategic dependency.

The `formal-conjectures` Erdős commits in-window concerned problems 44, 148, 162, 282, 295, 503, 620, 831, 891, 1085, and 1166 (one commit linked several). None provided a 1052-relevant arithmetic lemma.

## Important limitations

1. **Current-main versus moving REST snapshot.** The subject-independent first-parent path audit is exhaustive for all 2,934 commits reachable from the later fetched `origin/main` snapshot in the exact interval. The earlier REST inventory returned 2,952 commits while branch history was moving. Because its complete SHA set was not persisted, the 18-item difference cannot be identified or classified retrospectively from the later branch alone; this report does not imply that those 18 are unreachable through GitHub if their SHAs were known, nor that their generic-title diffs were checked. All 1,006 title-matched diffs were separately fetched and reviewed.
2. **Generic merges.** The first-parent scan found `ddffd856...`, an upstream-sync merge whose comparison with its first parent listed 8,776 Erdős paths, including 4,280 1052 paths. It was classified as a bulk import of duplicate upstream history from its merge role and path shape. Those 8,776 individual file diffs were **not** theorem-by-theorem reviewed, so no such claim is made. The meaningful generic-title, non-sync 1052 hit was the `80aac69...` proof above.
3. **First-parent semantics.** Generic commits were checked against their first parent, which is the appropriate view of what each commit introduced onto the audited branch. Alternate-parent comparisons of merges can expose large duplicate histories and were not treated as thousands of new results.
4. **Merged versus proposed.** This report covers default-branch/merged commits. It does not treat an unmerged PR commit as merged, nor a conditional reduction as proof of its assumptions.
5. **Lean trust boundary.** No added key file contained local `sorry`, `admit`, or `axiom`, and immediate imported reduction files checked were also clean. A full transitive import and `#print axioms` audit was not performed. GitHub commit signatures for the key bot merges were unsigned; signature status is orthogonal to Lean checking.

## Recommended focus

Use `coverFromStarts` as the organising structural theorem. Concentrate new mathematical and Lean work on a uniform root bound and on excluding two long disjoint binary chains for the transfer support. In parallel, prove the missing abundance bridge from the varying value `W / (1 + 2^-a)` to finitely many fixed rational products, or generalise the one-path argument uniformly in `a`. Only then does the already-merged one-path theorem supply the desired finiteness conclusion. The Pratt weight is a plausible invariant for the structural bounds; its exact cancellation identity has been independently derived but still needs Lean formalisation.
