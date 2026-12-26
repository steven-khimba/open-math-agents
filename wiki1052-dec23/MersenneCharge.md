# Counting exceptional prime powers without an exponent cutoff

Let n be unitary perfect, a=ν₂(n), and X_p=p^e_p the full power
of p in n. Call an odd p with e_p>1 exceptional here if every odd
prime dividing X_p+1 is a Mersenne prime occurring just once in n.
Write M_i=2^i−1. There are distinct indices i_p of Mersenne primes
for these p satisfying

    M_{i_p} ≤ min(p, 2e_p−3),
    Σ_p [i_p (2^(i_p−1)+1) − 1] ≤ a+1.

In particular the number is at most π(1+log₂(a+2)), hence
O(log a / log log a). This uses no geometric conjecture or finite
exponent search. It bounds a count, leaving the sizes of individual
powers uncontrolled as a grows.

## The local inequality

The identity ∏(X_p+1)=2n ensures squarefreeness of the odd output
of each exceptional p. Use [OddExponent](OddExponent.md) and
[UnitExponent](UnitExponent.md). Then l=e_p is prime, l≡3 mod 4,
and b=ν₂(p+1)=ν₂(l+1)≥2. Write

    p+1=2^b ∏_{i in I} M_i,    F=(p^l+1)/(p+1)=∏_{j in J} M_j.

The sets are disjoint. Every j in J is odd since p has order 2l
modulo M_j by coprimality with p+1. Also F≡l≡3 mod 4 by evaluating
the alternating polynomial at −1. Thus |J| and B=Σ_J j are odd.

Put A=b+Σ_I i and z=p/2^A. Since the product of factors 1−2^(−j)
is at least 1−Σ_{odd j≥3} 2^(−j)=5/6,

    (5/6) 2^B ≤ F < p^(l−1) < 2^((l−1)A).

Consequently B≤(l−1)A, and parity saves a further bit. Using
p+1≤2^A gives z^l < F/2^((l−1)A) ≤ 1/2.

If I is empty choose i=b, so M_i=p and 2^i≤l+1≤2(l−1).
Otherwise take i=min I and m=2^i. Clearly M_i≤p. For i=2 we
already have m≤2(l−1). For i≥3 we have

    1−z ≤ Σ_{r in I} 2^(−r) + 2^(−A) ≤ 27/(20m).

Indeed a singleton costs at most 5/(4m). With two or more indices
the sum costs at most 4/(3m) since all are odd, and A≥i+2+5.
Now ln 2 > 56/81 by the first two terms of 2 atanh(1/3).
Thus

    56/81 < −l ln z ≤ l(1−z)/z ≤ 27l/(20m−27),
    m < (1512+2187l)/1120 < 2(l+1).

Since m is divisible by eight and l≡3 mod 4 this gives m≤2(l−1),
as required.

## Summing without overlap

When I is empty the chosen prime is the repeated base itself,
with ν₂(X_p+1)=b=i. Otherwise it is a simple recipient M_i,
with ν₂(M_i+1)=i. Simple recipients cannot be shared by two
bases by the unitary identity. This also separates every chosen
prime from all the J factors across all rows.

Put m=2^i and H=im/2. Bernoulli's inequality yields

    F > (3/4)p^(l−1) ≥ (3/4) 2^H (1−1/m)^(m/2) ≥ (3/8) 2^H.

As F<2^B we have B≥H−1. The J recipients contribute B and
the chosen prime contributes i to Σ_{odd q} ν₂(X_q+1)=a+1.
Summing gives the claim. The local example 3³+1=4·7 attains
both local inequalities with i=2, B=3.

## Consequence for all repeated nonseeds

With the notation of [MersenneLift](MersenneLift.md#a-finite-cost-in-the-unitary-perfect-identity),
let D now count every odd nonseed with e_p>1 and g count the
exceptional ones among them. The same choice of one odd copy
outside the simple Mersenne primes of R for each remaining row gives

    3^(D−g) ≤ 4 Z W,    n > 2^(3a+T_R−c−3) V 3^(D−g).

Thus the loss against charging every row is at most a^o(1).
Mixed outputs still need a lower bound on their total size to
improve this route to finiteness.

[Lean](MersenneCharge.lean) checks only parity, constants and
integer rounding ([log](MersenneCharge.log)). The [integer tests](check_mersenne_charge.py)
exercise the estimates and the five known examples ([log](mersenne_charge.log)).
The written proof has not been independently reviewed.
