# A bounded sequence of cut states forces finiteness

Order the odd full powers of an even unitary perfect n in **any**
order. At each nonempty prefix take the [adjacent cut quantities](erdos1052-h2-cut-defects-2026-12-13.md)
s,F,O,d, so O=2^s F+d. Here s is the accumulated dyadic cost
minus one, F is the outgoing odd product, O the incoming odd
product, and d the positive defect. Let M be the maximum of F and d
over the prefixes of this ordering.

**Then a=v₂(n) ≤ 2^(M+O(log(2M)))**, with an absolute implied
constant. In particular every order incurs a state with
max(F,d) ≥ log₂ a − O(log₂ log₂(4a)). One may minimise M over
orders before applying the bound. There are finitely many solutions
admitting an ordering with M bounded. The argument does not give
an upper bound on this minimum, so does not prove H2.

## Large prefixes can only add simple primes

All logs are binary. Write L=log(2M). At the first prefix with row
X, F is the odd part of X+1, O=X and d=(X−1)/2. Thus s=O(L).
At the last prefix s=a and F=d=1. Use the notation of the adjacent
cut identity for the transition from s to S=s+t, adding X=p^e:

    GB=FW,     R=2^t Wd−Bf,      O=RD,      P=RX/B=2^S G+f.

G,P,f are the next F,O,d. Here B is a power of p and W has no p
factor. We have B,W≤M and the adjacent bound gives

    t = O(L+√(sL)),    log R ≤ t+2L,    log X ≥ S−log R.

For s≥C L with sufficiently large absolute C we may therefore take
t≤s/10, log R≤s/8 and X≥2^(7s/8).

Apply the [constant form of abc](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean)
with exponent 5/4 to 2^S G+f=P. This is primitive since P and G
use disjoint bases and P is odd. The radical divides 2GfRp since
P divides RX. If e≥2 then log p≤(S+2L)/2 by X≤BP and
P≤2^(S+1)M. Hence

    S ≤ log P ≤ (5/4)(1+2L+s/8+(S+2L)/2)+O(1),

impossible for sufficiently large C since (5/4)(1/8+1/2)<1.
Thus X=p>M and B=1 at every such step. The use of abc is confined
to this paragraph.

Consequently G=FW throughout this final segment. As the last F is
one, all these F and W equal one. Also the next shared product R'
divides P=Rp. By the same estimate log R'≤S/8<log p, so R' divides
R. If the threshold is crossed, the first s above it is O(L) by
the bound on t, and the first R there is at most 2^O(L).
Thus there are O(L) constant-R blocks and every R is at most
2^O(L). If no transition starts above the threshold, a=O(L)
already.

## A periodic block cannot continue indefinitely

Fix a block of constant R. Each transition obeys

    R+f = 2^t d,     p = (2^S+f)/R.

All defects here are odd. Reading backwards, the next state f
uniquely determines the previous d as the odd part of R+f, and
t=v₂(R+f). Thus the block, read backwards, consists of at most
M transient steps followed by complete cycles and at most M
additional steps. If a cycle occurs, let T be its total cost.
Its distinct states lie in [1,M], so

    T ≤ Σ_{i=1}^M v₂(R+i) ≤ M+floor(log(R+M)).

The last estimate counts multiples of each power 2^j in the interval:
at most M/2^j+1, with no terms beyond floor(log(R+M)).

Choose a state f at corresponding transitions of consecutive complete
cycles. Reading forwards again, their primes are
(2^(S+jT)+f)/R for consecutive j starting at zero. Iteration of
the state relation gives R | (2^T−1)f. Since R divides 2^S+f,
gcd(R,f)=1, so 2^T≡1 modulo R, also valid for R=1.

Take the smallest r>log R congruent to S modulo T. Then
Y=(2^r+f)/R is an odd integer greater than one and at most
2^T+M. Choose a prime q dividing Y. Within any φ(Rq) consecutive
indices j one has j ≡ (r−S)/T modulo φ(Rq). At each such index
Euler's theorem gives 2^(S+jT) ≡ 2^r modulo Rq. Thus q divides
the corresponding prime, even if q divides R. At most one of the
distinct primes can equal q. There are fewer than 2φ(Rq) complete
cycles, hence at most 2R(2^T+M) of them.

Each transient or partial step has t≤log(R+M). Combining the bounds,
the total cost per block is at most 2^(M+O(L)). Summing over the
O(L) blocks proves the claim. For bounded a the support is bounded
by a+2, and the usual compactness argument gives finiteness: in
an infinite family of fixed length sort the powers and extract a
subsequence with each constant or tending to infinity. The constant
rows alone would have limiting abundance two, impossible with any
further positive abundance factors greater than one.

## Checks

The exact script experiments/h2_defect_cycles.py checks the backward
map and period bound on 1,036 cycles, including 134 compatible
with a binary residue. The prime obstruction is tested with three
different starting offsets. The adjacent identity itself is checked
by experiments/h2_cut_defects.py on all 11,285 example transitions.
These are finite arithmetic checks, separate from the written proof.
