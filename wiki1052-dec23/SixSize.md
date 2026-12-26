# Six paths force log n / a to diverge

Let n range over unitary perfect numbers with at most six canonical
pure paths and put a=ν₂(n). Then

    log₂ n / a → ∞    as n → ∞.

This allows arbitrary odd outputs on the sixth head. It uses
[SixMoving](SixMoving.md) for the five small heads. The proof below also works for any bounded number of
paths when at most one head escapes, without a residue assumption. It does not bound a in general.

Suppose L=log₂ n=O(a) in an infinite sequence, so a tends to
infinity. Write each path from the formal odd anchor C, the odd
part of its head plus one, as X=2^s C−V at its top X=p^e, with
0<V<2^s. Call a path long if s/a has positive limit, taking
subsequences to fix the path count and all normalised log heights
of tops and normalised costs. A large top has positive limiting
log height divided by a. All other tops are small. A long path
has large top since log X≥s−1. Every large top on a bounded-head
path is long.

## Two properties of long paths

First, there is a constant ε>0 and for each long path a positive
odd integer v of log size o(a) such that

    X ≡ −v mod 2^⌊εa⌋.

Indeed choose the reverse marks up to s/2, where the mark zero
represents the top. Each represents a vertex of log size at least
s/2−1, so their number is bounded by L/(s/2−1). Fix their count
and take limits of their positions divided by a. Retain the marks
with limit zero, whose powers of two sum to v. All other marks
are beyond εa for sufficiently small ε. For a top receiving any
binary payment we have v>1, since its prime base cannot be 7
modulo 8 and hence ν₂(X+1)≤2.

Second, e stays bounded. Otherwise let e tend to infinity.
The individual path inequality in [BinaryPathMass](BinaryPathMass.md)
gives log p≥a^η for some fixed η>0. Also log p=o(a), so the first
reverse step costs at most log(p+1)=o(a) and must reach a real
vertex. Thus the odd part of X+1 is a single prime power. By
[the lifting argument](FixedPowerArms.md#2-small-bases-on-a-pure-path)
either e is a power of two or e is odd and p=2^h−1.
In the first case ν₂(X−1) tends to infinity, forcing arbitrarily
many initial unit steps, contradicting the bounded count above.

In the second case the first reverse step costs h=o(a) and reaches

    W=(p^e+1)/(p+1) ≡ e mod 2^h.

Indeed the alternating quotient has e terms each 1 modulo p+1.
The reverse map x ↦ oddpart(x+1) on an odd integer x>1 reaches
one within cumulative cost at most 2 log x+2. To see this,
each step of cost u reduces x−1 by at least the factor 2^u,
until the last step whose cost is at most log(x+1) at that stage.
Since log e=O(log a)=o(h), W follows the same steps as e until
the corresponding vertex is 1 modulo 2^(h−O(log e)). The
congruence loses exactly the step cost in available precision
each time, and all those vertices exist since s≫a. We again
obtain arbitrarily many unit steps within the first half of the
cost, impossible. This proves boundedness of e, including when
the top's base varies.

## If all large tops are long

Let D be the product of the binary payments to small tops, so
log D=o(a) by the bounded path count. For each large top write
gᵢ for the exponent paid from the binary successor. Then

    2^a+1=D ∏ pᵢ^gᵢ.

Choose a bounded common multiple M of the eᵢ. Raise to power M
and reduce modulo 2^⌊εa⌋ with ε<1. This gives

    1 ≡ D^M ∏ (−vᵢ)^(M gᵢ/eᵢ).

The right side has log absolute value o(a), so this is equality.
Some gᵢ>0 since D is small, and that vᵢ exceeds one, impossible.

## One short path with a large top

Only the path of the escaping head Y can remain. Denote its top
by Z=z^f and write Z=2^s C−V, s=o(a), C=oddpart(Y+1).
All other heads are bounded. The prime z must receive binary
input. Indeed writing Z=2^t Y−W with 0≤W<2^t and t≤s gives

    gcd(Z,Y+1) | 2^t+W.

Thus all nonbinary input to z has log size o(a). In particular
z tends to infinity by the bounded valuation of each fixed
binary base from [SixBounded](SixBounded.md), which only uses
the bounded number of tops in the layer argument.

In fact the whole Z comes from the binary row. If Y pays z,
then log z=o(a), f tends to infinity, and Y cannot equal Z.
The odd part of Z+1 is then a single prime power. Since z is a
growing binary divisor it cannot be Mersenne, so f is a power
of two by lifting. The number of steps between Z and Y is
bounded since all vertices have log size at least log Z−s,
and all these steps are units because ν₂(Z−1) tends to infinity.
Thus Z=2^t(Y−1)+1. If z divides Y+1 then z divides 2^(t+1)−1,
bounded, a contradiction. No bounded head can pay z either.

Index the remaining large tops by i. They are long, so each pᵢ
grows by boundedness of eᵢ. Thus any nonbinary input to these
tops is entirely from Y. With D as before and c the part of C
paid to small tops, log c=o(a), we have the exact equalities

    2^a+1=D Z ∏ pᵢ^gᵢ,        C=c ∏ pᵢ^(eᵢ−gᵢ).

Substitute Z=2^s C−V and move the term containing V to the other
side. Raise to the bounded common multiple M, then reduce as
before. The two sides now have log absolute size o(a), giving
an exact integer identity

    (2^s c D ∏(−vᵢ) − 1)^M = (D V)^M ∏ (−vᵢ)^(M gᵢ/eᵢ).

Put A=D∏vᵢ. Taking absolute values and Mth roots gives

    2^s c A−1 ≤ V A ≤ (2^s−1) A.

Hence A=c=1. In particular no gᵢ can be positive, since that
would give vᵢ>1. We are left with 2^a+1=Z. The equality also forces
V=2^s−1, so C=2^(a−s)+1. Every remaining large top has vᵢ=1
and thus Xᵢ≡−1 modulo 8. Its prime base is 7 modulo 8 and
cannot divide any positive power of two plus one. Yet all such
tops divide C and there must be at least one since C grows and
c=1. This contradiction proves the assertion.

The [integer checks](check_binary_path_mass.py) test the carry,
reverse-step and elimination identities. The limiting argument
and use of logarithmic forms are written mathematics.

