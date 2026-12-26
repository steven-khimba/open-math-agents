# Exponent growth after deleting payments

This is a conditional written deduction using the rational abc inputs
of [ScaleLedger](ScaleLedger.md) and [Height](Height.md). The external
proofs and the full deductions have not been independently verified.
All logs are binary.

Let n be unitary perfect, a=ν₂(n) and m=ω(n)−1. For odd primes in
n write X_p=p^e_p, H_p=log X_p and h_p=log p. Draw one edge p→q
for each positive odd payment, with weight ν_q(X_p+1) log q.
Delete any set of these edges of total weight D. Take the strongly
connected components C of the remaining graph, including singletons.
Within C let s_C count vertices and r_C count retained internal edges
minus s_C plus one. Set

    B=a+1+D,    x=log B,    κ=7387/200426,    c=1/(4(1+κ)).

For any component define

    L_C=log max_{p∈C} H_p,    T_C=(L_C−x)_+,
    Q_C(x)=∑_{p∈C} (log H_p − max(x,log h_p))_+.

Here u_+=max(u,0). Thus Q_C(x) measures the exponent contribution
above the scale of the external supply. Uniformly in the deletion,
as m grows, the bound is

    ∑_C Q_C(x) ≤ ∑_C [s_C T_C − (1+κ)T_C²] + o(m²)
                ≤ c ∑_C s_C² + o(m²).                            (1)

In particular the sum of log e_p over the odd primes is at most
m log B + 0.241114 ∑ s_C² + o(m²). This improves the component
coefficient 1/4 of Height and allows the deletion set to depend on n.

There is a second bound, sensitive to the number of edges. Let Z
be the additive constant in the rational abc estimate with loss
1/100. Put

    b=100(B+Z+log(2m)+1),    y=log b.

For every component with r_C≥1,

    ∑_{p∈C} (log e_p−y)_+ ≤ ∑_{k≥0} min((s_C−k)_+,3(r_C−1−k)_+)
                          ≤ 3r_C(r_C−1)/2.                        (2)

Singletons contribute zero. This uses path compression and
successive deletions of minimum-height rows.

## What survives deletion

