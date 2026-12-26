# A bound on every run, including components with cycles

Let n be unitary perfect. Write X_v for the full power of the prime
v in n, t_v=v₂(X_v+1) and a=v₂(n). Logs are binary. Take any subset
H of the odd primes of n. At each v in H pool all incoming v-parts
from outside H, including from 2, into I_v. Keep internal parts separate.
Choose any nontrivial part M_v, allowing the pool. Define

    J_v = X_v/M_v,
    X_v+1 = 2^t_v U_v ∏_{chosen children w} M_w.

A chosen child is an internal recipient choosing v's payment. Thus
U_v is the product of all odd payments leaving H or unselected at
internal recipients. A regular vertex has J_v=U_v=t_v=1 and one
chosen child. Let h_i be the lengths of all maximal nonempty runs
of regular vertices, counting even those outside the trees rooted at
selected pools. Write β=0.36937. Define

    L = ∑ h_i^β + ∑_{v in H} (log I_v)^β,
    R(γ) = 1 + ∑_{v in H} [(log U_v)^β + (log J_v)^γ]
             + ∑_{v in H, t_v≥5} t_v^β.

**Result.** With [base-2 Artin density](ArtinForest.md#inputs-and-provenance)
there are two versions, uniform in n, H and the selections.

* Using rational abc as in [ForestMoment](ForestMoment.md), L ≪ R(β).
* Without abc, L ≪_γ R(γ) for every fixed 2β<γ≤1. For example
  γ=0.74 works. This uses the classical bounds of Matveev and Yu
  specified below. In particular it recovers the 0.36937 exponent
  in both [RunThreshold bounds](RunThreshold.md) without abc, since
  every positive log in these sums is at least one.

The first version charges a payment of m bits only m^β, even for
many separate large payments. It also charges all long runs on the
left. For example r distinct runs each of length at least l require
R(β) ≫ r l^β. A single payment of m bits contributes only O(m^β)
even when counted at both ends. Large or numerous exceptional values
are still allowed.

## Uniform modulus by excluding two squares

Use c=0.53949, s=1.927, K=2^64. Fix a large real T independent of n.
Set m=⌊T⌋, d=⌈5 log(4m)⌉. For any regular run of length h≥T let
y be the payment immediately below it. The run values read upwards
are 1+2^j(y−1) for 1≤j≤h. They are powers of distinct odd primes.

For each odd prime p≤m−d with 2 primitive modulo p, either y≡1
modulo p or p occurs as a base at an index d<j≤m. Indeed the
interval contains a full period of powers of 2. At any such hit
p^e, e must be even since 2^j divides p^e−1 and p≤m. By lifting,

    2^j ≤ (p−1)(p+1)·2e,

so e>2m for large m. There are at most two hits. Otherwise two
indices have the same parity and their corresponding squares u²,v²
satisfy v²=1+D²(u²−1) with D=2^((j₂−j₁)/2)>1 and u>D. The right
side lies strictly between (Du−1)² and (Du)².

Consequently any two such runs have both endpoints (top payment
and payment immediately below) congruent to 1 modulo a common odd
Q with log Q≥cT. Take the product of the primitive-root primes
in the range, omitting at most four exceptions. Their total loss is
at most 4 log m, and the density estimate gives the assertion for
every T≥T₀ with **absolute** T₀. Applying it with T=h to a single
run gives log y≥ch. This avoids any upper bound on the exponents
in n.

## Costs with a cutoff

Write E_v=2^(t_v−1) U_v, w_v=1+log(E_v J_v). Set

    F(x) = ∑_i min(h_i,x) + ∑_{irregular v} min(w_v,x).

An all-regular cycle is impossible by strict decrease of X along
its edges. Each run ends just above an irregular vertex, and
different runs end above different vertices since indegree is at
most one. For T≥T₀ remove runs of length ≥T and form their graph
of first subsequent removed runs, stopping on each path at the first
such run, including a return to the start. The intervening pieces
are disjoint since every vertex has at most one parent. A cycle
reachable from a removed run must contain that run, so no cycle
lies within its piece. This also applies to the graph obtained by
stopping at any set of marked vertices below. Components without
a stop need not be counted in the pieces.

Let b be the weight within a piece. For a unary piece call it
cheap if b<cT, and write S(T) for their number. The telescoping
inequalities of [RunThreshold](RunThreshold.md#a-telescoping-inequality)
hold unchanged, including for self-loops. Every child potential
is spent at most once. Persistence up to min(sT,h,k) for a parent
of height h and one child of height k holds for the same reason.
The charge plus the parent's potential never exceeds 2sT before
multiplication by c. Hence the piece weight can be capped at 2csT.
For a leaf use b≥ch from the closed subtree bound and the uniform
modulus. For one child the uncapped amount required from (3) of
RunThreshold is at most csT. Capping each irregular vertex instead
of the entire piece can only increase the available amount. Thus

    c ∑ f_T(h_i) ≤ ∑_{irregular v} min(w_v,2csT)
        + ∑_{h_i<T} h_i + cT S(T) + c ∫_T^{sT} S(u) du,             (1)

where f_T(h)=min(2sT,h)+min(sT,h)−2sT for h≥T and zero otherwise.

In the abc version, the [marked-region argument](ForestMoment.md#why-cheap-split-pieces-are-sparse)
gives

    KT S(T) ≤ 2 F(KT).                                             (2)

Indeed the proof there needs only sufficiently large T and the
common modulus. In the marked graph the number of branching marks
is at most the number of leaves by the indegree bound, even with
cycles. In a unary region the next mark may be the starting mark.
The excluded endpoint is still counted via its own cheap piece.
The affine identity along this path remains valid with repeated
endpoint, and the abc estimate explicitly allows common factors.
Each region boundary is at an irregular vertex. Within a region
of weight at least KT, capping each whole run and each irregular
weight separately at KT preserves that lower bound.

## How to replace abc

We use [Bugeaud, Estimates for linear forms in logarithms, Theorems A and G](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=6).
For positive rational inputs of degree one, Matveev's estimate
(Theorem A, pp. 1–2) bounds the negative log of a nonzero absolute
linear form in at most three real logarithms by a constant times
the product of the log heights (each raised to at least 1) times
log(3B), for coefficients of absolute value ≤B. Yu's estimate
(Theorem G, p. 6) gives, for an odd prime p and odd integer d≥1,

    v₂(p^e−d) ≪ log p · log(2d) · log(3e)      if p^e ≠ d.         (3)

Use p^e d^(−1)−1 at the place 2, omitting d when it equals 1.
The valuation is unchanged since d is odd. Neither use requires
multiplicative independence.

### The value obtained on substituting one

On the path of a cheap piece, each upward map is
x ↦ (C_v x−1)/J_v with C_v=2E_v times the product of payments
to side children. Compose from the next run's top payment Y to
the present piece's first payment X. Write

    D X = A Y − B,        A=∏ C_v,     D=∏ J_v.

By charging side subtrees, log(AD)≤b<cT. Moreover B≥0 and
B+D≤AD. Start at (1,0,1) and update (A,B,D) to
(C_v A,C_v B+D,J_v D). The inequality follows from C_v≥2,
J_v≥1 and A≥1. Since X and Y are 1 modulo the common Q,
Q divides A−B−D. Its absolute value is less than AD<Q.
Consequently

    A−B=D.                                                        (4)

Thus substituting 1 at the bottom gives 1 at the top. Some J_v
must exceed 1. Otherwise some C_v exceeds 2 by maximality and
the substituted value strictly increases above 1.

Let U be the lowest such split vertex, p its base. On substituting
1, its full power becomes a positive odd integer d since all lower
maps have J=1. Crucially **d≤D**. Start at 1 at the top using (4)
and descend by x ↦ (J_v x+1)/C_v. If 0<x≤R with R≥1, the next
value is positive and at most J_v R. Just before descending at U,
multiply by J_U to bound its substituted full power. This proves
the claim even with many short regular runs in the piece.

For the next run of length h≥T, Y=1+2^h(y−1) with y>1.
The composition up to the full power at U has integer slope,
so p^e−d is positive and divisible by 2^h. Since p divides J_U,
(3) implies

    T ≤ h ≪ (log D)² log(3e).                                    (5)

### When the exponent itself is enormous

Take β/γ<λ<1/2. Pieces with log D≥T^λ
number at most

    T^(−λγ) ∑_{v in H}(log J_v)^γ,                                (6)

by disjointness and subadditivity. In all remaining cheap pieces
mark U as above. By (5), log(3e) ≫ T^(1−2λ).

Form the graph of first subsequent marks. Any leaf region has
weight at least log X_U, by iterating the row upper bounds from U.
For a unary region of weight r let W be the first split vertex
strictly after U up to and including the next mark. Its payment
is q^f. All intermediate J are 1 and the side subtrees are in the
region. Thus

    p^e = A' q^f − B',     1≤B'<A',     log A'≤r.

If r<KT, then log p≤r and log q≤max(r,cT), using the next cheap
piece if W is its mark. Put H'=log(p^e). Then e,f≤H'+1 since
q^f≤p^e. The positive form ln A'+f ln q−e ln p is at most
B'/p^e. Theorem A therefore gives

    H' ≤ r + O_K(T³ log(3H')).

This yields H'=O_K(T⁶) using log(3H')≪√H'. It contradicts
log(3e) ≫ T^(1−2λ) for sufficiently large T. Every leaf or unary
region consequently costs at least KT. The same clipping and
counting as in (2) now gives

    S(T) ≤ 2 F(KT)/(KT) + T^(−λγ) ∑_{v in H}(log J_v)^γ.           (7)

