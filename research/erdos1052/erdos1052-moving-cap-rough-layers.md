# Rough layers and large paths for a moving local prime cap

Use the [local cyclotomic divisor gap](erdos1052-local-cyclotomic-divisor-gap.md)
in a downstream-closed collection of repeated origin groups
\(\mathcal Q\). Let \(P\) be its largest repeated base, \(X\) its
least full physical row, \(g=\log X\), and \(a=v_2(n)\).
Assume \(g\ge\gamma a\) and \(P\le a^\theta\) for fixed
\(\gamma>0\) and \(0<\theta<1\). This allows \(P>\sqrt a\).
No bound on repeated bases outside \(\mathcal Q\) is used.
All logarithms are natural.

At a source \(q^{e}\), write \(e=2^s m\), \(m\) odd, and set
\(U=(P-1)/2\), \(V=(g-1)/\log q\). Say a raw layer
\(\Phi_{2^{s+1}d}(q)\), \(d\mid m\), is low when
\(2^s d\le U\) and high otherwise. For large \(a\), \(V>U\);
the gap excludes \(U<2^s d<V\). All odd factors of a low
layer are repeated in the capped closure. Each high layer
has a simple primitive prime distinct from the primitive
primes in all other layers and from the simple roots of all
other sources. In a high layer every odd factor is simple
except possibly one imprimitive prime at most \(P\), of
valuation one.

## Exact whole-block stratification

If \(2^s>U\), all layers are high. Otherwise set \(R=V/U\) and
factor \(m=m_<m_\ge\) by putting the full powers of primes
\(\ell<R\) in \(m_<\) and the other powers in \(m_\ge\).
For every \(t\mid m_\ge\), all layers at indices
\[
 2^s t d,\qquad d\mid m_< ,
\]
are of the same kind, low or high. The product of these
raw factors is exactly
\[
 \Phi_{2^{s+1}t}(q^{m_<}).
\]
In particular \(2^s m_<\le U\). Any low block has
\[
 \Omega(t)\le
 \frac{\log(U/(2^s m_<))}{\log R}\ll_\theta1 ,
 \tag{1}
\]
where \(\Omega\) counts prime factors with multiplicity.
Although the low indices need not be all divisors of one
index once \(P\) exceeds the square-root scale, their rough
parts have bounded degree. Each high block costs at least
\(\tau(m_<)\) distinct first-generation simple rows.

Indeed a multiplication from \(u\le U\) by a prime
\(\ell<R\) cannot cross to \(V\): \(u\ell<V\).
The gap forces the result to stay at most \(U\).
A block starting above \(U\) stays high by monotonicity.
The product formula follows by the cyclotomic identity
\(\Phi_n(Z^M)=\prod_{d\mid M}\Phi_{nd}(Z)\) when
\((n,M)=1\), applied to \(n=2^{s+1}t\).
The all-small block starts at \(2^s\le U\), proving
\(2^s m_<\le U\). Inequality (1) follows from
\(t\ge R^{\Omega(t)}\) and \(2^s t m_<\le U\).
Since \(V/U\gg_{\gamma,\theta}a^{1-\theta}/\log a\),
the bound is uniform for fixed \(\theta<1\).

