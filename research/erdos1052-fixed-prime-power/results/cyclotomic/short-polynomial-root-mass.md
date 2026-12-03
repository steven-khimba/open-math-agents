# A square-root bound for seed roots of one-parameter templates

Let \(p>1\) be an integer dividing \(2^E+1\), \(E\ge1\).
Suppose

\[
 p=P(2^B)/D,\qquad
 P\in\mathbb Z[T],\qquad B,D\ge1,
\]

where \(P\) has degree \(d\ge1\), positive leading
coefficient, and a positive real root. Put
\(H=\max_i|[T^i]P|\ge1\). Then

\[
 \frac B2
 \le \left(\left\lfloor\frac EB\right\rfloor+1\right)
                \log_2(2H)+\log_2(4dD).
\]

In particular \(B=O(\sqrt E)\), and \(\log_2p=O(\sqrt E)\),
when \(d,H,D\) are bounded. The bound also applies to a
family with bounded \(d\) and
\(\log H+\log D=o(\log E)\), in which case
\(\log_2p=o(\sqrt{E\log E})\).

## Proof

Write \(x=2^B\), \(E=kB+r\) with \(0\le r<B\), and let
\(a>0\) be the leading coefficient of \(P\).
The congruence \(2^E\equiv-1\pmod p\) gives
\[
 2^r x^k+1\equiv0,\qquad
 x^{k+1}+2^{B-r}\equiv0\pmod p .
\]
Choose the first binomial if \(r\le B/2\), and the
second otherwise. In either case it has degree
\(m\le k+1\), coefficients at most \(2^{B/2}\), and is
strictly positive on the positive real axis.
The [complementary congruences and positive-root argument](ShortSeedPolynomial.lean)
are checked in Lean.

For each \(m\ge0\), reduce \(a^m T^m\) modulo \(P\) to a
polynomial \(Q_m\) of degree less than \(d\) with integer
coefficients. The construction starts with \(Q_0=1\),
multiplies by \(aT\), and replaces the term in \(aT^d\)
using \(aT^d=-\sum_{j<d}[T^j]P\,T^j\) modulo \(P\).
Each coefficient grows in absolute value by at most
\(a+H\le2H\) per step. Thus the chosen binomial, after
multiplying by \(a^m\), has an integer remainder \(Q\)
of degree below \(d\) with coefficients bounded by

\[
 V=2^{B/2+1}(2H)^{k+1}.
\]

This remainder is nonzero as a polynomial: at the
positive real root of \(P\) it agrees with a positive
multiple of the chosen binomial. Also \(p\mid Q(x)\).

Suppose the claimed inequality on \(B\) fails. Then
\(V<x/(2dD)\), \(x>2dH\), and therefore
\(p=P(x)/D\ge x^d/(2D)\) by dominance of the leading term.
The nonzero integer polynomial \(Q\) has \(Q(x)\ne0\),
since \(x>1+V\) and the leading term then exceeds
the sum of the lower terms in absolute value. But
\(|Q(x)|\le dVx^{d-1}<x^d/(2D)\le p\), contradicting
divisibility. This proves the inequality.

Writing \(A=\log_2(2H)\) and \(C=\log_2(4dD)\), one
gets \(B^2\le2EA+2B(A+C)\), hence
\(B\le\sqrt{2EA}+2(A+C)\). The size assertions
follow from \(p\le(d+1)H\,2^{dB}\).

## Root templates and their contribution to the whole seed

One application is an ordinary root subtree in which every
shift multiplier has the form \(c_v2^{k_vB}\), where
\(c_v\) is a positive rational number and \(k_v\) a
nonnegative integer. The number of vertices, the \(k_v\)
and the rational coefficients are assumed bounded.
This models one varying shift exponent shared across
the subtree, with bounded rational multipliers.
The recursive expression is

\[
 P_v(T)=c_v T^{k_v}\prod_{w\text{ child of }v}P_w(T)-1 .
\]

If some multiplier varies, the root polynomial has a
positive leading coefficient and a positive real root.
Indeed, the polynomials of constant subtrees evaluate
to the actual fixed positive primes. If the root has
a varying child, evaluate at one of that child's
positive roots to get \(-1\), and compare with its
eventual positive value at large \(T\). If its own
multiplier alone varies, its value at zero is \(-1\).
This inducts up the tree. Clearing a common rational
denominator preserves the positive root and produces
the required \(P,D\). A fully constant subtree simply
has bounded root size.

Now fix the core \(q^e\). In any ordinary seed packet,
each seed root of size at most \(2^X\) has a distinct
ordinary descendant leaf of size at most \(2^X\).
At most \(e\) such leaves are charged. Every neutral
leaf is a Mersenne prime \(2^b-1\) with \(b\) prime
and \(b\le X+1\). Therefore the total logarithmic
mass of roots of this size satisfies

\[
 \sum_{\log_2 p\le X}\log_2p
 \le X\bigl(e+\pi(X+1)\bigr).
\]

For \(X=O(\sqrt E)\), this is \(O(E/\log E)\).
More generally it is \(o(E)\) for any
\(X=o(\sqrt{E\log E})\). Thus the bounded templates
above carry only \(o(E)\) logarithmic mass even if
their number grows. The same holds for bounded
polynomial degree and \(H,D=E^{o(1)}\).

For the pure Fermat packet the full logarithmic mass is
\(E+o(1)\). For either first Aurifeuillean factor of
\(4^\ell+1\) with \(E=2\ell\), it is \(E/2+O(1)\).
Both cases therefore require roots outside every fixed
family of these one-parameter templates. This uses the
whole seed product and supplies a restriction on many
subexponential roots, where the S-unit gcd estimates
for an individual exponentially large root do not apply.

## A bound independent of subtree shape

For the pure Fermat seed, the
[two-sided deficit bound](fermat-deficit-lattice.md)
improves the coefficient in the range of sublinear root log
size and also applies without shape assumptions.

For any ordinary root \(p\), let \(B_p\) be its
subtree's sum of shift 2-valuations and \(J_p\) its charge.
Multiplying all shifts gives subtree gain
\(2^{B_p}q^{J_p}/p>1\), so

\[
 \Delta_p=2^{B_p}q^{J_p}-p
\]

is a positive integer. Apply the polynomial estimate
to \(P(T)=q^{J_p}T-\Delta_p\) and \(D=1\). This removes
all subtree-shape assumptions. In particular, if
\(\Delta_p\le E^\epsilon\) for any fixed \(\epsilon>0\),
then, uniformly over these roots for a fixed core,

\[
 \log_2 p\le
 \sqrt{2\epsilon E\log_2 E}+O_{q,e,\epsilon}(\log E).
\]

Using this upper cutoff in the distinct-leaf bound,
the prime number theorem shows that the total base-2
logarithmic mass of these roots is at most
\((4\epsilon/\log 2+o(1))E\), where the denominator
is the natural logarithm of 2. In an R1 packet,
taking \(\epsilon=1/16\) makes that strictly less than
three quarters of the packet's mass \((1/2+o(1))E\).
Thus for large \(E\) at least one quarter of the mass
has \(\Delta_p>E^{1/16}\). Along a sequence with no
root of exponential size in \(E\), the same fraction
up to \(o(1)\) comes from neutral subtrees, since at
most \(e\) root subtrees carry charge and their
combined logarithmic mass is \(o(E)\).
