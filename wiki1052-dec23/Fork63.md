# Two parity-separated expansions at a quarter return

Assume entropy equality as in section 1 of [EntropyGap](EntropyGap.md),
with A/a→∞. Use H=A/2 and consider the **physical** cycle of
[Pair62](Pair62.md). Each selected edge pays its whole valuation.
The rows are distinct and in cyclic order, with

    X_i=U_i D_i,    X_i+1=C_i D_{i+1},    D_{k+1}=D_1.
    log D_1∼H,  log U_1=o(H),  log X_k∼2H,  Σ_{i<k} log C_i=o(H).

All logs are binary. The number of rows may grow.

**Claim.** Such a cycle must have unboundedly many substantial
extra inputs in the following precise sense. For each fixed n,
the nth largest log U_i divided by H has positive liminf (pad by
zeros). The path supplying the quarter payment also has at least n
side multipliers with that property. In particular no bounded-length
cycle of this type can occur. We do not assume the no-large-edge
conclusion of section 2 of EntropyGap.

## The second path

Use H units in all flow comparisons. The cycle heights are ≥1−o(1)
by telescoping. Its extra inputs have total 1+o(1). By Pair62 there
is a unique extra payment r with log r∼H/2 entering row j≥2.
Write U_j=Lr, log L=o(H). All remaining individual extras have
weight ≤7/16+o(1) by the pair bound. Every positive limiting extra
fills its source, so its source has limiting height at most 1/2.
At each fixed good cut in (1/2,1) the cycle extras exhaust the
entering weight 1+o(1), by the small-input bound of EntropyGap.
Take a diagonal good cut just below 1/2 with entering weight
1/2+o(1), keeping the supplier of r above it. The extras other
than r exhaust this cut as well.

At off-cycle rows above that last cut the sum of all inputs other
than the largest is o(1). Indeed a second input bounded below
would imply all significant inputs are upward and fill their
sources. For a limiting target height in (1/2,1], a significant
such edge crosses a fixed exhausted cut between 1/2 and the target.
At height 1/2 it crosses the diagonal cut. Above 1, any significant
input from a limiting source below 1 is likewise excluded. Two
remaining inputs must therefore each have weight at least 1,
requiring height 2 and both inputs of weight 1. This last case
needs the following additional cut argument.

At any fixed good cut in (1,2), the cycle alone supplies at
least 2−o(1) from below. Indeed the closing payment of size
1+o(1) leaves the upper part of the cycle, and the other output
of its final row has weight 1+o(1). For this statement one need
not know the targets of the other output. Just balance the subset
of cycle rows above the cut. Inputs into that subset from off-cycle
rows above the cut have total o(1), by the extra-source bound and
the small-input estimate. Extra payments from the final row to
cycle rows also have total o(1) by the same reasoning. Thus the
incoming weight from below is at least log(D_1 C_k)/H−o(1)
= 2−o(1), since log C_k=log(X_k+1)−log D_1∼H. This exhausts the
staircase. This excludes the remaining split. The small-input
estimate now gives the asserted aggregate o(1) bound.

Trace largest parents back from the supplier of r to the cycle.
Exiting below the diagonal cut is impossible by exhaustion and
an off-cycle loop contradicts the subset input bound. Only row k
can start the path since all other cycle multipliers together have
log o(H). Write the intervening rows from bottom to top as

    I_1 y_1+1=m_1 r,   I_i y_i+1=m_i y_{i−1}   (2≤i≤d).

Here y_d divides C_k, all m_i are even, log m_1=o(H),
and I=∏ I_i has log o(H). There is at least one intervening row
because the supplier of r has height 1/2+o(1). Put

    M_i=∏_{h≤i}m_h,   I^{(i)}=∏_{h≤i}I_h,    M=M_d,
    G=Σ_{i=1}^d I^{(i−1)}/M_i.

Then I y_d=M(r−G). Each nonempty partial sum of G has odd
numerator over the displayed even denominator M_i, because only
its last term contributes odd numerator.

