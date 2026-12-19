# Excluding the singleton at determinant two

**Paper theorem with an exhaustive arithmetic check.** The nonunit compressed component at determinant two cannot be a singleton, regardless of the exponent or the presence of the closed pair 9,5. Run `python3 uniform1052/binary_square.py`. The two stages below first locate the possible bases and then exclude their binary forests.

Use the [compressed component classification](Shapes.md). Suppose the nonunit component has just one repeated base q, with full power q^e and exactly e−2 self-returns. Allow the separate closed pair 9,5. The simple rows outside that pair belong either to the binary group or to the q group. The binary group sends two copies of q, so 2^a+1 ≥ q². Indeed processing each simple prime x replaces it with the odd part of x+1, strictly decreasing the outstanding odd product.

The following argument is for 2≤e≤E. It does not impose a numerical limit on a or q. The implementation is [square.py](square.py).

## Enumerating prefixes without knowing q

Handle q≤200 separately by including all primes in that range except those in the optional pair. For q>200 expose the simple rows outside the pair through 2q−2 in increasing order. None can pay q. Each new row plus one equals a positive power of two times a subset product of currently unsupplied simple roots, possibly times 3 if the pair still needs its one external copy. Its 5 is already supplied. The search uses necessary primality tests only.

At a prefix write A for its abundance, b for its root count, d for the remaining pair debt (zero or one), and L for 2 without the pair or 3/2 with it. Require A<L. Put

    H = floor((2b+12+2E+2d)/(1−A/L))+1.

If the next simple row is above H and 2q−2>H, then the remaining simple rows contribute log abundance at most (2b+2d+2E+8)/H. Indeed each path of simple parents from a payment to a visible root, 3 or q costs at most 2/H since x−1 at least doubles upwards. There are at most b+d+e such starts. Paths above new Mersenne terminals cost at most 8/H in total by summing 4/2^j over 2^j>H+1. These paths cover the unseen rows even with mergers. The binary and q rows together cost at most 1/(q²−1)+1/q² < 4/H. This contradicts log(L/A) ≥ 1−A/L.

Thus it suffices to branch on next rows through H and at each node test whether the prefix is the complete one through 2q−2. For that test q lies between lo=max(201,ceil((seen+2)/2)) and hi=floor((H+2)/2), where seen is the last exposed prime or initially 2. In particular any actual solution follows a branch until its complete prefix is tested.

## Recovering q from a subset of roots

Choose the visible roots belonging to the q group. Let i be their number and P their product, multiplied by 3 if an as yet unseen payment to the pair comes from that group. Cancellation of all simple rows in the q group gives

    q² (1+1/q^e) A_unseen = P 2^j

for some integer j, possibly negative. Here A_unseen includes only the unseen simple rows of this group. Indeed the e−2 self-returns cancel from q^e, and any visible payment to 3 cancels against the same factor in the visible abundance. This accounts for both possible origins of the pair payment.

The left side is strictly between q² and 2q². Repeating the path bound at 2q−2 gives

    log(P 2^j/q²) ≤ 1/q² + (i+E+5)/(q−1).

The code checks b+E+6 ≤ lo/2 at every nonempty interval. Thus half the last bound is below 1/2. Using exp(x)−1 ≤ 2x on [0,1/2] and i+E+6 ≤ q/2 gives

    0 ≤ floor(sqrt(P 2^j)) − q ≤ i+E+6.

The bit lengths of lo², 2 hi² and P bound j directly. All square roots are integer floors, also for negative j. This yields a finite list of candidate bases without factoring any binary seed.

## Checking candidates

Factor q^e+1 and follow all forced simple successors, stopping at q and the pair. Reject double spends, incorrect self-return totals and abundance at least two. SymPy supplies factors. The program checks their product and recursively certifies each prime p by the complete factorisation of p−1 and a modular order witness for each prime divisor of p−1. For each such divisor r a witness has order containing the full r-part of p−1 modulo every prime divisor of p, forcing each such divisor to be at least p.

For each surviving closure search the binary simple forest in increasing order. Now A includes the fixed closure, the optional pair and the current binary prefix. If the total visible dyadic cost is c, then a≥c−1. Also a≥floor(log₂(q²−1)). Use the larger lower bound m and set T=2/(1+2^(−m)). At each visited state check A<T. The same path estimate forces the next row through

    floor((2b+8+2d+2u)/(1−A/T))+1,

