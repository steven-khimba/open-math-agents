# Prime untouched seed roots cannot have only unary arms at minimum degree

Fix a core \(q^e\) in R1 with \(q\equiv2\pmod3\). Let \(\ell\mid m=a/2\) be an escaping prime factor. Suppose the untouched Aurifeuillean factor \(P=L_\sigma(\ell)\) is itself prime. Put

\[
 A=(\ell-1)/2=2^t3^h d,\qquad \gcd(d,6)=1,\qquad x=2^{2^t3^h}.
\]

The integer \(t\) here is the valuation of \(A\), rather than of the exponent \(a\). The plus phase has \(t=0\), and the minus phase has \(t\ge2\). The root is uncharged and has at least \(\tau(d)\) children by the [prime-seed marker argument](r1-prime-seed-markers.md).

**If the root has exactly \(\tau(d)\) children, their ordinary subtrees cannot all be unary paths along an escaping sequence.** The lengths of the paths need not be bounded. In particular, if \(d\) is prime, an escaping sequence cannot have such a prime root with exactly two ordinary children and with no other fork below the root.

## Rational gain excludes a unary child packet

Write \(H(z)=z^2+\sigma z+1\). The ordinary child product of \(P\) is \(H(x^d)\). Its cyclotomic factorization has one nontrivial integer factor \(C_v\) for each divisor \(v\mid d\), with \(C_1=H(x)\). Under minimum degree, each \(C_v\) is one ordinary child prime, since the factors have disjoint ordinary support by supplier uniqueness. For a prime divisor \(l\mid d\), one has \(C_l=H(x^l)/H(x)\). For a prime power \(l^j\mid d\), the factor is \(C_{l^j}=H(x^{l^j})/H(x^{l^{j-1}})\).

Suppose a growing child prime \(C_v\) is asymptotic to \(2^{E_v}/C\), for integer \(E_v\) and fixed odd \(C\). Its subtree gain equals \(2^{B_v}q^{J_v}/C_v\). The fixed core bounds \(J_v\), and the gain bounds give finitely many possibilities for \(B_v-E_v\). Thus a subsequence has gain limit \(R=C2^kq^j\), a rational with dyadic denominator. If \(C>1\), then \(R\ge1\) and equality is impossible by odd valuations. If \(C=1\), equality likewise forces \(j=k=0\), a neutral child packet. We will choose a factor for which this is impossible, so \(R>1\).

A unary path with this gain limit cannot occur. Take a subsequence on which membership of every fixed prime stabilizes along the paths. The gain limit equals the gain of the stabilized support: any contribution from a path starting above \(N\) is bounded by \((N+1)/(N-1)\). The support is not empty since \(R>1\), and it is not finite since any nonempty finite downward-closed set leaves an ordinary prime in its reduced denominator. The stabilized support is therefore an infinite path. Indeed, between two fixed members the path consists only of primes at most the larger one, and their supplier relations stabilize. The bounded charge leaves an eventually pure prime ray. Its gain is irrational by the single-ray theorem, and multiplying by a finite rational prefix cannot change this. This contradicts rational \(R\). [Single-ray obstruction and packet compactness](packetwise-limit.md)

## Choosing the growing child factor

If \(x\toinfty\), use \(C_1=H(x)\), with \(2^{E_v}=x^2\) and \(C=1\). In the plus phase the neutral gain \(x^2/H(x)\) is below 1. In the minus phase the neutral gain is \(x^2/(x^2-x+1)\). Every ordinary vertex would then exceed \(x\), hence be at least \(2x-1\) by descent to a Mersenne leaf. A branching shift is too large for the seed. The forced unary ladder has vertices \(1+2^i(x-1)\), for \(1\le i\le \log_2 x\). For even \(\log_2 x\to\infty\) the elementary ladder obstruction supplies a composite vertex. [The neutral 3-power packet obstruction](seed-packet-bounds.txt)

If \(x\) stays fixed, then \(d\toinfty\). If a prime divisor \(l\) of \(d\) tends to infinity, use \(C_l=H(x^l)/H(x)\). This is asymptotic to \(x^{2l}/H(x)\), where the fixed odd denominator \(H(x)\) exceeds 1.

Otherwise, pass to a subsequence with a fixed prime \(l\mid d\) of unbounded valuation in \(d\), and choose growing \(j\le v_l(d)\). For \(X=x^{l^{j-1}}\), the child factor \(C_{l^j}=H(X^l)/H(X)\) is asymptotic to \(X^{2l-2}\). In the minus phase its normalization is strictly above 1, so the neutral gain is below 1. In the plus phase, the putative neutral gain is

