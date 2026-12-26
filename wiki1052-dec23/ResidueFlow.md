# A height cost from primes congruent to 3 modulo 4

Use binary logs. Let n be unitary perfect, a=v₂(n), and
suppose a is even. For each odd prime p of n let e_p=v_p(n),
H_p=e_p log p and v_p=ν₂(p^e_p+1). Write S for the primes
dividing 2^a+1, and define

    L = Σ_(p in S, e_p=1) log p,
    T = Σ_(p≡3 mod 4, e_p=1) v_p,
    N = Σ_(p outside S, p≡1 mod 4, e_p=1) log p.

Along any sequence with a→∞, the rational abc inequality
used in [SimpleSize](SimpleSize.md) gives

    log n ≥ (19/3)a − (4/3)L − 2T + (2/3)N − o(a).           (1)

In particular, exactly four simple odd primes require
log n≥(19/3−o(1))a. This strengthens the previous 6a
bound. The proof does not assume a bound on the number
of suppliers or the sizes of their individual payments.
The external abc statement has been checked at statement
level only.

## Balance on the two residue classes

Let U and B consist of the odd prime bases congruent to
1 and 3 modulo 4 respectively. Every seed belongs to U,
since its order for 2 has dyadic part at least four.
Write H_B=Σ_B H_p, and let J be the sum of H_p over
p in U with odd exponent. A base in B cannot divide an
even power plus one. Thus every copy of a prime in B
must be supplied by an odd exponent. All rows in B
combined can send at most

    H_B − Σ_B v_p + Σ_B log(1+1/p^e_p)

in log weight to B, since their binary outputs are
unavailable for those payments. The rows in U can send
at most J+Σ_U log(1+1/p^e_p). The total correction
is less than one by unitary perfection. The demand H_B
therefore gives the unconditional inequality

    J ≥ Σ_B v_p − 1.                                         (2)

Each row in U pays exactly one binary copy, so
Σ_B v_p=a+1−|U| and J≥a−|U|.

## Counting the extra copies

Write m for the number of odd bases. The factorial
bound m!≤n gives m=o(log n) as n grows.

For p in B with e_p≥2, H_p≥3v_p−3, by parity and
p≥2^v_p−1 in the odd case. This gives

    H_B ≥ 3a−2T−O(m+1).

The seed height under abc is at least 2a−L−o(a)
before counting any copies beyond two. For a repeated
seed of odd exponent the extra height is at least H_p/3.
Outside S every odd-exponent repeated row in U has its
entire height available. The simple rows in U account
for L+N of J. Consequently

    H_U ≥ 2a−L + N + (J−L−N)/3 − o(a).

Together with (2) this gives (1) with an error
O(m+1)+o(a). On any subsequence with log n=O(a) we have m=o(a).
On any subsequence with log n/a→∞, the desired bound
is automatic since N≤log n and (19/3)a+(2/3)N≤log n
eventually. This proves (1).

For four simple odd primes [GlobalObstruction](GlobalObstruction.md)
gives 3,5,7,13 and 4|a. Hence L,T,N are bounded, proving
the claimed improvement.

## A sharper statement for four simple primes

Let Z be the total height at odd-exponent seeds, V the
total height at odd-exponent nonseeds in U of exponent
at least three. In the four-simple case (2) yields

    Z+V ≥ a−o(a)

whenever log n=O(a). The same proof gives

    log n ≥ 6a + Z/3 + V − o(a)
          ≥ (19/3)a + (2/3)V − o(a).                          (3)

Thus a sequence approaching the lower bound must have
nearly all its odd-exponent supply to B on seed rows.
Moreover all but o(a) bits of seed height come from
exponents two and three, with the exponent-three seed
height a+o(a). Indeed any odd exponent at least five
costs at least 3H_p/5 above its two copies, instead of
H_p/3. Even exponents above two likewise have excess
at least half their height. These are nonnegative extra
terms in (3).


## Five simple primes

If the fifth prime q is a seed and K=log((2^a+1)/q), then
L=a−K+O(1) and the other simple rows have bounded height.
Thus (1) gives log n≥5a+4K/3−o(a).

Assume in addition the geometric input and the written
[return theorem](ReturnSurface.md). With five simple
odd primes, if the fifth prime q lies outside S then

    log n ≥ (11/2−o(1))a.                                      (4)

We may again suppose log n=O(a). The other four simple
primes are 3,5,7,13 by [FiveSimple](FiveSimple.md), so a
is even and L is bounded. If q belongs to U then T is
bounded and (1) suffices. Otherwise write t=ν₂(q+1).
If t≤5a/12 then (1) suffices again. For larger t the
unique supplier p is an odd repeated row of odd exponent
e≥3, as in SimpleSize. It cannot be a seed, since the
return theorem would give t=o(a).

If p belongs to B, use the proof of [SimpleSize (3)](SimpleSize.md)
with the correction H_p−3v_p retained in H_B. The bound
there is 21a/4−o(a). The extra a/3−o(a) in (1)
comes from U alone, so the resulting lower bound is
(67/12)a−o(a).

If p belongs to U it is a nonseed. Count its full height H_p
in addition to the seed height 2a−o(a), and use
H_B≥3a−2t−o(a). For e=3, either q divides p+1 or
q divides p²−p+1, so H_p≥3t/2−O(1). For e≥5,
the abc argument of SimpleSize gives H_p≥5t/3−o(a).
In both cases the result is at least 6a−t/2−o(a),
which proves (4).

The geometric input is needed here only for a seed supplier
of a nonseed q. The bound (4) for a nonseed supplier follows
from rational abc alone.
