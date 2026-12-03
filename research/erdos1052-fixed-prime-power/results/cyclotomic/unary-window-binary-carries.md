# Binary carries in a window of fresh unary chains

Take a rational supplier forest and a fully frozen cut as in
[the leaf-only window](leaf-only-window-periodicity.md). The cut contains
all charged vertices. Write its tail gain as
\(T=AP_F/(2^{S+\nu}D)\), with \(D\) odd, and let \(h\) be the least
outside span. Fix \(U<2h\) and assume no outside vertex of span at most
\(U\) has an old cut root below it. Then all vertices through \(U\) are
in disjoint fresh unary chains. Indeed, any such vertex has at most one
child, since two outside child spans would sum to at least \(2h\) even
before counting the vertex's own positive valuation. Every fresh leaf
is neutral, so its label is \(2^k-1\) with \(k\) prime and, for large
\(h\), odd. The label is 1 modulo 3. In a unary continuation
\(p'=2^g p-1\) from \(p\equiv1\pmod3\), an even \(g\) gives a multiple
of 3 larger than 3. Thus every gap in a fresh unary chain is odd and all
its labels stay 1 modulo 3. Its marked spans alternate in parity.

Let \(n_k\) count outside vertices of span \(k\le U\), \(K\) be the
number of fresh unary chains through this cutoff, and
\[
 C=\sum_{k=h}^{U}(n_k-1)_+.
\]
Since there are no old attachments, every degree below \(2h\) is linear
with coefficient \(n_k\). Let
\(T_U=1+\sum_{k=h}^{U} n_k2^{-k}\). For any fixed \(\eta>0\), when
\(U\le(2-\eta)h\), the refined remainder bound from
[the leaf-only window](leaf-only-window-periodicity.md) gives
\[
 0<T-T_U\le c h 2^{-U}
\]
for large \(h\), where \(c\) is fixed. Choose an integer
\(J=U-\lceil\log_2(cDh)\rceil-1\) and consider the interval
\(I=[S+\nu+1,J]\) when it is nonempty. The same proof works all the way
up to \(U<2h\) with a margin of \(2\log_2 h+O(1)\) instead.

## Nondyadic target and signed parity

If \(T\) is nondyadic, each \(2^j T\) for \(j\ge S+\nu\) has fractional
part at least \(1/D\). Since \(2^j(T-T_U)<1/D\) for \(j\le J\), it
follows that \(\lfloor2^j T\rfloor=\lfloor2^jT_U\rfloor\) on this
range. In particular their canonical digits on \(I\) agree. If \(b_k\)
denote these target digits, they satisfy
\[
 \left|\sum_{k\in I}(-1)^k b_k\right|\le K+3C.
\]
To prove this, the signed sum of the actual multiplicities over \(I\)
has absolute value at most \(K\), by parity alternation along each
chain. Replacing multiplicities by their indicators changes that signed
sum by at most \(C\). One can then obtain the binary expansion of \(T_U\)
by adding the missing \(C\) units to the finite Boolean support, with each
unit of size \(2^{-k}\) at its own position \(k\). When adding one unit,
binary carrying flips a consecutive run of 1s to 0s and at most one 0 to
1. Intersection with \(I\) leaves a consecutive interval of flipped 1s,
whose signed sum has absolute value at most 1, plus at most one new 1.
Thus each addition changes the signed parity sum by at most 2.

An even-period binary tail with nonzero parity bias per period forces
\(K+C\) to be linear in \(|I|\), with constants depending on \(D\), when
\(|I|\) grows. In fact \(K=o(h)\), since distinct starting exponents are
primes up to \(2h\). The elementary estimate \(\pi(x)=o(x)\) follows by
sieving by any fixed set of small primes, taking the upper density limit,
and then using that the finite products of \((1-1/p)\) tend to zero.
Hence when \(|I|\gg h\), the biased periodic word forces \(C\gg_D h\).
For example this applies whenever the reduced odd denominator of \(T\)
is a nontrivial power \(3^w\). Its order is \(2\cdot3^{w-1}\), by lifting
from \(4-1=3\). Doubling through the odd half period negates the long
division remainder modulo \(3^w\), so the second half of a period is the
bitwise complement of the first half. There are exactly \(3^{w-1}\)
ones in the period, an odd number. The even and odd positions therefore
cannot contain equal numbers of ones.

## Dyadic target and an exact sieve barrier

If \(T\) is dyadic, \(2^jT\) is integral for \(j\ge S+\nu\). The
strictly positive error, of size less than \(2^{-J}\), gives
\(\lfloor2^jT_U\rfloor=2^jT-1\) on this range. The digits of \(T_U\)
on \(I\) are all ones. Adding a binary unit creates at most one new
one, so at most \(C\) positions of \(I\) may be absent from the actual
span support. In particular a collision-free window must cover every
position. The following model shows why carrying alone cannot force a
collision, even when arbitrarily many predetermined residue tests are
imposed on the unary labels.

Take any finite set of odd sieve primes and choose a large positive
integer \(s\) divisible by the orders of 2 modulo those primes. Use one
fresh unary chain with mark series at \(1/2\) equal to
\[
 X=\frac{1}{2^s+1}=0.\overline{0^s1^s}\quad\text{in base 2}.
\]
Its first marked span is \(h=s+1\), and its gaps are 1 or \(s+1\).
Start with \(p_0=2^{s+1}-1\) and iterate \(p'=2^g p-1\) along the
chosen gaps. The start and every later label are 1 modulo every sieve
prime, because both gaps act as multiplication by 2 modulo those primes
before subtracting 1. The normalized endpoint through any mark is
exactly 1 minus the partial mark value, by the recurrence. The entire
unary gain telescopes, giving the exact value
\[
 \frac{1}{1-X}=1+2^{-s}.
\]
This is a dyadic target with exponent \(s\), and the complete formal
model has no collisions, attachments, or forks. Its labels need not be
prime, including its initial Mersenne label. The construction provides a
family of exact local gain models for a fixed finite sieve, without a
claim that the successive models can be embedded in cuts of one forest
with a fixed global rational gain.

There is also a fixed-global-gain version if primality is dropped on
the old cut as well. In each model take a separate old component with
labels \(2^j+1\) for \(1\le j\le s\), ordered upward by the unit-gap
recurrence. Its first label is 3 with shift 4. Its terminal label is
\(2^s+1\) and the component gain is \(2^{s+1}/(2^s+1)\). Use that whole
finite component as the cut. For \(s\ge2\) the fresh component starts
above every old label, so no labels coincide. The total gain is exactly
\(2\) for every \(s\), since the two gains multiply to 2. This version
satisfies the formal cutoff and gain identities for a sequence with
fixed global gain. It imposes the finite residue sieve only on the
fresh component.
