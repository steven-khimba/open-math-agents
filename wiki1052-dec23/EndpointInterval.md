# A sharp interval for the last payment on a return path

Write X_v=v^ν_v(n) for a unitary perfect n. Start at any prime p
in n with e=ν_p(n), N=e log p. Logs are binary. Take any paths
back to p with nonempty odd interiors, distinct bases across and
within interiors, and no internal p. Every edge carries the entire
part of X_v+1 supported on its target. Let J sum the logs of the
ratios of full interior powers to incoming payments. Write

    X_last+1 = u p^h,   p ∤ u,   H=h log p,
    B=N+1_{p=2}−∑H+2J.

## Result

Fix 0<δ<1/2. Count the odd primes r≠p up to N^δ that receive
payments from at least N^(1/2−δ) different simple odd primes
(primes occurring once in n). If there are at most k such r for
a fixed integer k≥0, put l=k+1_{p odd}. Then uniformly

    B ≫_{k,δ} √N (log N)^(1/(2l+2)).                               (1)

For p=2, k=1 this raises the log exponent from 1/6 to 1/4.
It applies to the largest payment per branch of every spanning
tree rooted at 2, using J on just the selected paths. A bound on
the total number of split odd primes suffices. For odd p this
also controls returns that take arbitrarily many steps with
arbitrary extra inputs.

**Near equality.** If k≥1 and B is at most a fixed multiple of the
right-hand scale in (1), all k eligible odd primes must occur and
be bounded in terms of that multiple, k and δ alone. Write
L₀=(log N)^(1/(l+1)). Each of the k primes has exponent ≫√(N L₀).
In fact ≫√(N/L₀) different simple endpoints each supply **all k**
of them with at least a constant times L₀ copies each.

This is a restriction on a hypothetical family. The hypotheses do
not limit either the number of eligible primes or B in general.

## One endpoint per cofactor in each class

Use the [path compression](PathSpacing.md#compressing-a-path).
When all interior vertices have whole input, write their full
powers in order as Q₁=X,...,Q_s, so Q_i+1=o_i Q_(i+1) for i<s,
with o_i even. Start at P=1, R=2. At each internal link in order
replace P by Po_i and R by R+Po_i, using the old P on the right.
As in [PathDivisors](PathDivisors.md), substitution gives

    X−1=P u p^h−R,      P<R≤2P.

The inequalities persist since o_i≥2. The class parameter of
[EndpointSupply](EndpointSupply.md#capacity-for-a-fixed-u) is
z=P u p^h/R. Consequently

    z < Q_s+1 ≤ 2z.                                                (2)

At fixed z and u there is **at most one** h, since successive
values of u p^h grow by at least two. The open lower endpoint
matters at p=2. Thus two such paths would share their last full
power, impossible. The argument allows all lengths and all even
internal multipliers, including odd factors. It saves the previous
factor 1+2L in the class count.

## A bound on the weight carried by any one u

For absolute constants c₀,c₁>0, take 1≤L≤c₀ log N and suppose
B≤c₁√(NL). We show that a subcollection of total H at least N/2
has simple interiors, u≤2^L and, for every fixed value of u,

    ∑_{that u} H ≪ N L / log N.                                   (3)

Use v=log(4AC) from PathSpacing, where A multiplies the remaining
outputs after removing path edges and C multiplies the extra inputs.
Then ∑v≤3B+O(1). Remove paths with H≤Rv where in this paragraph
R=√(14N/L). These lose at most R(3B+O(1)). The remaining paths
satisfy H²≤14Nv, so v<L, u≤2^L and H<√(14NL). Remove also the
paths with any repeated interior prime, at total cost
O(B√(N/log N)) by [SimplePaths](SimplePaths.md). Both losses
together are at most N/4 for sufficiently small absolute c₀,c₁
and large N. We began with ∑H≥N−B. The remaining paths now
have whole inputs and satisfy (2).

Let 2d be the order of p modulo the first prime X. Then d divides
e with odd quotient c=e/d, X divides p^d+1 and X≡1 modulo d.
The [path collision](PathSpacing.md#collision-and-spacing) with
exponent d gives H²≤14Nv/c, so

    H < M_c=√(14NL)/c,       d log p > Nv/L.

Here and above the collision is unchanged in binary units.
As log p≤H and L≤c₀ log N, we have d≥N^(1/3) eventually.
At fixed c, write A=P u. Then A p^h≡R modulo d and both A,R
are at most 2^L. For two paths with h₁≥h₂ we have

    A₁ R₂ p^(h₁−h₂) ≡ A₂ R₁ mod d.

If the classes differ, the two integers differ. The second is
smaller than d, hence the first is at least d. For c₀≤1/100 this
forces H₁−H₂≥(log N)/4. At fixed u each class occurs at most
once by (2). Therefore its total across all c for this u is at most

    ∑_{c≤e} M_c(1+4M_c/log N)
        ≪ √(NL) log(2N) + NL/log N ≪ NL/log N.

This proves (3). It also shows that ≫(log N)/L distinct cofactors
are needed. Discarding all cofactors used fewer than
2^(−L)√(N/L)/100 times costs less than N/20 in weight, so the
same lower bound on their count applies even with this frequency
requirement.

## Applying the cofactor count

Take c₀ also below δ/2. If an odd prime dividing a surviving u
is ineligible, it is ≤2^L≤N^δ and receives payments from fewer
than N^(1/2−δ) simple odd suppliers. Removing all such paths
costs at most

    2^L N^(1/2−δ) √(14NL) = o(N).

The remaining mass is at least N/3. Its cofactors are supported
on at most l primes, including 2 when p is odd. There are at most
(1+L)^l choices. Set L=c L₀ with c>0 sufficiently small depending
on k,δ. By (3) the total is O((1+L)^l NL/log N), less than N/3
for this c and large N. Thus B>c₁√(NL), proving (1).

For near equality take L=C L₀ with C sufficiently large to
ensure B≤c₁√(NL). Since k≥1 this still satisfies the upper
cutoffs on L. Now ≫L^l different u are required. If the allowed
set of primes is S we have at most

    ∏_{r∈S} (1+L/log r)

choices. Hence |S|=l and each log r is bounded, since all other
factors are at most 1+L. For each r there are O_l((1+αL)L^(l−1))
products with fewer than αL copies of r. By (3), taking α>0
sufficiently small in terms of C,l leaves at least N/4 weight
with at least αL copies of every prime simultaneously. Divide by
the maximum H to get the claimed number of endpoints. Incoming
valuations add by ∏(X_v+1)=2n, proving the exponent bound.

## Verification

The [Lean proof](EndpointInterval.lean) covers the interval
induction and uniqueness at fixed cofactor for every base p≥2
([axioms](EndpointInterval.log)). The [integer tests](check_endpoint_interval.py)
cover even multipliers, collisions with different exponents and the
sharp upper endpoint ([output](endpoint_interval.log)). The
asymptotic deductions and imported path estimates are written proofs.

    bash check_endpoint_interval.sh
    python3 check_endpoint_interval.py