Use the [inventory argument](Feedback.md#inventory-and-deletion).
Replace each deleted edge by an external supply to its target
and an external loss at its origin, preserving balances. Process
components in topological order. The available log supply starts
at log(2^a+1)+D≤B and cannot increase since each odd row sends
strictly less odd weight than it receives. The original incoming
product I of any C, including the binary source, therefore has
log at most B. For the original outgoing product O including
binary payments we have

    1 < O/I = ∏_{p∈C}(1+1/X_p) < 2.

In particular log O≤B+1. The identities inside each component
below use the original rows, including deleted payments.

## Applying the scale estimate above the boundary

In a component of size s sort the powers increasingly. Write
T_i=X_i+1 and use the reduced suffix ratio L_i/I_i of
[PrimeLedger](PrimeLedger.md), starting with O/I. The local
identities and the potential certificate of ScaleLedger apply
to this arbitrary list. Use m in its cutoff W_i=b_i/(m+2)^4,
in its additive allowance C and in the high-row threshold.
Using a global m keeps the radical errors small even for short
components. For this section b_i is the shifted log denominator
of the ledger, distinct from the constant b in (2).

For the high-base count take a separate abc loss η>0 with additive
constant Z_η. Start at

    z₀=x+O_η(log(2m)),

choosing the allowance large enough that 2^z₀ exceeds
10⁹ C, B+1 and Z_η. For y≥z₀ every prime in the initial
numerator or denominator is already below the threshold 2^y.
The reduced fraction

    L_i/I_i = (O/I) ∏_{j<i} X_j/T_j

shows that log I_i≤B+∑_{j<i}(H_j+1). Its radical, counting
both numerator and denominator, uses only the original boundary
and primes exposed by earlier rows. Any prime of T_i outside C
already divides O. The same potential as in ScaleLedger, with
initial allowance O_η((m+2)2^y), therefore charges only new
primes in C. At any B or E step with W_i≥2^y there are two
such primes. Indeed the current base and a prime of U_i outside
I_i are distinct, and neither can have appeared earlier. Both
belong to the current or a later row, so an earlier occurrence
would still be in the denominator unless cancelled by the
original boundary. That boundary contains no prime this large.

Thus, writing R(y)=#{i:h_i>2^y} and N(y) for the indicated
B,E steps, the high count gives

    R(y) ≥ L_C−y+0.415 N(y)−O_η(log(2m))−s log(1+η).

For z₀≤z≤y≤L_C the initial b_i after scale z is at most
B+C+s(2^z+1). Telescoping the loss through the rows up to y
therefore gives the same interval inequality as in ScaleLedger,
with an error O_η(log(2m)). In the low count the starting
denominator costs x, so l(y)≥y−x+D_{z,y}−O_η(log(2m)),
where D_{z,y} sums the ledger losses over the interval.

Translate the averaging argument of ScaleLedger by z₀.
With ℓ=(L_C−z₀)_+ the triangle saving is κℓ². Each charged
step at u=log H_i costs at most 0.415(u−z₀)_+ and contributes
at least 0.415(u−z₀−4 log(m+2))_+ through the high count.
The discrepancy is O(s log(2m)). The omitted interval from
x to z₀ costs at most s(z₀−x). Also T_C≤s+O(log(2m))
by the doubling bound on the shifted denominators. Consequently

    Q_C(x) ≤ s T_C − (1+κ)T_C²
              + O_η(s log(2m)+log²(2m)) + s T_C log(1+η).

This holds also when L_C≤z₀ by Q_C(x)≤s T_C and T_C=O_η(log(2m)).
Summing the errors over at most m components and letting η
decrease after taking limits proves (1).

## Compressing paths with one incoming and one outgoing edge

In a nonsingleton component keep only the internal edges u→v
for which u has exactly one retained internal outgoing edge
and v has exactly one retained internal incoming edge. These
edges form disjoint directed paths, allowing isolated vertices,
unless the entire component is a directed cycle. In that case
r_C=1 and the [peak bound](Feedback.md#inventory-and-deletion)
gives max H_p≤2(B+log(2m))<b.

On any retained path take a segment from p to q with distinct
endpoints. At each step u→v write M for the payment and put

    X_u+1=A M,    X_v=J M.

The other factors A and J come from the component boundary or
deleted edges. Along the segment their respective log sums are
at most B+1+D and B+D, since each corresponding payment is
counted at most once on each side. Thus the log of the product
of all A and J is at most 4B+1. Iterating J(X_u+1)=A X_v gives

    P X_p + R = Q X_q,    P=∏J,    Q=∏A,    1≤R≤m P Q.

Indeed the constant term is a sum with at most m terms, each
a product of a subset of the factors. Moreover H_q≤H_p+4B+1
by the same identity or the step sizes.

If both endpoint exponents are at least three, apply abc to
this last equation, charging R in full and using the combined
radical of the other terms. The common gcd divides R. We get

    0.99 H_p ≤ H_p/3 + H_q/3 + log(PQ) + log R + Z.

This gives H_p<b. Hence each path contains at most one vertex
with H_p>b and e_p≥3. Every positive term in (2) needs both
conditions, since h_p≥1 and y>1.

To count paths write r=r_C, s=s_C, let u,v count vertices of
outdegree and indegree at least two, respectively, and let j
count edges from the former set to the latter. The number of
edges removed is 2(r−1)+u+v−j. The remaining graph is a path
forest for r≥2, hence has r−1+u+v−j paths. Since u,v≤r−1
this is at most 3(r−1).

## Counting the paths at successive scales

Start at C with incoming budget B₀=B for the modified graph.
At each stage k remove a minimum-height vertex from every
current component and take the strongly connected components
of each remaining induced graph separately. A singleton simply
disappears. For a parent with modified incoming weight ≤B_k,
the original cut identity gives minimum height ≤B_k+log(2m).
The deleted vertex sends at most that much weight to the
remainder. Processing the child components in topological order
within this parent therefore bounds each child's modified incoming
weight by

    B_(k+1)=2B_k+log(2m),    B_k≤2^k(B+log(2m)).

Here the modified incoming weight includes **all** transfers from
outside the parent in the modified graph. The original boundary
of each child still costs at most B_k on entry at stage k and
at most B_k+1 on exit. All originally deleted edges within a
child have total weight at most D≤B_k. The path argument thus
applies with B_k in place of B, so the number of vertices of
exponent ≥3 and height >2^k b in a component of rank r'≥1
is at most 3(r'−1). This also holds for a cycle by Feedback
applied with the new incoming budget. Singletons contain no
such vertices. Every vertex removed before stage k has height
below 2^k b.

The sum of the ranks of the children of a nonsingleton is at
most the rank of the parent minus one. Their cycle spaces use
disjoint edges, and a cycle through the removed vertex is
independent of them. Consequently the sum of (r'−1)_+ drops
by at least one whenever it is positive. At stage k it is at
most (r−1−k)_+. Integrate the count of exponents with
log e_p>y+t over t≥0. On k≤t<k+1 these vertices have
H_p>2^k b and e_p≥3. Their count is at most 3(r−1−k)_+.
There are also at most (s−k)_+ surviving vertices since at
least one is removed at every nonempty stage. Summing gives (2).

The same proof bounds Q_C(y) restricted to e_p≥3. Each
remaining exponent costs at most one bit, so Q_C(y) is bounded
by the first upper bound of (2) plus s_C.

## Consequences for large products

Suppose log a=o(m) and ∑ log e_p≥λm² for fixed λ>0.
For any 0<ε<λ, delete **any** edges of total weight ≤2^(εm).
Equation (1) forces a component of size at least

    ((λ−ε)/c−o(1))m.

Also (2) forces some component with cycle rank at least

    ((λ−ε)/(1.5−√3/2)−o(1))m.

Indeed the first upper bound of (2) is at most s plus the
integral of min((s−t)_+,3(r−t)_+) for t≥0. The integral is
s²/2 for r≥s, 3r²/2 for s≥3r, and
3r²/2−(3r−s)²/4 otherwise. Dividing by sr for r>0 gives
at most 1.5−√3/2, by the arithmetic-geometric mean inequality
in the middle range. Summing and using ∑s_C=m gives the claim.

These need not be the same component. In particular any partition into
two sets both larger than (1−(λ−ε)/c+o(1))m must have
more than 2^(εm) weight crossing in **each** direction,
by deleting just one direction. For a sequence approaching
the coefficient c, every partition with both sides of
positive proportional size therefore has exponentially large
payments across it in both directions.

The exact boundary and exposure bookkeeping was checked on
all 1,035 edge deletion choices in the five known examples,
covering 11,293 suffix steps. These checks do not test the
asymptotic inequalities. The estimates leave open growth
with a smaller exponent product and do not bound m.