No hypothesis on the total height or the number of rows was needed.

## Summation and the original variables

Integrate (1) with weight β(1−β)T^(β−2) from the fixed T₀ to
infinity as in [RunThreshold](RunThreshold.md#integrating). The last
term of (7) costs O_γ(∑(log J_v)^γ) because λγ>β. Every capped
irregular term integrates to O(w_v^β) by splitting at its own
cutoff. The extension to zero for the left side costs O(1) per run,
absorbed by the irregular count. Thus in either case

    [cC−β−2cs K^(−β)] ∑ h_i^β
       ≪_γ ∑_{irregular v} w_v^β + ∑_{v in H}(log J_v)^γ,

with C as in RunThreshold and the bracket positive by the
[exact check](run_threshold_checks.log). Omit the last sum for (2).

To bound the irregular sum, retain an edge exactly when a whole
child takes the entire odd output and t_v≤4. The edges are disjoint
paths by strict decrease and unique supply. A path bottom is either
a row with U_v>1, a row with t_v≥5, a row paying a selected split
child, a leaf of value 3 or 7, or a row paying at least two whole
children. The third type is counted by the number of J_w>1,
since split children have only one selected parent. The last type
numbers at most half the path count by indegree. Hence there are
O(R(γ)) paths. The [modular path argument](TwoSteps.md#a-finite-bound-along-each-path)
bounds the number of retained t_v>1 by O(1) per path with at most
six extra cuts. Along retained edges, irregularity otherwise requires
J_v>1. This bounds the irregular count and the weighted sum by
O(R(γ)) by subadditivity, using γ≥β.

Finally unselected pools divide their respective J_v. Selected pools
start disjoint trees whose log inputs are bounded by their summed
weights. Grouping by whole runs and irregular vertices before taking
power β gives the claimed bound on L.

For all odd primes H, the pool product is 2^a+1 and ∏ U_v divides
G=∏ J_v. Hence a^β≤L. In the version without abc the same strict
coefficient check works at a slightly larger exponent with γ=1.
This absorbs constants to recover [RunThreshold (1)](RunThreshold.md).
The whole-payment argument can already be read with density alone.

## Verification scope

[Lean checks](AllRuns.lean) cover the square obstruction, numerator
bound, fixed-point deduction and downward estimate. [Axiom report](AllRuns.log).
[Finite controls](check_all_runs.py) check the arithmetic and
persistence on directed graphs including cycles. [Output](all_runs_checks.log).
The assembly, integrations and external number theory remain written
arguments. There is no claim of a bound on a.
