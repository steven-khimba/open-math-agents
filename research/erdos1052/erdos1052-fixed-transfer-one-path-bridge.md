# Fixed-transfer one-path bridge by adjoining the dyadic origin

## Result

Let \(W=N/D\) with positive integers \(N,D\), and fix \(m\ge 0\).
For every \(a\ge 1\), suppose \(X_a\) is a finite set of odd primes such
that
\[
  \prod_{p\in X_a}\left(1+\frac1p\right)
    = \frac{W}{1+2^{-a}},                                      \tag{1}
\]
and suppose there is an embedded pure odd-prime chain \(C_a\subseteq X_a\)
with
\[
  |X_a\setminus C_a|\le m.                                    \tag{2}
\]
Then only finitely many pairs \((a,X_a)\) can occur.

The proof uses the machine-checked Lean theorem
[`finiteOnePathSupports`](https://github.com/lefttosolve2/open-math-agents/blob/254d3acd39660b44fc75f86d9b5f08c17075a4a5/reductions/Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H2.R1.H4.R2.H1.R1.H1.R3.lean),
introduced in commit
[`254d3acd39660b44fc75f86d9b5f08c17075a4a5`](https://github.com/lefttosolve2/open-math-agents/commit/254d3acd39660b44fc75f86d9b5f08c17075a4a5).
Its relevant signature is

```lean
theorem finiteOnePathSupports (m N D : ℕ) (n0 : 0<N) (d0 : 0<D) :
    {X : Finset ℕ | (∀p∈X,0<p) ∧
      (∏p∈X,(1+(p:ℝ)⁻¹))=(N:ℝ)/D ∧
      ∃ (r : ℕ) (p s : ℕ→ℕ),
        (∀i≤r,(p i).Prime ∧ Odd (p i)) ∧
        (∀i<r,0<s i) ∧
        (∀i<r,p (i+1)+1=2^(s i)*p i) ∧
        (range r).image (fun i => p (i+1))⊆X ∧
        (X\(range r).image (fun i => p (i+1))).card ≤ m}.Finite
```

The crucial detail is that every member of `X` need only be positive.
Primality and oddness are required only of the embedded chain.

## Proof

Put
\[
                   Y_a=X_a\cup\{2^a\}.
\]
Since \(a\ge1\), the integer \(2^a\) is positive and even. Every member
of \(X_a\) is odd, so \(2^a\notin X_a\). Therefore the finite-product
identity for an inserted element and (1) give
\[
\begin{aligned}
 \prod_{y\in Y_a}\left(1+\frac1y\right)
  &=\left(1+\frac1{2^a}\right)
       \prod_{p\in X_a}\left(1+\frac1p\right)\\
  &=(1+2^{-a})\frac{W}{1+2^{-a}}=W=\frac ND.       \tag{3}
\end{aligned}
\]

The chain \(C_a\) is still contained in \(Y_a\). It consists of odd
primes, so \(2^a\notin C_a\), and hence
\[
 |Y_a\setminus C_a|
   = |X_a\setminus C_a|+1
   \le m+1.                                                   \tag{4}
\]
All elements of \(Y_a\) are positive. Equations (3)--(4), together
with the unchanged chain relations, place every \(Y_a\) in the finite
family supplied by `finiteOnePathSupports (m+1) N D`.

It remains to show that augmentation has not lost the exponent. If
\(Y_a=Y_b\), then the even element \(2^a\) belongs to
\(Y_b=X_b\cup\{2^b\}\). It cannot belong to the all-odd set \(X_b\),
so \(2^a=2^b\), and injectivity of powers of two gives \(a=b\).
Moreover,
\[
                  X_a=\{y\in Y_a:y\text{ is odd}\},
\]
so \(Y_a\) also recovers the original support. Thus
\((a,X_a)\mapsto Y_a\) is injective into a finite family, proving the
claim.

## Stronger all-component formulation

There is a stronger direct formulation for complete unitary-perfect
numbers. For any such number \(n\), let
\[
  Z_n=\{p^{v_p(n)}:p\mid n\}
\]
be the finite set of its distinct prime-power components, including
the dyadic component \(2^a\). Distinct prime bases make these component
values distinct, and
\[
 \prod_{z\in Z_n}\left(1+\frac1z\right)
   =\frac{\sigma^*(n)}n=2.                                  \tag{5}
\]
If a binary simple-prime path \(C_n\subseteq Z_n\), in the theorem's
exact convention \(C_n=\{p(1),\ldots,p(r)\}\), exists with
\(|Z_n\setminus C_n|\le m\) uniformly, then
`finiteOnePathSupports m 2 1` makes the family of possible \(Z_n\)
finite. Since \(n=\prod_{z\in Z_n}z\), the family of numbers \(n\) is
finite as well. This needs neither a fixed transfer nor a fixed
repeated core.

If a separate structural argument counts the initial anchor \(p(0)\)
as part of its path, either use `coverFromStarts`' exact output or drop
that anchor and increase the exception allowance by one.

This all-component use is a natural generalisation of the application
already made in the source file's `main` theorem; it is not claimed as
independent novelty. The binary-support augmentation above remains a
useful explicit bridge for fixed-transfer reductions stated only in
terms of \(X_a\) and \(W/(1+2^{-a})\).

## What this closes and what remains

For a fixed binary transfer, \(W\) is fixed while the binary simple
forest abundance is exactly \(W/(1+2^{-a})\). Adjoining the single
dyadic-origin entry \(2^a\) converts that varying abundance into the
fixed rational product \(W\), at a cost of one exceptional vertex.
Therefore no stratification of the varying abundance values, and no
uniform reproof of `finiteOnePathSupports`, is needed.

Combined with `coverFromStarts`, this gives finiteness of the pairs
\((a,X_a)\) once the following two structural inputs are uniformly
bounded:

1. the number of starting vertices (roots) of the binary forest; and
2. the shorter length of every pair of disjoint binary chains.

Those two bounds give a uniform distance \(m\) from one pure chain;
the bridge then applies. To use the stronger all-component formulation
for complete-number finiteness, the number of prime-power components
outside that chain must also be uniformly bounded. A fixed repeated
core supplies this immediately; a general fixed-transfer statement
must establish it rather than silently assume it.

This note proves neither structural input. The existing heavy-path
cover is only an abundance approximation and does not bound the number
of exceptional vertices. The rational product of two infinite
irrational prime-path abundances also remains an escape case.

For the residual \(D=243\) case with core
\(3^5\cdot61\cdot31\), the number of non-binary components is fixed.
Thus a uniform one-path distance for the binary forest would feed
directly into the all-component theorem and give finiteness of the
complete candidates.

## Formalisation status

`finiteOnePathSupports` is Lean-proved at the exact source linked
above. The augmentation bridge proved here has been independently
audited at the mathematical level, including the finite-set collision,
cardinality, parity, injectivity, and rational-casting points. The
augmentation bridge itself is **not yet formalised in Lean**.
The all-component formulation has also been independently audited;
no component-collision or recovery issue remains when the component
set is the one used by the proved `componentAbundance` theorem.