\[
 \rho=\frac{1+X^{-1}+X^{-2}}{1+X^{-l}+X^{-2l}}.
\]

This is strictly below \(1+1/(X-1)\), so all ordinary vertices exceed \(X-1\). The logarithm \(\log_2 X\) is odd in the plus phase. Hence any uncharged Mersenne leaf has odd exponent at least \(\log_2 X+2\). The path caps starting at all such leaves give \(1-\rho^{-1}\le (2/3+o(1))/X\), by summing \(2/(2^k-2)\) over those exponents. The displayed value instead has \(1-\rho^{-1}\sim1/X\). Thus this growing child factor cannot be neutral either. This exhausts the possibilities for \(d\) and proves the exclusion.

## Bounds on surplus children

In the same setting, if \(s\) is the root's ordinary degree, then at most \(s-\tau(d)\) of the cyclotomic factors \(C_v\) can split into several child primes. Any sequence of a growing factor with a rational gain limit greater than 1 must split if every child subtree is unary, by the argument above for a prime factor. Thus two such factors exclude degree \(\tau(d)+1\) as well. This applies when \(x\to\infty\) and \(d>1\), using \(v=1\) and any prime divisor of \(d\). The latter factor is nonneutral by exactly the plus/minus calculation above with \(X=x\). It also applies when \(x\) is fixed and one fixed prime has unbounded valuation in \(d\), using two consecutive growing powers, or when \(d\) has two different escaping prime factors. If a single prime \(l\) escapes and \(l^2\mid d\), one can instead use \(v=l\) and \(v=l^2\).

## Every marker in the escaping plus phase requires two leaves

In the plus phase, suppose \(x=2^{3^h}\to\infty\). Then,
eventually along the sequence, every marker packet below the root
has at least two ordinary leaves. In particular the entire
subtree has at least \(2\tau(d)\) ordinary leaves. If all child
subtrees are unary, the root itself has degree at least
\(2\tau(d)\). More generally, if \(F\) counts forks strictly
below the root, its degree \(s\) satisfies \(s+F\ge2\tau(d)\).

To check this uniformly in the choice of a moving \(v\mid d\),
put \(D=v/\operatorname{rad}(v)\), \(X=x^D\), and
\(n=3\operatorname{rad}(v)\). Then
\[
  C_v=\Phi_{3v}(x)=\Phi_n(X),\qquad
  \rho=\frac{X^{\varphi(n)}}{\Phi_n(X)} .
\]
Here \(n\) is odd and squarefree, and \(X\) has an odd dyadic
exponent \(k=\log_2 X\). The divisors of \(n\) below five are 1
and 3 with opposite Möbius signs. Consequently
\[
  \log\rho=
  \mu(n)\bigl(-\log(1-X^{-1})+\log(1-X^{-3})\bigr)+E,
  \qquad |E|\le 2X^{-5}\quad(X\ge8).
\]
The bound follows by summing
\(\sum_{j\ge5}-\log(1-X^{-j})\le
X^{-5}/((1-X^{-1})(1-X^{-5}))\); it does not depend on
\(v\). In particular \(\rho\to1\).

If \(\mu(n)=-1\), the neutral gain \(\rho\) is below one and
is infeasible. If \(\mu(n)=1\), it satisfies both
\[
  \log\rho<-\log(1-X^{-1}),\qquad
  \log\rho\ge X^{-1}-2X^{-3}-2X^{-5}.
\]
Thus a neutral packet of gain \(\rho\) has every ordinary prime
strictly greater than \(X-1\). Its leaves are Mersenne primes,
so their distinct exponents are odd and at least \(k+2\).
The product of their upward path caps bounds the gain even when
paths overlap. Its logarithm is at most
\[
 \sum_{i\ge0}\frac{2}{2^{k+2+2i}-2}
 \ \le\ \frac{2}{3X(1-1/(2X))}
 \ <\ X^{-1}-2X^{-3}-2X^{-5}\qquad(X\ge8).
\]
This excludes neutral gain for every marker simultaneously.

