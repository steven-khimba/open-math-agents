# Large exponents force unbounded supplier entropy per bit

**Conditional draft for Erdős 1052.** Uses the short proof in
[Path4](Path4.md) and [SaturatedPaths](SaturatedPaths.md), including
the truncated Vojta input. These external inputs have not been
independently verified. The entropy and circulation calculations
are elementary. All logs are binary.

Take a unitary perfect n. Include the binary row. Put

    X_v=v^e_v,     H_v=log X_v,      N=Σ H_v=log n,
    w_uv=ν_v(X_u+1) log v,
    A_u=Σ_v w_uv=log(X_u+1),      J_v=Σ_u w_uv=H_v+[v=2].

For the positive edges define total weighted supplier entropy

    E_in=Σ w_uv log(J_v/w_uv).

**Claim.** For every κ>0 there is an absolute C_κ such that

    E_in ≥ κ log n − C_κ log rad(n).                              (1)

More precisely, if any sets of rows whose minimum exponent tends
to infinity carry a positive fraction of log n, then E_in/log n
tends to infinity. There is no cap on size, depth, splitting or
number of cycles. Compared with [StrictGlobalEntropy](StrictGlobalEntropy.md)
this allows an arbitrary coefficient for the full graph. The earlier
fixed coefficient also works on smaller sets of split vertices,
where the present proof does not give (1).

## Short segments

For fixed L and 0<τ<1 there exists an integer D such that no
directed walk of length from 1 to L between two rows of exponent
≥D (possibly the same row) has both properties below.

* Each edge u→v has H_v≥τ H_u.
* The final edge into the destination v pays at least τ J_v.

To prove this suppose the endpoint exponents both tend to infinity.
Pass to fixed length and fix each exponent or let it diverge. Start
again at the last diverging exponent before the destination. Erase
loops among the remaining internal vertices. Their exponents are
fixed, so they differ from the endpoints and the final edge remains.

Write P=p^f for the new start and H=f log p. Along this suffix
all heights are comparable with H. Indeed each internal vertex has
base log at most its predecessor's height plus one, and has bounded
exponent. At the final vertex use the large payment instead.
The lower bounds follow by multiplication of τ along the path.
In particular the final base q has log q=o(H).

For q distinct from p, apply SaturatedPaths with small prime set
{q} starting at P. Each internal power divides a bounded power
of the preceding successor. The final q-part of the last successor
must have log o(H), a contradiction. This includes a single step.
For q=p, a single step is impossible. The following extension of
Path4 excludes the remaining case.

### A moving starting prime

On the suffix from p back to p let the internal primes be
x₁,…,x_l with fixed exponents b_i. All log x_i are comparable
with H, so these primes are odd eventually. The final condition
is ν_p(x_l^b_l+1)≥c f for fixed c>0. Use the short route in
Path4 with scale H, starting coordinate P, small field k at that
scale and valuation v=lim ν_p/f.

