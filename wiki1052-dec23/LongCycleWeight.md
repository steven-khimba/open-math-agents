# A uniform loss for cycles of three or more odd prime powers

Let k≥3 and let X_i be positive powers of distinct odd primes p_i,
indexed cyclically from 0 to k−1. For each i choose D_i>1 dividing
both X_i and X_(i−1)+1. Put

    U_i = X_i/D_i,        C_i = (X_i+1)/D_(i+1),
    H_i = log X_i,        u_i = log U_i,
    S = Σ H_i,            L = Σ u_i.

Logs are natural. Thus S−L is the total log weight supplied by
the chosen cycle edges. The following elementary bound holds with
an absolute implied constant, uniformly in k and all the powers:

    S ≤ (2k−8/5)L − (log 2) k²/4 + O(1).                         (1)

No perfectness assumption is needed. A whole incoming power
D_i=X_i is allowed at any vertex. For k=2 the separate
[mutual bound](MutualWeight.md) gives S≤(19/8)L+O(1).

In a unitary perfect number, L measures the input missing from
the selected edges, with multiplicities. In particular for triangles
the selected share is at most 17/22+o(1) as S grows. More generally
for disjoint cycles of lengths from 2 to K, K≥3, their combined
missing share is at least 1/(2K−8/5)−o(1) as the combined height
grows. Indeed the number of cycles is lower order by the factorial
bound on the product of distinct primes. This applies to the
vertex-disjoint cycles remaining after [retaining one supplier per
prime](HighCutElementary.md). The fraction still tends to zero
with K. The result gives no positive uniform loss on arbitrarily
long cycles and makes no claim about the other edges.

## The gap and the first two changes of height

Rotate to H_0=h=min H_i. Write a_i=H_i−h, a=a_1, u=u_1 and

    m₂ = min_{2≤i<k} a_i,       m = min(a,m₂),       G = ∏_{i=2}^{k−1} U_i.

In this proof a is a log height difference, unrelated to a binary
exponent. Write O(log k) with absolute constants throughout.
The positive integer

    T = ∏ C_i − ∏ U_i = exp(L) [∏(1+1/X_i) − 1]

is odd because every C_i is even. The product in brackets before
subtracting one is at most k+1, since the X_i are distinct integers
at least two and the product over 2,...,k+1 telescopes. Expanding
successively, the excess over one is at most (k+1)k exp(−h).
Consequently

    log T ≤ L−h+O(log k),       h ≤ L+O(log k).                  (2)

Since D_(i+1)≤(X_i+1)/2<X_i, we have a_(i+1)≤a_i+u_(i+1).
In particular

    0≤a≤u≤L,     0≤a_i≤L,      u≤L−(m₂−a)₊,                     (3)

where x₊=max(0,x). The last inequality follows from
m₂≤a_2≤a+u_2 and u+u_2≤L.

We will prove

    2h+a+m₂ ≤ (17/5)L+O(log k).                                 (4)

The difference between m and m₂ matters when the vertex immediately
following the minimum is the next smallest one.

## Collapsing the path from vertex 1 back to vertex 0

Define the integer J by

    D_0 ∏_{i=1}^{k−1} C_i = X_1 G + J.

Cancelling the D_i shows that the left side equals
X_1 G ∏_{i=1}^{k−1}(1+1/X_i). In particular J=G+J′, where

    J′ = (X_1+1) G [∏_{i=2}^{k−1}(1+1/X_i) − 1] > 0.

The telescoping estimate used for (2) gives

    log J′ ≤ log G + a−m₂ + O(log k),
    log J  ≤ log G + a−m  + O(log k).                            (5)

Write C=C_0. Then C D_1=D_0 U_0+1 and log C=u−a+O(1).
Multiplication of the defining equation of J by C gives

    T D_0 = U_1 G + C J.                                         (6)

Indeed C X_1 G=(D_0 U_0+1) U_1 G. Reduce (6) after multiplying
by C and use C D_1≡1 modulo D_0. Since U_1 and D_1 are powers
of the same prime, put U_1/D_1=r/s in lowest terms, so that

    log r = (2u−h−a)₊,         log s = (h+a−2u)₊.

