# Geometric payments force primitive orders

Assume the fixed-loss [rational abc inequality](Height.md), as in
[GlobalSupplierEntropy](GlobalSupplierEntropy.md). The external proof
has not been independently rebuilt here. Logs are binary.

In a unitary perfect number take a set S containing 2 and every odd
prime with multiple suppliers. The tree from s in S follows all
payments outside S, stopping on each payment back into S. Nonroot
vertices receive their entire full powers from unique parents.
Call each payment into S an exit, keeping separate sending sites.
Write X=s^e for the full power at the root and H=log X.

## Result

Suppose e tends to infinity and there are distinct exits of weights
w_i to primes t_i in S satisfying, for every fixed rank i≥1,

    w_i/H → 2^(−i),       log t_i = o(H).                         (1)

These are the geometric weights relevant to the
[four-input regime](FourInputs.md). The conclusion below concerns
the whole-power trees just defined. No assumption on the number
of other exits or the number of roots is needed.

* For each fixed odd m>1 the first K=ceil(log m) ranks in (1) alone
  exclude m|e for all sufficiently large H.
* Every fixed ranked exit comes through a first child r satisfying
  ord_r(s)=2e. **The first two ranks already have this property
  under just their own hypotheses in (1).**
* The distinct prime divisors r of X+1 with ord_r(s)=2e have
  total log weight H−o(H). Consequently

      φ(2e)/e → 1,         Σ_{l odd prime, l|e} 1/l → 0.           (2)

The final assertion controls moving prime divisors as well as fixed
ones. It allows powers of two and arbitrarily large prime exponents.

## Localising a path at a smaller exponent

Write X_v for the full power at any vertex v. The log weight of all
exits of the tree is H plus the sum of log(1+1/X_v) over the tree,
by cancellation. The sum of these abundance logs over the entire
number is one. In particular the tree has at most H+2 vertices,
since every odd vertex sends at least one bit to 2.

First, rational abc on X+1 gives

    log rad(X+1) ≥ (1−η)H − log s − O_η(1)

for each fixed η>0. Letting η decrease after taking limits gives
log rad(X+1)=H−o(H). Thus the total log weight of copies beyond the first in X+1 is
o(H). An exit sent directly by s to any t with log t=o(H) has
weight o(H). Each fixed ranked exit therefore comes through a
first child. Under the full hypothesis (1) even the sum of all
direct exits is o(H), since the first k ranks leave at most
(2^(−k)+o(1))H for every fixed k.

Let w be an exit to t on a path starting with an odd child r.
For any d|e with e/d odd and r|s^d+1 we claim, uniformly,

    2w ≤ d log s + log t + o(H).                                 (3)

Put Y=s^d. Because the child r receives its full power from s,
lifting gives the exact identity

    X_r = r^ν_r(Y+1) L,           L=r^ν_r(e/d) ≤ e/d.

This handles the case in which the full child does not divide
Y+1. Retain the path from r through the row sending w, including
both ends. Set

    N=L Y,       P=L(Y+1) ∏_{v on path}(1+1/X_v).

The factor L supplies the missing copies at r. Every successive
child divides its parent's successor in full. Hence P is an
integer divisible by the entire payment to t, and N<P≤4N.
The sending row has full power at least 2^w−1. Every preceding
path row is at least as large, since all are odd. Also
L(Y+1)≥X_r. Bounding one minus the reciprocal product gives

    0 < (P−N)/P ≤ (H+2+2L) 2^(−w).

Indeed each path factor costs at most 2^(−w), while
X_r+1≥2^w and L(Y+1)≥X_r give 1/(Y+1)≤2L·2^(−w).

Apply abc to N+(P−N)=P after division by g=gcd(N,P).
The log radicals of the three reduced terms are at most
log s+log L, log(P−N)−log g, and log P−w+log t respectively.
The residual term −η log g is favourable. We obtain

    2w ≤ (1+η)log P + log s + log L + log t
          + log(H+2+2L) + O_η(1).

Since log P≤d log s+log L+2, log s=o(H), and L≤e≤H, this
proves (3) by taking η arbitrarily small. No bound on the number
of copies in X_r was imposed.

For a first child r put d=ord_r(s)/2. Then d|e and e/d is odd,
so a proper order has d≤e/3. By (3) it can carry no exit of
weight exceeding H/6+o(H) to a prime of log size o(H). In
particular both the half and quarter payments require full order.

## An odd divisor would leave too little room

Suppose m>1 is fixed and odd, and m|e along a subsequence.
Let Y=s^(e/m) and K=ceil(log m). For every first child r|Y+1,
(3) with d=e/m bounds any of the first K exits passing through
it by H/(2m)+o(H). But

    1/(2m) < 2^(−K) < 1/m,

because m is not a power of two. None of the first K exits can
therefore pass through any of these children. Nor can they be
direct exits.

The product of the full powers at all other first children divides
(X+1)/(Y+1), since their bases are coprime to Y+1. In particular
a child sharing a base with both factors is excluded in full.
Equivalently, if one assigns the entire shared powers to the
Y+1 side, the extra factor is at most m by lifting over all odd
shared bases, and the valuation at 2 is unchanged for odd m.

By cancellation in the disjoint subtrees of the other children,
their total exit weight is at most

    log((X+1)/(Y+1)) + 1 ≤ (1−1/m)H + O(1).

Yet the first K exits already weigh (1−2^(−K)+o(1))H, strictly
more. This contradiction proves the finite-rank assertion.

## Exhausting the primitive part

At any fixed rank i, (3) with d=ord_r(s)/2 implies that the
odd integer e/d is bounded along the sequence. Every fixed odd
divisor greater than one is eventually excluded, so d=e.
For each fixed k the primitive first children together must
therefore have total log height at least

    Σ_{i≤k} w_i − 1 = (1−2^(−k)+o(1))H.

This uses the union of their subtrees, counting a first child
only once even if several ranks pass through it. Let k grow
after taking the limit. Removing repeated copies costs o(H) by
the first abc estimate. All these distinct primes divide Φ_(2e)(s),
whose log equals φ(2e) log s + O(1) by Möbius inversion, since
Σ_{j≥1} |log(1−s^(−j))| is uniformly bounded for s≥2.
This proves the first limit in (2). The second follows from
φ(2e)/e=∏_{l odd prime, l|e}(1−1/l).

The argument is an asymptotic restriction on the proposed
geometric pattern. It does not exclude that pattern for all
exponents or establish finiteness.
