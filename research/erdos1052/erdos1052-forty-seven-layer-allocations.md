# Split-layer exclusions for powers of 47

For binary transfer \(T=47^e\), put \(W=T/2^{\lfloor\log_2T\rfloor}\).
There is no unitary perfect number with
\[
1\le e\le144,\qquad \frac95\le W<\frac{128}{65}.
\]
The 18 exponents in this range are
\[
7,16,25,27,34,36,45,54,63,72,81,90,99,108,117,126,135,144.
\]
The [exact replay](erdos1052-forty-seven-layer-allocations.py)
checks the abundance gaps and exhausts the allowed layer allocations.
The exclusion allows arbitrary numbers of simple terminals and forks.

## Binary phase and layer abundance

For transfer supported on 47, the
[seed component argument](erdos1052-seed-normalized-gaps.md#the-simple-3-component)
excludes dyadic parts 4, 8, 16 and 32. For odd \(a=v_2(n)\) and
for \(64\mid a\), it factors off isolated 3, with an additional
factor at most \(130/129\) in the high even phase. The no-3 gap
\([1.321,1.5)\) then forces \(W<9/5\) whenever \(T>65\).
All 18 transfers are above 65, so the remaining phase is
\(a=2m\) with \(m\) odd.

The initial component is \(5\to3\). If \(3\mid m\), the
layer at 3 adds \(13\to7\), since 7 is simple for support 47.
The two components would force
\(W>(8/5)(16/13)=128/65\). Thus \(3\nmid m\). The earlier
[odd-part sieve](erdos1052-seed-normalized-gaps.md#the-middle-mantissas-at-dyadic-part-two)
then makes every prime divisor of \(m\) at least 53.

After the initial component, the product of all layer abundances
is strictly below \((5/8)W<16/13\). A layer with return \(47^h\)
has abundance \(47^h2^{-b}e^{-g_d}\). For squarefree layers with
even or odd numbers of prime factors, use the correction centres
\(4/5\) and \(5/4\) respectively. For nonsquarefree layers use 1.
As in the [powers-of-seven allocation](erdos1052-seven-layer-allocations.md#keeping-the-dyadic-scale-in-the-allocation),
these centres have multiplicative envelope
\([1-\epsilon,1/(1-\epsilon)]\), with
\(\epsilon=1/(15\,4^{51})\), by summing the logarithmic terms
starting at 53. Pure squarefree layers would be too abundant
at their first possible dyadic scale. Pure nonsquarefree layers
are ruled out by the existing
[positive](erdos1052-pure-prime-square.md#positive-layers-must-spend-transfer-at-even-reduced-exponent)
and [negative](erdos1052-pure-prime-square.md#the-split-seed-excludes-all-other-pure-negative-layers-at-k2)
obstructions at dyadic part two. Thus each noninitial layer returns.

## Split layers and exact allocations

At a prime index, the two halves have correction centres
\(1/2,5/2\) and error at most \(2^{-24}\) in the same multiplicative
envelope. The [pure-half obstruction](erdos1052-seven-layer-allocations.md#the-pure-half-obstruction)
forces a return in the first half. The second half, if pure,
would have abundance at least \((5/4)(1-2^{-24})>16/13\).
Therefore every prime index costs at least two units.

The replay checks a broad no-3 abundance gap \([1.066,1.141)\)
and seven smaller gaps specified by the exact centres of candidate
halves. It discards a candidate only if its entire envelope lies
in one of these gaps. It applies the same test to a recombined
prime-index layer using that layer's exact scale and its tighter
whole-layer correction envelope. In particular this can exclude
a split whose individual halves both pass the gap checks.

For each fixed exponent, enumerate multiplicity profiles of \(m\).
With \(r\) distinct primes and \(\tau(m)\) divisors, the minimum return
is \(\tau(m)-1+r\), so only finitely many profiles need checking.
For each profile the replay assigns returns and scales to all
noninitial layers. It keeps the least lower abundance product for
each pair of partial sums. The final sums must be
\(\sum h=e\) and \(\sum b=1+\lfloor\log_2T\rfloor\), using the exact
normalization identity. Every profile in the stated 18 cases
either exceeds the abundance cap or fails to reach those sums.