If a moving marker has just one leaf infinitely often, it
cannot split into several ordinary child primes and its single
child subtree is unary. Its gain is \(2^Bq^J/C_v\), with bounded
\(J\), so the ratio above tending to one forces a constant
\(B-\varphi(n)\log_2 X\) and constant \(J\) on a subsequence.
The resulting rational gain limit is at least one, and equality
would force the neutral packet just excluded. A limit greater
than one contradicts the unary-ray argument above. Hence every
marker has at least two leaves eventually. The marker packets
are disjoint. A split marker contributes at least one surplus
child, and an unsplit marker needs its own fork strictly below
the root. This gives the stated total leaf and fork bounds.

## Bounded base and a bounded number of marker primes

In either phase, if \(\omega(d)\le W\) along a sequence, there
can be only a bounded number of one-leaf markers. Along the
subsequences covered below the leaf count is therefore
\(2\tau(d)-O_{q,e,W}(1)\) when \(X\) is bounded for the possible
one-leaf markers. In the plus phase the previous result treats
every unbounded \(X\) as well.

Suppose to the contrary that a sequence of one-leaf markers
has \(v\to\infty\), bounded \(X=x^{v/\operatorname{rad}(v)}\),
and at most \(W\) distinct prime factors. Pass to a constant
\(X\) and write \(\operatorname{rad}(v)=wz\), with \(w\)
fixed and the least prime factor of \(z\) tending to infinity.
This follows by stabilizing each of the at most \(W\) ordered
prime factors, since the bounded power part forces an unbounded
radical. The factors \(z\) are squarefree, and we may keep
\(\mu(z)\) constant. Put \(c=3\) in the plus phase and \(c=6\)
in the minus phase. In the cyclotomic product for \(\Phi_{cwz}\),
the divisors from \(cw\) contribute its normalized fixed factor
to power \(\mu(z)\). In logarithms all other divisor terms
have total magnitude at most
\(\sum_{j\ge \min \operatorname{PrimeFactors}(z)}-\log(1-X^{-j})\),
which tends to zero. Hence the normalization tends to
\[
  \left(\frac{\Phi_{cw}(X)}{X^{\varphi(cw)}}\right)^{\mu(z)}.
\]

Every prime divisor of \(\Phi_{cw}(X)>1\) is \(1\bmod3\).
For \(c=3\) it divides \(X^{2w}+X^w+1\), and \(X^w\equiv-1\bmod3\).
For \(c=6\) it divides \(X^{2w}-X^w+1\), and \(X^w\equiv1\bmod3\).
In both cases 3 does not divide the factor. The corresponding plus
or minus quadratic forces order three or six for \(X^w\) modulo
each divisor prime. Thus the fixed normalization has an odd
prime valuation outside \(q\), since \(q\equiv2\bmod3\).
The gain limit of the putative unary packet is again rational,
but it cannot be one after multiplication by any dyadic power
and any bounded power of \(q\). The unary-ray theorem excludes
it. This proves that the possible one-leaf values of \(v\) are
bounded when \(X\) is bounded and \(\omega(v)\le W\). Combined
with the escaping-base plus argument, any one-leaf marker has
bounded \(v\) in the plus phase under just \(\omega(d)\le W\).

## A modular obstruction in the escaping minus phase

Take the minus phase and a moving marker \(v\). Put
\(D=v/\operatorname{rad}(v)\), \(X=x^D\), \(k=\log_2 X\) and
\(n=6\operatorname{rad}(v)\). For \(X\to\infty\) the inverse
normalization is \(1+\mu(n)/X+O(X^{-2})\), uniformly in \(v\);
this follows from the same divisor-product bound. For a one-leaf
packet the unary-ray theorem again requires a neutral dyadic
gain, so \(\mu(n)=1\) is necessary. A neutral unary arm with
that target gain has to contain every fixed initial rung of
\[
 u_i=1+2^i(X-1),\qquad i\ge1 .
\]
Indeed, its Mersenne leaf must be \(u_1=2X-1\), since every
ordinary prime exceeds \(X/2\) by the gain bound, \(k\) is even,
and starting at an exponent at least \(k+3\) gives gain only
\(1+O(1/(4X))\) with leading coefficient at most \(1/4\).
The gain through \(u_j\) is \(2^jX/u_j\). If the arm stops there
or makes a nonunit shift next, its total gain is bounded by
\[
  \frac{2^jX}{u_j}\,C(4u_j-1)
   =1+\frac{1-2^{-j-1}}{X}+O_j(X^{-2}).
\]
For fixed \(j\) this is too small.

