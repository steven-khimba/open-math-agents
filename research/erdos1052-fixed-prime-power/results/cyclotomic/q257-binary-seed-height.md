# The binary seed containing 257

Let the repeated prime be \(q=257\) and \(a=8m\), with \(m\) positive odd. Set \(\nu=v_{257}(2^a+1)=1+v_{257}(m)\) by LTE. Let \(w\) count the copies of \(q\) supplied by ordinary binary shifts, and put \(u=w+\nu\).

- If \(\nu\) is even, there is no witness through \(u=2^{229}\) by the [periodic charge sieve](uniform-high-height-charge-cut.md#exponential-charge-exclusion).
- If \(\nu\) is odd, ordinary \(5\) is the internal supplier of \(3\), and \(2^{10}\mid e\). The [exact two-packet cutoff](q257-two-packet-cut.md) now excludes all 180 effective charges, including the last lane \(u=44\).
- In the odd-\(\nu\) case, 47 odd primes through 487 are excluded as divisors of \(m\) by inherited seed paths.
- The exponent \(a=8\) is directly excluded.

## Effective charge and the even seed valuation

The ordinary binary seed is \(C=(2^a+1)/q^\nu\). Binary cancellation gives its gain as a dyadic multiple of \(q^u/(1+2^{-a})\). The ordinary core charge is \(e-u\) because the \(q\)-copies in the binary seed already consume \(\nu\) of the budget. The [core and binary normalization](high-height-gain-allocation.md#exact-binary-and-core-gain) is unchanged with \(u\) in place of its \(w\). The doubled binary normalization would make core gain below one and is impossible, even when the binary ordinary packet is empty. The binary packet has at most \(w\le u-1\) positively charged vertices; the core has dyadic span at most \(D=\lfloor\log_2(q^u)\rfloor\).

If \(\nu\) is even, then \(C\equiv2\bmod3\). An ordinary binary terminal supplies \(3\), so the periodic charge sieve applies. The original deletion and allocation proof through \(u=180\) also works independently. Its only near-one effective charges for \(q=257\) were \(u=1,178\). A positive even \(\nu\) requires \(u\ge2\). At \(u=178\), the binary gain is below \(q^u/2^D<4/3\), although the ordinary binary packet contains \(3\).

## Odd seed valuation, the internal supplier, and the core exponent

For odd \(e\), \(q^e+1\) inherits \(258=2\cdot3\cdot43\). The shift from \(43\) demands \(11\), whose shift demands \(3\) again. Hence \(e\) is even. When \(\nu\) is odd, both ordinary seed products are \(1\bmod3\). Each could have at most one \(2\bmod3\) factor by the unique ordinary supply of \(3\). It follows that neither has any such prime factor, and neither has \(3\) as a factor.

The [internal-supplier bound](internal-three-supplier.md) now forces ordinary \(5\) to supply \(3\) inside one of the packets. It bounds the entire path from the supplier of 3 upward, including any charged vertices on that path, and uses the positive-residue charge caps only on the rest of the forest. In particular for supplier \(11\), the gain of that path excluding \(3\) is at most \(28/25\), which is already too small after multiplication by the pooled cap. The [first replay](check_q257_binary_seed_height.py) checks this strict bound for \(q=257\).

If \(e\equiv2\bmod4\), then \(257\equiv2\bmod5\) implies \(5\mid257^e+1\). This contradicts the conclusion that the negative label \(5\) cannot be a seed root. Hence \(4\mid e\). The [separate core-height replay](check_internal_three_core_heights.py) excludes heights \(1\) through \(9\) in this branch and yields \(1024\mid e\), as well as excluding several higher individual heights.

## Allocating off-path starts and the whole path from 5

Delete the entire upward path from \(5\) through its terminal. The ordinary vertices outside this path and \(3\) in each packet form a downward-closed positive-residue forest. No off-path descendant of any off-path vertex can be \(3\) or \(5\): that vertex would then belong to the unique upward path. Every off-path charged start thus satisfies the positive-residue forced-closure test. Gains are estimated separately on the marked whole path and on the rest, so a charged vertex on the marked path is counted even when it fails the off-path eligibility test.

The basic [odd-valuation replay](check_q257_binary_seed_height.py) allows \(5\) on either side and uses the original progression pool. It excludes 99 effective charges. For the [refined replay](check_q257_odd_seed_allocation.py) the controlled labels are neutral Mersenne leaves \(7,31,127\) and the first four exact off-path charged starts \(4111,16447,105883,263167\). A controlled label forces its descendants into the same packet. The union of the forced subtrees contributes the exact individual gain floor and pays its actual core span or binary charge. Uncontrolled eligible off-path starts are enumerated through \(10^6\). Their six-level refined caps are pooled with upper bounds on the later progression, after sieving by small prime divisors. Choosing the largest caps permitted by the remaining budgets only enlarges the bounds, including when both packets use the same tail bound. Each scaled product in this pool is rounded upward, so the arithmetic tests only reject when the upper bounds truly fail.

An ownership choice also bounds any side child joining the marked path. Its off-path subtree contains a neutral leaf or a charged vertex. The minimum possible label of either is bounded below using the selected Mersenne owners, the selected exact charge starts, and the next possible uncontrolled starts. If \(M\) is this lower bound, a joining neutral fork has multiplier at least \(2M\), or at least \(4M\) when the path vertex is \(5\), since that step needs an even dyadic shift. A charged step has multiplier at least \(2q\). Below these bounds and the chosen cutoff 256, refine the possible pure unary multipliers, rejecting candidates with a certified small divisor. Use the generic doubling-tail cap for the remainder. The actual entire marked path lies in the resulting interval union. Including its cap and its lower gain endpoints in the allocation yields the 123 exclusions and the unique owner in each of the 57 surviving lanes. See the [refined output](q257-odd-seed-allocation.out).

## Inherited prohibitions on the odd part \(m\)

If an odd prime \(\ell\) divides \(m\), then \(2^{8\ell}+1\mid2^{8m}+1\). An ordinary prime factor of the smaller number is consequently a binary terminal. Each certificate uses such a prime and gives one of three contradictions: a forced negative-residue label other than \(5\), a squared ordinary factor in a shift, or two distinct suppliers of the same ordinary prime. For example, \(\ell=3\) forces \(97\), whose shift is \(2\cdot7^2\); \(\ell=5\) forces \(4278255361\to2139127681\to101\), ending at a forbidden negative label. The [exact replay](check_q257_odd_seed_multiplier_paths.py) checks primality by trial division and modular seed inheritance for all 47 cases. The full list appears in its [output](q257-odd-seed-multiplier-paths.out).

## The exponent \(a=8\)

If \(a=8\), the seed \(257\) itself supplies its single repeated copy and the ordinary binary packet is empty. The core has dyadic span \(8\). The [replay](check_q257_binary_seed_height.py) checks all 31 legal prefixes below 128 of dyadic span at most 8. Above a prefix of span \(b\), at most \(8-b\) primes remain, each at least 128. Multiplying by the gain cap \((129/128)^{8-b}\) gives maximum total gain \(129/65\). This is strictly below the required core gain \(512/[257(1+257^{-e})]\), using even \(e\ge2\).
