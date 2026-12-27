# Componentwise suffix growth with finitely many repeated bases

Let `n>1` be unitary perfect, let `a=nu_2(n)`, and write

    X_p=p^nu_p(n),        H_p=log_2 X_p.

Let `r` be the number of repeated odd prime bases. This note gives an
unconditional global height bound obtained by separating the strongly
connected components before applying the suffix argument of
[Windows42](Windows42.md). It also records an elementary halving lemma
for a return through one simple path.

## Uniform boundary budget for every component

Use the physical odd payment graph, with an arrow `p -> q` whenever
`q|X_p+1`. Contract its strongly connected components. The resulting
graph is acyclic.

For a component `C`, let `I_C` and `O_C` be the products of the odd
payments entering and leaving it. Include payments from the binary row
in `I_C`. Cancellation inside `C` gives

    2^c O_C/I_C = product_(p in C)(1+1/X_p),
    c=sum_(p in C) nu_2(X_p+1).

In particular `O_C<I_C`. Processing the component graph in topological
order therefore never increases the total boundary supply. Every
component has incoming logarithmic budget below

    log_2(2^a+1) < a+1.                                         (1)

This is the benefit of separating the components. Supply leaving an
earlier component is not added again to the binary budget.

## Suffix growth inside one component

Fix a component `C`. Put

    m_C=|C|,
    H_C=max_(p in C) H_p.

Order its full powers increasingly. Call an internal arrow upward when
its target full power is larger than its supplier full power. A simple
target cannot receive an upward arrow. Indeed for simple `q`,
`q|X_p+1` implies `q< X_p`. Thus every distinct upward target is one
of the repeated bases.

Let `s_C` be the number of distinct upward targets in `C`. Then

    s_C <= r,        sum_C s_C <= r.                             (2)

The physical-suffix estimate in Windows42, using (1) for its initial
inventory, gives the absolute bound

    H_C << B (2^(s_C+1)-1)^(m_C/(s_C+1)),
    B=a+1+log_2(8(a+1)).                                        (3)

When `s_C=0`, the stronger conclusion is `H_C<=B` up to the same
absolute harmless constant. The proof of (3) allows arbitrary input
from larger rows, arbitrary splitting, and repeated use of one target.
Only the number of distinct upward targets matters.

Put, for `r>=1`,

    beta_r=(2^(r+1)-1)^(1/(r+1)),
    theta_r=log_2 beta_r
           =log_2(2^(r+1)-1)/(r+1) < 1.                         (4)

Since `m_C<=a+1`, (2)--(4) imply

    max_(p odd) H_p << (a+log(a+2)) beta_r^(a+1).                (5)

The first values are

| `r` | `beta_r` | `theta_r` |
|---:|---:|---:|
| 1 | 1.732050808 | 0.792481250 |
| 2 | 1.912931183 | 0.935784974 |
| 3 | 1.967989671 | 0.976722649 |
| 4 | 1.987340755 | 0.990839262 |

Thus every fixed bound on the number of repeated bases gives a strict
exponential saving over the unrestricted base two in the logarithmic
row height.

## Consequences for the whole number

There are at most `a+1` odd bases. From (5),

    log_2 n <= a+(a+1) max_p H_p,

and hence

    log_2 log_2 n <= theta_r a+O_r(log(a+2)).                    (6)

This does not bound `a`, but it rules out double-logarithmic growth at
rate one whenever `r` is fixed.

The component form retains more information than (5). For `T>B`, any
component with `H_C>=T` has

    m_C >= log(T/(C_0 B))/log beta_r,                            (7)

where `C_0` is the absolute constant in (3). Since the component sizes
sum to at most `a+1`, the number of components with
`H_C>=B 2^(lambda a)` is at most

    (theta_r/lambda)+o(1).                                      (8)

Thus only boundedly many components can live at any fixed positive
exponential height scale.

## A refinement when repeated exponents are bounded

The second suffix estimate in Windows42 can be applied component by
component as well. If every repeated exponent in `C` is at most `E`,
then every exponent in `C` is at most `E`, since the others equal one.
For any integer `k>=2`, let `alpha_k` be the positive solution of

    sum_(j=1)^(k-1) alpha_k^(-j)=1

with `alpha_2=1`, and put

    mu(E,k)=max(E^(1/k),alpha_k).

The suppressed exponent intervals are empty, so

    H_C <<_k B mu(E,k)^m_C.                                     (9)

For `E=2`, taking `k=2` gives base `sqrt(2)`. For `E=4`, taking
`k=3` gives the golden ratio. This can improve (3) when repeated
exponents are controlled independently.

## A return through one simple path loses half the exponent

The following elementary lemma supplies an arithmetic restriction
which is absent from the abstract component flow.

Let `q>1` be odd and suppose `p_0,...,p_l` are odd integers with

    p_0 | q^e+1,
    p_i+1 = M_i p_(i+1)        for 0<=i<l,
    p_l+1 = M_l q^h,

where every `M_i>=2` is an integer. Then

    h <= e/2.                                                     (10)

This includes a path through simple prime bases. Side outputs are
absorbed into the multipliers `M_i`, so no unary or no-branching
assumption is needed along the selected path.

To prove (10), composition gives

    p_0=A q^h-B,        0<B<A.

Indeed this starts with `(A,B)=(M_l,1)` at the last step. Replacing
`p` by `M p-1` sends `(A,B)` to `(MA,MB+1)`, and `MB+1<MA`
whenever `M>=2` and `B<A`.

Suppose `h>e/2` and put `d=e-h<h`. Modulo `p_0`,

    A q^h == B,

so `p_0` divides the positive integer `Bq^d+A`. But `h>d` and
`q>=3` give

    Aq^h-B > Bq^d+A,

a contradiction. Therefore a self-return from `q^e`, through one
simple path, can supply at most half the copies at `q`.

In particular a singleton repeated-base component whose internal
feedback supplies more than half of its exponent must use at least two
different return paths. This is a genuine branching condition, not
just an absolute boundary loss.

## Remaining feedback obstruction

The estimates above substantially narrow the high-height case, but do
not establish finiteness.

* The rate `theta_r` in (6) is strictly below one but remains positive.
* A component can use several return paths to the same repeated target,
  evading the single-path halving lemma.
* A cycle through two or more repeated bases is not covered by (10),
  because the full power at each intermediate repeated vertex is
  assembled from all its incoming payments before its successor is
  factored.

Thus a counterexample with fixed `r` and very large height must be
concentrated in one of finitely many cyclic components, must meet the
strict suffix rate (3), and must realise its feedback through either
several return paths or a multi-base repeated cycle. Excluding those
two configurations is the remaining component-level problem.
