# A height cost at every polynomial scale

Let n be unitary perfect, a=ν₂(n)≥1, Y=2^a+1, and take binary
logs. For each fixed c≥1 write

    P_c = Σ_(q prime dividing Y, q≤a^c) log q,

where e_q is the exponent in n. Let R=log rad Y, L the log sum
of simple seeds (prime factors of Y with e_q=1), and T the sum
of ν₂(p+1) over simple nonseed primes p≡3 mod 4 in n. Unconditionally,

    log n ≥ 13a/3 + 2R − 4L/3 − 2T + P_c/(3c) − o(a).             (1)

For exactly four simple odd primes, [GlobalObstruction](GlobalObstruction.md)
gives 4|a and bounded L,T once a≥7. Under the rational abc input
of [SimpleSize](SimpleSize.md) we have R=a+o(a). In particular

    log n ≥ 19a/3 + P_c/(3c) − o(a).                              (2)

Thus near 19a/3 every fixed polynomial range contains only o(a)
bits of seed primes. This replaces the fixed positive fractions
in [SmallSeedSquares](SmallSeedSquares.md) in this limiting regime.
The earlier estimates can still give better constants away from it.
No geometric conjecture is used.

## The available excess

We may assume log n=O(a) since the right side is bounded above
by O(a). The number m of odd rows is o(a) by m!≤n. Let B be the
nonseed prime bases congruent to 3 modulo four, and U all
remaining odd bases, including every seed. This allows odd a.
A seed cannot be 7 modulo 8, since 2 would have odd order there.
Write H_p=e_p log p and v_p=ν₂(p^e_p+1). Thus v_p≤2 throughout U
by parity and the odd-power factorisation. Let J be the height sum
over odd-exponent U rows. Put

    E = Σ_(U outside the seeds) H_p,
    F = Σ_(seeds with e_p≥4) (e_p−2−1_(e_p odd) e_p/3) log p,
    C = Σ_(p in B) max(0,H_p−b_p v_p),

where b_p=1 for simple rows and 3 otherwise. Each negative part
in the last comparison is O(1). Since Σ_B v_p=a+1−O(m),

    H_B = 3a−2T+C+o(a),
    H_U ≥ 2R−4L/3+J/3+F+2E/3.

These follow by counting copies, including the contribution L to J.
No prime of B divides the binary output or an even power plus
one. As in [ResidueFlow](ResidueFlow.md), the combined B rows and
odd-exponent U rows must meet all the B demand. Their odd outputs
to U therefore have total log size at most J−a+o(a), with J≥a−o(a).
It suffices to prove

    P_c ≤ 3c C + (3/2)(J−a) + E + (15/4)F + o(a).                       (3)

Indeed 3c times the available excess C+(J−a)/3+F+2E/3 covers
this expression for c≥3/2. For 1≤c<3/2 the left side is o(a)
by the elementary count of irregular seeds in SmallSeedSquares
(take η<1/4), so (1) follows directly.

## Counting the B rows with efficient binary output

Write y_p=log p/log a. For each fixed K≥1 we have

    Σ_(p in B) min(1,K/y_p) H_p ≤ K C + o(a).                     (4)

Even exponents have v_p=1 and cost O(m) in total errors.
For odd exponents write p+1=2^v_p d_p. Fix 0<ε<1/2.
If d_p≥a^(1−ε), then log p−v_p≥(1−ε)log a−1. Since
e_p≥b_p, the summand in C is at least e_p((1−ε)log a−1).
Thus the desired comparison on these rows has coefficient
K/(1−ε−1/log a).

There are O(a^(1−ε/2)) remaining odd-exponent B rows. For
v_p≤a^(ε/2) count pairs (v_p,d_p), and above this cutoff use
Σ v_p=a+1. On these rows write H_p≤C_p+b_p v_p with C_p
the individual summand. After weighting, the second term is
O_K(log a) per row since v_p≤log p+1. This proves (4)
by letting ε decrease to zero, using C=O(a).

## The square rows

Give an odd prime r weight w_r=min(1,2c/y_r). Weight each
payment of one copy of r by w_r log r. The only possible
targets of a square seed q are U rows and 2. Every odd target
r satisfies r≤(q²+1)/2<q². Thus the weighted odd output is
at least

    2 log q min(1,c/y_q) − 1.

A seed of exponent e can receive at most e−1 copies from these
rows, since the binary row supplies one already. Subtract the
capacity w_q log q for every square seed from both sides of
the summed comparison. The net contribution on the left,
up to the one-bit errors, is nonnegative for all q and equals
log q for y_q≤c. The nonseed U capacity is at most E.
Cubic seeds have capacity 2w_q log q. Adding the missing
small simple, cubic and higher-exponent seed weights to count P_c yields

    P_c ≤ L_c + Σ_(cubic seeds q) (2w_q+1_(y_q≤c)) log q
          + E + (15/4) F + o(a).                                 (5)

Here L_c counts the log weight of simple seeds up to a^c.
Indeed exponent e≥4 costs at most e log q here, and the ratio
e/(e−2−1_(e odd)e/3) is at most 15/4, attained at five.


## The simple and cubic rows

For a cubic seed q factor its odd output as

    ((q+1)/2^v_q)(q²−q+1).

Weight the first factor's log by (3/2)w_q and the second by
(3/4)w_q. Together they contribute at least 3w_q log q−O(1).
This covers the summand of (5) since w_q=1 when y_q≤c.
For each simple seed up to a^c also count its odd output with
unit weight. This covers L_c up to O(m) since v_q≤2.
Any payment to U costs at most 3/2 times its log, so together
these cost at most (3/2)(J−a)+o(a).

For a B target r the first factor has y_r≤y_q and the second
has y_r≤2y_q. Both coefficients are therefore at most
min(3/2,3c/y_r). This also covers the simple rows since their
odd targets have y_r≤c. By (4) with K=2c the weighted B payments
are at most 3c C+o(a), counting all multiplicities. This proves
(3) and hence (1).

The argument still allows superpolynomial seed bases at small
height excess, and all growth regimes with large log n/a.

## Number of prime bases near equality

Along any sequence attaining (1) without its P_c term to within
o(a), all of C,E,F,J−a are o(a) by nonnegativity up to o(a).
In particular P_c=o(a) for every fixed c. This implies

    ω(n) = o(a/log a).

Indeed the B primes below a^c have total height o(a) by (4).
The nonseed U primes have total height o(a) by the bound on E.
Together with P_c this bounds the log radical up to a^c by o(a),
so its prime count is o(a/log a) by the factorial bound. Above
a^c there are O(a/(c log a)) primes, with absolute implied constant
because log n=O(a) uniformly at equality. Let c grow. This applies
in particular to the four-simple case near 19a/3 under rational abc.

[Finite controls](check_polynomial_seed_mass.py) check the row
partition on the five known examples, the weight inequalities
and the higher-exponent coefficient ([results](polynomial_seed_mass.log)).
The asymptotic argument is written and has not been formalised.
