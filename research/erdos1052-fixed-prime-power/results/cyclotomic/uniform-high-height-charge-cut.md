# A uniform high-height exclusion for repeated primes at least 7

Let \(q\ge7\) be the repeated prime of an H2 witness, let
\(v_2(a)\ge2\), and write \(\nu=v_q(2^a+1)\). Let \(w\) be the
ordinary charge spent by the binary packet and put \(u=w+\nu\).
If the ordinary binary seed \((2^a+1)/q^\nu\) is \(2\bmod3\)
and \(u\le180\), **there is no witness**. This applies to every
prime \(q\ge7\), with no upper bound on the core exponent or the
number of ordinary primes. In particular it applies when
\(q\nmid2^a+1\) and \(w\le180\). It also covers the case where
\(q\) enters the seed but either \(q\equiv1\pmod3\) or \(\nu\) is even,
subject to the bound on \(u\).

## The shared charge budget

Write \(D=\lfloor\log_2(q^u)\rfloor\) and \(R=q^u/2^D\).
Ordinary cancellation gives binary gain equal to a dyadic multiple
of \(R/(1+2^{-a})\). This gain lies in \([1,2)\), so the
multiplier is 1 or 2. The multiplier 2 would give the complementary
core gain \(1/[R(1+q^{-e})]<1\), which is impossible. Thus the
binary ordinary span is \(a-D\). Exact balance for the whole
witness gives the ordinary core span \(B_C\) by
\[
                   B_C+v_2(q^e+1)=D+1.
\]
Thus \(B_C\le D\), and the number of positively charged core
vertices is at most \(D\). The binary packet has at most \(w\)
charged vertices. In particular \(u=0\) is impossible, since
the binary gain would be \(1/(1+2^{-a})<1\).
Across both packets there are at most
\[
                              N=u+D
\]
charged vertices. No valuation of a large core shift is used.

