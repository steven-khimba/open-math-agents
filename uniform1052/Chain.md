# The chain at determinant two

Use [Shapes](Shapes.md). Write the distinct repeated bases in the nonunit component in chain order as q=x₁,…,xₙ=r, n≥2. Each group consists of its repeated power and all its simple descendants through the first repeated payments. The binary row has its own simple group. A separate pair 9,5, when present, receives its one external 3 either from the chain (h=1) or the binary group (h=0). Set h=0 without the pair.

## Suffix inequalities

For a suffix starting at xᵢ multiply its group abundances. Internal factors cancel. Its only input is xᵢ for i<n, or r² for i=n. Its numerator is 2 to its total dyadic cost times every payment to earlier bases and possibly a 3 to the pair. Every noninitial suffix pays at least one earlier base by strong connectivity. Every nonempty group product is less than two. Induction therefore gives

    xᵢ > q for 1<i<n,       r² > q.

The entire chain abundance B is 2^C 3^h / q, with C the total cost. Thus 1<B<2 fixes C uniquely. Since the final group has abundance strictly below B, also r²>2q/B. Put p=min(q,r). This is the least base in the nonunit component, since any internal simple vertex has a decreasing path to a repeated base. [Anchor](Anchor.md) gives p<2^49, so q<2^98 and C≤98.

If r<q the backwards payments are particularly restricted. The last group must pay xₙ₋₁ since that vertex needs a second incoming copy. It can pay no other earlier copy since r²<q². Then xₙ₋₁<r². Repeating the argument for the whole suffix starting at xₙ₋₁, it must pay xₙ₋₂ and cannot pay a second earlier copy. The last group cannot make this payment, so xₙ₋₁ makes it. Continuing proves that each consecutive pair has one backwards payment and there are no other backwards payments. This argument allows self-returns and the optional payment to 3. In particular every net indegree is two.

## Common prefix calculation

Use the [square sieve](Square.md) with one copy of q from the binary group. Expose simple rows outside the pair through 2p−2. They cannot pay a chain base. Write L=2 without the pair or 3/2 with it, A for visible abundance, b for root count and d for unspent pair debt. For a cost bound C≤M use

    H=floor((2b+14+2d+M)/(1−A/L))+1.

Indeed if 2p−2>H and no further simple row is at most H, unseen chain rows contribute at most M/H in log abundance, since each has full power above H. Binary simple rows contribute at most (2b+8+2d+2)/H by the path argument. The binary row contributes at most 1/(q−1)≤2/H because 2^a+1≥q. This contradicts the deficit. As in the square sieve one can therefore enumerate the next row through H and test each prefix as complete with 2p−2≤H.

Let P be the product of visible roots belonging to chain groups times 3 if a chain payment to the pair remains unseen. Then

    t=P 2^j = q times the abundance of unseen chain rows,
    j=C minus the visible chain cost.

In particular j≥2, tA/L<q<t and 1−q/t≤j/(2p) by summing 1/(X+1) over unseen chain powers X≥2p−1. For p=q this gives t−q≤M and [chain.py](chain.py) uses M=50. More generally if q≤Kp, K≤2^15, use M=64 and t−q≤2Kj. [ratio.py](ratio.py) implements the latter without the pair.

## Binary and core tests

The binary forest search in chain.py uses the same argument as the singleton search with one available copy of q. Its initial abundance is B times the optional 4/3. If the strict comparison fails, the whole base must be checked separately. For a specified lower bound u on p, core_screen enumerates the simple rows in chain groups through 2u−2, allowing h copies of 3 to the pair. At any complete prefix with abundance A and residual cost c≥2, the two required repeated rows have powers at least q² and u². Every other unseen row has power at least 2u−1. Hence

    A < B ≤ A (1+1/q²)(1+1/u²)(1+1/(2u−1))^(c−2).

If this test needs refinement for r<q, fixed_end enumerates a prefix through 2q−2 for fixed r, allowing arbitrary payments to r. All other repeated bases are at least q. When c=2, only the q and r powers can be missing. Test the exact product by enumerating r powers until even the q² upper bound fails and checking whether the required q power is integral and a power of q.

## Excluding the separate pair

For p=q use the paired run of chain.py. For r<q, [pair_chain.py](pair_chain.py) first strengthens the residual pair gap to 1/64 using 83 prefix states. Delete chain repeated rows and every simple row leading to them. The retained forest with the pair has abundance below 2(1−1/64). If q≥32768, then r≥182. The deleted rows other than paths to r, together with the binary row, contribute at most 102/32767 in log abundance. Indeed the chain contains at most 98 rows, with all repeated powers >q and every simple path to a nonfinal repeated base starting at ≥2q−1. The binary group has at most one path to q, costing ≤1/(q−1), plus its seed.

