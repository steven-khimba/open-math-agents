# Erdős 1052 research checkpoint

These are partial results on the finiteness of unitary perfect numbers.
The [problem remains open](https://lefttosolve.com/p/Erdos1052.erdos_1052).

- The [forest bounds](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests) give a strict gap below 2 for the abundance of pure successor forests. Combined with the [full-ledger sieve](erdos1052-receiving-columns.md#repeated-primes-below-a-power-of-the-logarithm), this bounds the least repeated odd prime by $(\log(3+a))^C$ for an absolute $C$ and large dyadic exponent $a$. The preceding [rough-terminal sieve](erdos1052-rough-terminal-sieve.md) gave $\exp(O(\sqrt{\log a}))$. The sieve also gives a lower bound on the reciprocal mass of repeated bases below this scale. A [scale-dependent estimate](erdos1052-rough-terminal-sieve.md#sifting-at-the-scale-of-each-terminal) forces a fixed upper bound on the least repeated prime in any family of bounded reciprocal mass. In fact, the [even-exponent repeated bases alone](erdos1052-rough-terminal-sieve.md#the-reciprocal-mass-must-come-from-even-exponents) must carry a growing reciprocal sum if the least repeated prime escapes. The same obstruction holds for repeated exponents divisible by [any fixed power of two](erdos1052-rough-terminal-sieve.md#arbitrarily-high-divisibility-of-the-repeated-exponents).
- The [sieve using incoming valuations](erdos1052-exponent-capacity-sieve.md) forces a growing reciprocal sum even among repeated primes whose exponents exceed a growing power of their bases. It also gives uniform abundance tails when such exponents have bounded reciprocal mass.
- The [donor height bound](erdos1052-donor-height.md) adds a logarithmic factor to the required size of suppliers feeding a repeated prime. The [order-weighted valuation bound](erdos1052-two-adic-cut.md#where-the-valuation-from-a-large-exponent-can-go) shows where those repeated powers in turn must send their log valuation.
- The [incoming-height sieve](erdos1052-incoming-height.md) bounds the reciprocal charge of simple rows with nearby suppliers, including chains of any fixed length. If the supplier has few other odd factors, the dyadic budget gives a stronger tail cutoff.
- A [shifted-prime sieve](erdos1052-receiving-columns.md) localises the remaining many-column rows to small receiving primes with valuations exceeding \(X^{1-arepsilon}\), where \(X\) is the row's successor. It uses reciprocal charge directly. The full-ledger sieve forces almost all small-prime reciprocal mass into high-valuation columns in any nonvanishing tail. The [partial-balance model](erdos1052-height-gap-model.md) shows that the named columns and the dyadic budget can agree exactly while abundance approaches 2 and selected charge persists.
- Under bounded reciprocal mass at sufficiently high exponents, the [discounted valuation matrix](erdos1052-exponent-capacity-sieve.md#compactness-of-the-discounted-valuation-matrix) converges in absolute sum along a subsequence and controls the abundance of escaping suppliers to each finite set of receiving primes. The [compact-limit charge bound](erdos1052-compact-repeat-charge.md) forces a fixed simple prime to feed a fixed base of diverging exponent if every repeated prime power escapes.
- The [phase-cycle construction](erdos1052-phase-cycle-model.md) realises mutual supply and exact named-column capacities at arbitrarily high phases. An [infinite completion](erdos1052-height-gap-model.md#an-infinite-system-with-exact-odd-balance-and-abundance-two) has exact odd balance and real abundance two, with infinite dyadic cost.
- The [sole repeated core classification](erdos1052-terminal-prime-bounds.md#classification-for-134-small-sole-repeated-cores) finds only 90 among 134 cases. The [separate classification of the core $5^4$](erdos1052-terminal-prime-bounds.md#complete-classification-for-the-core-54) finds only Wall's number.
- The [two-terminal bounds](erdos1052-terminal-prime-bounds.md#a-second-repeated-odd-prime-at-most-1500) force two repeated odd primes at most 1,500 when the exponent of 2 is at least 10.
- The [seed obstructions for the core $3^{11}$](erdos1052-terminal-prime-bounds.md#inherited-seed-restrictions-without-a-terminal-count-bound) force the exponent of 2 to be at least 1,592 in the class $a\equiv8\pmod{16}$.
- The [small-seed certificate](erdos1052-terminal-prime-bounds.md#all-additional-seed-primes-exceed-109) excludes all additional seed primes at most one billion and raises the exponent bound to 1,928 in that branch.
- The [two remaining stripped cases](erdos1052-terminal-prime-bounds.md#a-sharper-tail-bound-for-the-two-stripped-minima) force the prefixes $(23,31)$ and $(31,37,47)$, respectively.
- The [sole repeated base is at most 2,000](erdos1052-terminal-prime-bounds.md#a-uniform-bound-on-the-sole-repeated-base) whenever the exponent of 2 is at least 14, with no restriction on the repeated exponent.
- For the same dyadic range, [only nine sole repeated bases remain](erdos1052-terminal-prime-bounds.md#nine-possibilities-for-the-sole-repeated-base).
- The [remaining exponent phases](erdos1052-terminal-prime-bounds.md#further-exponent-restrictions-on-the-nine-bases) force divisibility by 1,024 or 2,048 at several bases. The sole-257 branch also requires a dyadic exponent of at least 1,928.
- For [sole base 5 with an odd repeated exponent](erdos1052-terminal-prime-bounds.md#the-low-forest-when-the-repeated-exponent-at-base-5-is-odd), the repeated exponent is at least 103 and the binary exponent at least 566. Only one simple forest survives through 300.
- The [seed reachability and comparison bounds](erdos1052-seed-and-mersenne.md) force specific Mersenne primes between solutions with the same core and binary exponents related by odd divisibility.
- If two solutions with the same repeated core have binary exponents related by an odd multiple and the smaller exponent is at least eight, [the multiplier is prime](erdos1052-seed-and-mersenne.md#the-multiplier-in-a-comparable-pair-is-prime). Retaining only the divisor layers needed for repeated valuation gives another solution with the same core.
- In the [sole-257 branch](erdos1052-r257-binary-transfer.md), the merged support restrictions and exact forest searches force binary transfer at least $257^{40001}$, and $v_2(n)\ge320232$.
- The [compulsory forest cut](erdos1052-r257-binary-transfer.md#excluding-valuation-ten-by-a-compulsory-forest-cut), adapted from PR 112023, excludes the phase \(v_2(v_{257}(n))=10\) in the sole-257 branch.
- Applying the cut to every cyclotomic factor of the repeated seed gives a [divisor bound](erdos1052-r257-binary-transfer.md#a-divisor-bound-for-the-repeated-exponent) of \(u\ge40001\,\tau(m)\) for \(m\) the odd part of \(v_{257}(n)\).
- [Matveev's theorem and the terminal tail](erdos1052-r257-binary-transfer.md#bounding-prime-factors-of-the-binary-index) bound the number of prime factors of \(a/8\) in terms of \(u\), both with and without multiplicity.
- An independent [joint two-layer certificate](erdos1052-r257-binary-transfer.md#a-joint-check-for-two-repeated-seed-layers) excludes the transfers through 15,002 when the exponent of 257 is not a power of two.
- At fixed transfer, [a bound on vertices outside a path in each prime-index layer](erdos1052-r257-binary-transfer.md#prime-index-layers-with-bounded-branching-off-a-path) gives an effective bound on the exponent of 2.
- At bounded layer return, [the two-terminal case](erdos1052-r257-binary-transfer.md#both-terminals-are-bounded-at-fixed-layer-return) has effectively bounded terminal primes. The modular checks force at least eleven return units near two disjoint roots and at least seven near a merge when both arms are long enough.
- With at most two binary terminals, [prime transfers and powers of 3 through \(3^{1000}\)](erdos1052-one-terminal-chain.md#large-exponents-at-fixed-transfer-with-two-binary-terminals) give finite sets for each fixed transfer. The latter proof reduces to disjoint paths at an odd prime exponent and uses an exact search with real abundance bounds.
- The [bounded-terminal certificate](erdos1052-one-terminal-chain.md#an-exact-gap-for-forests-with-forks) includes forks and proves finiteness for every odd transfer from 3 through 10,001 with at most three binary terminals, and through 511 with at most four. The [divisor-layer bound](erdos1052-one-terminal-chain.md#a-uniform-bound-from-the-divisor-layers) works without fixing the transfer and bounds the binary exponent in terms of the repeated core when its odd part has at least five divisors and there are at most two binary terminals.
- For fixed transfer and at most three binary terminals, the [exponent shape theorem](erdos1052-one-terminal-chain.md#the-exponent-shapes-with-three-binary-terminals) reduces any unbounded family to a power of two or a fixed power of two times a growing odd prime.
- With up to three binary terminals and transfer \(3^u\), the [uniform cap](erdos1052-one-terminal-chain.md#a-uniform-abundance-cap-for-powers-of-3) bounds the binary exponent whenever the dyadic mantissa of the transfer exceeds \(3673/2000\). At each fixed power of 3 the [Fermat index obstruction](erdos1052-one-terminal-chain.md#fermat-exponents-with-a-divisible-index) excludes sufficiently large exponents \(a=2^s\) when any of \(4,6,10,11,29\) divides \(s\).
- The [affine recurrence obstruction](erdos1052-one-terminal-chain.md#gap-prefixes-that-cannot-recur) shows that every tail of an infinite unary prime chain has a prefix that never occurs again, even after reducing step sizes modulo the order of 2 at its first prime.
- The [pure-path cover](erdos1052-one-terminal-chain.md#a-covering-bound-for-the-pure-tails) bounds the Hausdorff dimension of the limiting products from three infinite pure paths by \(3\log_2(100/81)<1\). A separate integer certificate gives dimension below 1 for four paths, and for five when at least four use eventual costs 3 modulo 4.
- At fixed transfer with four terminals, the [exponent shape theorem](erdos1052-one-terminal-chain.md#the-exponent-shapes-with-four-binary-terminals) reduces the composite odd indices to a prime square or a growing prime times a fixed prime when the dyadic part is fixed. With a growing dyadic part the odd index is 1 or prime.
- The [Fermat transport extension](erdos1052-one-terminal-chain.md#allowing-wieferich-transfer-primes) allows transfer support on 3, 1093 and 3511. For powers of 3 with four terminals and \(12\mid s\), the [two-fork reduction](erdos1052-one-terminal-chain.md#two-early-forks-at-four-terminals) leaves only two seed components with two terminals each and both forks at bounded depth.
- The [two-sided mantissa search](erdos1052-one-terminal-chain.md#splitting-a-power-of-three-transfer-between-two-growing-layers) proves finiteness for fixed transfers \(3^u\) through \(u=5000\) with at most two binary terminals. With four terminals it closes the two composite fixed-\(k\) branches and the growing-\(k\) prime-index branch through \(u=10001\). Five [uniform intervals](erdos1052-one-terminal-chain.md#uniform-gaps-with-two-terminals) give further two-terminal exclusions with no transfer cutoff.
- The [one-terminal bound](erdos1052-one-terminal-chain.md#an-explicit-one-terminal-bound-uniform-in-the-transfer) gives \(v_2(n)=O(D^2)\) uniformly when all transfer primes are non-Wieferich, and an unconditional explicit recursive bound in terms of \(D\).
- The [five- and six-terminal layer bounds](erdos1052-five-six-terminal-layers.md) give stronger divisor profiles at arbitrary fixed transfer. For powers of 3 they exclude the five-terminal branches with two charged groups through transfer exponent 5,013, and the six-terminal three-layer branches through 10,001 or 15,002 according to whether two or three mantissas exceed 1.
- The [explicit fork bounds](erdos1052-fork-and-layer-bounds.md#a-short-trunk-with-two-terminal-primes) bound the trunk cost by \(O(D^2)\) for non-Wieferich transfer support and give explicit bounds on both terminal primes. The [layer pairing theorem](erdos1052-fork-and-layer-bounds.md#pairing-layers-without-a-terminal-cap) restricts the exponent shapes at every fixed prime transfer and infinitely many fixed powers of 3, with no terminal cap. The [pure-layer replay](erdos1052-fork-and-layer-bounds.md#pure-binary-layers-without-a-terminal-cap) excludes sufficiently large pure prime-index layers without a terminal cap.
- The [fork child constraints](erdos1052-fork-and-layer-bounds.md#lower-bounds-and-congruences-for-the-fork-children) give uniform lower bounds or a CRT restriction, and a [numerator-one trunk](erdos1052-fork-and-layer-bounds.md#removing-a-numerator-one-fork-trunk) can be removed exactly to give two disjoint arms. The [arbitrary-return caps](erdos1052-fork-and-layer-bounds.md#uniform-abundance-caps-with-arbitrary-odd-return) give mantissa exclusions for any transfer divisible by 3 with two or three binary terminals, strengthening when 5 and 7 are repeated as well.
- The [pure-forest prime-transfer certificate](erdos1052-prime-transfer-spectrum.md) gives finiteness on explicit mantissa intervals covering 79.30% of each dyadic range of large prime transfers, without a terminal cap. It also gives an interval test for arbitrary odd transfer products.
- For a [single fork at power-of-three transfer](erdos1052-fork-and-layer-bounds.md#one-simple-seed-root-at-power-of-three-transfer), every sufficiently large seed exponent has numerator one. Outside a uniform \(a=O(D)\) range the trunk peels to two arms at an odd prime exponent with direct factor 3.
- The [varying-transfer exclusion](erdos1052-composite-transfer-spectrum.md) makes the prime mantissa bounds uniform on compact intervals outside a sparse set of Fermat divisors. The [directed density count](erdos1052-composite-transfer-spectrum.md#counting-with-the-distribution-of-the-charge) excludes at least 33.56% of odd transfer values in the dyadic-block limit, without a cap on transfer factors or terminals. The [direct-capture lemma](erdos1052-composite-transfer-spectrum.md#low-mantissa-forces-direct-fermat-factors) excludes transfer 641 outright. For semiprimes with one fixed prime through 61, the [one-return gaps](erdos1052-composite-transfer-spectrum.md#one-small-prime-factor) sharply restrict the exponent shapes.
- The [negative-layer certificate](erdos1052-pure-prime-square.md) forces every noninitial layer to spend transfer at dyadic part one. At dyadic part two, the signed Sophie Germain factors exclude all pure negative non-squarefree layers, leaving only index 3 as a possible pure negative layer. It excludes every pure positive layer at dyadic part at least 4 and every pure negative layer at dyadic parts from 4 through 8192. Without a cutoff on the dyadic part, the [forest polynomial bounds](erdos1052-pure-prime-square.md#a-long-stem-before-the-first-fork) force a long unary stem and exclude every pure negative layer with exactly two terminals. With exactly three terminals they force the dyadic part to be at least $2^{15775}$.
- The [prime-transfer shape theorem](erdos1052-one-return-layer-gaps.md) restricts every binary exponent at prime transfer above 5 to a power of two, an odd prime or twice an odd prime, even as the transfer varies.
- The [semiprime shape theorem](erdos1052-semiprime-shapes.md) gives pointwise exponent restrictions and exact mantle-carry intervals, based on a general exact layer pairing. The same pairing and the negative-layer sieve give a [subquadratic bound on the number of odd divisors of the binary exponent](erdos1052-semiprime-shapes.md#a-subquadratic-divisor-count-for-arbitrary-transfer) in terms of the number of transfer factors, with a linear bound outside an explicit divisibility class. [The least omitted prime](erdos1052-semiprime-shapes.md#the-least-omitted-prime) sharpens the general bound to $O(J\min\{k,\log(2J)\})$ for $J$ transfer factors counted with multiplicity. In the [exceptional 4033 closure](erdos1052-residual-4033.md), the successor graph is strongly connected and the exact replays restrict the least residual prime power to 73, with 11 possible second components.
- The [exact prime-transfer exclusion](erdos1052-prime-transfer-exact.md) rules out 10,689 prime transfers strictly between 5 and 112,919. It bounds the dyadic exponent by 43 before checking complete binary closures and their residual components. The only possible exception in this range is transfer 65,537 at exponent 16.
- The [low-transfer certificate](erdos1052-low-transfer-exclusions.md) combines direct seed capture, pure abundance gaps and exact finite forest checks. It excludes 96,972 individual transfers through one million with \(3\nmid D\) and mantissa below \(4/3\).
- For a [sole repeated Fermat prime](erdos1052-r257-binary-transfer.md#ordinary-children-in-the-squarefree-seed-layers), every nontrivial squarefree divisor layer consumes a separate dyadic budget. In the sole-257 branch a [finiteness criterion](erdos1052-r257-binary-transfer.md#a-finiteness-criterion-from-the-primitive-successors) applies when there are boundedly many prime factors of \(a/8\) and its top layer, and the odd factors of all top-layer successors come from a fixed finite set.
- The [exact layer rounding identity](erdos1052-r257-binary-transfer.md#exact-rounding-across-the-binary-seed-layers) forces at least 177 units of indirect 257-transfer into one cyclotomic layer. An independent [terminal-path bound](erdos1052-r257-binary-transfer.md#exclusion-of-transfer-exponent-889) excludes transfer exponent 889 across all three prefixes.
- The [shifted-root bounds](erdos1052-shifted-root-suppliers.md) limit every individual return valuation and give quadratic exponent bounds when returns are separated into distinct root trees or distinct child subtrees below one branch point.
- The [combined return bound](erdos1052-return-forest-congruence.md) limits what any \(j\le r-1\) simple primes can jointly return to a repeated prime \(r\), including suppliers in different trees.
- The [polynomial bound on self-transfer](erdos1052-self-transfer-polynomial.md) limits how much of a repeated exponent can be returned through a simple forest of bounded branching.
- The [odd successor ratio](erdos1052-two-adic-cut.md) gives a modular cut for residual searches and a global weighted divisibility constraint on immediate supply. At transfer 65,537 it shows that one optional component after 139,021 cannot receive any of the successor of 65,537.
- An [S-unit argument](erdos1052-s-unit-binary-cost.md) bounds the exponent at an origin when its transfer uses a fixed finite set of receiving primes and its own dyadic cost stays bounded.
- The [compressed supplier identities](erdos1052-compressed-suppliers.md) show that even after accounting for simple descendants, each repeated origin transfers less repeated-prime value than its own size.
- The [gap below the next power of two](erdos1052-compressed-suppliers.md#the-gap-below-the-next-power-of-two) bounds the number of strongly connected components in the residual graph for arbitrary odd transfer. A transfer one below a power of two forces the whole residual graph to be strongly connected.
- For a fixed set of repeated bases, [cyclotomic layer bounds](erdos1052-compressed-suppliers.md#bounds-on-the-odd-parts-of-the-source-exponents) control the number of prime factors and divisors of the odd parts of the binary and repeated exponents in terms of valuation transfers.
- For each fixed binary transfer, the [residual enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite) gives finitely many possible repeated cores. A certificate checks small transfers without limiting the repeated-prime count or the exponents in advance.
- The [elementary divisor bound](erdos1052-compressed-suppliers.md#elementary-bounds-in-terms-of-binary-transfer-multiplicity) uses only the prime factors of the binary transfer counted with multiplicity. A [replacement by simple Mersenne primes](erdos1052-compressed-suppliers.md#replacing-groups-by-simple-mersenne-primes) leaves only 90 when that transfer is squarefree and supported on Mersenne primes.
- The [forced-tree finiteness proof](erdos1052-one-terminal-chain.md#finiteness-after-removing-forced-trees) handles any fixed core with at most one residual terminal. Its [finite certificate](erdos1052-two-core-terminal-cap.py) excludes a box with two repeated primes and up to six total terminals.

Run the exact certificates with Python 3.10 or later from this directory.

```sh
python3 erdos1052-large-repeat-pure-forest.py
python3 erdos1052-sole-large-repeat.py
python3 erdos1052-sole-repeat-list.py
python3 erdos1052-sole-core-exponent-phases.py
python3 erdos1052-odd-core-divisors.py
python3 erdos1052-five-odd-forest.py
python3 erdos1052-pure-forest-gap.py
python3 erdos1052-pure-prime-layer-gap.py
python3 erdos1052-prime-transfer-intervals.py
python3 erdos1052-semiprime-three-intervals.py
python3 erdos1052-rough-transfer-intervals.py
python3 erdos1052-transfer-density-convolution.py
python3 erdos1052-pure-prime-square.py
python3 erdos1052-semiprime-shapes.py
python3 erdos1052-residual-4033.py
python3 erdos1052-residual-4033-prefix.py
python3 erdos1052-one-return-layer-gaps.py
python3 erdos1052-prime-transfer-exact.py
python3 erdos1052-low-transfer-exclusions.py
python3 erdos1052-small-sole-core.py
python3 erdos1052-fifth-core.py
python3 erdos1052-two-terminal-cutoff.py
python3 erdos1052-two-small-repeats.py
python3 erdos1052-two-core-terminal-cap.py
python3 erdos1052-two-arm-abundance.py
python3 erdos1052-bounded-terminal-transfer.py
python3 erdos1052-arbitrary-transfer-cap.py
python3 erdos1052-pure-path-cover.py
python3 erdos1052-small-binary-transfer.py
python3 erdos1052-r257-binary-transfer.py
python3 erdos1052-three-v11-terminal-bound.py --limit 1000
python3 erdos1052-three-v11-seed.py
python3 erdos1052-three-v11-small-seed-roots.py
python3 erdos1052-stripped-minimum31.py
python3 erdos1052-stripped-tail.py
```

Run the paired-prefix certificate with a C++20 compiler supporting unsigned 128-bit integers.

```sh
c++ -O3 -std=c++20 erdos1052-prime-two-terminal.cpp -o /tmp/erdos1052-prime-two-terminal
/tmp/erdos1052-prime-two-terminal
```

The Lean files cover supporting arithmetic and uniqueness for a fixed repeated core and dyadic exponent. The complete forest arguments use the proofs in the notes and the exact certificates above.