## The two integer defects

Let V=∏ C_i, P=∏_{i<j} U_i, Q=∏_{i>j} U_i. The integers

    T=V−P Q L r,     T'=V M/y_d − P Q L I

are positive odd and have log o(H). Indeed V/(PQLr) is precisely
the product of the cycle abundances (1+1/X_i). Multiplying by
the second path abundances gives (VM/y_d)/(PQLI). There are
O(a+1) rows, and the minima of their log heights are at least
H−o(H) and H/2−o(H) respectively. The two denominators have
logs H+o(H) and H/2+o(H). Positivity and the bounds follow by
subtracting one. Direct substitution yields

    T' r = I T + (I P Q L + T') G.                         (1)

Put c_i=∏_{h<i} C_h. The cut computation in [CycleBalance61](CycleBalance61.md)
gives

    B=Σ_{i<j} c_i ∏_{i<h<j} U_h,   S=Σ_{i≥j} c_i ∏_{i<h≤k} U_h,
    T B+P S=K r.

Indeed r divides both D_j and U_j since log D_j≥H−o(H).
The partial composition c_j D_j=P D_1+B and the full composition
T D_1=U_j Q B+S give the divisibility. The numerator is positive
odd (B odd and S even), and at most PQ times 2^o(H). Thus K
is a positive odd integer of log o(H).

Consequently the expansion

    F=S/Q + T B/(P Q)
     =Σ_{i=j}^k c_i / ∏_{j<h≤i} U_h
       + Σ_{i=1}^{j−1} T c_i / (Q ∏_{1≤h≤i} U_h)

has nested odd denominators, in order j+1,...,k,1,...,j−1.
Its relation to G from (1) is

    T' F − K I L G = K(I T + T' G)/(P Q).                  (2)

The right side is at most 2^(−H/2+o(H)) as G≤I.
The two outer multipliers T′ and K I L are odd of log o(H).

## Interlacing the large factors

For an extra factor U_i with i≠j let p be the normalised log
of the product of factors preceding it in F, and u=log U_i/H.
For a path multiplier m_l with l≥2 put b=log M_{l−1}/H,
v=log m_l/H. Truncate F and G immediately before those factors.
After multiplication by their coefficients in (2), the two
partial sums are distinct by odd versus even reduced denominator.
Their separation is at least 2^(−(p+b)H). Their tails are at
most 2^(−(p+u)H+o(H)) and 2^(−(b+v)H+o(H)), respectively.
The errors are uniform since all c_i and I have log o(H) and
the number of terms is O(a+1). Hence

    min(p+u, b+v, 1/2) ≤ p+b+o(1).                         (3)

One can also take all of G, dropping b+v and using b=log M/H.
Thus each u≤b+o(1), since p+u≤1/2+o(1).

The u's sum to 1/2+o(1), with vanishing total in individually
vanishing terms by the small-input estimate at cycle targets.
The v's have the same vanishing-tail property. Indeed the path
multipliers consist of side outputs and powers of two. Total binary
loss is o(1). For any fixed small good threshold t, outputs below t
weigh at most the entering cut weight plus o(1), at most 2t+o(1)
by the staircase and balance. Above t the small-input estimate
applies. Let t decrease to zero. Since some u stays positive,
the full-G comparison forces total multiplier mass bounded below.

Suppose along a subsequence some u bounded below has p→0.
Choose a small fixed ε so the first v≥ε exists and all preceding
multipliers have combined normalised log less than half that
lower bound on u. This is possible by the vanishing-tail property
and log m_1=o(H). Then u>b, v>p, p+b<1/2 with uniform margins,
contradicting (3). Conversely if some v bounded below has b→0,
choose the first u above a sufficiently small fixed threshold
so p is less than both 1/4 and half the lower bound on v. Again
(3) fails. Neither list can have a first substantial jump with
negligible prefix.

