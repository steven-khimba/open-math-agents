# A monotone count of odd valuations in the binary row

Let F_x(u) count odd primes r≡2 modulo 3 occurring to **odd** valuation in x^u+1, for odd u and integer x≥2. Write M(u) for the number of prime factors of u congruent to 2 modulo 3, with multiplicity. Then

    F_2(u) = M(u) + 2 ∑_{d|u} c(d),       c(d) nonnegative integers.       (1)

In particular F_2(u)≥F_2(v)+M(u/v) whenever v|u. This counts distinct primes even when a prime present at v has disappeared from the count at u. The nonnegative divisor expansion also lets contributions from incomparable indices be added without counting their common divisors twice.

## Implication for #1052

Let n be unitary perfect, a=v₂(n) odd, Y=2^a+1, and call an odd prime split if it divides two different rows p^v_p(n)+1. Then

    v₃(n) − 1 − v₃(a) + #{split r|Y with r≡2 mod 3}
        ≥ F_2(a) ≥ M(a) + 2 #{p|a prime in the direct table}.             (2)

Indeed each counted unsplit prime r has its full odd exponent supplied by 2. Hence its successor supplies 3. Other counted primes are split. The binary row already supplies 1+v₃(a) copies of 3. Every counted split seed needs at least one further copy beyond Y, so n/(2^a Y) ≥ 3^F_2(a). For each prime p in the [direct table](parity_primes.txt), p≡1 modulo 3 and F_2(p)≥1 by the displayed witness in that row. Thus c(p)≥1 by (1) and F_2(1)=0. The contribution at p is at least two even though only one witness was needed.

This strengthens the m−k+1 estimate in [Ascent](Ascent.md) to m, with additional terms at other indices. It allows arbitrary splitting. If only 3 is split then v₃(n)≥1+v₃(a)+F_2(a). If only 5 is split, F_2(a)=0 since 5 cannot divide Y. In this last case F_2(d)=0 for **every** divisor d of a.

## Proof of (1)

Write C_d=Φ_(2d)(2)=Φ_d(−2) for d>1 odd, with C_1=3. For each odd prime r≡2 modulo 3 occurring anywhere in these products, write h=ord_r(2)/2. Then h is odd, h>1 and r>h. The prime occurs in C_h with its initial valuation, and subsequently only in C_(hr^i) for i≥1, each time once. Indeed its valuation in 2^u+1 is zero unless h|u, and otherwise is its initial valuation plus v_r(u/h) by lifting. This lists the contributions uniquely since 2^u+1=∏_{d|u} C_d.

Let b_d count primes of this residue class starting at d with odd valuation. Let t_d count later occurrences at d. Then t_d≤1 since a returning r must be the largest prime divisor of d. It is zero at every prime power because h>1 and h|r−1.

For d>1, C_d≡Φ_d(1) modulo 3. The latter integer is p for d a power of p and 1 otherwise, by evaluating (X^d−1)/(X−1) at 1 and inducting over divisors. For d=3^i, write z=2^(3^(i−1))≡−1 modulo 3. Then C_d=z²−z+1 is 3 modulo 9, so its quotient by 3 is 1 modulo 3. All C_d are odd. Thus with R_d=1 for powers of primes 2 modulo 3 and zero otherwise,

    b_d+t_d ≡ R_d modulo 2,      t_d R_d=0,      b_d≥R_d+t_d.

Assign to d the signed change Δ_d in the number of odd valuations. Each starting prime contributes its initial parity. Each returning prime contributes +1 if its preceding valuation was even and −1 otherwise. For any u, summing over divisors of u telescopes separately at each prime, since the occurrences are nested by divisibility. Consequently

    F_2(u)=∑_{d|u} Δ_d,    Δ_d≥b_d−t_d≥R_d,    Δ_d≡R_d modulo 2.

This gives (1) with c(d)=(Δ_d−R_d)/2, including c(1)=0. For example at d=55 the extra copy of 11 cancels its original odd valuation from d=5. The layer 55 necessarily supplies a new prime to replace it.

## Other suppliers

For x≡0 or 1 modulo 3, all Δ_d for d>1 are even and nonnegative. Indeed Φ_d(−x) is 1 modulo 3 by its constant term or by Φ_d(−1)=1 for odd d>1. It is odd even for odd x since Φ_d(1) is odd. A return may now occur at a prime power, but R_d is always zero. The initial term F_x(1) is kept separately. Thus F_x(u)≥F_x(v) for v|u. This covers the even binary exponent a=K u with K the exact power of 2 and x=2^K, and every odd row with full power 1 modulo 3.

For x≡2 modulo 3, the same argument as for 2 works except when r≡2 modulo 3 divides x+1 and d=r^i. Here h=1 allows t_d=R_d=1, and Δ_d can be −1. For example F_44(1)=1 but F_44(5)=0, since 44^5+1=3²·5²·421·1741. The exception matters for generalisation.

## Finite exclusions when only 5 is split

The 893 direct witnesses all exclude their indices as divisors of a. A further four primes p are excluded by the following test. Let q divide 2^p+1 exactly once. If q does not divide a then its exponent stays one in Y, hence also in n by unique supply. But q+1 supplies an odd prime s>5 to exponent one with s≡2 modulo 3. This forces s to pay 3, already supplied by 2. If q divides a instead, the last column witnesses F_2(pq)>0, impossible by (1).

|p|q|s|prime of valuation one in 2^(pq)+1|
|---|---|---|---|
|19|174763|43691|15652822859|
|109|2077756847362348863128179|17|1005098252856757363747351565819|
|139|4506937|17|28817355179|
|157|2350291|83939|37604657|

These are exclusions of divisors, irrespective of how large the other prime factors are. The lists are not exhaustive. No upper bound on a follows.

## Checks

[Integer checker](check_layer_parity.py) recomputes 840 divisor increments by Möbius inversion and verifies all 897 exclusions by modular powering and trial division or recursive primality certificates ([results](layer_parity.log)). [Lean](LayerParity.lean) checks local parity, loss and summation inequalities only ([axioms](LayerParity.log)). The cyclotomic argument is a written proof.