If \(s\) is a fixed odd prime for which 2 is primitive modulo
\(s\), and \(s-1\nmid k\), then \(1-X\not\equiv0\bmod s\).
One of \(2^i\), \(1\le i\le s-1\), equals \((1-X)^{-1}\)
modulo \(s\). The corresponding required rung is composite
for large \(X\). Thus any one-leaf marker at large \(X\) forces
\(s-1\mid k\). For example \(s=11\) forces \(5\mid D\) because
\(k=2^t3^hD\). Every escaping minus marker with \(5\nmid D\)
therefore needs two leaves, including every squarefree marker
and every marker with \(v_5(v)\le1\).

A finite set of ladder primes already makes the bounded-support
conclusion independent of phase over a broad range. The following
pairs give an odd prime \(r>3\) and a prime \(s\) with
\(r\mid s-1\) and full order \(s-1\) for 2 modulo \(s\).

| \(r\) | \(s\) | \(r\) | \(s\) |
|--:|--:|--:|--:|
| 5 | 11 | 73 | 293 |
| 7 | 29 | 79 | 317 |
| 13 | 53 | 173 | 347 |
| 29 | 59 | 31 | 373 |
| 11 | 67 | 97 | 389 |
| 41 | 83 | 19 | 419 |
| 53 | 107 | 17 | 443 |
| 23 | 139 | 233 | 467 |
| 37 | 149 | 127 | 509 |
| 43 | 173 | 139 | 557 |
| 89 | 179 | 281 | 563 |
| 113 | 227 | 293 | 587 |
| 67 | 269 | 103 | 619 |

These entries are checked by trial division and by
\(2^{(s-1)/u}\not\equiv1\bmod s\) for every prime \(u\mid s-1\).
An escaping one-leaf marker in the minus phase must have every
one of the 26 primes \(r\) dividing \(D\), so every \(r^2\)
must divide \(v\). In particular \(\omega(d)\le25\) rules out
one-leaf markers with unbounded \(X\) in the minus phase.
Together with the bounded-base and plus-phase arguments this
gives \(2\tau(d)-O_{q,e,W}(1)\) leaves when \(\omega(d)\le W\le25\)
in either phase. The statement only uses finitely many explicit
primitive-root examples.

## Uniform divisor count for a prime untouched root

The fixed core gives the uniform ordinary gain bound
\(R_0=2q^e/(q^e+1)<2\). For any marker, whether its factor
splits or is prime, the gain of the union of the subtrees of
its child primes is
\[
  2^Bq^J/C_v = 2^{B-\varphi(n)\log_2X}q^J\rho .
\]
This follows by cancellation inside the union, with \(C_v\) as
the product of its root primes. These unions are disjoint for
different markers, so the sum of their charges is at most \(e\).

For all sufficiently large \(X\) depending on \(q,e\),
\(\rho\to1\) uniformly in \(v\), and \(J=0\) would force
\(B-\varphi(n)\log_2X=0\). A smaller integer exponent gives
gain below one and a larger one gives gain above \(R_0\).
The plus-phase estimate excluded the resulting neutral gain
for every marker packet, including packets with several
children. Thus when \(x\) is sufficiently large, every plus
marker spends charge and \(\tau(d)\le e\).

In the minus phase the same argument applies to
\(\mu(6\operatorname{rad}(v))=-1\), since the inverse
normalization is then strictly below one at large \(X\).
In particular, every prime-power marker \(\ell^j\) spends
charge when \(x\) is sufficiently large. Thus
\(\Omega(d)\le e\) in that range.

For bounded \(x\), all but finitely many singleton markers
\(v=\ell\) have gain bounded away from one in either phase.
Indeed, their inverse normalizations tend to \(H(x)/x^2\) as
\(\ell\to\infty\), whose numerator has an odd prime factor
outside \(q\). The powers of 2 and of \(q\) that can multiply
this limit into \([1,R_0]\) form a finite list, and none gives
one. Since the packets are disjoint and their total gain is
bounded, the number of these singleton markers is bounded.
The finitely many smaller \(\ell\) do not affect boundedness
of \(\omega(d)\). Finally for every prime-power marker
\(\ell^j\), the base \(X=x^{\ell^{j-1}}\) grows uniformly with
\(j\). In either phase, each such marker above a fixed base
threshold spends charge. This bounds all prime multiplicities
and hence \(\tau(d)\) uniformly over the prime untouched root
branch for the fixed core. This argument places no bound on
the size of an individual prime factor of \(d\).

## Neutral minus markers with arbitrary forks