At most two simple rows outside the last group can pay r. Inside that group the cost c satisfies 2^c q < 2r² by the suffix inequality, so it has at most c−1 simple rows. The distinct starts 2kr−1 cost together at most the harmonic sum through c+1 divided by r−1. The script checks r from 182 through 999 with c bounded above by the bit length of floor(2r²/32768). For r≥1000 use harmonic sum less than 6. The total is strictly below 1/64, impossible. The [finite check](pair_chain.log) tests q<32768 for r<q by the core and binary tests. The paired searches always ban 3 as a simple vertex and track its debt separately.

## Small binary exponents without the pair

[small_seed.py](small_seed.py) tests a=1 through 19. First follow 2^a+1 and all simple successors ignoring collisions. Any possible external receiver q must occur in this exploration. Repeat stopping at q, requiring exactly one copy for a chain and no other collisions. The resulting binary simple primes cannot occur in the chain. For q=7 this rules out r=3,5. Otherwise start with the bound r²>2q/B. Run core_screen with increasing lower bounds until it excludes all higher bases. For each prime r passed along the way use fixed_end, skipping binary primes. The [log](small_seed.log) also includes the two-copy seed cases for comparison. There only q=3 or 5 occurs. For q=5 the seed uses 3, 7 and 41, so the least available simple group row is at least 19 (11, 13 and 17 would resupply 3 or 7). The bound (26/25)(20/19)^4 < 32/25 excludes it.

## Independent binary implementation

[forest.cpp](forest.cpp) stores each unpaired prefix abundance as 2^c/D with D the product of visible binary roots times the remaining q copies. It enumerates all subsets of roots, including the simple root 3 when present. For each permitted odd product s it tests every power-of-two multiple of s in the successor interval and replaces D by D/s times the new prime. GMP probable-prime filtering only discards witnessed composites. The [comparison](cross.log) with the Python search on all 24 odd primes below 100 agrees on 87,614 states and the maximum horizon. The full search uses a≥20, covered below that by the small seed test.

Reproduce on this machine from this directory with

```sh
clang++ -O3 -std=c++17 -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib forest.cpp -lgmpxx -lgmp -o /tmp/forest1052
python3 cross.py /tmp/forest1052
python3 inputs.py 1 16 > /tmp/bases1
/tmp/forest1052 1 20 < /tmp/bases1
```

## The binary exponent when q>16r

Assume no separate pair, q>16r and q≥524289. Then r≥725. We claim the retained pure forest after removing all chain repeated powers and their simple ancestors contains a payment to 5. Otherwise run [forced_low.py](forced_low.py), the same prefix gap search as above with 5 prohibited as a child and no pair. Its [98 states](forced_low.log) bound the retained abundance below 2(1−1/256). The deleted rows plus seed contribute less than 1/256 in log abundance. Indeed replace 32768 in the previous harmonic estimate by 524289, test 725≤r<2000, and above that use 6/(r−1)+102/524288. This contradiction proves the claim.

Thus 5 is simple with a simple supplier and its successor supplies simple 3. Neither prime can divide the seed 2^a+1, so 4 divides a. That seed is 2 modulo 3. It needs a prime divisor equal to 2 modulo 3. Any such simple divisor would pay 3, already occupied by 5, so it would have to be 5 itself, which was excluded. The only possible repeated seed divisor is q. Therefore q divides the seed directly, q≡2 modulo 3, and the rest of the binary forest is pure.