We obtain D_0 | rG+s C²J, a positive integer. Using
log D_0=h−u_0 and log G=L−u_0−u in (5) gives

    h ≤ max(L−u, L+u−h−a, L+u−a−m, L−u+h−m) + O(log k).         (7)

This uses just the two possible signs of 2u−h−a in the
two summands. Keeping all four expressions as an upper bound
requires no choice at equality.

## Four cases for the maximum

If the first expression in (7) is maximal, then
2h+a+m₂≤2L−2u+a+m₂+O(log k)≤3L+O(log k) by (3).
If the second is maximal, 2h+a+m₂≤L+u+m₂+O(log k)
gives the same bound. In the third case we have

    h+a+m₂ ≤ L+u+(m₂−m)+O(log k) ≤ 2L+O(log k)

because m₂−m=(m₂−a)₊. Apply (2).

In the fourth case u+m≤L+O(log k). If m=m₂ then
a+m₂≤L+O(log k), which suffices by (2). Otherwise m=a,
so u+a≤L+O(log k) and a≤L/2+O(log k). Each of the following
conditions gives (4) immediately by (2) and (3):

    a≤(2/5)L,       h≤(19/20)L,       m₂≤(9/10)L.

Suppose all three fail. Now u≤(3/5)L+O(log k), so
h+a−2u≥(3/20)L−O(log k). We may suppose this is positive,
since L=O(log k) already implies (4). In particular U_1 divides
D_1. This allows one more cancellation in (6).

## The second divisibility and the parity obstruction

Multiply (6) by U_0, writing J=G+J′. We get

    T C D_1 = (U_1+C) U_0 G + W,      W=T+C U_0 J′.

Thus M=(C U_0 G+W)/U_1 is an integer. Substituting it back gives

    T C² D_1/U_1 = M U_1 + C M − W.

The integer C M−W is odd, since C is even and T is odd.
Hence gcd(D_1/U_1,U_1) divides a nonzero integer. By (2) and (5),

    log W ≤ max(L−h,L−m₂)+O(log k),
    log M ≤ L−a−u+O(log k).

The latter uses h and m₂ above a up to O(log k). Both arguments
of the gcd are powers of p_1, including the possible power one.
Taking logs of the divisibility gives

    min(h+a−2u,u) ≤ max(L−2a,L−h,L−m₂)+O(log k).                (8)

Here u≥a>(2/5)L while the maximum is at most (1/5)L.
Also h+a−2u≥(3/20)L−O(log k), whereas
max(L−h,L−m₂)≤(1/10)L. Unless L=O(log k), inequality (8)
therefore gives h+a−2u≤L−2a+O(log k). Using u≤L−a+O(log k)
yields h+5a≤3L+O(log k). Finally

    2h+a+m₂ ≤ 7L−9a+O(log k) ≤ (17/5)L+O(log k).

This completes the proof of (4).

## Summing uniformly over the cycle length

For every i≥1 the exact step relation gives

    a_i = Σ_{j=1}^i u_j − Σ_{j=0}^{i−1} log C_j
          + Σ_{j=0}^{i−1} log(1+1/X_j)
        ≤ L − i log 2 + log(k+1).

Remove indices 1 and one index attaining m₂ among 2,...,k−1.
The remaining k−3 positive indices sum to at least (k−3)(k−2)/2.
Use (2) and (4) to obtain

    S ≤ (2h+a+m₂) + (k−2)h + (k−3)L
        − (log 2)(k−3)(k−2)/2 + O(k log k)
      ≤ (2k−8/5)L − (log 2) k²/2 + O(k log k).

The function A k log k − (log 2)k²/4 is bounded above for any
fixed A, proving (1) with an absolute additive error. No threshold
depending on the individual primes or exponents was used.

## Finite checks

An in-memory enumeration used every odd prime through 41, exponents
1 through 6, distinct bases, and every allowed incoming power on
each edge. Rotating the smallest power to index 0 gave 85 triangles,
369 cycles of length four, 876 of length five and 3,914 of length
six, counting the choices of incoming powers. The checks verified
(6) and the divisibility preceding (7) throughout. In the 1,317
cases with U_1 dividing D_1 they also verified the integer identity,
parity and gcd divisibility preceding (8). This tests the local
algebra. The uniform estimates are a written proof.
