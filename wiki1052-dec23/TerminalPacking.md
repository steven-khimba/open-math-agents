# Counting split primes at the ends of paths

Use the notation and hypotheses of [OrderMatching](OrderMatching.md). All logs are binary. A split prime is an odd prime with at least two distinct suppliers in the identity ∏(X_q+1)=2n, including the row at 2. Define the cost of a group Q by

    D(Q) = ∑_{q∈Q} log H_q       if r≡3 modulo 4,
           log W                 otherwise.

For fixed r and α>0, suppose ord_d(r)≥d^α. If at most k odd primes split, for fixed k≥1, then as d grows

    D(Q) ≫_{r,α,k} (log d / log log d)^(1+1/(k+1)).                (1)

The split primes may vary with n. In particular with r=3, boundedly many split primes force the product outside 2 and 3 to exceed every fixed power of d in these groups. This conclusion needs no bound on lifts.

## Counting paths

Take m different seeds paying r, with distinct B_q=2^(t_q−1)H_q and t_q≤2. Assume m≥2, so r is split. Associate a tagged integer to each seed.

* If H_q has only split prime factors, use B_q, including H_q=1.
* Otherwise choose an unsplit odd child s dividing H_q. Its entire power X_s divides H_q by unique supply. Continue through unsplit odd children until a vertex v has none. Use X_v+1.

Every step from an odd parent w to an unsplit child z has X_z≤(X_w+1)/2<X_w. Thus the paths terminate. An internal vertex cannot be another seed, since it already receives from its odd parent and a seed receives from 2. Two paths cannot meet at an unsplit vertex, by tracing unique suppliers backwards. Thus the second integers are distinct by unique factorisation, and the first are distinct by hypothesis. Tags separate the two types.

Both integers are ≤2H_q and supported on 2 and split primes. In particular for T≥0 the number of rows with log H_q≤T is at most

    2 (⌊T⌋+2)^(k+1),                                               (2)

by counting exponent vectors. Take T=c_k m^(1/(k+1)) with c_k sufficiently small. For m large at least half the rows then cost more than T each. This proves ∑ log H_q ≫_k m^(1+1/(k+1)).

For (1) we may assume D(Q)≤(log d)^4, since otherwise we are done. The larger-product version of OrderMatching with β=α/2 supplies m≫_α log d/log log d such seeds.

## Combining many groups

Let K be the exact power of 2 in a. Fix an odd prime p≠r, and suppose p^J divides a with J tending to infinity. Put L=log(Kp^J). Uniformly in K and the remaining odd factors of a,

    ∑_{ceil(J/2)≤j≤J} D(Q_{Kp^j}) ≫_{r,p,k} (J L / log L)^(1+1/(k+1)).    (3)

Indeed write d_j=Kp^j, d₀′=Kp^ceil(J/2). Lifting the order gives ord_{d₀′}(r) ≫_{r,p} d₀′. For the odd part lift from ord_p(r) using the valuation of r^ord_p(r)−1. For K≥4 lift from r² using the valuation of r²−1. The two orders have gcd at most the 2-part of p−1, so their lcm has the stated size. In particular this common order exceeds every d_j^(1/3) for large J.

If any cost exceeds (log d_j)^4 the result follows from J=O(L) and k≥1. Otherwise apply OrderMatching with α=1/3 and β=1/6 in every group. The selected seeds are distinct by exact order. All satisfy B_q r^h_q≡1 modulo d₀′, with h_q below the common order. Thus equal B_q would give equal h_q and equal X_q even across groups. Apply (2) once to the union of ≫J L/log L seeds.

For odd a, fixed p≥5 and 3 the only split prime, (3) gives ≫_p J³/(log J)^(3/2) bits outside 2 and 3. Every factor counted there is a whole unsplit prime power at a nonseed, so the product divides n/(2^a(2^a+1)). This still allows a to grow without bound.

## When the number of split primes varies

Under the small-product hypotheses D(Q)≤C log d of OrderMatching, keep its κ, λ, β and L=log d. There are at least (log L)^λ disjoint paths from different selected seeds to different **split** primes other than r of size ≤2L^κ, for large d. Here the paths stop on first reaching a split prime, and only the portions through unsplit children are required to decrease in size.

Indeed keep the ≫L/log L rows with H_q≤L^κ. Match them to split primes other than r dividing their tagged integer. If a maximal matching has fewer than (log L)^λ edges, unmatched integers are supported on the matched primes together with 2 and r. The Rankin estimate in OrderMatching with bound 2L^κ and two extra primes gives o(L/log L) integers, each with at most two tags. This contradicts the row count. The matched primes are smaller than every starting seed and cannot be internal vertices. Each divides the initial payment or the terminal payment as required.

## Verification

[Lean](TerminalPacking.lean) checks only the abstract injection count and cost summation ([axioms](TerminalPacking.log)). [Integer checks](check_terminal_packing.py) examine five known examples and a local branching forest ([log](terminal_packing.log)). Only the largest known example exercises a nonempty selected path. The forest tests both tags and all four path choices, without assuming it comes from a solution. The arithmetic and asymptotic arguments are written proofs.