By the earlier [prime-transfer exponent theorem](../research/erdos1052/erdos1052-one-return-layer-gaps.md#exponent-shapes-for-all-prime-transfers), a=2^s. The order of 2 modulo q is 2a, so 8 divides q−1. Then 2 is a quadratic residue, giving 4a | q−1. Also r<2^39. Indeed if r≥2^39 the same tail bound 6/(r−1)+102/(q−1) is below 1/(4·10^10), contradicting the [pure forest gap](../research/erdos1052/erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests). Thus q<r²<2^78, s≤75. As q>2^19 divides the seed, s≥5.

For the lower cutoff q≥524289 we use the earlier [prime transfer exclusion](../research/erdos1052/erdos1052-prime-transfer-exact.md). Indeed q>16r excludes 3 and 5. The cutoff and exponent theorem are imported results. Their full certificate suites were not rerun here. The restriction on a is conditional on those earlier arguments and the preceding chain reductions. The resulting finite range of Fermat numbers is far too large to construct directly.

Each base in the remaining chain has net indegree two, so [NetTwo](NetTwo.md) forces every odd exponent (meaning the exponent on an odd base) to be a power of two.

## Completion of the chain calculation

**Scope.** This is a computer-assisted paper exclusion of determinant two, conditional on the cited earlier results. It has not been independently reviewed or fully formalised. The paired checks are in [chain_pair.log](chain_pair.log) and [pair_chain.log](pair_chain.log). Without the pair, use K=16. The [binary replay](cpp1.log) checks 11,335 candidate bases at a≥20 in 14,617,794 states with zero exceptions. The small seed check covers a<20. This leaves q>16r, which the preceding argument reduces to the direct seed case with 5≤s≤75.

### Enumerating necessary intervals

Use the common prefix argument with M=78, p=r, no pair. At a complete prefix we have

    max(524289, 16 ceil((seen+2)/2)+1) ≤ q ≤ min(2^78, floor((H+2)/2)²).

Enumerate t=P 2^j with 2≤j≤78 as before. Since r>√q and t<2q, the earlier deficit bound gives t−q≤jt/(2r)<2j√t. Retain the intersection with

    max(floor(tA/2)+1, t−2j(floor(√t)+1)) ≤ q ≤ t−1.

[fermat.py](fermat.py) merges these intervals. Every candidate must be 1 modulo 4·2^s and 2 modulo 3. Equivalently q=1+k·2^(s+2), with k congruent to 2^(s+2) modulo 3. For s=25 through 75 the [direct Python check](fermat.log) tests all 7,146,656 such integers. None has 2^(2^s) congruent to −1 modulo q.

For the shorter indices [refine_fast.py](refine_fast.py) narrows the intervals when t≥2^53. The roots outside the chosen subset belong to the binary group. Denote by V the value tA/2. If further binary simple rows are revealed, multiply V by their abundances. By cancellation

    q = V (1+2^(−a)) times the abundance of the still unseen binary simple rows.

Since the transfer q comes directly from the seed, all these rows are pure. Run the same simple forest expansion up to J=256(floor(√t)+1). If the current upper bound is u, the next row x must exceed V/(u−V), by the strict seed factor. Initially x also exceeds 2 floor(√lo)−2 for any valid lower bound lo on q, since all simple rows through 2r−2 were processed. At a prefix complete through J with b binary roots, the missing log abundance is at most (2b+8)/J. The seed portion of q−V costs at most q/(2^a+1)≤1. Therefore

    floor(V)+1 ≤ q ≤ floor(V)+2+floor((2b+8)t/J).

The [refinement](refine_fast.log) gives 25,863 merged intervals. [seed_window.cpp](seed_window.cpp) checks the two congruences, marks multiples of primes below 5,000 (all candidates exceed 524,288), and checks the remaining seed congruence by integer modular exponentiation. The [main run](seed_window.log) and [supplement](seed_extra.log) cover every s from 14 through 24.

### Indices 5 to 13

[seed_factors.py](seed_factors.py) uses published divisors as hints and verifies primality and the actual modular congruence locally. See the [Fermat number table in Pomerance](https://pages.cs.wisc.edu/~cs812-1/Pomerance.pdf#page=11). For index 8 the code uses 1238926361552897, verified directly, correcting an extra digit in the extracted text. Every seed prime equal to 2 modulo 3 must be q. Two different such primes are impossible. A single one either violates the size bound or fixes q, in which case the binary gap check applies with a≥20. The [output](seed_factors.log) excludes all nine indices. The extra checks at 15,16,18 are redundant.

### Reproduction of the seed checks

Run from this directory. The programs require Python with SymPy, and GMP for C++.

```sh
python3 forced_low.py
python3 seed_factors.py
python3 -c 'from fermat import verify; verify(25)'
python3 refine_fast.py
clang++ -O3 -std=c++17 -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib seed_window.cpp -lgmpxx -lgmp -o /tmp/seed1052
/tmp/seed1052 24 23 22 21 20 19 17 14 < /tmp/fermatfast1052.txt
/tmp/seed1052 15 16 18 < /tmp/fermatfast1052.txt
```

All index ranges must have zero hits. The candidate universe comes from deterministic prefix enumeration. No assumption on completeness of published Fermat factor tables enters the proof.