where u is the number of copies of q still available. Search all permitted subsets of roots and charges, excluding already occupied primes. A prefix of abundance ≥2 is impossible. The strict check A<T excludes termination at every visited prefix, even if the seed itself pays some charges.

## Removing the exponent cap from the base screen

For this step E bounds the contribution from paths paying q, independently of e. The product of the q row and its simple group abundances is 2^C 3^h / q² < 2, where h is zero or one and C is the dyadic cost. Thus C<1+2 log₂ q. At most C simple rows in this group pay q. At most two binary simple rows pay q.

First suppose q≥2^49. The search with E=6 verifies H<2^41 at every prefix. Hence 2q−2>H throughout. All paths above payments to q together cost at most

    (3+2 log₂ q)/(q−1) ≤ 101/(2^49−1) < 12/2^41 < 12/H.

The ratio decreases on this range. The prefix argument therefore forces another row through H at every step, impossible in a finite forest. This proves q<2^49 independently of the earlier anchor bound. In particular C<99.

Write the distinct simple rows paying q as x=2kq−1, with distinct positive integers k. Each path above such a row contributes at most 2/(x−1) ≤ 1/(k(q−1)). The sum over all k is bounded by the first 101 harmonic terms divided by q−1, hence less than 6/(q−1) since 1+log 101 < 6. This is at most 12/H when 2q−2>H. At the final prefix it is at most 12/(2q−2). These are exactly the two uses of E in the screen with E=6. The estimate 1/q^e ≤ 1/q² is unchanged.

Consequently [all_self.py](all_self.py) gives necessary base lists for **all** exponents e≥2. The [replay](all_self.log) gives 4,230 candidates through 598,569,370,493 without the pair and 114 through 839 with it. These are upper bounds. The lists may include composites or impossible configurations.

## Square replay

Run `python3 uniform1052/square.py 2`. The [log](square_new.log) covers 3,252 candidate bases without the pair and 89 with it. Only six and two respectively survive the closure and initial abundance tests. All are excluded by the remaining forest check. This rules out a singleton repeated square at determinant two, allowing the separate closed pair.


## Excluding all exponents at once

The q group abundance B=2^C 3^h / q² lies strictly between 1 and 2. Thus once q and h are specified, C is uniquely determined. No factorisation of q^e+1 is needed. Take h=0 without the pair and try both h=0 and h=1 with it. Multiply B by 4/3 for the pair if present and reject a product at least 2.

With the pair start the binary forest check above with this known abundance, cost C+2, two copies of q available and d=1−h. Exclude only q and the pair from simple candidates. Allowing primes already used in the unknown q group enlarges the search, which is safe for exclusion.

Without the pair use [exact_core.py](exact_core.py) to enumerate the entire q group in increasing order of full powers. Keep its current abundance A, remaining dyadic cost c, the last full power seen, the simple roots not yet supplied by a simple row and the number of copies of q already paid. Until A=B the least next power must be at most

    floor(c/(1−A/B))+1.

Indeed at most c rows remain, and each contributes at most the reciprocal of its full power in log abundance. A simple next row has successor a power of two times a subset of visible roots times a power of q. Ignore incoming payments from the q row until the end. The repeated next row can be any power q^e in the interval with e≥2 plus the number of copies already paid. Its dyadic cost is one if e is even, and v₂(q+1) if e is odd. After this choice enforce that subsequent simple payments do not exceed the outstanding self-returns. At equality the entire cost must have been spent by parity and exactly e−2 self-returns are required. No upper bound on e was assumed.

The [enumeration](exact_core.log) gives 2,008,058 states and six matches, all at e=2, with bases 5, 11, 139, 181, 199 and 271. For each match follow the forced successors and exclude those simple rows from the binary search. The [combined replay](singleton.log) checks both cases. The arithmetic uses exact integers and fractions. Probable-prime filtering of candidate rows only rejects witnessed composites. Forced factorisations are certified as described above.

**Correction.** An earlier binary search wrongly treated a simple 3 as unavailable to its parent even without the pair. The corrected generator distinguishes an ordinary root 3 from an external payment to the closed pair. The old 763,547-state count is withdrawn. The resulting additional branches include the partial seed 41,3,7 for q=5 at a=10, excluded because 7 already belongs to the q group. The present proof uses the corrected search and the sorted group enumeration.

Together with [Shapes](Shapes.md), this leaves only the chain at determinant two. See [Chain](Chain.md) for subsequent restrictions.
