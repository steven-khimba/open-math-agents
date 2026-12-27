# A finite divisibility bound for nested cuts

The binary argument in [Complement132](Complement132.md) works on
**arbitrary nested sets of odd rows**. No limiting sequence, entropy
hypothesis, prime-count restriction or abc inequality is used in the
finite lemma. Every positive even degree gives a nonzero test. In
the strict valuation case every positive degree works.

## Setup

For an even unitary perfect number label each odd prime p by its
full power X_p. For every odd target q, the payment from p is the
full q-part of X_p+1. Retain the binary factors of every odd row.
The column identities say the product of all payments to q, including
the one from the binary row, equals X_q.

For a nonempty set C of odd rows let U,V be the entering and leaving
products after cancelling the internal payments. Include all powers
of two in V. Then T=V−U is positive odd by the abundance ratio.

Take a simple path from C back to C with nonempty interior outside
C. Endpoints may coincide. Denote the outgoing and returning
payments by z,r and compose the interior equations to obtain

    I z+B=M r,    H=V/z,    t=H M−(U/r) I.

At row i the equation is u_i d_i+1=m_i d_{i+1}, where d_i is
the entering path payment, u_i the complementary input and m_i
the complementary output. Thus I and M are the products of u_i
and m_i. The offset B is the sum of all products of earlier m_i
and later u_i. It is odd since every m_i is even. The expanded
abundance ratio gives t positive odd, even when internal factors
remain uncancelled. Direct elimination gives

    t r=I T+H B.                                             (1)

Take a second set D containing C and every interior row of this
path. Use another path with nonempty interior outside D, from D
back to D, returning to a marked interior row of the first path.
Call its departure W and return y. With the second path equation
J W+G=A y, input and output U₂,V₂ for D, put

    L=V₂/W,     b=L A−(U₂/y) J,     c=J(V₂−U₂).

Equation (1) at the second cut says b y=c+L G. Here b,c,G
are positive odd, so 0<c/(b y)<1.

Compose the first path from the marked row to the end as

    Q+S=m r.

Thus Q is the path payment into the marked row times all u_i
from the mark onward. The offset S is odd and m is even. Since
y is an additional physical payment, y divides I and Q.

## The finite test

For any positive integer k write Q/yᵏ=n/d in lowest terms, with
n,d odd positive. Define

    F(X)=t n Xᵏ−m (I/y) T d X+t S d,
    Eₖ=t n cᵏ−m (I/y) T d c bᵏ⁻¹+t S d bᵏ,
    gₖ=gcd(L,d m H B).

Then gₖ divides Eₖ. Write v=ν₂(m H). If k is even, or the
marked row is not first, or D contains a row besides C and the
first path interior, then

    ν₂(Eₖ)=v,      gₖ ≤ |Eₖ|.                              (2)

In the remaining case Eₖ is divisible by 2^(v+1) and may be
zero as far as the valuation argument goes. For fixed cuts and
paths at most one positive degree can give zero.

### Proof

From (1), F(y)=d m H B, and Eₖ=bᵏ F(c/b). The difference
bᵏ F(y)−Eₖ equals

    L G [t n Σ_{i=0}^{k−1}(b y)^(k−1−i)cⁱ
                        −m (I/y) T d bᵏ⁻¹].                 (3)

Thus gₖ divides Eₖ. The bracket has parity k since m is even.
Further, W and z are odd, so L keeps all the binary factors
from C and the first path. More precisely

    ν₂(L)−v = ν₂(M/m) + Σ ν₂(X_p+1),

where the sum is over rows of D outside C and the first path
interior. This is nonnegative, and is positive precisely when
there is an earlier interior row or an additional row of D.
Since ν₂(bᵏ F(y))=v, (3) proves both parity assertions.

Finally

    Eₖ/(d bᵏ)=t Q [c/(b y)]ᵏ − m (I/y) T c/b + t S

is strictly decreasing in k. This proves the zero count and
does not require distinct path endpoints.

## Consequence for shared outputs

Take any product P of labelled payments leaving C other than z
that also leave D other than W. Then P divides both L and H.
In every case of (2) we have the exact inequality

    P ≤ d bᵏ max(t Q [c/(b y)]ᵏ+t S, m (I/y) T c/b).

This also holds for a product selected from the common factors
of L and m H B. To use it as an exclusion criterion one needs
an independent lower bound on the shared product. Large defects
b or T can make the bound weak.

For example, consider a sequence with log-height units tending
to infinity. Suppose the first path reaches a band of height
h and has total extras of height w. Suppose also the marked row
has entering payment of height at least h and its suffix has
negligible multipliers. Let the second band have height s, with
h/s an integer, ht y=s+v' and ht J=v'. Assume all four defects
are negligible and ht r=h+w, as in Layers64. The offset S has
upper height w−s−v'. Take k=1+h/s and assume the strict case
or even k. The entering payment and y have the same prime base,
so ht d≤(k−1)v'. Since ht Q=h+w, the inequality gives

    ht P ≤ w−s+(h/s)v'.

This recovers the shared-output obstruction at arbitrary separated
scales. In particular w=s forbids any positive shared mass.
The finite result does not itself force such an overlap or bound
the number of prime powers.

## Replay

Run `python3 check_nested133.py` with SymPy installed.
The [log](nested133.log) counts ordered path and core choices
using the full odd payments of the five supplied examples.
The smaller four have no eligible pairs. The largest has 12,798,
of which 12,174 satisfy the strict valuation condition. For each
pair the script checks degrees 1 through 12, including monotonicity,
exact divisibility and both valuation branches. It observed no
zero evaluation in the 7,488 equal-valuation tests. That observation
does not extend (2) to all odd degrees.

The sample with the smallest strict-case ratio has upper path
79 → 5 → 313, lower path 37 → 19 → 5, cores {79,157,313}
and {5,37,79,157,313}, and k=1. Here F(y)=128, E₁=6272,
L=256 and g₁=128. The ratio is 49, illustrating the slack
that remains even in a small example.
