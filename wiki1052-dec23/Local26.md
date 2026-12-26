# A local test at three for the actual quadratic

For the mixed endpoint of [Orders19](Orders19.md) with input
one modulo three after a pure step, **every quadratic inversion
separated from that last pure step by at least one map has full
degree**, assuming the downstream inversions have full degree.
There are no exceptional parameter values for this statement.
It uses neither a height conjecture nor a bound on any power.

This bypasses the rational square test in Orders19. A square after
taking the full norm need not have been a square in the original
field. We stop one inversion earlier.

## Setup

Use the maps of [Orders18](Orders18.md), including the initial
quadratic among the maps T. Let ζ be a primitive sixth root and
write K=ℚ(ζ). For the final pure map put

    V^H = 2Dζ−1,      D ≡ 1 mod 3,      H a power of two ≥ 2.

The condition on D comes from the actual output being one modulo
three. In the completion of K at three, 2Dζ−1 equals
(D−1) ± D√−3 and is a uniformiser. Thus K(V) has a unique place
above three, residue field 𝔽₃ and absolute ramification index 2H.

Consider an earlier quadratic P(X)=3JU with J≡1 mod 3. Suppose

    W(U)=V,     W=F ∘ R,     c=1/(4J),

where F is the last intervening map, R possibly the identity.
Put Y=R(U), C=R(c). The residue of C agrees with the actual
input of F, since c starts at one, all Q have unit denominators
and T sends every input −1 modulo three to one modulo three.
In particular C is a rational 3-adic unit.

Full downstream degrees imply that F(Y)=V has full degree over
K(V) and R(X)−Y is irreducible over K(Y). If 12J(U−c) were a
square in K(U), so would be its norm to K(Y), namely

    M (C−Y),       M = (−12J)^deg(R) / lc(R) ∈ ℚ*.

## Last intervening map pure

For F=Q with power h and cofactor 2E, the reduction of
Y^h=2EV−1 is X^h+1=0. Its roots are simple and all have order
2h, divisible by four. Each Frobenius orbit therefore has even
length. For σ the reduction of C, the product of σ−θ over all
roots θ is σ^h+1=−1 in 𝔽₃. Some orbit has product −1. In its
residue field σ−θ is nonsquare, since its norm is nonsquare.

The corresponding unramified extension of the completion of K(V)
realises a place of K(Y) by Hensel lifting and full degree.
Every rational multiplier is square there. Indeed −3 is already
a square, and both residue signs are squares in even degree.
Thus M(C−Y) is nonsquare at this place.

## Last intervening map mixed

For F=T with denominator 3J′, the two roots are

    Y± = (1 ± √−3 √(1−4J′V))/2.

Both are in the completion of K(V), since the second radicand
reduces to one. Full degree gives both embeddings. Now C≡−1 mod 3,
so C−1/2 has 3-adic valuation at least one, whereas the other
term has valuation 1/2. Hence (C−Y+)/(C−Y−) reduces to −1 in 𝔽₃.
The two images of M(C−Y) cannot both be squares. This completes
the proof.

## What this gives for the path

If the last two maps are both pure, every earlier quadratic
passes. In particular a seed followed by any positive number
of pure steps passes the mixed endpoint at residue one
(the one-step case uses Orders19 on the limiting family).
With at least two pure steps at the end this works also after
arbitrary admissible earlier switches. The power inversions
and subdivision checks are exactly those of Orders18–19.
Under their conditional accounting the endpoint therefore
pays twice the input rate or supplies its full diffuse charge.

The sole adjacent test left by this argument is a T immediately
followed by the final Q. Here W is empty. The integral case of
Orders19 leaves only finitely many (J,D) for each fixed H under
its height input, and J=1 is impossible for a split. The argument
forcing bounded J to equal one at a binary seed does not apply
automatically to an internal T. No unrestricted finiteness follows.

## The adjacent case requires at least two distinct primes in J

In fact the integral norm test of Orders19 has **no exceptions
when J is one or a prime power**, without any height hypothesis.
Write L=(4J)^H, with J odd, H a power of two ≥2. Suppose

    (r+sζ)²=1+L−2DLζ

with D a positive integer. The root is integral, so r,s are
integers. Choose r positive. Then r²−s²=1+L, s(2r+s)=−2DL,
so s<0. Modulo eight r is odd and 4 divides s. Hence the
full 2-part of L divides s. Put v=r+s, w=r−s. Then

    0<v<w,    vw=1+L,     (w−v)(w+3v)=8DL.

The case v=1 gives |s|=L/2, impossible. Also v≡1 mod 4 since
every prime dividing 1+L divides a square plus one and is odd.

Every odd prime dividing L divides just one of w−v and w+3v
since v is coprime to L. Allocate its entire power in L to A
in the first case, B in the second. Allocate the full 2-part
to A. Then L=AB, gcd(A,B)=1, and

    A | v²−1,          B | 3v²+1.

Indeed multiply the two linear factors by v and use vw=1+L.
Moreover 2A divides w−v, so v²≡1+L mod 2A and k=(v²−1)/A
is odd. Write l=(3v²+1)/B, divisible by four. Modulo v,

    Ak ≡ AB ≡ −1,        Bl ≡ 1.

Thus B≡k and A≡−l modulo v. Since v²<1+L we have B>k.
Both B and k are odd, so B≥k+2v. Consequently l<3v/2.
As A+l is a positive multiple of v divisible by four, we obtain

    A > 5v/2,       B > 2v.

In particular B has an odd prime. If A were a power of two,
then A divides v²−1 and v≡1 mod 4 imply A/2 divides v−1.
This contradicts A>5v/2. Hence A too has an odd prime, necessarily
distinct. In fact the odd part of A must have a prime dividing
v+1, since otherwise A/2 divides v−1. This proves the claim.

## Exact checks

[Code](local26.py) and [output](local26.log) check both residue
signs for h=2,4,…,128 and 48 norm identities. The divisor loop
also tested 107,465 factor pairs for every odd J up to 50,000,
500 and 40 at H=2,4 and 8 respectively. None gave an integral
D. For each tested pair (H,J) this checks all positive D at
once, since v,w determine D. These finite ranges do not exhaust
the possible composite cofactors.