If the nth largest term of either list tends to zero on a
subsequence, extract limits of the first n−1 ranked terms.
The remaining terms together tend to zero by the tail property.
The earliest positive-limit term in expansion order (extract the
order as well) would have negligible prefix, a contradiction.
This proves the claim. It still permits two infinite lists of
positive limiting masses accumulating at the start of both
expansions. No unconditional existence of the initial cycle is
claimed.

## Forced jumps at every dyadic scale

In fact for every fixed n≥1, the nth largest u and nth largest v
have liminf at least 2^(−2n−2). This conservative common bound
uses only good cuts strictly below the threshold.

Extract ranked limits in both lists. For any dyadic t≤1/4 the
mass of positive entries strictly smaller than t on each list
is at most t. To see this take a finite selection of such entries.
For u, each substantial constituent payment fills its source in
the limit. Hence these sources lie below a fixed good cut just
below t, up to negligible tails. For v, each substantial constituent
side payment must be downward and fills its target, as the row
already pays the path at least 1/2−o(1) and cannot also fill an
upward payment. Its target is thus below the same kind of cut.
Use the small-input estimate for targets above the cut to handle
vanishing payments, and the negligible binary loss. These cuts
have entering weight tending to t and outgoing weight at most that.
Take increasing finite selections to prove the assertion.

As the u list sums to 1/2, there is some u≥1/4. The full-G
comparison therefore forces total v mass ≥1/4. Now fix dyadic
t≤1/8. Both lists have entries ≥t. Choose the first such entry
in each expansion order, working with ranked limits and extracting
relative orders. There are finitely many entries ≥t and the
vanishing-tail property ensures their limiting preceding masses
p,b are at most t. Since p+b≤2t<1/2, (3) implies

    either u=t and b=t, or v=t and p=t.

Thus at least one of the two first jumps hits t exactly, and the
other list puts its full allowed mass t below threshold before
that jump. The list hitting t has a term of size t and the other
list has total t in smaller entries. In particular at the next
threshold t/2 that other list has some entry in [t/2,t), since
its mass strictly below t/2 is at most t/2.

Hence each list meets [t/2,t] for every such t. Taking
t=2^(−3), 2^(−5), ..., 2^(−2n−1) gives n disjoint intervals
and proves the stated bound.

## Exact dyadic rigidity on both sides

Append one more multiplier m_{d+1}=C_k/y_d to the v list. This is
even. It consists of the remaining output of the final cycle row
after its two selected payments. The total v mass is now 1/2+o(1)
by I y_d=M(r−G) and log C_k∼H. The tail and cut bounds still hold
since these additional side payments cannot be upward in positive
limiting weight (the row already sends one unit to D_1). Inequality
(3) for this last position is just the full-G comparison with an
additional term b+v=1/2+o(1) inside the minimum.

On either list and for each dyadic t≤1/4, at most one positive
limiting entry belongs to [t,2t). Indeed two would use up the
entire allowance 2t strictly below 2t, while arbitrarily small
positive entries also exist. At t=1/4 use the total bound.
If an entry belonged to (t,2t), the total strictly below t would
be strictly smaller than t. The first entry ≥t on that list
would then exceed t (there is no room for an entry equal to t)
and have preceding mass strictly smaller than t. On the other
list the first entry ≥t exists, by its total 1/2 and the cut
bound, and has preceding mass at most t. Thus p+b<1/2, u>b,
v>p, contradicting (3) in either orientation.

No entry can be 1/2 since there are infinitely many positive
entries. Both lists are therefore exactly

    1/4, 1/8, 1/16, ...

in decreasing order of size, since their total equals this entire
geometric sum. In particular the nth largest u tends to 2^(−n−1).
For v excluding the appended entry the nth largest has liminf
at least 2^(−n−2). These are size rankings, not an assertion
about the order along the paths.

## The algebra check

[Exact replay](check_fork63.py) tests both integer defects, the cut
divisibility and the two expansions on 500 synthetic systems, with
12,275 prefix comparisons. Some artificial payments are units.
[Output](fork63.log) tests the identities, not the limiting graph
arguments or the existence of solutions.
