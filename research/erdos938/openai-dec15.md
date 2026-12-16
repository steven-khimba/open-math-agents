# Weighted lower bounds for the reduced step

## Status and correction

This note extracts a new explicit consequence of the weighted inequality in
OpenAI's 14 December 2026 manuscript, *The Erdős--Mollin--Walsh conjecture and
gaps in powerful progressions*. It does **not** solve Erdős 938, and it is
conditional on the correctness of that newly released theorem.

An earlier draft claimed that

\[
                         P(N)<1250N^{0.599297}
\]

was useful progress. It is weaker than the elementary bound
\(P(N)\le\sqrt g\le3\sqrt N\), proved below, and has been withdrawn. The
actual advance is a weighted lower bound for the reduced step \(D\), including
a stronger prime-power special case that the manuscript's headline gap bound
loses.

The OpenAI proof has not been independently checked here. Run
`python3 openai_dec15_check.py` to reproduce every numerical constant and test
the inequality on the 31 exact progressions in `triples.csv`.

## Set-up

Let \(n-d,n,n+d\), with \(n>d>0\), be powerful integers. Put

\[
 g=\gcd(n,d),\qquad N=n/g,\qquad D=d/g.
\]

Thus \(\gcd(N,D)=1\). Define, as in the manuscript,

\[
 P(m)=\prod_{p\parallel m}p,\quad
 T(m)=\prod_{p^3\mid m}p,\quad
 E_+(m)=\prod_{p^e\parallel m,\ e\ge4}p^{e-3},
\]

and \(W_*(m)=mT(m)^{3.09}E_+(m)^{1.801}\). Write

\[
 U=P(N-D)P(N)P(N+D).
\]

The source proves that \(U\) is squarefree. If the original three terms are
powerful, then \(g\) is powerful and \(U\mid\operatorname{rad}(g)\).

## The weighted reduced-step bound

The manuscript's corollary **Simple prime factors** gives

\[
 N^\chi\left(\frac{W_*(N)}N\right)^\kappa P(N)^\lambda
 < \frac{2345}{2}D^{5/3}U,                                        \tag{1}
\]

where

\[
 \chi=\frac53-\sqrt{\frac52}=0.0855278365\ldots,
 \quad \kappa=0.0814559153\ldots,
 \quad \lambda=0.5811388300\ldots .
\]

Solving (1) for \(D\), with
\(\beta=3\chi/5=1-3/\sqrt {10}\), gives

\[
 \boxed{
 D>c_0N^\beta
 T(N)^{0.1510192670\ldots}
 E_+(N)^{0.0880212621\ldots}
 P(N)^{0.3486832980\ldots}
 U^{-3/5},}                                                       \tag{2}
\]

where

\[
 c_0=\left(\frac2{2345}\right)^{3/5}=0.0144056311\ldots .
\]

Using only \(U\mid\operatorname{rad}(g)\) gives

\[
 D>c_0N^\beta
 T(N)^{0.1510192670\ldots}
 E_+(N)^{0.0880212621\ldots}
 P(N)^{0.3486832980\ldots}
 \operatorname{rad}(g)^{-3/5}.                                   \tag{3}
\]

The published spacing corollary drops all three weights. Formula (2) is an
explicit, computable strengthening when the reduced centre has high prime
multiplicities or when \(U\) is small.

## A prime-power special case

Suppose

\[
                         N=p^e,\qquad g=p^f
\]

for a prime \(p\), integers \(e\ge3\), \(f\ge2\), and \(p\nmid D\).
Then \(P(N)=1\), and \(p\) divides neither \(N-D\) nor \(N+D\). Since
\(U\mid\operatorname{rad}(g)=p\), it follows that \(U=1\). Formula (2)
becomes

\[
 \boxed{
 D>0.0144056\,p^{0.1393379640\ldots e-0.1130445193\ldots}.}         \tag{4}
\]

This bound is independent of \(f\). By contrast, the headline inequality
\(d>n^\beta/52\) only gives

\[
                         D>p^{\beta e-(1-\beta)f}/52,
\]

which becomes vacuous as \(f\) grows. Thus (4) is a genuinely stronger
growth restriction on this infinite parameter regime. With fixed \(p\), the
reduced step must grow as a positive power of \(N=p^e\), regardless of the
size of the common powerful factor.