The ordinary binary seed is \(2\bmod3\), so there is a terminal
\(r\equiv2\pmod3\). It supplies ordinary \(3\) and is unique.
As in the [binary supplier calculation](high-height-gain-allocation.md#deleting-the-binary-supplier-of-ordinary-3),
its order forces \(r\equiv1\pmod{2^{t+2}}\), where \(t=v_2(a)\).
For \(t=2\) the first possibilities \(17,65\) are ruled out by
duplicate supply of \(3\) and compositeness, respectively. For
\(t=3,4\) the first possibility is the composite \(65\); for
\(t\ge5\) the power of two alone gives the bound. Hence \(r\ge113\).
Also \(a=4\) is impossible: if \(q=17\) the ordinary seed is 1,
and otherwise its seed \(17\) supplies ordinary \(3\) twice.
Thus \(a\ge8\).

Delete \(r\) and pool both ordinary packets. The remaining \(3\)
is isolated and all other labels are \(1\bmod3\). The pooled
ordinary gain is at least
\[
        \frac{2}{(1+1/256)(1+1/113)(1+1/q^2)} ,
\tag{1}
\]
using the exact full balance, \(a\ge8\), \(r\ge113\), and \(e\ge2\).

## A bound independent of how charge is allocated

Cover the pooled forest by upward paths from the neutral leaves
and positively charged vertices, stopping before a subsequent
charged vertex. Neutral leaves are globally distinct. The
[isolated-3 neutral cap](isolated-three-charge-cap.md#neutral-path-caps-including-all-forks)
therefore applies **once** to the whole union:
\[
   C_0=\frac43\frac{64}{51}\frac{256}{243}\frac{64}{63}
              \left(1-\frac8{3(2^{13}-2)}\right)^{-1}.
\]
The charged labels are also globally distinct, and are odd,
\(1\bmod3\), and \(-1\bmod q\). The \(j\)-th smallest such label
is at least \((2+6j)q-1\), with \(j=0,1,\ldots\). Each charged
path from \(p\) contributes a factor at most \(1+2/(p-1)\).
Their combined gain is at most \(1/(1-U)\), where
\[
 U=\sum_{j=0}^{N-1}\frac2{(2+6j)q-2}
       \le\frac1{q-1}\sum_{j=0}^{N-1}\frac1{1+3j} .
\tag{2}
\]
This estimate charges each possible start only once, regardless
of which side it belongs to.

First, for \(q\ge41\), \(\log_2 q\le q/7\). It holds at \(41\) since
\(41^7<2^{41}\), and the linear right side grows faster thereafter.
If \(u\le180\), then \(3N\le540(1+q/7)\le91q\).
Taking the first two terms of the sum in (2) exactly and bounding
the rest by an integral gives
\[
 \sum_{j=0}^{N-1}\frac1{1+3j}
 \le\frac54+\frac13\log\max\{1,(3N-2)/4\}
 \le\frac54+\frac13\log(91q/4).
\]
Since \(\log(91\cdot41/4)<7\) and
\(\log(q/41)\le(q-41)/41\), this implies
\[
         U\le\frac{43/12+(q-41)/123}{q-1}\le\frac{43}{480}.
\]
Finally, the resulting upper gain \(C_0/(1-43/480)\) is strictly
smaller than (1) at \(q=41\). The latter increases with \(q\).
The [exact constant check](check_uniform_high_height_charge_cut.py)
verifies both this strict rational inequality and the exponential
estimate for the logarithm.

For larger charge budgets, (1) and (2) still give an explicit
sufficient condition for exclusion without enumerating any forest.

## Refinement down to 7

The ordinary starting factors at \(7,31,127\) can be bounded
by \(56/45,224/213,112/111\), respectively. To verify these
numbers, use six levels of the [neutral path recursion](compatible-isolated-three-charge-cap.md#bounding-paths-that-start-at-charged-vertices),
checking multipliers 2 and 8 for proper divisors up to 101 and
using the generic alternative at multiplier 14. Tests may keep
composites without a detected divisor and may keep choices that
are impossible because of the repeated prime. This only enlarges
the bound. The remaining neutral leaves retain the same tail cap.
If the repeated prime itself is 7 or 31, omit the corresponding
ordinary neutral factor.

For \(q\ge37\) the integral calculation works with
\(3N\le92q\), \(\log_2 q\le q/7\),
\(\log(92\cdot37/4)<27/4\), and
\(\log(q/37)\le(q-37)/37\). These give
\(U\le[7/2+(q-37)/111]/(q-1)\le7/72\).
With the refined neutral cap, this yields a strict contradiction
at \(q=37\) and all larger \(q\).

For \(q=7,11,13,17,19,23,29,31\), the replay lists exactly the
eligible charged starts through \(100{,}000\) using the
[forced descendant test](isolated-three-charge-cap.md#eligible-charged-starts).
Above that cutoff it uses the appropriate arithmetic progression,
discarding only labels divisible by one of the checked small primes.
This gives an increasing list that contains every possible charged
start. Multiplying the generic path factors of its first
\(180+\lfloor\log_2(q^{180})\rfloor\) labels upper-bounds every
allowed charged budget. All eight resulting bounds are strictly
below (1). [Exact replay](uniform-high-height-charge-cut.out)

## Exponential charge exclusion

The same hypotheses on the binary height and ordinary seed give a
larger exclusion when \(q\ge37\). Put \(N=u+\lfloor\log_2(q^u)\rfloor\)
and
\[
 B(q)=\left\lfloor \frac{108}{25}
                 \left(\frac{q-1}{9}-\frac54\right)\right\rfloor .
\]
There is no witness if \(3N\le 4\cdot 2^{B(q)}\). For \(q=257\),
the periodic sieve below excludes **\(u\le2^{229}\)**. This covers
every binary height at least two with the ordinary seed
\(2\bmod3\), including the exceptional height with even seed
valuation.

Let \(C\) be the refined neutral cap and \(L_q\) the lower gain in
(1). Bound each positively charged path factor by the exponential
of its reciprocal sum from (2). For \(N\ge2\), the logarithm of the
product of all charged path factors is at most
\[
 \frac{1}{q-1}\left(\frac54+
        \frac13\log\frac{3N-2}{4}\right).
\]
This follows by taking the terms at indices 0 and 1 exactly and
bounding the rest by the integral starting at index 1. For \(N=1\)
the bound \(1/(q-1)\) suffices. Here the logarithm is natural.

The fourth-order alternating lower bound for \(\log(1+x)\), with
\(x=L_{37}/C-1\), gives \(\log(L_{37}/C)>1/9\). The lower gain
\(L_q\) increases with \(q\), and \(\log2<25/36\) by the degree-four
exponential sum. Thus the charged bound is smaller than the required
\(\log(L_q/C)\) whenever \(3N\le4\cdot2^{B(q)}\).

For \(q=257\) and \(u\le2^{118}\), the inequality \(257<2^9\) gives
\(N<10u\), so \(3N/4<2^{121}\). The logarithmic charge bound is then
at most \((5/4+(121/3)(25/36))/256\), which is strictly below the
fourth-order lower bound for \(\log(L_{257}/C)\).

To improve the 257 bound, write the charged labels as
\(p_j=(4+6j)257-1\), \(j\ge0\), using \(257\equiv2\bmod3\).
Sieve by \(5,7,11,13,17\), which are all smaller than \(p_0\).
Each block of \(M=85085\) consecutive indices has \(K=46080\)
survivors by the Chinese remainder theorem. The first block's
reciprocal sum is computed with upward rounding on a denominator
\(2^{40}\). For block \(b\ge1\) every term \(2/(p_j-1)\) is
at most \(1/(3\cdot257Mb)\). The possible prime starts are a
subset of the sieve survivors, so the first \(N\) survivors
upper-bound the sum for any \(N\) actual starts. When \(u\le2^{229}\),
these first \(N\) survivors lie in the initial block and at most
\(H=\lceil 10\cdot2^{229}/K\rceil\) later blocks. The tail sum
is at most \(K(1+\log H)/(3\cdot257M)\). The rounded first block
sum plus this tail, with \(\log H<217(25/36)\), is strictly below
the same lower bound for \(\log(L_{257}/C)\).
[Rational replay](uniform-high-height-charge-cut.out)