The first-order path caps also give a modular charge restriction
on whole marker packets, including split ones. In the minus phase
write \(X=2^k\), \(k=2^t3^hD\), so \(4\mid k\).
Take the primes \(3,5,7,11,13,17,19,31,37\) for sieving
shift values and \(3,5,7,11\) for sieving Mersenne exponents.
The replay proves that for 6105 of the 6930 residue classes
\(k\bmod27720\) with \(4\mid k\), every marker packet with
base \(X\ge8192\) must spend positive charge.

Indeed, the normalized inverse gain satisfies
\[
  \left|\log\rho+\mu(n)\log(1-X^{-1})\right|
   \le \frac{X^{-2}}{(1-X^{-1})(1-X^{-2})}
   <2X^{-2}\qquad(X\ge16).
\]
Since the fixed 3 and 5 give gain \(8/5\) separately, the
marker packet has gain strictly below \(5/4\). The estimate
puts \(\rho\) strictly between \(5/8\) and 2, so a charge-free
marker would have to have gain exactly \(\rho\). When
\(\mu(n)=-1\), this value is already less than one. Otherwise
\(X\log\rho\ge1-2/X\). Also
\(\log\rho<1/X+3/X^2\), so a neutral Mersenne leaf of
exponent at most \(k-1\) contributes too much gain by itself.
The start exponents are therefore at least \(k+1\) and odd.

Every ordinary vertex in these neutral packets is \(1\bmod3\)
and is not \(4\bmod5\), since ordinary 3 and 5 already have
suppliers. A unary shift has odd dyadic valuation. Below
the first mixed shift a leaf of exponent \(k+u\) follows
vertices \(2^{k+u'}-C\). An odd shift \(b\) takes
\((u',C)\) to \((u'+b,2^b C+1)\). The inequality
\(C\le2^{u'}-1\) holds initially and is preserved by this map.
For each odd starting offset below 13, the
script stores the maximum sum of coefficients \(2^{-u'}\)
along all such paths. It rejects affine values failing the
small-prime tests, and rejects leaf exponents divisible by
one of the indicated exponent primes. All values and leaf
exponents in these tests exceed the possible divisors for
\(X\ge8192\). At the first possible unary step to offset
at least 13, use an unrestricted path coefficient \(2^{1-u'}\)
at the least such reachable offset. The coefficient from
all leaves starting at offset 13 or later is at most
\(\sum_{i\ge0}2^{1-13-2i}=8/(3\cdot2^{13})\).

If an earlier step is mixed, its new vertex is at least
\(2(2X-1)^2-1\), since both ordinary children are at least
\(2X-1\). Its entire upward path contributes at most
\(1/(4(X-1))\) to \(X\log g\), by the ordinary path cap.
There are at most six low starting offsets. For all finite
unary prefixes, the inequality \(p\ge2^{u'}(X-2)\) bounds
the actual contribution by the stored coefficient times
\(X/(X-3)\), including the unrestricted tails beyond offset
13. The ordinary upward paths cover the forest; overlaps
only increase the bound. Thus if \(c_k\) is the computed
coefficient, the total neutral gain \(g\) obeys
\[
 X\log g\le c_k\frac{X}{X-3}+\frac3{2(X-1)} .
\]
The replay checks that 6105 classes have
\(c_k\le12271/12288\). Already at \(X=8192\) this upper bound
is strictly less than \(1-2/X\), and the inequality strengthens
as \(X\) increases. This excludes the neutral gain \(\rho\).

In every minus case, a marker with an odd number of distinct
prime divisors has \(\mu(n)=-1\), so it spends charge even
without the modular test. In particular \(\Omega(d)\) is
bounded by the charge of the untouched packet for every minus
witness. Counting all odd-support markers gives the lower bound
\((\tau(d)-\prod_{r\mid d}(1-v_r(d)))/2\) on this charge.
Here the product runs over distinct prime divisors of \(d\).
If \(k=\log_2 x\) itself is excluded by the modular
test and \(x\ge8192\), every squarefree marker also spends
charge, giving the stronger lower bound
\(2^{\omega(d)}+\Omega(d)-\omega(d)\) on that packet's charge.
In the plus phase with \(h\ge1\), the previous neutral gain
exclusion applies with \(X\ge8\). The same \(5/4\) gain
bound then shows every marker spends charge even without
taking a limit.

    python3 check_r1_minus_marker_residues.py
    python3 check_r1_minus_marker_residues.py residues

[Exact modular replay output](r1-minus-marker-residues.out).