The same argument applies whenever \(N\) is powerful and every prime of
\(g\) divides \(N\). In that situation \(U=1\), so all the weights in (2)
survive.

## Baseline imposed by consecutiveness

Now assume the three terms are consecutive in the sequence of powerful
integers. Let \(q=\lfloor\sqrt n\rfloor+1\). The square \(q^2\) is powerful,
so

\[
 d\le q^2-n\le2\sqrt n+1\le3\sqrt n.
\]

Consequently

\[
 D\le3\sqrt{N/g},\qquad g\le9N.                                  \tag{5}
\]

If \(p\parallel N\), powerfulness of both \(gN\) and \(g(N-D)\) forces
\(p^2\mid g\). Hence

\[
                         P(N)^2\mid g,qquad P(N)\le3\sqrt N.       \tag{6}
\]

This explains why the withdrawn \(N^{0.599297}\) estimate was no advance.

Combining (2) and (5), without discarding the weights, gives the necessary
condition

\[
 \frac{g^{5/6}}U
 T(N)^{0.2516987783\ldots}
 E_+(N)^{0.1467021035\ldots}
 P(N)^{0.5811388300\ldots}
 <7317N^{0.7478054968\ldots}.                                     \tag{7}
\]

The exact denominator \(U\), rather than \(\operatorname{rad}(g)\), is
important. Formula (7) can exclude simultaneous large common factors and
high-multiplicity reduced centres, although no single-factor corollary now
known closes the problem.

## Numerical check and remaining gap

The checker evaluates (2) on every exact consecutive progression currently
recorded locally. The largest ratio of its lower bound to the actual \(D\)
is \(0.006004\), at \((1728,1764,1800)\). Thus it is a structural and search
constraint, but it does not threaten the known examples.

To finish Erdős 938, one must show that every sufficiently large candidate
violates the conjunction of (2) and (5), or construct an unbounded
consecutive family. A concrete next target is to classify branches on which
\(U\) remains bounded while \(T(N)\) or \(E_+(N)\) grows. The prime-power
calculation shows that the new theorem has real force on such branches.

## Source

- OpenAI, *The Erdős--Mollin--Walsh conjecture and gaps in powerful
  progressions*, Theorem **Gaps and simple prime factors** and Corollaries
  **Simple prime factors** and **Gap with a common divisor**, 14 December
  2026:
  <https://github.com/openai/math/tree/main/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026>


## A second filter from the prime-order paper

Use [Corollary 7.3 in the Beal manuscript](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L3014-L3018) on the primitive identity

    D² + (N−D)(N+D) = N².

Whenever N and D are powerful, the two squares are 4-full. Thus the product of the reduced endpoints cannot be 3-full, since then at least two terms would have to contain a prime of order three. In particular, if U=1 and D is powerful, some odd prime occurs to **exactly the second power** in precisely one reduced endpoint. Indeed both endpoints are powerful, their gcd divides 2, and the 2-adic order of their product is either zero or at least three. This is a separate necessary condition at every height. It does not assume consecutiveness or any particular Pell family.

The prime-power lower bound above gives explicit constants. The [earlier abc estimates](abc/counting.md) already give stronger asymptotic restrictions in some regimes. In particular when N=p^e, g=p^f, e≥3, f≥2, the endpoint product is powerful. The radical in the displayed identity is at most pDN ≤ 3 N^(3/2), since D ≤ 3√(N/g). Thus abc with exponent 5/4 already bounds N in this branch. The explicit estimate here should not be read as a new asymptotic exclusion of this branch.


## Explicit exclusion on a prime-power ray

For N=p^e, g=p^f as in (4), combining the lower bound with (5) gives

    p^f < 43400 p^(0.721325 e + 0.226090).

Indeed (3/0.0144056)^2 < 43400 and both exponents have been rounded upwards. Thus, for example, no such consecutive triple can have f ≥ 4e/5 once e ≥ 200, even for p=2, since 2^(200·0.078675 − 0.226090) > 43400. The same constants work for every larger prime. This is a finite explicit exclusion in a range where the elementary bound alone merely gives p^f ≤ 9p^e.
