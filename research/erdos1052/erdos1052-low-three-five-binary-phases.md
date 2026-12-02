# Low binary phases at powers of three and five

Let \(a=v_2(n)\) and let \(T\) be the total odd transfer from the
binary group. The [exact replay](erdos1052-low-three-five-binary-phases.py)
checks the finite arithmetic and abundance certificates below.

- The binary closures at \(T=9\) have exactly the exponents
  \(a=3,4,5,7,8\). The transfer \(T=27\) is impossible.
- The transfers \(5^7,5^{10},5^{13},5^{16},5^{19},5^{22},5^{25},5^{28}\)
  are impossible in all binary phases. At \(T=5^4\), the binary
  exponent must be \(22\). At \(T=5\), it must be 2 or 6.
- Transfers \(25\) and \(625\) are impossible. Transfer \(125\) gives only Wall's known
  unitary perfect number at \(a=18\). The classification allows arbitrary
  residual cores and binary forests.
- At any \(T=5^u\) with odd \(a\), every prime divisor of \(a\)
  is at least 199 and is \(1\bmod6\). Such an exponent uses at
  least \(\tau(a)-1+\omega(a)\) copies of 5.

For the listed exponents, the residual odd components must still
satisfy their balance equations.

Run the verifier with `--deep` to include the final three-return
gap at transfer 27. The `--complete-five` option checks the Fermat stages
for transfers 25 and 125 using PARI/GP and a C++20 compiler.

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

## Complete classification at transfers 25 and 125

Let \(W=\operatorname{mantissa}(5^u)\) and \(C=3W/4\). The exact bounded-return search, with arbitrary forks and terminals and with simple 3 omitted, excludes these two intervals:

| \(u\) | Centre \(C\) | Excluded interval | States |
| --- | ---: | --- | ---: |
| 2 | \(75/64\) | \([C-2^{-40},C)\) | 1,804 |
| 3 | \(375/256\) | \([C-2^{-50},C)\) | 52,534 |

For odd \(a\), remove the isolated seed component 3. The remaining forest has abundance \(C/(1+2^{-a})\) and spends at most \(u\) copies of 5. The odd-index sieve above gives \(a\ge199\) for \(a>1\), putting it in the gap. At \(a=1\) the seed 3 has no odd successor and there is no transfer.

### The phase \(a=2m\)

