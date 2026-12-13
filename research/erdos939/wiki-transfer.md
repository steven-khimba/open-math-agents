# Lemmas transferred to Erdős 939

The [Left to Solve frontier](https://wiki.lefttosolve.com/api/frontier/Erdos939.erdos_939) records one remaining [weighted quartic statement](https://wiki.lefttosolve.com/d/955811). The search in wiki_scan.py retained 921 unique entries marked proved in wiki_hits.json. The index snapshot refers to open-math-agents at 4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda. Results are limited to the first 50 hits per query, so this is not exhaustive. The statements below are adaptations on paper, not imports checked by Lean.

## From #1052 and A217835 to large prime powers

Three useful ideas via LTS Wiki are [CoreOrders.many_primitive_factors for #1052](https://wiki.lefttosolve.com/d/72619), [BinaryPackets.wieferich_of_square for #1052](https://wiki.lefttosolve.com/d/883756) and [the binary Zsigmondy theorem for A217835](https://wiki.lefttosolve.com/d/618953). The first has a base restriction z≥3. For base 2 we use the third result instead. The second has a square in its hypothesis, so we give the higher-exponent proof below. See also [the #1052 valuation transfer](https://wiki.lefttosolve.com/d/877493) and [the adaptation of Chan's #364 argument](chan-transfer.md).

Let x>y≥1 be coprime. Suppose xᵐ−yᵐ is 4-full. For each divisor d of m with d≥7 and d≥√m there is a distinct prime q with

    ord_q(x/y)=d,     q⁴ | x^(q−1)−y^(q−1).

Indeed [Bang–Zsigmondy](https://mathworld.wolfram.com/ZsigmondyTheorem.html) supplies the order. Since q≥d+1 and d divides q−1, q divides neither d nor m/d. Hence q does not divide m. Both the m-th and (q−1)-th power differences have exactly the valuation of xᵈ−yᵈ by lifting the exponent. The former has valuation at least four. Distinct orders require distinct primes.

For a 4-full sum xᵐ+yᵐ take d dividing m with odd quotient, 2d≥7 and 2d≥m/d. Use the same theorem at order 2d. Then q divides xᵈ+yᵈ and q>m/d, so the same argument applies. In particular if m=2ᵏt with t odd, every divisor u≥√t of t gives such a d=2ᵏu provided 2d≥7.

For the special exponents of [the Chan transfer](chan-transfer.md), each selected odd valuation is at least five. Since the selected prime exceeds 3 and the exponent has no other prime factors, the same lifting gives q⁵ in place of q⁴ for those primes, with x,y the bases after absorbing any additional exponent factor.

## Forcing factors of the exponent

Consider the #939 cases 1+(2ᵐ−1)=2ᵐ and 1+2ᵐ=2ᵐ+1. In each case m≥4. Suppose M divides m and 2ᴹ≡1 modulo an odd prime q in the difference case. For the sum require m/M odd and 2ᴹ≡−1 modulo q. Then q divides the required 4-full neighbour. In either case

    v_q(2ᵐ ± 1) = v_q(2^(q−1)−1) + v_q(m).

To see this use the order of 2 modulo q and lift to exponent m for the difference and 2m for the sum. In the latter case the opposite factor is a unit. Thus a prime with v_q(2^(q−1)−1)=1 forces q³ into m. Starting with M=2 for even m in the difference case, or M=2ᵏ with k=v₂(m) in the sum case, multiply M by each newly forced q³. For the sum this preserves the odd quotient. No unproved hypothesis on Wieferich primes enters.

Run python3 binary_test.py and gp -fq binary_test.gp. The first uses modular exponentiation and a sieve, the second computes multiplicative orders independently. Both examine ascending odd primes up to one million, assert that each added prime is simple at exponent q−1, and give the following bounds. The two logs also agree on residues of each final M modulo 1000000007 and 1000000009.

| Required 4-full number | Condition | Distinct odd primes forced into m | Bound on m |
|---|---|---:|---:|
| 2ᵐ−1 | m even | 332 | > 10^5076 |
| 2ᵐ+1 | k=0 | 11 | > 10^133 |
| 2ᵐ+1 | k=1 | 43 | > 10^618 |
| 2ᵐ+1 | k=2 | 4 | > 10^51 |
| 2ᵐ+1 | k=3 | 1 | > 10^8 |
| 2ᵐ+1 | k=4 | 1 | > 10^15 |
| 2ᵐ+1 | k=5 | 1 | > 10^9 |
| 2ᵐ+1 | k=6 | 1 | > 10^18 |

For the first row m therefore has at least 2·4^332 divisors. Pairing d with m/d gives at least 4^332 divisors d≥√m, all greater than 7. Thus **at least 4^332 distinct primes q would have to satisfy q⁴ | 2^(q−1)−1**, each exceeding √m. This is a necessary consequence, not a contradiction. For the second row there are at least 4^11/2 such primes by the odd-quotient argument. The table gives no bound for odd m in the difference case or k≥7 in the sum case. General #939 triples need not contain 1 or a power of 2.
