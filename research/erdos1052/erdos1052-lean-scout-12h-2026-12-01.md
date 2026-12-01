# Erdős 1052 Lean scout — 12-hour audit (2026-12-01)

## Bottom line

The strongest newly merged Lean result is a genuine one-path finiteness theorem for a **fixed rational reciprocal product**, not a complete fixed-transfer theorem and not a solution of Erdős 1052. A second merged proof constructs an unconditional completely additive Pratt-tree weight. Together they isolate useful structural work—bound the number of roots and rule out two arbitrarily long disjoint binary chains—but an additional abundance bridge is still required because the binary abundance occurring in the transfer problem varies with the exponent.

No cross-problem commit in the audited interval supplied a new primitive-divisor, multiplicative-order, Zsigmondy, Matveev, Mateev, Bugeaud–Laurent, or comparable theorem that closes that gap.

## Audit interval and coverage

- Exact UTC interval: **2026-12-01 06:53:56 through 2026-12-01 18:53:56**.
- Main repository: `lefttosolve2/open-math-agents`, default branch (`main`).
- The interval was partitioned into 48 adjacent 15-minute `committer-date` searches for commit metadata matching `Erdos`/`erdos`. No slice reached the connector's 100-result cap. Results were deduplicated at slice boundaries.
- Result: **1,006 unique merged/default-branch commits** across 107 apparent Erdős problem identifiers.
- **441/441 exact Erdős 1052 commits** were fetched with their diffs; zero fetch errors.
- **565/565 other Erdős commits** were fetched with their diffs; zero fetch errors.
- A separate `google-deepmind/formal-conjectures` default-branch scan fetched the latest 100 commits, whose range extended back to 2026-11-28. This fully covered all **25 commits** in the requested interval, including **9 commits touching 11 Erdős problem files**. None contained a transferable 1052 arithmetic lemma; they were proof-link, problem-entry, or unrelated results.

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

## Cross-problem findings

The full 565-commit non-1052 diff scan found no recent cross-problem theorem that materially advances the general-transfer gap. The nearest utilities were standard p-adic subtraction/factorial lemmas in Erdős 396 proofs, such as a valuation comparison under `p^L ∣ n+1`; they do not supply root bounds, disjoint-chain bounds, exact forest cancellation, or a new primitive-divisor theorem. They are therefore not promoted as a strategic dependency.

The `formal-conjectures` Erdős commits in-window concerned problems 44, 148, 162, 282, 295, 503, 620, 831, 891, 1085, and 1166 (one commit linked several). None provided a 1052-relevant arithmetic lemma.

## Important limitations

1. **Commit-name scope.** The 1,006 open-math-agents commits are exhaustive for default-branch commits in the exact interval whose indexed commit metadata matched `Erdos`/`erdos`. A generically titled commit that changed an Erdős file could be missed.
2. **Live generic-history fetch.** A blob-filtered shallow fetch of `origin main` (`git fetch --depth=5000 --filter=blob:none origin main`) was still active when this report was written. It had live `git remote-https` children but no output and no visible `index-pack`, so no byte progress or completion can be claimed. It was being observed without restart.
3. **Merged versus proposed.** This report covers default-branch/merged commits. It does not treat an unmerged PR commit as merged, nor a conditional reduction as proof of its assumptions.
4. **Lean trust boundary.** No added key file contained local `sorry`, `admit`, or `axiom`, and immediate imported reduction files checked were also clean. A full transitive import and `#print axioms` audit was not performed. GitHub commit signatures for the key bot merges were unsigned; signature status is orthogonal to Lean checking.

## Recommended focus

Use `coverFromStarts` as the organising structural theorem. Concentrate new mathematical and Lean work on a uniform root bound and on excluding two long disjoint binary chains for the transfer support. In parallel, prove the missing abundance bridge from the varying value `W / (1 + 2^-a)` to finitely many fixed rational products, or generalise the one-path argument uniformly in `a`. Only then does the already-merged one-path theorem supply the desired finiteness conclusion. The Pratt weight is a plausible invariant for the structural bounds; its exact cancellation identity has been independently derived but still needs Lean formalisation.
