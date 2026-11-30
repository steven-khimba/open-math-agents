# Primitive parts when the width has fixed prime support

Fix a squarefree integer \(K>1\) with \(\varphi(K)\ge3\).
Let \(N\) range over widths with \(\operatorname{rad}(N)=K\),
and write \(g=N/K\). Let \(P_N\) be the product of the full
powers in \(R_N=(3^N-1)/2\) of the odd primes \(\ell\) for
which \(\operatorname{ord}_\ell(3)=N\). Then, for all
sufficiently large \(N\) with this prime support, with an
effective threshold depending only on \(K\):

- \(P_N\) is greater than one and is no proper perfect power.
- A hypothetical A402459 counterexample has an asymmetrically
  allocated odd prime \(\ell\) of order \(N\), so the rotation
  polynomial is nonzero at a primitive \(N\)-th root of unity.
- If \(\varphi(K)>K/2\), a counterexample needs at least two
  distinct primes of order \(N\). For such \(K\), there are
  effectively only finitely many possible counterexample
  widths with at most one distinct primitive prime.

In particular the last conclusion applies when \(K=pq\) for
any fixed pair of distinct odd primes. The comparison
\(2(p-1)(q-1)>pq\) already holds at \(p=3,q=5\) and the
difference increases in each variable.

## Fixed polynomial and the prime correction

The cyclotomic Möbius product gives
\(\Phi_N(3)=\Phi_K(3^g)\), since only \(d=N/s\) with \(s\)
squarefree can contribute to the product for \(\Phi_N\).
For an odd prime \(\ell\ne3\), write
\(h=\operatorname{ord}_\ell(3)\) and
\(c=v_\ell(3^h-1)\). Lifting the exponent gives
\[
v_\ell(3^m-1)
=c\,{\bf 1}_{h\mid m}
+\sum_{j\ge1}{\bf 1}_{h\ell^j\mid m}.
\]
Since \(3^m-1=\prod_{d\mid m}\Phi_d(3)\), the valuation of
\(\Phi_N(3)\) at \(\ell\) is \(c\) if \(N=h\), one if
\(N=h\ell^j\) for \(j\ge1\), and zero otherwise. In the
second case \(h\mid\ell-1\), so \(\ell\) is the largest
prime divisor of \(K\). There is at most one such
correction, and its exponent is one. The prime two can
divide \(\Phi_N(3)\) only when \(N\) is a power of two,
by the same divisor-product calculation using
\(v_2(3^m-1)=1\) at odd \(m\) and \(2+v_2(m)\) at even \(m\).
The hypothesis on \(\varphi(K)\) excludes that case.
The prime three divides no cyclotomic value here.
Hence, for \(q\) the largest prime in \(K\),
\[
\Phi_K(3^g)=bP_N,\qquad b\in\{1,q\}.
\]

## Excluding perfect powers effectively

The polynomial \(f(T)=\Phi_K(T)\) is fixed, with
\(\varphi(K)\ge3\) simple roots. For a fixed \(b\in\{1,q\}\),
apply Bérczes–Evertse–Győry over \(K_{\mathrm{field}}=\mathbb Q\),
with only the infinite place in their set of places, to
\(f(x)=by^m\) in integers \(x=3^g\), \(y>1\), \(m\ge2\).
Theorem 2.3 bounds \(m\) effectively for \(m\ge3\);
Theorems 2.1 and 2.2 bound the height of \(x\) effectively
for every remaining \(m\ge3\) and for \(m=2\), respectively.
Here the height of \(3^g\) is \(g\log3\).
Taking the larger bound over the two values of \(b\)
excludes all proper powers above an effective threshold.
[Bérczes, Evertse and Győry, Theorems 2.1–2.3](https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf)

The displayed bounds also allow a changing radical.
Write \(n=\varphi(K)\). The coefficients of \(\Phi_K\) have
absolute value at most \(2^n\), by expanding the product
over its unit-circle roots. The source height parameter
\(\hat h\) is therefore at most \(K\) over \(\mathbb Q\),
since \(b\le K\). Also \(\log(4n),\log(6n)\le K\) and
\(\log(10n^2)\le2K\) for \(K\ge5\). The logarithm of the
height bound in Theorem 2.2 is at most \(262K^5\).
Theorem 2.3 gives \(\log m\le91K^2\) for \(m\ge3\).
Substitution into Theorem 2.1 bounds the logarithm of
the height by \(22K^4\exp(273K^2)\le\exp(274K^2)\).
Consequently \(\log g>262K^5\) suffices to exclude squares,
and \(\log g>\exp(274K^2)\) suffices to exclude all proper
powers. For example, these hold eventually when
\(K\le(\log N)^{1/6}\) and \(K\le(\log\log N)^{1/3}\),
respectively, provided \(\varphi(K)\ge3\).

### An elementary linear bound when the correction is absent

If \(b=1\), the following argument proves that \(g\ge12d\)
suffices, where \(d=\varphi(K)\). It applies for \(d\ge2\).
In particular, \(K^2\le N/12\) suffices in this case.
One sufficient test for absence of the correction is
\(N/q^{v_q(N)}>q-1\), since the order modulo \(q\)
divides \(q-1\) if \(q\ne3\). There is no correction
at the prime three.

Put \(S=3^g\) and suppose \(f(S)=y^\ell\) with \(y>1\)
and \(\ell\) prime, which suffices to check all proper powers.
The reciprocal roots of \(f=\Phi_K\) have absolute value one,
so \(f(S)\le(S+1)^d<S^{d+1}\) in this range.
If \(\ell>d\) and \(\ell\ne3\), the power map is injective
on units modulo \(S\) when \(\ell\ge5\). Hence
\(y\equiv1\pmod S\), and \(1<y<S\) is impossible.
For the only remaining case with \(\ell>d\), namely
\(d=2,\ell=3\), the argument below still holds with \(j=1\).

