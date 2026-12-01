# Cyclotomic layer counts for fixed pure anchors

Fix an odd positive integer \(D\) and a finite list of \(k\)
odd prime anchors. Consider an unbounded family of solutions
\[
D\prod_{i=1}^{k}P_i=2^a+1
\]
where each \(P_i\) is the endpoint of a pure prime path from
its own anchor. Each edge has the form \(p\mapsto 2^u p-1\)
with integer \(u\ge1\). Endpoints and anchors may repeat.
Write \(a=bm\) with \(b\) a power of two and \(m\) odd.

The power \(b\) has an effective bound. Pass to fixed \(b\).
The [factorisation bound for a fixed number of roots](erdos1052-three-moving-pure-roots.md#factoring-the-exponent)
bounds \(\Omega(m)\), counting multiplicity. Therefore on a
subsequence one can write
\[
m=d\prod_{i=1}^{h}\ell_i^{e_i}
\]
with \(d,e_i,h\) fixed, \(h\ge1\), and \(\ell_i\) distinct primes
tending to infinity. Put \(U=\prod_i(e_i+1)-1\). Let \(C\)
count the divisors \(d'>1\) of \(d\) with an even number of
distinct prime factors for which \(\Phi_{2d'}(2^b)\) is a prime
reachable by a finite pure prime path from a fixed anchor. Then
\[
D\mid 2^{bd}+1,\qquad
k\ \ge\ \Omega\!\left(\frac{2^{bd}+1}{D}\right)
         +2\tau(d)U-C(2^{h-1}-1).
\]
Here \(\tau(d)\) counts the positive divisors of \(d\), and
\(\Omega(1)=0\). In
particular, when \(d=1\) every growing layer needs at least two
roots and \(k\ge2(\prod_i(e_i+1)-1)\). In that case \(h\)
distinct growing primes require at least \(2^{h+1}-2\) roots.

## Bounding the 2-part of the exponent

If \(D>1\), a prime \(p\mid D\) fixes \(b\): the order of \(2\)
modulo \(p\) has 2-part \(2b\). If \(D=1\) and \(b\ge2\), the
factor \(F_b=2^b+1\) is \(2\bmod3\), so some prime \(R\mid F_b\)
is \(2\bmod3\). Every prime divisor of \(F_b\) has order \(2b\)
for the base \(2\), hence is \(1\bmod4\). The root \(R\) must
occur among the endpoint copies. If its path is nonempty, its
last edge has cost one, since a larger cost gives \(3\bmod4\).
A unit edge with output \(2\bmod3\) starts at the prime \(3\)
and therefore has endpoint \(5\). Otherwise \(R\) is one of
the fixed anchors. Thus either \(b\le2\) or
\(2b=\operatorname{ord}_{x_i}(2)\) for some anchor \(x_i\).

## Limits of the growing layers

For an odd \(n\mid m\), put
\[
W_n(b)=\frac{\Phi_{2n}(2^b)}{2^{b\varphi(n)}}
      =\prod_{c\mid n}(1+2^{-bc})^{\mu(n/c)}.
\]
A growing layer is one indexed by \(n=d'\prod_i\ell_i^{f_i}\)
with \(d'\mid d\) and some \(f_i>0\). There are \(\tau(d)U\)
such layers. The prime factors of \(D\) all lie in the fixed
layers for large members of the subsequence. Indeed, for a
fixed prime \(p\mid D\), write \(m=dM\). Every growing prime
eventually exceeds \(\operatorname{ord}_p(2)\) and \(p\).
Because \(2^{bdM}\equiv-1\bmod p\) and \(M\) is odd and coprime
to the order, \(2^{bd}\equiv-1\bmod p\). The lifting-the-exponent
identity gives
\[
v_p(2^{bdM}+1)=v_p(2^{bd}+1)+v_p(M)=v_p(2^{bd}+1).
\]
The product of the fixed layers is \(2^{bd}+1\), so no
growing layer contains \(p\). In particular \(D\mid2^{bd}+1\),
and the fixed layers account for exactly
\(\Omega((2^{bd}+1)/D)\) endpoint copies, counted with
multiplicity. These come in addition to the counts for growing
layers.

If some \(f_i\ge2\), every nontrivial term in the Möbius product
has a growing divisor \(c\), and \(W_n(b)\to1\). If all positive
\(f_i\) equal one, put \(u=\#\{i:f_i=1\}\). Then
\[
W_n(b)\longrightarrow W_{d'}(b)^{(-1)^u}.
\]
In each case \(\Phi_{2n}(2^b)\) grows and takes at least one
endpoint copy. If it takes exactly one, it equals that endpoint
\(P\), since it is coprime to \(D\). Fix the endpoint's anchor
and the integer \(b\varphi(n)-S\) on a subsequence, where \(S\)
is its total path cost. This integer is bounded because
\(P/2^S\) stays between the anchor minus one and the anchor.
The limit of \(P/2^S\) is the layer's normalised limit times
a fixed power of two.

By the [forward-limit classification](erdos1052-fixed-anchor-forward-limits.md),
a rational limit must be a fixed prime path vertex divided by
a power of two, approached from below when the endpoint grows.
This excludes a singleton layer if some \(f_i\ge2\), since its
limit would be a power of two. It also excludes odd \(u\),
since the limit then has a nontrivial odd denominator. For
even \(u\), the fixed prime vertex would have to be
\(p=\Phi_{2d'}(2^b)\).

There is one more restriction on \(d'\). Put
\(c_0=d'/\operatorname{rad}(d')\), where \(\operatorname{rad}\)
takes the product of the distinct prime factors. The leading
term of \(\log W_{d'}(B)\) as \(B\to\infty\) is
\(\mu(\operatorname{rad}(d'))2^{-B c_0}\); the other divisors
with nonzero coefficient are at least \(3c_0\). For even \(u\),
the factorisation
\[
W_n(b)=
\prod_{J\subseteq\{i:f_i=1\}}
W_{d'}\!\left(b\prod_{j\in J}\ell_j\right)^{(-1)^{|J|}}
\]
gives the approach direction to \(W_{d'}(b)\). The singleton
subsets all contribute the sign \(-\mu(\operatorname{rad}(d'))\)
to the logarithmic difference. Their terms dominate those
from subsets of size at least two, since the smallest product
of two growing primes is much larger than the smallest
growing prime. Thus if \(d'\) has an odd number of distinct
prime factors, the approach is from above, also excluding a
singleton layer.

## Excluding all singleton layers with fixed divisor one

It remains to exclude \(d'=1\) when the exponent vector is
squarefree and has even nonzero support. Only the case
\(p=F_b=2^b+1\) prime needs consideration. Fix a proposed
singleton layer with selected growing primes. Denote the two
smallest by \(r<t\) and write
\[
x=2^{-br},\quad y=2^{-bt},\quad
\epsilon=1-\frac{W_n(b)}{W_1(b)},\quad
W_n(b)/W_1(b)=\frac{G}{H},\quad
H=\prod_{\ell\mid n}(1+2^{-b\ell}).
\]
The factor \(G\) comprises the subsets of size at least two
in the preceding product, so \(G=1+o(x^2)\).
The number of selected primes is fixed and consecutive
distinct odd primes differ by at least two. Consequently
\(\epsilon/x\to1\) if their gaps from \(r\) all grow, and
in general
\[
\epsilon/x
 \le \sum_{j=0}^{u-1}2^{-2bj}+o(1).
\]
If \(t<2r\), then \(y\ge2^b x^2\), and
\[
(1-x)H\ge(1-x^2)(1+y)>1+\tfrac12x^2
\]
for large \(r\), so \(\epsilon>x\). If \(t>2r\), then
\(\sum_{\ell>r}2^{-b\ell}\le(2^{-b}/(1-2^{-2b}))x^2
\le (2/3)x^2\). This gives
\((1-x)H\le 1-(1/3+o(1))x^2<G\), so \(\epsilon<x\)
and \(\epsilon/x\to1\). Equality \(t=2r\) is impossible
for odd primes.

The rational forward limit fixes a path prefix ending at
\(p\), of some total cost \(s\). The remaining binary shift,
after rescaling by \(2^s\), has value \(p\epsilon\). Indeed
\(P/2^S=2^{b\varphi(n)-S}W_n(b)\to p/2^s\) forces
\(b\varphi(n)-S=b-s\) on the subsequence. Write
\[
p\epsilon=2^{-v}\beta,\qquad
v=br-b,\qquad \beta=(1+2^{-b})\epsilon/x .
\]
The displayed estimates put \(\beta\) between one and two
for large \(r\), so the first escaping edge has cost \(v\).
The following marker positions are the ones in the binary
expansion of \(\beta-1\).

If \(t<2r\), then \(\beta>1+2^{-b}\). The finite geometric
sum bound above also gives \(\beta<1+2^{1-b}\), since
\[
(1+2^{-b})\sum_{j=0}^{u-1}2^{-2bj}
 < \frac{1}{1-2^{-b}}\le1+2^{1-b}.
\]
This holds for \(b=1\) as well, because the sum is finite.
The next edge has cost \(b\). But the two consecutive edges
of costs \(v,b\) starting from \(p=2^b+1\) would give
\[
2^b(2^v p-1)-1=p(2^{v+b}-1),
\]
a larger multiple of \(p\).

If \(t>2r\), then \(\beta\) approaches \(1+2^{-b}\) from
below. The binary expansion after the first escaping edge
therefore forces the next cost \(b+1\), then arbitrarily
many unit edges. The starting vertex of these unit edges
is
\[
z=2^{b+1}(2^v p-1)-1=p(2^{v+b+1}-2)+1.
\]
All these vertices exceed \(11\) once \(r\) is large. The
unit map multiplies \(z-1\) by \(2\) modulo \(11\), and
\(2\) has order \(10\). Ten consecutive unit updates would
therefore hit zero at some vertex unless \(z\equiv1\bmod11\).
Since \(p\ne11\), this forces \(2^{v+b}=2^{br}\equiv1\bmod11\),
which is impossible as \(5\nmid br\) for growing prime \(r\).

Both possibilities contradict a singleton in this layer.
Every growing layer thus takes at least two copies, except
possibly those with \(d'>1\) counted in \(C\) and a nonempty
even subset of the growing prime indices. There are exactly
\(2^{h-1}-1\) such subsets, proving the claimed bound.

## Two growing primes and a squarefree fixed divisor

When \(b\ge2\), a singleton is also impossible for a layer
\(n=d'rt\) with \(d'\) squarefree and two growing primes \(r<t\).
It suffices to treat the remaining case where \(d'\) has an even
number of distinct prime factors and \(p=\Phi_{2d'}(2^b)\) is
prime. Write
\[
\epsilon=1-W_n(b)/W_{d'}(b),\qquad \lambda=br.
\]
The Möbius product has
\(W_{d'}(B)=1+2^{-B}+O(2^{-3B})\), since \(d'\) is squarefree
and has even prime count. Applying its two single-prime
corrections and its double correction gives
\[
2^\lambda\epsilon\longrightarrow\gamma,\qquad
\gamma=
\begin{cases}
1,&t-r\to\infty,\\
1+2^{-bg},&t-r=g\text{ fixed}.
\end{cases}
\]
Pass to one of these two gap behaviours. Write
\(\gamma=C_0/2^K\) in lowest terms, so \(C_0=1,K=0\) in the
first case and \(C_0=2^{bg}+1,K=bg\) in the second.
The rational forward limit fixes an initial vertex \(p\),
and the remaining binary shift has value \(p\epsilon\).
Let \(j=\lfloor\log_2(p\gamma)\rfloor\) and \(v=\lambda-j\).
Then \(2^v p\epsilon\) tends to
\(\beta_*=pC_0/2^T\) with \(T=j+K\). Its odd numerator
exceeds one, so \(1<\beta_*<2\), and the first escaping edge
has cost \(v\).

The value \(\beta=2^v p\epsilon\) cannot equal \(\beta_*\)
for large members of the family. The shifted tail
\(\beta-1\) has exact denominator \(2^{S-s-v}\), where \(s\)
is the fixed initial prefix cost and \(S=b\varphi(n)+O(1)\);
this denominator is unbounded, whereas \(\beta_*-1\) is
fixed. If \(\beta\) approaches from above, the terminating
digits of \(\beta_*-1\) force a prefix of total cost \(T\)
after the first escaping edge. Starting from the vertex
\(y=2^v p-1\), this prefix gives
\(2^Ty-(pC_0-2^T)\equiv0\bmod p\), a composite vertex
for large \(r\).

If \(\beta\) approaches from below, its nonterminating
boundary digits force the vertex
\[
z=2^{T+1}y-(2(pC_0-2^T-1)+1)
  =p(2^{v+T+1}-2C_0)+1
\]
followed by arbitrarily many unit edges. For any odd auxiliary
prime \(q\ne p\) with \(2\) of order \(q-1\) modulo \(q\),
these unit edges force \(z\equiv1\bmod q\), because all
vertices in the fixed suffix window grow. Thus
\[
2^{v+T}=2^{\lambda+K}\equiv C_0\pmod q.
\]
For \(t-r\to\infty\), take \(q=11\) unless \(p=11\), in which
case take \(q=13\). Their orders are respectively \(10\) and
\(12\), whose odd parts do not divide \(br\) for large \(r\).
This contradicts \(C_0=1\). For \(t-r=g\) fixed, take \(q=3\).
Here \(p\ne3\): for \(d'=1\) one has \(p=2^b+1>3\), and
for \(d'>1\) the Möbius product at \(2^b\equiv1\bmod3\)
gives \(p\equiv1\bmod3\). The left hand side of the congruence
is \(2^{bt}\equiv1\bmod3\), but \(C_0\equiv2\bmod3\).

This rules out a singleton on every two-prime support when
the fixed divisor is squarefree and \(b\ge2\). In particular,
if \(d\) is squarefree and \(h\le3\), every growing layer
requires two endpoint copies. The bound then improves to
\[
k\ge \Omega\!\left(\frac{2^{bd}+1}{D}\right)+2\tau(d)U.
\]