The facts about factors used here follow from the
[raw appearance formula](erdos1052-local-cyclotomic-divisor-gap.md#raw-appearances-and-the-gap).
A low layer has log value at most
\(U\log q+1/(q^{2^s}-1)<g\), so any odd factor is below
\(X\) and cannot be a simple row in the closure. A high
layer has a primitive prime \(r\) of order \(2^{s+1}d>P-1\),
so \(r>P\) and is simple. An imprimitive odd prime \(r\)
has layer index \(d=d_0r^j\), with \(d_0\mid r-1\).
It is the largest prime divisor of \(d\), hence unique,
and has valuation one in that layer. Its primitive
appearance also occurs in the full successor. Thus it is
repeated, and closure gives \(r\le P\).
In particular, each high-layer imprimitive copy can be
charged to a different first-generation simple row in its
own raw layer. All such copies over the closure have total
log weight at most the available number of those simple rows
times \(\log P\). This does not depend on the full exponents.

## Direct receipts at small columns

Let \(r\) be a repeated receiving base, and suppose \(r<R\)
for a given source \(q\) that pays it directly. The initial
half-order \(d_0=\operatorname{ord}_r(q)/2\le(r-1)/2\le U\).
All imprimitive copies belong to the chain \(d_0r^j\).
None can cross from low to high by a multiplication by
\(r<R\). The combined log weight of the lifts is therefore
at most \(\log U\). The initial valuation has log weight
at most \((r-1)\log q/2+\log2\), from \(q^{d_0}+1\).
Consequently for a receiving base \(r\) of polylogarithmic
size in \(a\), the total direct log input from every repeated
source in this capped closure is
\[
 O\bigl(\pi(P)(r\log P+\log(3P))\bigr)=o(a)
\]
for each fixed \(\theta<1\). A source that does not pay \(r\)
contributes zero. The inequality is also immediate when
\(P\) remains bounded. No bound on \(\log e\) was used.

## A bounded number of first roots constrains the exponent

Suppose a particular source has at most \(K\) simple
first-generation children. Then
\[
 \Omega(m)\le K+C_\theta
 \tag{2}
\]
for a constant \(C_\theta\); in particular \(\tau(m)\) is
bounded in terms of \(K,\theta\). In the high phase all
\(\tau(m)\) layers already cost distinct simple roots.
In the low phase take a chain starting at \(t=1\) and
multiplying the prime factors of \(m_\ge\) one by one,
including multiplicities. At most \(C_\theta\) product steps
are low by (1). There is at least one high step: the top
index is \(e\), and \(e\log q\ge g>U\log q\).
If \(h\) steps are high, they cost \(h\tau(m_<)\) distinct
simple roots. Since \(\tau(m_<)\ge1+\Omega(m_<)\) and
\(h\ge1\),
\[
 K\ge h\tau(m_<)\ge h+\Omega(m_<).
\]
Combine with \(\Omega(m_\ge)\le h+C_\theta\) to prove (2).
This includes \(m_<=1\) or \(m=1\); \(m_\ge=1\) cannot
occur in low phase.

For \(K=1\) in low phase, the same count gives \(m_<=1\)
and forces all proper divisors of \(m\) to have low indices.
Unlike the stronger square-root-cap hypothesis, this does
not force \(m\) to be prime. Its number of prime factors
with multiplicity is nevertheless bounded by \(1+C_\theta\).
The top layer has the form \(z\) or \(rz\), with one
simple prime \(z\) and at most one imprimitive \(r\le P\).

## From bounded first-root count to a large branch or long path

Assume \(K\) fixed for the source, put \(E=e\log q\), and
suppose \(\log E/\log a\to\infty\). Let \(H=\sqrt E\).
Then its simple trees have either two incomparable simple
rows of log size above \(H\), or a simple path of length
\[
 \gg_{K,\theta}
 \frac{\log E}{\log a+\log\log(E+3)}
\]
whose rows beyond the initial root all have log size above
\(H\). This is a moving-cap extension of the
[singleton successor bound](erdos1052-singleton-second-generation.md).
The length contributes that many units to the residual
dyadic budget.

To prove this, assume there are not two such first-generation
roots. With \(Q=q^{2^s}\), the top raw factor
\(F_m=\Phi_{2m}(Q)\) is high. Its degree gives
\[
 \log F_m=\frac{\varphi(m)}m E+O(1)\gg_{K,\theta}E,
\]
by (2) and \(\varphi(m)/m\ge(2/3)^{\omega(m)}\).
Its nonsimple factors have combined log size \(O(\log P)\):
at most one imprimitive odd prime and the possible dyadic
factor in the initial layer when \(m=1\).
Hence one of its simple primes \(z\) has
\(\log z\gg_{K,\theta}E\). It is the only first root above
\(H\) under the stated alternative. In every proper raw
layer the low-factor bound is \(O(P\log P)\), while a high
factor consists of simple roots of log size at most \(H\)
and at most one imprimitive prime. The possible 2-part
is bounded by \(q+1\) and occurs only in the initial layer.
With \(\tau(m)\) bounded, the product of all proper raw
factors therefore has log size \(O_{K,\theta}(H+P\log P)\).
The same bound holds for every \(Q^d+1\), \(d\mid m\), \(d<m\),
since it is a subproduct of proper raw factors.

In the Möbius product for \(F_m\), only \(Q^m+1=q^e+1\)
uses the top exponent. Absorbing the proper factors and
\(F_m/z\) gives positive integers \(I,J\) with
\[
 z=\frac{I(q^e+1)}J,\qquad
 \max(\log I,\log J)\ll_{K,\theta} H+P\log P .
\]
This covers \(m=1\), where the proper products are empty.
Given any simple descendant \(x\) on a path \(z=A x-B\),
\(0\le B<A\), its exact successor satisfies
\[
 AJ(x+1)=I q^e + I+(A+B)J.
\]
Thus the p-adic comparison uses \(q^e+W\), with the
**small** base \(q\) and the positive rational shift
\(W=1+(A+B)J/I\) of logarithmic height
\(O_{K,\theta}(1+\log A+H+P\log P)\).
This choice of base is important even when \(2^s\) is large.

Apply the same two-log form of
[Yu's valuation estimate](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=1)
as in the singleton successor proof. At an odd prime
\(r\le P\) the field can be chosen of degree at most two and
residue degree one: use \(\mathbb Q\) if \(r\equiv3\bmod4\)
or the split Gaussian field if \(r\equiv1\bmod4\);
at 2 use the cube-root field. This gives
\(O(r/\log^2 r)\) times the two heights and \(\log(e+3)\)
for unit arguments. At a prime dividing \(q\) or the
numerator or denominator of \(W\), unequal valuations give
their minimum; if both nonzero valuations agree, then
\(h(W)\ge E\) and the positive numerator of \(q^e+W\)
has log size at most \(E+h(W)+\log2\).
The extra factor \(I\) costs at most \(\log I\) in the sum.
Hence for absolute \(F=O_{K,\theta}(P^2(1+\log P)\log(e+3))\),
enlarged to at least 2, the log of the full
\(P\)-smooth part of \(x+1\) is at most
\(F(\beta+\log A)\), where
\(\beta=O_{K,\theta}(1+H+P\log P)\) is chosen sufficiently
large and positive.

If some simple row has two children above \(H\), they are
incomparable by uniqueness of suppliers. Otherwise follow
the unique above-\(H\) child from \(z\) until none exists.
Omitted simple children contribute at most \((a+1)H\) log
weight at each step. For \(Z_i=\beta+\log A_i\), the actual
edge multipliers therefore give
\(Z_{i+1}\le(F+1)Z_i+(a+1)H\), starting with \(Z_0=\beta\).
If the path has \(j\) edges, termination gives
\[
 \log z\le(\beta+(a+1)H)(F+2)^{j+1}.
\]
Since \(\log z\gg_{K,\theta}E\), \(H=\sqrt E\), and
\(\log a=o(\log E)\), taking logs proves the path bound.
This does not require the other groups to have bounded
first-generation rank, and does not assume that the closure
has bounded total rank.

## The first-generation rank need not be bounded

In fact the preceding path-or-fork result holds with no bound
on the source's number \(K\) of simple first-generation roots.
For every source in this regime,
\[
 \tau(m)\ll_\theta K.
 \tag{3}
\]
In high phase this is immediate. In low phase write \(C_\theta\)
for an integer bound in (1). If
\(\Omega(m_\ge)>2C_\theta\), complementary division
\(t\mapsto m_\ge/t\) injects low blocks into high blocks,
because the complementary rough degree is greater than
\(C_\theta\). Thus at least half the rough blocks are high.
If \(\Omega(m_\ge)\le2C_\theta\), its total block count is at most
\(2^{2C_\theta}\) and at least one block is high. In either
case the total block count is at most a constant times the
high block count. Multiplying by \(\tau(m_<)\) proves (3),
since every high individual layer requires its own simple
primitive first-generation prime. Across the entire closed
collection these first-generation primes are disjoint, so (3)
also gives \(\sum_{q\in\mathcal Q}\tau(m_q)\ll_\theta a\).
Thus the available simple-row cost bounds the raw divisor
tallies together, even across a cap above the square-root scale.

Now \(\omega(m)\le\log_2\tau(m)\), and hence
\[
 \frac{\varphi(m)}m\ge(2/3)^{\omega(m)}
       \gg_\theta K^{-\log_2(3/2)}.
\]
There are at most \(a+1\) first roots in any source.
If \(\log E/\log a\to\infty\), the largest top root \(z\)
therefore satisfies
\[
 \log z\gg_\theta E/K^{1+\log_2(3/2)}\gg \sqrt E,
\]
even after the possible nonsimple factors of log size
\(O(\log P)\) are removed.
Take \(H=\sqrt E\). If two first roots are above \(H\),
the incomparable-root alternative already holds. Otherwise
\(z\) is the only one, so all simple primes in proper raw
factors have combined log size at most \(K H\). There are
\(O_\theta(K)\) proper raw layers by (3), each of whose
nonsimple part has log size \(O(P\log P)\): this follows
from the low-layer size bound and the high-layer one-copy
rule. Their combined log size is therefore
\(O_\theta(K(H+P\log P))\).
Each proper factor \(Q^d+1\) is a subproduct of them.
Multiplying the proper factors that occur in the Möbius
formula uses at most \(\tau(m)\ll_\theta K\) factors.
Thus the same exact representation holds,
\(z=I(q^e+1)/J\), now with
\[
 \max(\log I,\log J)\ll_\theta K^2(H+P\log P).
\]
In the affine path argument take
\(\beta=O_\theta(1+K^2(H+P\log P))\), enlarged to cover
the coefficient heights. The factor \(F\) from the p-adic
bound can be taken
\(O(P^2(1+\log P)\log(e+3))\) with an absolute constant.
The largest-child recurrence gives
\[
 \log z\le(\beta+(a+1)H)(F+2)^{j+1}
\]
unless there is a fork into two simple children above \(H\).
Here \(\log\log z\ge \log E-O_\theta(\log a)\) and
\(\log(\beta+(a+1)H)\le\tfrac12\log E+O_\theta(\log a)\).
Consequently under the exponential gap and the local cap
\(P\le a^\theta\), **every** source with
\(\log E/\log a\to\infty\) has either two incomparable
simple descendants with log size above \(\sqrt E\) or
a path of length
\[
 \gg_\theta \frac{\log E}{\log a+\log\log(E+3)}
\]
above that threshold. No bound on \(K\) or on the number of
proper factors needs to be assumed.
