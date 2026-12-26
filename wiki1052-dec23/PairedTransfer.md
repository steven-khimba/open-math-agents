# A marked square cannot grow on one paired payment alone

Use [the repeated-root trees and marks](SquarePaths.md). Read the
marked path from its omitted leaf o upwards to the root p². Write
t=t_o, β=0.36937 and u=2+η for fixed η>0. All logs are binary.
The same proof allows nonroot prime powers on the path as in
[OrdinaryRows](OrdinaryRows.md). Use the gap and prime distribution
inputs of FreeStep, in particular
[dense divisibility](DenseDivisibility.md) at two different scales.

Suppose that an odd prime q receives **exactly two copies** in
aggregate from this path. These may be at one row or two. Write
U'_v for the product of transfers at v after removing the q-part.
Put

    S=1+∑_v (log U'_v)^β + ∑_{v≠o,t_v≥9} t_v^β.

All other transfers, including those at o, are counted. We do
not require q to be marked or even to have exponent two in n.

**Claim.** Uniformly in q and n,

    (log q)^β ≪ S^(u²),       (log p)^β ≪ S^(u³).                (1)

Thus if the only transfers are the two copies of q and there
are no unomitted steps of size at least nine, p is bounded by an
absolute constant. This strengthens the [two-square estimate](AdjacentSquares.md)
in this setting by eliminating dependence on q's own tree.

## Set-up

Let E=S^(1/β) and x=log q. Assume for a contradiction that
x/E^(u²) tends to infinity. In particular E=o(x).
The original moment W_i is O(S+x^β) by subadditivity, since
there are at most two q payments. The marked bound justified just below
therefore gives H_i=log(p²)≪x^u. With h the chosen run length,

    x≤H_i,     h≥3H_i/8,     t≤H_i+1.

The first inequality holds because a transfer is smaller than
the full root. Use the expansion

    p²=UF 2^(t+h)−UG 2^h + C,      F=R D₀,      G=R+r+1,
    C=U−v=c²,          U G² 2^h=4 F C 2^t.

Here D₀ is the entire odd output at o. The maps between o and
the run compose to Ry−r, and those above it to Uy−v. All map
multipliers are even. The product UF contains just two copies
of q. Moreover every odd prime of U divides F to at least the
same exponent, by [the coprimality argument](AdjacentSquares.md#what-a-mark-implies).
So there is at most one copy in U.

In any piece above o with no q payment the sum of the β-powers of
nonunit step costs is O(S). Indeed cut at every transfer or step
of size at least nine, and use [the finite path bound](EightSteps.md#counting-nonunit-steps)
on the remaining stretches. A piece abutting h therefore has
total log cost O(E) by the [one-sided gap proof](FreeStep.md#1-bounding-the-gaps-between-runs).
In a general such piece all cost outside a longest long run is
O(E), by the same proof in both directions. An empty run at
the top is used if there is no long run.

Here is a direct check of the marked bound, so the proof uses
no abc. Apply the same gap observation on the whole part above
o, now charging all transfers with moment W_i. It gives
log(2UFG)≪W_i^(1/β), since log D₀ is also charged.
At the input to h, the value minus one is F 2^t−G. For
t=O(W_i^(1/β)) the run modulus bounds h by O(W_i^(1/β)).
Otherwise stripping powers of two and applying DenseDivisibility
gives h≪W_i^(u/β)+(log(2t))^K for some fixed K. The exact
identity gives |t−h|≪W_i^(1/β). Absorption now bounds t+h
and hence H_i by O(W_i^(u/β)). Only the explicit identities of
a mark and the distinct prime powers on its path enter.

## Locating the copies

If both occur in F then q divides G by the exact identity.
The input to h equals 1 modulo q. If the last q payment
in upward order is above o, the maps from immediately after
that payment to the run have the form y↦M y−b, log M≪E,
0≤b<M. They send −1 to 1 modulo q, so q≤M+b+1,
a contradiction. If both copies are at o, log R and hence
log G are O(E), again impossible.

There is thus one copy in U and one in F. Write

    U=2^y q u₀,       F=2^z q f₀,       i=ν₂(G),

with u₀,f₀ odd and log(u₀ f₀)≪E. Taking odd parts gives

    u₀ G²=2^(2i) f₀ C.                                            (2)

The upper tail evaluated at 1 gives C≥2q−1, since the map
paying q produces at least 2q−1 and later maps cannot decrease
this value. If the lower copy were at o we would have log G≪E
as before, contradicting (2). In particular log D₀≪E.

## The portion before the first payment

Consider the maps after o but before the lower copy of q. All
except one run have total log cost O(E). At the input of that
run the value minus one is a 2^t−b with a,b positive integers
and log(2ab)≪E, by composition from D₀ 2^t−1. If t is at most
a sufficiently large fixed multiple of E, the run modulus bounds
its length by O(E). Otherwise remove the dyadic parts and use
[DenseDivisibility (4)](DenseDivisibility.md#application-to-chains-of-odd-prime-powers).
As t≪x^u, the whole portion has log cost

    O(J),       J=E^u+(log(2x))^K,         J^u=o(x),              (3)

for some fixed K. The maps between that q payment and h cost
O(E) by the boundary observation. The multiplier at the payment
after dividing out q has log O(E) too. Consequently z≪J and

    G=Dq+e,               D,e≥1,         log(2De)≪J.              (4)

Indeed the lower maps before the payment give a₀ y−b₀ and
those after the payment give a₁ y−b₁. If the payment map is
m q y−1, then D=a₁ m(a₀+b₀), e=a₁+b₁+1.

## A second long run is forced

Above h evaluate the maps at 1 as in
[AdjacentSquares](AdjacentSquares.md#a-copy-on-either-side).
The portion before the upper payment costs O(E). In the
portion after it remove a longest long run of length j. Its
other maps cost O(E). Thus

    C=2^j(A q−B)+C',     B>C'≥1,   A≥1,    log(2ABC')≪E.         (5)

Here A and B include the multiplier after the run. The constant
subtracted at the input minus one is at least two, so B≥2C'.
The estimates are made on the actual path before substituting 1.

Comparing sizes in (2), (4) and (5) gives 2i+j=x+O(J).
Consider the integer

    N=f₀ A 2^(2i+j)−u₀ D² q
     =2u₀ D e + [ f₀ 2^(2i)(B 2^j−C') + u₀ e² ] / q.

It is strictly larger than 2u₀ D e and has log O(J), since
2^(2i+j)/q≤2^O(J). By (4) we have Dq≡−e modulo 2^i,
whence N≡u₀ D e modulo 2^i. The positive integer N−u₀ D e
therefore gives i≪J. It follows that j=x+O(J).

## Eliminating q

The input to h minus one is F 2^t−G. The input to j minus one
after substituting 1 above h is A₀ q−B₀, where A=V A₀,
B=V B₀ and V is the multiplier after j. The two actual runs
have lengths ≫x. The [common run modulus](AllRuns.md#uniform-modulus-by-excluding-two-squares)
therefore supplies ≫x/log x distinct odd primes of size O(x)
dividing both

    q(f₀ 2^(t+z)−D)−e,            A q−B.

Indeed the output of h is 1 modulo those primes, so evaluation
at 1 gives the correct residues for the second input. Use the
common modulus at a fixed small multiple of x. Elimination
gives the same prime divisors of

    B f₀ 2^(t+z) − (B D + A e).                                   (6)

The exact square identity gives t+z=h+y+2i−2 by taking
2-adic valuations, since C is odd. Hence t+z≥h−2 ≫x. The
coefficients in (6) have log O(J), so the expression is positive.
Strip powers of two from them. The resulting positive exponent
is O(x^u) and the odd coefficients still have log O(J). By
[DenseDivisibility (1)](DenseDivisibility.md),

    x ≪ J^u+(log(2x))^K' = o(x)

for a fixed K', a contradiction. This proves the first bound of
(1). Substitution into H_i^β≪(S+x^β)^u gives the second.

The main application is a [bound using only counts](OrdinaryRows.md).

## Local checks

[Lean checks](PairedTransfer.lean) cover the lower affine
composition, the cleared quotient identity, divisibility of
N−u₀ D e, the positivity comparison and elimination of q.
[Axioms](PairedTransfer.log). The [finite controls](check_ordinary_rows.py)
include 3,115 square identities with general odd factors, of
which 2,959 have unequal factors. [Transcript](ordinary_rows.log).
These are arithmetic tests rather than a formalisation of the
two dense divisibility arguments.
