# Two inverse-residue tests for the isolated square

These are finite bounds for shifted factors. Neither computation
requires a list of large primes or a factorisation of a large power.
They apply independently of any asymptotic threshold in [CoupledSquare](CoupledSquare.md).

## Ternary row

For every odd prime b<2^4096 the product of odd parts of q+1
over prime factors q>3 of 3^b+1, counted with multiplicity, is

    U(3,b) > b/3593.                                             (1)

This also bounds the product of actual Z_q from below, since
q≡1 mod 3 and the odd-part inequality in CoupledSquare permits
increasing multiplicities.

Put F=(3^b+1)/4. All its prime factors have order 2b for 3.
Take q with minimum t=v₂(q+1), write q=2bj+1, and put
z=(q+1)/2^t. Then

    2^(t−1) z = bj+1,       F ≡ ±1 mod 2^t.

If t≤2, z>b/2 suffices. For b≡7 mod 8 the residue F≡3 mod 8
forces this. If b≡1 mod 4, v₂(F−1)=v₂(b−1) by lifting, so
t≤v₂(b−1) when t≥3. Then j≡−1 mod 2^(t−1), again giving
z>b/2.

Thus b≡3 mod 8 and t≥3. Now F≡−1 mod 8, hence

    3^b ≡ −5 mod 2^(t+2),      j ≡ −b^(−1) mod 2^(t−1).         (2)

The first congruence fixes b modulo 2^t by lifting differences
of powers. Starting with b₃=3 there is a unique least positive
representative b_t, and the next is either b_t or b_t+2^t,
since v₂(3^(2^t)−1)=t+2. Its value is nondecreasing. Compute
j_t as the least positive representative in the second congruence.
Then z>b j_t/2^(t−1). This works even when b is much larger
than b_t, and when several factors have equal t.

The [exact lift](check_partner_lift.py) until b_t≥2^4096
[gives](partner_lift.log) max floor(2^(t−1)/j_t)=3592.
It maintains 3^b_t and 3^(2^t) modulo a fixed 2^4128, beyond
every required precision. This proves (1).

At arbitrary height, (2) also forces 3·5^j≡−1 mod 2^(t+1).
Indeed j is odd and 3^(bj+1)≡1 modulo that power. If
z≤b^(1/2−δ), then j_t/2^(t−1)<b^(−1/2−δ). Thus the
reciprocal residues, not just the original representatives,
must have large gaps between nonzero binary digits.

## Binary square

Let ℓ be a prime ≡5 mod 9 below 3^1024, a=ℓ². For q|2^a+1
let X_q=q^f with any f≥v_q(2^a+1), and put Z_q equal to the
part of X_q+1 coprime to 6. Then

    ∏_{q>3} Z_q ≥ ℓ²/12.                                        (3)

The first layer (2^ℓ+1)/3 contributes at least ℓ/6 by
[MixedThree](MixedThree.md). We show the second layer
F=(2^(ℓ²)+1)/(2^ℓ+1) contributes at least ℓ/2. Otherwise
all its primes are simple since a repeated one contributes at
least q²/16 and q≥2ℓ²+1. Write q+1=2m·3^h with 3∤m.
Since v₂(q+1)≤2, we have m≤2Z_q<ℓ and

    m·3^h ≡ 1 mod ℓ².

In particular h>0 and all h are distinct, since for each h the
residue determines m. As F≡−1 mod 3 the number of primes is odd.
Expanding the product of −1+2m·3^h gives V=v₃(F+1)=min h
with no cancellation. Hence

    3^V>ℓ,       [3^(−V)]_(ℓ²)<ℓ,                               (4)

where brackets mean least positive residue.

By the [lifting argument](BinaryLogGap.md) ℓ is the representative
u_V solving G(u)≡0 mod 3^V, because ℓ<3^V. At a digit k the
condition G(u_k)≢0 mod 3^(k+1) means this is its exact valuation.
The [integer check](check_square_lift.py) through 1032 digits
[verifies](square_lift.log) u_1033≥3^1024 and no odd representative
≥5 at its exact valuation has the small inverse in (4). This
proves (3) without using a Wieferich condition. The same computation
checks that all 326 distinct odd representatives ≥5 fail the
base-3 prime-square congruence through those digits.

For an arbitrary exceptional prime where the second-layer product
is below ℓ/2 there is a further deterministic test. Starting with
R=F, let ε=±1 agree with R modulo 3. If R>1 put h=v₃(R−ε),
m=[3^(−h)]_(ℓ²). The same distinctness argument forces
2m·3^h−1 to be the next prime factor. Divide it out and repeat.
Failure of divisibility, primality, or the size bound rules out
such a low product. This is a necessary test, with no assertion
of efficient evaluation for very large ℓ.