For clarity, P has radical of log o(H), and the starting line
with its two axes is saturated. The valuation is trivial on k
and the centre is generic on P=0 over k. The moving-prime
justification is in [SaturatedPaths](SaturatedPaths.md#the-starting-prime).
Use subdivisions T=p^floor(f/m) with fixed m. Then P=c₀T^m
with c₀=p^(f mod m) positive in k, and v(T)=1/m. The same
holds at every refinement. Only positivity, support of log o(H)
and membership in k are needed of these constants. At a first
algebraic step over k(T), the curve proof and étale classification
give a parameter t with t^r=c₁T for c₁∈k*. Dividing t by
p^floor(f/(mr)) leaves an element whose r-th power is small,
hence itself small. The factor proof on the subdivided line is
unchanged. With independent prime coordinates already present,
the proof over the older field in Path4 uses the newest prime
and its two axes and makes no reference to the original base.

Thus at each algebraic step the new prime is a polynomial in
the latest independent coordinate or in T, dividing the previous
shift up to a small scalar. The univariate shifts are initially
1+c₀T^m and subsequently 1+F^b for a prime polynomial F or a
fresh coordinate. Positivity on the nonnegative axis propagates
as in Path4. At the end x_l has either positive residue in the
ordered copy of k or transcendental residue over k. Neither can
satisfy x_l^b_l+1=0 in the residue field. This proves the
short-segment assertion conditionally on that argument.

## Counting disjoint segments

Let S be any subset of the vertices of exponent ≥D. Write

    F_τ = Σ_{H_v<τ H_u} w_uv,
    G_τ = Σ_{v∈S, w_uv<τ J_v} w_uv.

Then

    Σ_{v∈S} H_v ≤ F_τ + G_τ + 1 + (N+2)/(L+1).                    (2)

Make the graph balanced by adding separate auxiliary edges from 2
to each v of weight A_v−H_v. Their sum is exactly one, also when
a loop at 2 is counted. Now incoming and outgoing totals both
equal A_v+[v=2]. Decompose the real weights into cycles by taking
a directed cycle and subtracting its smallest edge weight each
time. Split every cycle meeting S into consecutive segments
between visits to S, allowing a full cycle for a single visit.
Each segment contributes its weight once to the mass visiting S.

Segments of length greater than L cost at most (N+2)/(L+1)
in total visiting mass. Charge shorter segments using any
auxiliary edge to that edge. Every remaining segment either
has a height decrease counted by F_τ or its final edge is counted
by G_τ. The charges are disjoint within each cycle. This proves
(2) even when different cycles use a common vertex or edge.

A version for any fixed k follows by retaining just the k largest
incoming payments per v in S. Their total is at most

    F_τ + kτ(N+1) + 1 + (N+2)/(L+1).                              (3)

Indeed count only segments ending with a retained edge and charge
the small final edges by at most kτJ_v each.

## Entropy

Let E_out=Σ w_uv log(A_u/w_uv). The difference E_out−E_in is
Σ A_u log A_u−Σ J_v log J_v, hence has absolute value at most
2(log(N+1)+2) by comparison to Σ H_v log H_v and the two unit
increments. As w_uv≤J_v≤2H_v, each bit in F_τ costs at least
log(1/(2τ)) in outgoing entropy. Each bit in G_τ costs at least
log(1/τ) in incoming entropy. For τ<1/2 we obtain

    2 E_in ≥ log(1/(2τ)) (Σ_S H_v − 1 − (N+2)/(L+1))
              − 2(log(N+1)+2).                                      (4)

For a sequence of sets with minimum exponent diverging and
Σ_S H_v≥δN, take L>2/δ. After the lower limit in N, τ can be
arbitrarily small. For (1) take L=3, log(1/(2τ))=4κ+8 and
all vertices of exponent at least the resulting D. Their total
height is at least N−D log rad(n). Absorb the logarithmic error
using the spare linear term and log rad(n)≥1. This yields (1).

In particular, if every row has at most k suppliers, then for
each ε>0 all but ε log n bits of height lie on bounded exponents
(the bound depends on k,ε), since E_in≤(N+1)log k. The same holds
when the weighted mean of the logs of the supplier counts is
bounded. The input does not establish such a bound for unrestricted
unitary perfect numbers. Numerous tiny incoming payments, or
large height decreases followed by redistribution, remain possible.

## A shorter proof of (1) with a growth rate

For (1) alone the fixed-loss rational abc input in [Height](Height.md)
suffices. Write R=log rad(n). As N/R tends to infinity,

    E_in ≥ (1−o(1)) N log(N/R).                                    (5)

Indeed retain only edges of multiplicity exactly one. Let M be their
total weight. Each row's loss from log(X_u+1) to log rad(X_u+1)
is bounded by η A_u + log u + Z_η by abc. Each omitted payment
costs at most twice its contribution to that loss. Thus

    M ≥ (1−2η)(N+1) − 2(1+Z_η)R,

using the number of vertices ≤ R. Take η arbitrarily small after
passing to the limit to get M/N → 1. Let m_v be the number of
retained suppliers at v. The retained part alone contributes at least

    Σ_v (log v) m_v log m_v ≥ M log(M/R),

by convexity with 0 log 0 = 0. This proves (5) and hence (1), by
absorbing bounded N/R in C_κ. Also for any fixed k the top k
suppliers per column together pay at most N+1−M+kR = o(N)
in this regime. These statements require no control of path lengths.

This proof gives no divergence when N/R stays bounded. In that case
payments with multiplicity greater than one can absorb a positive
fraction of N in the estimate, which is where the short-segment
result above adds information.

[Finite checks](check_entropy5.py) verify the implications (2)–(4)
on the [five examples](entropy5.log) for all nonempty subsets,
L=1,…,5, τ=1/2,1/3,1/8 and k=1,2,3 when the short-walk premise
holds. The premise is tested by integer comparisons, the log bounds
numerically. These tests do not check the asymptotic inputs.