At transfer 25, the [split-layer allocation](erdos1052-three-five-split-layer-prices.md#the-small-prime-indices-at-powers-of-five) leaves only \(a=10\).

At transfer 125, any prime index \(\ell\ge73\) dividing \(m\) forces both signed halves of its seed layer to spend transfer, by the [split-layer theorem](erdos1052-three-five-split-layer-prices.md#the-first-prime-index-layer). The initial factor 5 already uses one copy, so each half spends exactly one copy. Put \(x=2^{(\ell-1)/2}\). The undivided half has abundance \((5/4)/(1\pm x^{-1}+(2x^2)^{-1})\), using the unique dyadic scaling that gives abundance between 1 and 2. In particular this half omits simple 3. The verifier excludes \([5/4-2^{-40},5/4+2^{-33})\) for forests omitting 3 and spending at most one copy of 5, in two searches of 547 states each. The minus sign falls in this interval for all \(x\ge2^{36}\). For the plus sign the residue restriction \(\ell\equiv1,3\bmod8\) gives \(\ell\ge83\), since 73 has minus sign in the undivided factor. Then \(x\ge2^{41}\) puts the abundance in the same interval.

The existing small-index exclusions apply at \(W=125/64\) with one change: index 9 survives. The simple closure of \(4^9+1=5\cdot13\cdot37\cdot109\) has the rows \(13,7,37,19,109,11,3\). Together with the direct factor the rows spend three copies of 5. Index 27 cannot divide \(m\), since its seed contains \(279073\), which forces the path \(279073\to139537\to7\) and duplicates the copy of 7 from 13. The small-index sieve thus leaves \(m\in\{1,3,5,9,11\}\). Distinct prime indices among \(3,5,11\) share the compulsory child 7, and the squares of 5 and 11 are already excluded. The complete binary forests at those five indices spend respectively \(1,1,2,3,4\) copies of 5. Only \(m=9\) gives 125.

### Dyadic part at least four

Write \(a=2^s m\), with \(m\) odd and \(s\ge2\). The Fermat divisor \(F_s=2^{2^s}+1\) is \(2\bmod3\) and has no factor 5. Hence it contains a simple seed prime \(p\equiv2\bmod3\), whose successor supplies simple 3. The capacity at 3 makes this parent unique. Removing \(p\) and its child 3 leaves a descendant-closed forest, still with at most \(u\) copies of 5. Its abundance is
\[
 \frac{C}{(1+2^{-a})(1+1/p)}.
\]
For \(a\ge64\) and \(p\ge3\cdot2^{49}\), the deficit from \(C\) is less than \(C(2^{-64}+1/(3\cdot2^{49}))<2^{-50}\). It would lie in the relevant gap for either transfer. Thus \(p<3\cdot2^{49}\) in these stages.

Every prime divisor of \(F_s\) has order \(2^{s+1}\) for 2. It is therefore \(1\bmod8\), and the quadratic character of 2 refines the residue to \(1\bmod2^{s+2}\). The parent bound now leaves \(s\le48\). The [Pratt replay](erdos1052-transfer243-pratt-sieve.gp) certifies a divisor for 37 of the stages \(2\) through \(48\), including all \(s<6\). The successor closure of that divisor, stopped at 5, supplies at least two copies of 3. The [segmented integer sieve](erdos1052-fermat-five-parent-sieve.cpp) checks the remaining ten stages. It examines the progression \(p\equiv1\bmod2^{s+2}\), \(p\equiv2\bmod3\), \(p<3\cdot2^{49}\). It omits composites detected by small factors, rows with \(9\mid p+1\), and rows whose successor has a small factor other than 5 that is \(2\bmod3\), since such a simple child supplies 3 again. No remaining integer has \(2^{2^s}\equiv-1\bmod p\).

### The residual at \(T=25,\ a=10\)

The seed is \(25\cdot41\), with simple group \(41\to\{3,7\}\). The residual has total dyadic cost five, abundance \(32/25\), a repeated 5, and no primes \(3,7,41\). At most three residual rows have abundance at most \((26/25)(12/11)(14/13)<32/25\). With five rows, each cost is one, so the four odd prime powers besides the power of 5 are bounded below in increasing order by \(13,17,29,37\). This again bounds the abundance strictly below \(32/25\). With four rows, precisely one has cost two, and it cannot be the power of 5. If that row is at least 19, the other two cost-one rows besides 5 are at least 13 and 17, and \((26/25)(20/19)(14/13)(18/17)<32/25\). The unique remaining cost-two row is simple 11. Its successor supplies 3, which the binary group already supplies, a contradiction.

### The residual at \(T=125,\ a=18\)

The residual has abundance \(128/125\) and total cost seven. The binary forest has already filled the valuations at \(3,7,11,13,19,37,109\), so all these bases are forbidden in residual rows and their successors. A one-row residual would have the nonintegral value \(125/3\). For widths two through seven, the [ordered residual enumeration](erdos1052-four-row-transfer-range.md#exact-residual-enumeration) with these forbidden bases visits \(1,5,37,123,910,1543\) states respectively. The unique tuple is \((79,157,313,625)\) at width four. Exact multiplication of all prime powers and their successors recovers Wall's \(146361946186458562560000\).

## The residual at \(T=625,\ a=22\)

The binary phase argument already leaves only \(a=22\). The exact closure of \(2^{22}+1=5\cdot397\cdot2113\) has simple rows \(397,199,2113,7,151,19\), and the seed and successors supply four copies of 5. The residual must have abundance \(1024/625\) and total cost ten. Its rows and successors cannot contain those six binary simple primes. One row would have value \(625/399\), which is not an integer. The ordered residual search checks widths two through ten in \(1,2,2,5,9,11,14,11,4\) states, respectively, and finds no tuple. Thus transfer 625 is impossible.

## Complete exclusion at transfer 3125

The [split-layer argument](erdos1052-three-five-split-layer-prices.md#the-allocation-test) rules out \(v_2(a)=1\) at transfer \(5^5\). In every other phase the binary forest supplies simple 3. For odd \(a\) the seed supplies it directly. For \(s=v_2(a)\ge2\), the Fermat divisor \(2^{2^s}+1\) is 2 modulo 3 and is coprime to 5. One of its simple prime factors is 2 modulo 3, and its successor supplies 3.

The residual abundance must be \(4096/3125\), with total dyadic cost twelve and a power of 5 at least \(5^5\). No residual row or successor can use the filled simple valuation at 3. One row would require the nonintegral prime-power value \(3125/971\). For widths two through twelve, the [exact ordered enumeration](erdos1052-four-row-transfer-replay.py) visits 1, 2, 3, 8, 36, 378, 1,362, 10,479, 454, 21 and 10 states and finds no tuple. This completes the exclusion of \(5^5\) without bounding the numbers of binary roots, forks or terminals.
