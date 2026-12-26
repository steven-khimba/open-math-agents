# A fixed loss on repeated powers, independent of cycle length

Use natural logs. For each odd prime p of a unitary perfect n write
X_p=p^e_p, H_p=log X_p. Give p→q weight M_pq=ν_q(X_p+1) log q.
All vertices below are odd unless specified. A repeated vertex has
e_p≥2. Write R for their total log height.

**Conditional results.** Assume rational abc and the bounded-degree
abc estimate specified below. There is an absolute constant C with
the following properties.

* For any collection of vertex-disjoint directed cycles, the total
  log height of their repeated vertices is at most C times the
  total missing input on those cycles, measured by summing
  H_q−M_pq on the chosen edges. There is no dependence on cycle
  length or on the number of simple intermediaries.
* For **any** circulation 0≤f_pq≤M_pq, with equal incoming and
  outgoing sums F_p at every vertex,

      Σ_{p repeated} F_p ≤ C Σ_{p,q} f_pq log(H_q/M_pq).            (1)

  Only positive flows are summed. In particular every overlapping
  collection of cycles using only edges that fill at least a
  fraction 1−ε of the target has at most O(ε) of its flow through
  repeated powers, for 0<ε<1/2.
* Put a=ν₂(n), m=ω(n)−1 and let S be the total weighted incoming
  entropy at odd targets, **including** their binary supplies,

      S = Σ_{q odd} Σ_{p including 2} M_pq log(H_q/M_pq).

  Then

      R ≪ S + a log(2m).                                            (2)

  More precisely the binary term can use the entropy at the binary
  target itself plus O(a). Every simple target contributes zero
  to S. In particular if a log(2m)=o(R), a positive fraction of R
  is required in weighted supplier entropy at repeated targets.

This complements [Entropy](Entropy.md), which controls the peak.
It leaves the possibility of substantial splitting and the height
of long chains of simple primes unresolved.

## Input and local lemma

