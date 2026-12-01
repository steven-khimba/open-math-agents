# Low binary phases at powers of three and five

Let \(a=v_2(n)\) and let \(T\) be the total odd transfer from the
binary group. The [exact replay](erdos1052-low-three-five-binary-phases.py)
checks the finite arithmetic and abundance certificates below.

- The binary closures at \(T=9\) have exactly the exponents
  \(a=3,4,5,7,8\). The transfer \(T=27\) is impossible.
- The transfers \(5^7,5^{10},5^{13},5^{16},5^{19},5^{22},5^{25},5^{28}\)
  are impossible in all binary phases. At \(T=5^4\), the binary
  exponent must be \(22\). At \(T=5\), it must be 2 or 6.
- At any \(T=5^u\) with odd \(a\), every prime divisor of \(a\)
  is at least 199 and is \(1\bmod6\). Such an exponent uses at
  least \(\tau(a)-1+\omega(a)\) copies of 5.

For the listed exponents, the residual odd components must still
satisfy their balance equations.

Run the verifier with `--deep` to include the final three-return
gap at transfer 27.

## The complete binary closure at transfer nine

For odd \(a\), every noninitial cyclotomic layer
[spends return](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer).
The initial factor 3 already spends one copy, so there is at most
one noninitial index and \(a\) is 1 or prime. At a prime index
\(\ell\ge11\), the factor \((2^\ell+1)/3\) has only simple seed
primes. If its forest spends just one copy of 3, its abundance
must be
\[
 \frac{9/8}{1+2^{-\ell}}\in[768/683,9/8).
\]
The normalizing dyadic exponent is unique because the whole
envelope is strictly between one and two. The bounded-return
search excludes this interval in 28 states, without a terminal
or fork cap. The same gap applies whenever such a prime index
occurs in an odd \(a\), even if there are other layers.
Only the indices \(1,3,5,7\) remain at \(T=9\), and the index 1
only spends one copy.

