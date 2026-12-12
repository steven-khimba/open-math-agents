# The upper bound in Erdős problem 367

Steven Kearney, with OpenAI Codex · 12 December 2026

[Problem](https://www.erdosproblems.com/367) · [Formal target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/367.lean) · [Lean conclusion](Erdos367.lean)

For a positive integer m let B(m) be the product of those exact prime powers in m whose exponents are at least two. For every fixed positive integer k we prove

$$P_k(n)=\prod_{n\le m<n+k}B(m)\le n^{2+o(1)}.$$

This is part (i), the remaining upper-bound question. The stronger estimate with a fixed multiple of n² already fails for k = 3 by Wouter van Doorn's construction. The distinction matters because a factor such as log n can grow without bound while remaining n to a vanishing exponent.

## Proof

Write M for the product of the k consecutive integers. For each prime p, let the exponents in the individual terms be a₁,…,aₖ. In P the exponent is the sum of those aᵢ which are at least two. In B(M) it is the entire sum if that sum is at least two, and zero otherwise. Hence **P divides B(M)**. For example B(2)B(3)B(4) = 4 whereas B(24) = 8. This direction avoids any loss from small primes shared by different terms.

[Transfer367.lean](Transfer367.lean) proves the required inequality for any finite set of positive integers. The product of their powerful parts is a powerful divisor of their product. For k ≥ 3 and each positive integer r we apply [Erdős 935(i)](Input935.lean) with ℓ = k − 1 and ε = 1/r. The closed interval [n,n+ℓ] is exactly [n,n+k). Consequently, for all sufficiently large n,

$$P_k(n)^r\le B(M)^r < n^{2r+1}.$$

For k = 1,2 we have P ≤ n(n+1) ≤ 2n², so the non-strict integer inequality holds once n ≥ 2ʳ. For n ≥ 2 set

$$e(n)=\max\{0,\log P_k(n)/\log n-2\}.$$

For every r we eventually have 0 ≤ e(n) ≤ 1/r. Thus e tends to zero and the claimed inequality follows. [Bridge367.lean](Bridge367.lean) gives this last step.

## Why the input holds

The proof of 935(i) uses the constant form of abc proved in the [OpenAI Lean library](OAI/NumberTheory/ABC/Main.lean). Write rad for the product of distinct prime divisors. Prime by prime, B(M) rad(M)² ≤ M². It therefore suffices to show that rad(M) grows at least as fast as n to the power k−1−η for arbitrarily small positive η, up to a constant.

[Fold935](Fold935.lean) and [Poly935](Poly935.lean) construct integer polynomials F,U with deg F = D > 0, positive leading coefficient, U nonzero of degree at most D+1 and F(F−h) dividing a power of U for a fixed nonzero h. All points 0,−1,…,−(k−1) are roots of U. The construction begins with F=X, h=1, U=X(X−1). To add a missing point w, order 0,h,F(w) as a < b < c. The polynomial

$$g(X)=(X-a)^{b-a}(X-c)^{c-b}$$

has g(b) nonzero and derivative zero at b. Write g−g(b)=(X−b)²R. Replace F by g(F), h by g(b) and U by the product of U, F−F(w) and R(F). This covers the new point, retains the old ones and increases the degree bound to at most D deg g + 1.

[Divide935](Divide935.lean) and [Glue935](Glue935.lean) separate the k linear factors from U, leaving degree t ≤ D+1−k. The shifted abc bound of [Shift935](Shift935.lean) applied to F(n), F(n)−h for sufficiently large n gives, for every δ > 0,

$$ n^D \ll (\operatorname{rad}(M)n^t)^{1+\delta}.$$

Indeed the common divisor divides h, and all primes of the two values divide U(n). Rearranging gives exponent D/(1+δ)−t ≥ k−1−Dδ/(1+δ). Taking δ sufficiently small proves the required radical estimate. [Finish935](Finish935.lean) absorbs the fixed constants using slack in ε.

## Attribution

- The connection between [367](https://www.erdosproblems.com/367) and [935](https://www.erdosproblems.com/935) is known. [Scott Hughes](https://github.com/scottdhughes/erdos367) previously formalised the upper bound conditional on a radical estimate. The Granville–Langevin method is discussed by P. Ribenboim, *Finite sets of binary forms*, Publ. Math. Debrecen 68 (2006), Lemma 4.2. [Max Guillabert](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000057) formalised implications from abc for 935. No mathematical priority is claimed.
- [@Oceanswave](https://github.com/Oceanswave) contributed [R2](https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/reductions/Erdos367.erdos_367.parts.i.R2.lean) and [R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos367.erdos_367.parts.i.R2.H1.lean) to Left to Solve. The transfer uses the powerful-divisor lemmas of [Daniel Veljjanoski](https://github.com/veljjanoski/formal-conjectures-proofs/blob/03e17cd05ef4d72abf00c889294efcfe9feb0d5f/FcProofs/Erdos935.lean) under [MIT](Pell-LICENSE). The bundled #935 project includes other results for context. [Consequences.lean](Consequences.lean) retains their source links and individual credits.
- Steven Kearney used OpenAI Codex to develop the polynomial proof, the transfer to 367 and this standalone integration. The [OpenAI abc formalisation](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean), Lean, Mathlib and Formal Conjectures retain their respective credits. See [NOTICE](NOTICE).

## Reproduction

Run **bash verify.sh** with elan, Git, Python 3 and network access. This uses Lean 4.34.1, pinned Mathlib and the 507 bundled OpenAI files. The audit checks the imported upper bound, product lemma, integer bound and exact conclusion. The reference comparison is separate. Run **lake build FormalConjectures.ErdosProblems.367** in the reference checkout at 9097e2f90e66d2f6244209cb1c07f7120d17ec53 with Lean 4.33.1, then **lake env lean /absolute/path/to/Compare367.lean**. No proof object is transferred between toolchains. This independent package is outside the Left to Solve checker.