Use the [bounded degree statement recorded by MIT](https://math.mit.edu/~drew/abc-lean/)
under abc_numberField_of_finrank_le, with degree at most four.
For x≠0,1 in K we need only

    h(x) ≪ 1+log |disc K|+Σ_{v in S₀} log N(v),

where h is absolute logarithmic height and x,1−x are units away
from the indicated finite places. We also use the rational form
with exponent 1.01. The statements are external inputs, as in
[DyadicSquare](DyadicSquare.md). The proofs were not rebuilt here.

For any nonempty directed walk define its cost

    L=Σ_{edges p→q} (log C_pq+log U_pq),
    C_pq=(X_p+1)/exp(M_pq),       U_pq=X_q/exp(M_pq).

These ratios are integers and C_pq is even. Each step reads
X_q=U_pq(X_p+1)/C_pq. Thus along any positive-length segment
from X to Y,

    Y=r X+s,       r,s positive rationals of log height O(L).

Indeed use the product of the C's as denominator. The numerator
of r is the product of the U's and that of s is a sum of at most
L/log 2 terms each at most exp(L). Also |log X−log Y|≪L.

**Lemma.** On a walk with three repeated occurrences in order,
all three log heights are O(L). Occurrences may repeat vertices.

If one has exponent ≥3, take it and any other repeated occurrence.
Clearing denominators gives A X+B=D Y with positive coefficients
of log size O(L). Rational abc after reduction gives

    log Y ≤ 1.01(log X/e_X + log Y/e_Y) + O(L).

The common factor divides B, so restoring it costs O(L).
Since the reciprocal exponents sum to at most 5/6 this suffices.

Otherwise let the three squares be X,Y,Z, with Y=rX+s and
Z=tY+u. Take the positive real roots

    A=√X,      B=√(Y/r),      D=√(Z/(rt)).

Then A<B<D. The three differences of their squares are s/r,
u/(rt) and the sum of these, all positive of height O(L).
The field K=ℚ(√r,√(rt)) contains all three roots and has degree
at most four. Its log discriminant is O(L). Indeed take integral
squarefree radicands of log size O(L) by clearing denominators,
discard redundant generators and use the discriminant of the
order on the basis of squarefree products of the generators.

Remove the places above primes in the numerators and denominators
of r,t and the three differences of squares. Their total log norm
is O(L) by the degree bound. Elsewhere A,B,D are integral and all
pairwise sums and differences are units, because the products
of the corresponding sum and difference are units. In particular

    x=(B−A)/(B+D),       1−x=(A+D)/(B+D)

are units there. The bounded-degree input gives h(x)≪L. At the
chosen real embedding 0<x=(s/r)/((B+A)(B+D))≤exp(O(L))/X.
As log(1/x)≤4h(x), this proves the lemma.

## From three occurrences to arbitrary cycles

On any odd edge put

    z_pq=log(H_p/M_pq)+log(H_q/M_pq).

Both terms are nonnegative since M_pq≤H_q and M_pq≤log((X_p+1)/2).
The edge cost satisfies

    log C_pq+log U_pq ≤ 2(H_p−M_pq)+(H_q−M_pq)
                       ≤ 2 max(H_p,H_q) z_pq.

Indeed log(1+1/X_p)≤log(4/3)≤log(3/2)≤H_p−M_pq.
Also |log H_p−log H_q|≤z_pq. Thus any walk from one repeated
occurrence to the second following repeated occurrence has
Σ z_pq ≫ 1. If this sum is below one all heights are within
a factor exp(1) of the first and the lemma gives the claim.

On a cycle start such a walk at each repeated occurrence, winding
twice when there is just one. Each edge occurs exactly twice
if there is any repeated vertex. The local lemma summed in its
original form gives the first assertion because the sum of
H_p−M_pq equals that of H_q−M_pq around a cycle. The normalised
version bounds the number of repeated occurrences by O(Σ z_pq).
Any nonnegative finite circulation decomposes into weighted cycles
by repeatedly subtracting the minimum flow on a positive cycle.
Summing gives (1), since conservation cancels the two endpoint
potentials, giving Σ f_pq z_pq=2Σ f_pq log(H_q/M_pq).

## Restoring the binary row

Set H₂=log(2^a+1). Keep the original edge weights except for
arrows p→2, where we use

    w_p=M_p2−log(1+1/X_p)>0.

Each odd vertex now has total incoming and outgoing weight H_p.
The binary vertex sends H₂ and necessarily receives H₂ as well.
Decompose this circulation into simple cycles. On a cycle through
2, read the remaining odd vertices as a path. All but the last
two repeated occurrences start walks of the type just considered,
and each edge is used at most twice. Thus the number of repeated
odd occurrences is at most two plus O(Σ z_pq) on this cycle,
where z uses the modified weights. On cycles avoiding 2 no
additive term is needed. The total weighted cost of the additive
terms is at most 2H₂.

By conservation we again need only the incoming terms. On binary
arrows, writing A=(a+1)log 2, we have

    w_p log(H₂/w_p) ≤ M_p2 log(A/M_p2) + M_p2−w_p

by log x≤x−1. The error sums to less than log 2, and the main
terms sum to at most A log m by concavity. This proves (2).

## Explicit coefficients for powers above squares using rational abc alone

Define w_p=max(0,1−2/e_p). The following bounds only require rational
abc with arbitrary fixed loss. For each fixed ε>0 we obtain

    Σ_{p on disjoint cycles} w_p H_p
        ≤ (3+ε) Σ_{cycle edges p→q} (H_q−M_pq) + O_ε(1),             (3)

    Σ_p w_p F_p ≤ (4+ε) Σ_{p,q} f_pq log(H_q/M_pq) + O_ε(1).         (4)

Thus on cycles composed entirely of cubes or higher powers at least
1/9−o(1) of the log weight is missing, independently of length. On
cycles with minimum exponent tending to infinity the fraction is at
least 1/3−o(1). The global version is

    Σ_p w_p H_p ≤ (4+ε)(S+S₂) + (a+1) log 2 + O_ε(1),                (5)

where S₂=Σ_p M_p2 log((a+1)log 2/M_p2).

To prove these statements join consecutive repeated occurrences
on a simple cycle, wrapping once if there is just one. For each
such segment with endpoints X,Y let H=log X, J=log Y, let h
be the minimum log height along it and P the maximum. Use L as
above and let U,C be products of U_pq,C_pq along the segment.
Write k for its length. Exactly

    CY=UX+V,       V=UX(∏_{sources i}(1+1/X_i)−1)>0.

The product is at most two, so log V≤log U+H−h+log(2k).
For arbitrarily small fixed η>0 apply rational abc to the
reduced equation, charging the common factor to V. In detail,
if g is the common gcd the radical is at most
UC(V/g) exp(H/e_X+J/e_Y). Thus

    (1−η)log(CY) ≤ L + log V + H/e_X + J/e_Y + O_η(1).

Since log(CY)≥log U+H, log(2k)≤η L+O_η(1) and log(CY)≤L+P,

    h ≤ (1+2η)L + H/e_X + J/e_Y + η P + O_η(1).                  (6)

For (3), H−h≤log C and P≤H+log U+log 2. Add H−h to (6).
Summing over the segments counts each repeated height once on
the left and both of its reciprocal-exponent terms on the right.
The total of log U is the missing weight, that of log C differs
from it by at most log 2. To absorb ηΣH without losing control
of the squares, use only segments with at least one endpoint
of exponent ≥3, in the following symmetric form. Sum (6) after
adding (H+J)/2−h. We have H−h≤log C, J−h≤log U+log 2,
so the added term is at most L/2+O(1). The left after moving
the reciprocal-exponent terms is

    W=(w_X H+w_Y J)/2.

Segments joining two squares have W=0 and need no estimate.
On every other segment P≤6W+L+log 2. Thus summing gives
(1−6η)Σ W≤(3+6η) times the missing weight plus O_η(1)
per used segment. The number of used segments is at most twice
the number of vertices of exponent ≥3. The total additive error
is therefore absorbed into an arbitrarily small multiple of
Σ W plus a fixed constant, by separating bounded heights from
large ones. Choose η small enough to obtain (3).

For (4) let Z be the sum of z_pq over a segment. We have

    h/P ≥ exp(−Z) ≥ 1−Z,          L/P ≤ Z + (log 2)/P.

The second estimate uses log C_pq=H_p−M_pq+log(1+1/X_p)
and the total abundance bound. Divide (6) by P to obtain

    (w_X+w_Y)/2 ≤ (2+2η)Z + η + O_η(1)/P.

The left side, if positive, is at least 1/6. Thus for P above
a fixed threshold depending on η the two additive errors can be
absorbed with factor 1+O(η). Segments with bounded P have bounded
total contribution even after weighting by cycle flows, since each
starts at a bounded power and the flow through it is at most its
height. Summing and cancelling endpoint potentials proves (4).

Finally on cycles through 2 use consecutive repeated odd occurrences
in the remaining path without wrapping. The missing endpoint halves
sum to at most one per cycle, including paths with only one repeated
vertex. Applying the modified circulation argument above proves (5).

## Making the square loss explicit

Using the full coefficient 1+η in the bounded-degree input as
[stated in the verification record](https://math.mit.edu/~drew/abc-lean/),
we obtain, for any ε>0,

    R_on_disjoint_cycles ≤ (324+ε) Σ (H_q−M_pq) + O_ε(1),             (7)
    Σ_{p repeated} F_p ≤ (328+ε) Σ f_pq log(H_q/M_pq) + O_ε(1).      (8)

To see this, on a three-occurrence walk of length k join the first
two occurrences with coefficients C₁,U₁,V₁ and the last two with
C₂,U₂,V₂ as in (6). Use C=C₁C₂, U=U₁U₂, V=U₂V₁+C₁V₂.
Every one of V₁,V₂,V is at most k exp(L) by expansion. In the
three-square argument the three positive differences of squares are

    V₁/U₁,       C₁V₂/U,       V/U.

Thus the sum of log norms of places above primes dividing CUV₁V₂V
is at most 16L+12 log k. Both squarefree radicands are at most
exp(L), so the discriminant of the integral product basis is at
most 256 exp(4L), also an upper bound on the field discriminant.
For degree two use the single quadratic basis instead. Consequently

    log X ≤ 4h(x)+log(V₁/U₁)
          ≤ (81+80η)L + O_η(1+log k).

For the last inequality note that log X≤log(1/x)+log(V₁/U₁)
and the chosen embedding contributes at least one quarter of
log(1/x) to h(1/x)=h(x). If an exponent is ≥3 the rational
argument gives a smaller coefficient. Indeed for the chosen pair
let P be its larger endpoint log height. The reduced abc bound
used in (6) gives (1−η)P≤(5/6)P+2L+log k+O_η(1)
since CY≥max(X,Y). The third height differs by at most
L+log 2 along a segment of a simple cycle, or L+2 log 2
if the walk wraps twice. Here k≤L/log 2 and hence log k can
be absorbed at arbitrarily small linear cost. In either case
the starting height is at most (81+ε)L+O_ε(1).

Summing as in the first assertion gives (7) since the costs are
counted twice and the sum of costs is twice the missing input
plus at most log 2. Bounded additive errors per repeated vertex
are absorbed as in (3), taking a smaller ε first.

For (8), let P be the maximum log height on a three-occurrence
walk. The normalised cost Z satisfies L≤P Z+2 log 2 since the
walk can wrap twice. Also the first height is at least P(1−Z).
Thus 1≤(82+ε)Z+O_ε(1)/P. Sum on the cycles as before, counting
each edge twice and using conservation. Bounded-height starts have
bounded total flow and the error on larger starts is absorbed
as in (4). The same proof for the modified circulation gives

    R ≤ (328+ε)(S+S₂) + 2(a+1) log 2 + O_ε(1).

The [finite checks](check_repeated_flow.py) test affine compression,
the normalised cost inequalities, square differences and entropy
balance ([output](repeated_flow.log)). They do not prove the
height estimates.
