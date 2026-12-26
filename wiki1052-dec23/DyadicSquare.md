# A square between two dyadic scales

Write log for log₂. Let A,B,C be positive integers, t,h nonnegative
integers, and E≥log(2ABC). Suppose

    p² = A 2^(t+h) − B 2^h + C,       A 2^t>B>C,                (1)

with p a positive integer. Then either

    log p ≪ E,                                                   (2)

or the identity is a polynomial square after the two exponents
are aligned, in the precise sense

    B² 2^h = 4AC 2^t.                                            (3)

In case (3), C=c² and A 2^(t+h)=L² for integers c,L>0,
with p=L−c and 2Lc=B 2^h. This lemma needs no primality of p
and no assumptions on run lengths or primitive roots.

## External input

We use abc **uniformly over number fields of degree at most four**.
The needed statement is [Alpöge, Anonymous and Claude, as recorded
in the MIT verification of Sernau's version](https://math.mit.edu/~drew/abc-lean/)
under `abc_numberField_of_finrank_le`. See also the
[Waterloo description](https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/)
and [OpenAI's abc preprint](https://github.com/openai/math/tree/main/preprints/The-abc-conjecture-December-11-2026).
For x different from 0,1 in such a field K, and S containing all
finite primes at which x or 1−x fails to be a unit, we only need

    height(x) ≪ 1 + log |disc K| + ∑_{v in S} log N(v).

Here height is the absolute logarithmic Weil height in base two.
The degree and the loss in abc are fixed in this application.
We also use the rational form at any fixed positive loss.
A separate unspecified constant for each K would be insufficient.
These inputs are taken as external results, without a local rebuild.

## Aligning the exponents

Put H=log(p²). Since A 2^t−B≥1, we have H≥h. If t≤E+1
then H≤h+O(E), and the second inequality below suffices. For
t>E+1 the leading term dominates by a factor at least two over
B 2^h, so H=t+h+O(E). In either case H=t+h+O(E).

Apply rational abc to (1) first with B 2^h−C on the left
beside p², then with (A 2^t−B)2^h added to C. In the first sum
the common divisor divides B 2^h−C and A 2^(t+h), hence has log
O(E) by the odd part of A and the 2-part of C when h>v₂(C).
When h≤v₂(C) the first summand B 2^h−C already has log O(E).
In the second sum the common divisor divides C. Since rad(p²)≤p,

    (1−ε)H ≤ H/2 + h + O_ε(E),
    (1−ε)H ≤ H/2 + t + O_ε(E).

Consequently |t−h|≤2εH+O_ε(E). It is important to choose ε
only after obtaining the absolute constant in the next estimate.

## A conic and two units

Put k=min(t,h), X=2^k, a=A 2^(t+h−2k), b=B 2^(h−k).
Then p²=aX²−bX+C and M=log(2abC)≪E+|t−h|. Suppose
D=b²−4aC≠0. We prove k≪M with an absolute constant.

Use K=ℚ(√a,√C), taking the positive roots, and put

    z=(p+√C)/X,         X(z²−a)=2√C z−b.                        (4)

We have log |disc K|≪M. In degree four this follows from the
discriminant of the integral basis candidate 1,√a,√C,√(aC),
which gives an order of discriminant 256 a² C². In degree two
one of the two generating square roots suffices.

Outside primes above 2aD, z and √a are integral since X is a
power of two. Neither z−√a nor z+√a can vanish there modulo
the prime. Otherwise (4) gives b²≡4aC. The same calculation
in K rules out actual equality. Thus

    x=(z+√a)/(2√a),       1−x=(√a−z)/(2√a)

are nonzero units outside this set of primes. The sum of log norms
there is at most 4 log |2aD|=O(M). Uniform abc gives height(x)≪M,
hence height(z)≪M from z=√a(2x−1). By (4),

    X=(2√C z−b)/(z²−a),

so height(X)=k≪M by the ordinary sum and product inequalities
for heights. This proves H≤K₀(E+|t−h|) for an absolute K₀.
Take 2εK₀<1/2 in the first part and absorb to obtain (2).

If D=0 we have (3), and 4a p²=(2aX−b)². Thus a is a rational
square and so is C=b²/(4a). Both are positive integers and hence
integer squares. Taking L=√a X yields the stated formula, with
L>c since aX>b. This case is genuine for the numerical equation,
for instance A=1,B=2,C=1,t=h≥2 gives p=2^h−1. The lemma alone
does not ensure that the intermediate values are prime powers.

See [the application to repeated primes](SquarePaths.md).

## Local checks

[Lean](DyadicSquare.lean) checks the conic identity, local obstruction
and completion of the square, among other algebraic steps. See
[axioms](DyadicSquare.log). The [finite replay](check_square_paths.py)
checks 237 exact squares, 2,054 other squares and 22,856 residual
field instances. [Transcript](square_paths.log). This does not
verify the number-field theorem or the height argument.
