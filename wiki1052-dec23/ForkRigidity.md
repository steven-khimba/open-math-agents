# The only two-return forks below the valuation bound

Use the graph and binary logs of [TwoReturns](TwoReturns.md).
Let a=ν₂(n) and w=ν₂(a) tend to infinity. Choose a spanning tree
from 2 and retain up to two payments to 2 in each branch. Trim each
branch to the union of the paths to its retained vertices. Put

    F = a+1 − total retained payment,
    J = sum of log I on the trimmed trees,
    B = F + 2J,

where I is the full power at a vertex divided by its incoming edge.
No restriction is placed on the untrimmed branches. In particular
one can retain the two largest payments even when they are incomparable.

**Alternative.** Either B ≫ a^(1/3) w^(2/3), or at least half the
bits of 2^a+1 come from distinct first edge values X of the form

    X = 1 + 2^l (qr−1),       q=b 2^i−1,    r=c 2^j−1,             (1)
    l≥1,    b,c odd positive,    l + log(bc) < w/32.

Here q,r are distinct primes occurring once in n, both immediate
children of the same vertex. The l vertices from that vertex back
up to and including the seed each send exactly one bit to 2 and
have no odd output outside the displayed tree. All inputs in this
trimmed tree are whole. In addition, with U=a^(1/3)/w^4,

    min(i,j)>U,     |n' i − m j| > U   for all 1≤m,n'≤w.           (2)

The coefficients m,n' are integers. There are ≫ (a/w)^(1/3)
such forks in the second alternative. If B=o(a^(1/3) w^(2/3)),
the share of bits tends to one, and w/32 can be replaced by any
fixed smaller positive multiple of w. This describes the obstruction
to extending [PowerPath](PowerPath.md) to two arbitrary returns.
It allows forks of the form (1) and does not settle finiteness.

## The cost of the other branches

Use W=∏ I and V=∏ O on each nonempty trimmed branch. At a vertex,
O is its full power plus one divided by the product of the retained
child edges and by the marked binary payment 2^h if marked. Write
D=log(WV), T for the sum of marked exponents and X for the first
edge. By cancellation and abundance,

    1 ≤ 2^T V/(WX) ≤ 2,      ΣD ≤ B + log(1+2^(−a)).

Every unmarked vertex costs at least one bit of D. Also D≥1
for large w. Otherwise all vertices would be marked, hence on
one path, contradicting (2) of PowerPath with W=V=1. The number
of nonempty branches is thus at most B+1. The local polynomial
estimate (2) of TwoReturns gives

    T ≪ a^(2/3) D^(1/3) + D.                                    (3)

Here the number of vertices is at most D+2. It suffices to treat
B≤a^(1/3) w^(2/3). Branches with D≥w/32 carry in total at most
O((B+1)(a/w)^(2/3)) bits by (3) and log X≤T+D.

Among the remaining branches those with W>1 contain an odd base
at most 2^(w/32), since an extra input is a positive power of that
base. The trees are disjoint, so (3) bounds their total bits by
O(a^(1/32) a^(2/3) w^(1/3))=o(a). A single path is impossible by
PowerPath, which would give w≤4+3D. We are left with W=1 and a fork.

If the smaller payment i is at most U, treat that vertex as
unmarked, keeping the tree intact. The same polynomial estimate
with one mark and cost D+i bounds log X by O(√(a(D+i))+D+i).
Over at most B+1 branches this is o(a).

## Rigidity at the fork

Now i,j>U>w eventually. At the two leaves replace q=b2^i−1 and
r=c2^j−1 by −1. Here b,c are the leaf O values. Recompute the
tree upwards using the exact rule x=O∏children−1, valid since
W=1. The resulting signed root z satisfies z≡X≡1 modulo 2^w by
the order of 2 at the seed. Also |z−1|≤8V. Indeed the magnitude
on either lower arm is at most twice the product of its internal
multipliers, by the geometric series with ratio 1/2. Above the
join the product term costs at most 4V and the successive subtractions
at most 2V. Thus z=1.

Every recomputed value is odd and nonzero. An internal vertex
of absolute value one must equal +1, have O=2 and child product
one. Induction from the root gives this everywhere above the
leaves. A unary vertex cannot sit just above −1. Thus both leaves
are immediate children of the join, and the shared chain gives
(1) by iteration of x↦2x−1. In particular D=l+log(bc).
Both leaf powers are prime. Indeed if q=p^e, e≥2, then e even
is excluded modulo 4 and e odd gives 2^i dividing p+1 by the odd
geometric quotient. This would give q≥(2^i−1)^2>b2^i. The same
holds for r.

## Ruling out nearby rational ratios

Suppose |n'i−mj|≤U with 1≤m,n'≤w. Set t=floor(i/m),
i=mt+u and j=n't+v. Then 0≤u<w and |v|≤U+w².
With s=max(0,−v), the polynomial

    P(z)=2^s [1+2^l ((b 2^u z^m−1)(c 2^v z^n'−1)−1)]

is integral, P(2^t)=2^s X, and its coefficient sum in absolute
value is at most 2^R with R=O(U+w²+1), chosen ≥s+1.
It has a positive root since P(0)>0 and the first parenthesis
inside the product vanishes at a positive point. Take a primitive
irreducible integral factor L containing that root, of degree d.
Its leading coefficient has magnitude at most 2^R and every root
has modulus ≤1+2^R by the elementary polynomial root bound.

We claim t≪√(aR). We may assume t>4R+8, and t≤a+1 by the payment
budget. The odd part of |L(2^t)| divides X and has log at least
d(t−1)−R by the root bound and s≤R. Take k nearest to a/t and
h=a−kt. The polynomial

    H(z)=2^max(h,0) z^k + 2^max(−h,0)

has no positive root. Hence its resultant with L is nonzero.
The odd part just found divides H(2^t) since X divides 2^a+1,
so it divides the resultant by the integral Bézout identity.
The root product for the resultant gives

    d(t−1)−R ≤ log |Res(L,H)| ≤ kR+d(1+t/2+k(R+1)).

Thus t≪(k+1)R, proving the claim. Consequently each such branch
has log X≪w√(aU)+U. Multiplying by B+1 gives o(a), as w→∞.
This proves (2). Empty branches together cost at most B+1 bits
since the omitted first edges multiply to a divisor of 2^a+1
of log at most F+J+1 by the same abundance cancellation.
Adding the estimates proves the alternative, and (3) gives the
count by dividing the surviving weight by the maximum branch size.

## Checks

[Lean](ForkRigidity.lean) checks the local signed multiplication,
collapse and chain identity ([axioms](ForkRigidity.log)).
[Integer tests](check_fork_rigidity.py) cover 19,773 synthetic
forks and 1,944 resultant examples ([counts](fork_rigidity.log)).
The examples test the algebra, without assuming that those numbers
divide a Fermat number. The global estimates are written proofs
using the local polynomial bound from TwoReturns.