For even \(a=km\) with \(k\) a power of two and \(m\) odd,
\(k=2\) would force simple 5 and abundance at least \(6/5>9/8\).
For \(k\ge4\), the initial factor \(2^k+1\) contains no 3.
Its forest with zero or one copy of 3 has abundance at least
\(32/17\) or \(24/17\), respectively. Thus it spends both copies
and no noninitial prime-power layer can occur, since each would
[spend return](erdos1052-low-transfer-exclusions.md#prime-power-and-squarefree-indices-spend-transfer).
This forces \(a=k\). At \(k\ge32\), its normalized abundance
\((9/8)/(1+2^{-k})\) lies inside the
[two-return gap omitting 3 and 5](erdos1052-three-five-split-layer-prices.md#the-first-prime-index-layer).
Here 5 cannot be a simple vertex, since its own abundance
\(6/5\) would exceed \(9/8\). At \(k=16\) the seed 65537
spends two copies and supplies simple 11, whose successor
spends a third. The remaining even cases \(a=4,8\) and the
three odd cases have the exact simple forests below.

| \(a\) | Direct copies of 3 | Simple binary forest |
| ---: | ---: | --- |
| 3 | 2 | empty |
| 4 | 0 | isolated 17 |
| 5 | 1 | isolated 11 |
| 7 | 1 | \(43\to11\) |
| 8 | 0 | \(257\to43\to11\) |

At \(T=27\) and odd \(a\), the same layer count permits an odd
composite exponent only if it is a prime square. The preceding
one-return obstruction in its first prime-index layer excludes
squares of primes \(\ell\ge11\). At \(a=9\), the seed spends
three copies directly and the path \(19\to5\) spends another.
At \(a=25\), the seed prime 4051 supplies 1013 and its successor
supplies \(13^2\), impossible for a simple prime. At \(a=49\),
the seed prime 4363953127297 likewise supplies \(19^2\).

## The complete exclusion at transfer 27

If \(a=\ell\) is an odd prime at transfer 27, apart from
\(\ell=3\) the noninitial layer returns two copies of 3. Its
abundance is \((27/16)/(1+2^{-\ell})\). The search excludes
\([(27/16)/(1+2^{-53}),27/16)\) with this two-copy budget in
23,304 states, covering all \(\ell\ge53\). Among the smaller
indices, 3, 5 and 7 give transfer nine. The other prime indices
force at least three additional copies of 3, except index 47,
where a square of the simple prime 7 is forced. The replay
checks the following witnesses; arrows indicate forced simple
children, with the three-copy charge counted across all shown
vertices of each row.

| Prime indices | Forced part of the forest |
| --- | --- |
| 11, 13 | Seed 683 or \(2731\to683\), then \(683\to19\to5\) |
| 17, 19 | Seed 43691 or \(174763\to43691\), then \(43691\to11\) and \(43691\to331\to83\) |
| 23 | \(2796203\to5419\to271\to17\) |
| 29, 31 | Seed 3033169 or \(715827883\to3033169\), then \(3033169\to5\) and \(3033169\to43331\to23\) |
| 37 | \(25781083\to920753\) |
| 41, 43 | Seed 8831418697 or \(2932031007403\to8831418697\), then \(8831418697\to252283\to1069\to107\) |
| 47 | Seed 165768537521 supplies \(7^2\) |

At dyadic part 2, the
[split-layer exclusion](erdos1052-three-five-split-layer-prices.md#the-small-prime-indices-at-powers-of-three)
already covers transfer 27. At dyadic part 4 or 8, the initial
layer spends exactly two copies, as in the transfer-nine table.
The remaining copy forces \(m=\ell\) prime by the layer count.
Its abundance is
\[
 \frac{(3/2)(1+2^{-k})}{1+2^{-k\ell}}.
\]
For \(k=4\), a one-return gap omitting simple 17 covers this
value for every \(\ell\ge7\), in 768 states. At \(a=12\), seed
241 supplies \(11^2\). At \(a=20\), the path from seed 61681
through 30841 and 2203 supplies 19 and 29, both of which supply
simple 5. For \(k=8\), the one-return gap omits simple 257, 43
and 11 and covers every \(\ell\ge5\) in 1,458 states. At
\(a=24\), the path \(673\to337\) forces \(13^2\).

At dyadic part 16, the seed 65537 spends two copies of 3
and supplies 11 and 331. The rows 11 and 83 each supply another
copy, with 83 supplied by 331. At dyadic part 32, the seed
641 spends a copy and supplies 107, which spends three more.

For \(k\ge64\), the initial factor contains no 3. A pure
initial forest has abundance at least \(32/17>27/16\).
If it spends exactly two copies, its abundance is near \(9/8\)
and the two-return gap applies, since that forest is below
\(6/5\) and therefore omits simple 5. If it spends only one
copy, there must be a noninitial prime-index layer. Spending
one copy in that layer would make the product of its abundance
and the initial abundance
\((9/4)/(1+2^{-k\ell})>27/16\). The prime-index layer must
instead spend both remaining copies, and its abundance is
\((9/8)(1+2^{-k})/(1+2^{-k\ell})\). It too is below \(6/5\)
and in the two-return gap omitting simple 5.

The last possibility is three copies spent initially. Then
\(m=1\) and the initial abundance \((27/16)/(1+2^{-k})\) lies
in \([(27/16)/(1+2^{-64}),27/16)\). The three-return replay
exhausts that interval in 1,655,729 states.

## Eight complete power-of-five transfer exclusions

Suppose \(T=5^u\) and its dyadic mantissa \(W\le4/3\). The
simple binary forest has abundance strictly below \(W\), so
it cannot contain simple 3. If \(a\) is odd, the seed supplies
3. If the dyadic part \(k\) of \(a\) is at least 4, the Fermat
divisor \(2^k+1\) is \(2\bmod3\) and not divisible by 5.
Every prime in it is simple, since the transfer is supported
on 5. Some such prime is \(2\bmod3\) and supplies simple 3.
Thus \(k=2\) is the only possible phase.

The [split-layer and small-index exclusions](erdos1052-three-five-split-layer-prices.md#the-small-prime-indices-at-powers-of-five)
in that phase now exclude the eight transfers listed above.
At \(u=1,4\), the mantissas also satisfy \(W<4/3\), so their
\(k=2\) exponent lists already cover all phases.

## Odd exponents at powers of five

The odd seed supplies simple 3, which is an isolated root.
It cannot supply it twice, so \(3\nmid a\). If a prime
\(\ell\equiv5\bmod6\) divides \(a\), the factor
\((2^\ell+1)/3\) is \(2\bmod3\) and supported on simple primes.
It therefore contains a prime \(2\bmod3\), supplying simple
3 again. This leaves only primes \(1\bmod6\). For each such
prime \(\ell<199\), the replay gives a simple seed prime of
\(2^\ell+1\) and a path to 3. The primality checks use trial
division and, for larger primes, an exact witness whose order
modulo the candidate equals one less than the candidate.

Since the initial 3 contributes \(4/3\), the combined abundance
of all noninitial layers is strictly less than \(3/2\). If a
first prime-index layer spends one copy of 5, its abundance
would be \((15/8)/(1+2^{-\ell})\ge5/3\). Therefore each such
layer spends at least two copies, raising the standard layer
bound to \(u\ge\tau(a)-1+\omega(a)\). In particular, odd
\(a\) at transfer 25 must be prime, and at transfer 125 it
must be prime or a prime square, with all prime indices at
least 199.