Let \(j=\lceil d/\ell\rceil\), and let \(Q\) be the
degree-\(j\) truncation of the series \(f(T)^{1/\ell}\)
with constant term one. Its coefficients \(c_i\) satisfy
\(\lvert c_i\rvert\le 2^i(3/2)^{d/\ell}\) by Cauchy's
estimate on \(|T|=1/2\): use the analytic product of the
branches of the \((1-\alpha T)^{1/\ell}\) with constant term one.
Thus \(\lVert Q\rVert_1\le 2^{d/\ell+j+1}\le2^{d+2}\),
where the norm is the sum of absolute coefficient values.

Writing the series as \(\sum_{k\ge0}\binom{1/\ell}{k}(f-1)^k\)
shows that \(D=\ell^{j+v_\ell(j!)}\le2^{2d}\) clears
the denominators of \(Q\).
Indeed \(\binom{1/\ell}{k}\) is integral locally away
from \(\ell\), and has exact \(\ell\)-adic valuation
\(-k-v_\ell(k!)\). For a different prime, the arithmetic
progression of the \(k\) numerator terms meets each residue
class modulo its powers at least \(\lfloor k/p^i\rfloor\)
times, which covers the factorial denominator.
The bound on \(D\) uses \(j\le2d/\ell\) and
\(\ell^{1/(\ell-1)}\le2\).

Choose \(z=\pm y\) with \(z\equiv1\pmod3\), using a
negative sign only for \(\ell=2\), so \(z^\ell=f(S)\).
We have \(Q(S)\equiv1\pmod3\) in \(\mathbb Q_3\),
since \(v_3(D)<g\). The polynomial \(D^\ell(Q^\ell-f)\)
is integral and vanishes through degree \(j\).
Lifting the exponent in the difference of the two powers
gives
\[
v_3\bigl(D(z-Q(S))\bigr)
\ge (j+1)g-(\ell-1)v_3(D)-v_3(\ell)
\ge(j+1)g-d-3 .
\]
For \(\ell=3\) the deduction uses \(3j+1\le d+3\);
for other primes there is no valuation loss.
If \(z=Q(S)\) already, the deduction is unnecessary.
In real absolute value the integer \(D(z-Q(S))\) is at most
\(5\cdot2^{3d}S^j\), by the coefficient bound and
\(|z|\le (S+1)^{d/\ell}\le2^d S^j\).
For \(g\ge12d\), this is smaller than \(3^{(j+1)g-d-3}\).
Thus \(z=Q(S)\).

The linear coefficient of \(\Phi_K\) is \(-\mu(K)=\pm1\),
as seen in its Möbius product. Therefore \(c_i\) has
exact \(\ell\)-adic valuation \(-i-v_\ell(i!)\), since
the term \(k=i\) in the binomial expansion has strictly
smaller valuation than all terms with \(k<i\). If
\(\ell\ne3\), \(S\) is an \(\ell\)-adic unit, so the term
of degree \(j\) uniquely minimises the valuation of \(Q(S)\).
That valuation is negative, contradicting \(z=Q(S)\).
If \(\ell=3\), the nonzero polynomial \(D^3(Q^3-f)\)
has integer coefficients and coefficient norm at most
\(2^{10d+1}\). Here \(d/\ell+j+1\) gives
\(\lVert Q\rVert_1^\ell\le2^{4d}\) for \(\ell\le d\),
and the same bound for \(d=2,\ell=3,j=1\).
Multiplying the cyclotomic linear factors gives
\(\lVert f\rVert_1\le2^d\).
The polynomial is nonzero because \(f\) has simple roots.
An integral root cannot exceed the coefficient norm,
by comparing the leading monomial with the sum of
the lower terms. But \(S\ge3^{12d}>2^{10d+1}\).
This disposes of the cube case.

The elementary lower bound
\(\Phi_N(3)>3^{\varphi(N)}/2\) follows from the cyclotomic
product by discarding factors \((1-3^{-j})^{-1}>1\) and
bounding the product of the remaining factors below
by one minus the sum of their \(3^{-j}\). Thus
\(P_N>3^{g\varphi(K)}/(2q)>1\) for large \(g\).

## Consequences for the conjecture

If a primitive prime \(\ell\mid P_N\) has odd valuation,
its exponents in \(d=Y-B\) and \(e=Y+B\) sum to an odd
integer and must differ. Thus \(\ell\) survives in the
reduced denominator of \(B^2/(3^N-1)\). The no-square
conclusion ensures at least one such prime. Moreover,
its survival implies the rotation polynomial is nonzero
at a primitive \(N\)-th root of unity, since divisibility
by \(\Phi_N(T)\) would make \(B^2\) divisible by the full
power of \(\ell\) in \(3^N-1\).

If there is only one primitive prime, the no-perfect-power
conclusion forces \(P_N\) itself to be prime. An admissible
factor pair \(de=R_N\), \(4<e/d<6\), has both factors
strictly below \(\sqrt{6R_N}<\sqrt{3}\,3^{gK/2}\).
For \(\varphi(K)>K/2\), the lower bound on \(P_N\) exceeds this
once \(3^{g(2\varphi(K)-K)}>12q^2\). That prime would have to
divide a factor smaller than itself, which is impossible.
When the correction is absent, replace \(q\) in this
comparison by one. Then \(g\ge12\varphi(K)\) is enough
for both the perfect-power and size exclusions, even
when \(K\) varies subject to \(\varphi(K)>K/2\).
This leaves the bounded exceptional widths and arbitrary
allocations of multiple primitive primes.
