# A polynomial restriction on rational products of pure paths

This strengthens the exponential position bound in [Many-path overlap](../erdos1052-research/research/erdos1052/erdos1052-many-path-overlap.md).
It does not prove finiteness in [Erdős 1052](https://www.erdosproblems.com/1052).

Let a_i ≥ 2 be integer heads. On path i each step changes x to 2^u x−1,
with u a positive integer. Write S_i for the set of cumulative step costs,
and put

    y_i(n) = a_i − Σ_{s in S_i, s≤n} 2^(−s),    x_i = lim y_i(n).

At a mark s the node is exactly 2^s y_i(s). Its numerator is odd.
Let M(n) = 1 + Σ_i |S_i ∩ [1,n]|. Ties count separately.

**Theorem.** For h infinite paths with ∏ x_i = J/D rational in lowest terms,
the kth merged mark satisfies

    z_k = O(k^(2h−1)).

If D has an odd factor greater than one, or the paths eventually have the
same set of positions, the bound is O(k^h). Constants may depend on the
paths and the rational number. No primality or coprimality is required.
For two paths this gives cubic growth in general and quadratic growth
for a non-dyadic product.

The key is to freeze one path at a smaller scale. Once its node exceeds J,
its odd numerator forces a non-dyadic target for all the other paths.
This avoids repeating the entire induction at each smaller scale.

## A finite counting estimate

Write P = ∏ a_i and assume C ≥ 1 and

    0 < δ = ∏ y_i(N) − J/D ≤ C 2^(−N).                         (1)

Use M = M(N), H = 1 + log₂(DCP). Expand the finite product into separate
terms c 2^(−v). Each path contributes either its head or one negative
digit. There are at most M^h terms, |c| ≤ P. Set

    T_k = Σ_{v>k} c 2^(k−v),     R_k = T_k − 2^k δ.

Subtracting the terms through k from 2^k J/D shows R_k lies in (1/D)ℤ.
For 0 ≤ k < N with R_k nonzero, either 2^k δ ≥ 1/(2D) or
|T_k| ≥ 1/(2D). The first alternative costs O(H) indices. For the second,
subadditivity of min(1,x) for nonnegative x gives

    Σ_{k≥0} min(1,2D|T_k|)
      ≤ Σ_{(c,v)} Σ_{k=0}^{v−1} min(1,2D|c| 2^(k−v))
      ≤ (2 + log₂(2DP)) M^h.

The last estimate splits a geometric series at its first term below one.
Hence at most O(H M^h) indices have nonzero R_k. When the reduced
denominator has an odd factor greater than one, every index qualifies.
This proves N = O(H M^h) in that case, even for finite paths.

For infinite paths (1) holds at every N with C = hP, by telescoping
the product and bounding each omitted sum by 2^(−N).

## Completing a partial sum in a gap

Call a term proper if at least one path contributed its head. Partition
[0,N] at the distinct proper exponents in this interval, adjoining N.
Zero is included. There are O_h(M^(h−1)) gaps. In a gap from s to s+L,
choose one proper representation of s. For each missing path i let b_i
be its last mark through B = floor(L/(2h)), or zero if absent.

If all these b_i are positive, completing the representation produces
a full term with exponent r = s + Σ b_i ≤ s+L/2. For every s ≤ k < r
the full terms in T_k have the same sign and magnitude in total at least
2^(k−r). The proper terms in that tail and the scaled error together
have absolute value at most

    (P M^h + C) 2^(k−s−L).

Thus when 2^(L/2) > P M^h + C, all these R_k are nonzero. These intervals
are disjoint between gaps. In particular the sum of any one selected
b_i per such gap is O(H M^h). Short gaps failing the displayed test
have total length O_h((H + log₂ M) M^(h−1)).

## Freezing and the exponent 2h−1

For infinite paths with fixed target, all sufficiently large L have
every b_i positive and every node w_i = 2^b_i y_i(B) greater than J.
The threshold is fixed independently of N. The remaining shorter gaps
therefore cost O_paths(M^(h−1)) in addition to the short-gap cost above.

Choose any missing path i in each remaining gap. At B, divide the
product approximation by y_i(B) ≥ 1. The other h−1 paths satisfy (1)
at B with the same C and target

    J 2^b_i / (D w_i).

Since w_i is odd and larger than J, it cannot cancel completely. The
new denominator is at most D a_i 2^b_i. The finite non-dyadic estimate
therefore gives B = O_h((H+b_i) M^(h−1)). Summing over the gaps gives

    N = O_paths(M^(2h−1)).

For h=1 directly truncate at the last mark b through N, or zero. The
positive difference in (1) is at least 2^(−b)/D. Applying this before
each next mark gives bounded gaps. For all h use N=z_k−1 to obtain
the claimed bound, including ties.

If the sets eventually coincide, for large L all last marks at B equal
some b. The product at B has denominator dividing 2^(hb), so (1) gives
B ≤ hb + log₂(DC). The same summation gives N = O_paths(M^h).

## A uniform finite version

Without a threshold depending on the paths, (1) always implies

    N = O_h(H M^(h(h+1)/2)).

For one path, (1) holds at every earlier cutoff with C replaced by C+1,
so the preceding bounded-gap proof applies with gaps O(H).
Inductively (1) holds at B with C replaced by C+hP. Freezing any missing
path now gives L = O_h((H+b_i) M^((h−1)h/2)) by induction, regardless
of denominator. In gaps with a missing b_i equal to zero select that
one. In the other long gaps use the disjoint charge above. The short
gaps already satisfy the required total bound. This proves the assertion.

For a unitary perfect number 2^a times odd full prime powers, partition
the odd powers into h finite pure paths and a remainder F. Telescoping
each path gives abundance (a_i+1)/y_i(∞). Consequently with

    J/D = (∏ (a_i+1)) (∏_{Y in F} (1+1/Y)) / 2

the final product of normalised nodes is exactly (J/D)(1+2^(−a)).
Take N=a and C=(h+1)P in (1), allowing for omitted marks. Thus the
finite bound applies directly, with D odd and with the stronger exponent
h whenever D>1. Dependence on the heads and remainder through H matters.
The theorem supplies a minimum number of steps. A contradiction would
need a competing upper bound or a different obstruction for dense paths.

## Explicit two-path constants

For fixed infinite paths let A,B count their respective marks through N,
K=A+B, p,q their heads and L=ceil(log₂(4D(p+q))). Then

    (A+1)(B+1)+q(A+1)+p(B+1) ≥ N/D     if D is not a power of two,
    N+1 ≤ L+(max(A,B)+2)((A+1)(B+1)+d+KL)    if D=2^d.

Indeed take the infinite expansion and let C_i be its tail past i scaled
by 2^i. The positive part summed over 0 ≤ i < N is at most (A+1)(B+1).
Each pair s,t contributes at most min(1,2^(N−s−t)), bounded above by
min(1,2^(N−s)) min(1,2^(N−t)). Each path contributes at most one unit
beyond N to this factored sum. The negative part is similarly bounded by
q(A+1)+p(B+1). The non-dyadic claim follows since |C_i| ≥ 1/D.

For D=2^d partition at the union of marks through N, adjoining 0 and N+1.
At any cutoff with last marks a,b (default zero) the next mark e satisfies
e ≤ a+b+L, by comparing the positive truncation error with 2^(−a−b)/D
from below and 2(p+q)2^(−e) from above. This bounds the initial gap by L.

For each subsequent gap of length g starting at a first-path mark s,
put h' = max(0,g−L) and let t be the last second-path mark through h',
or zero. If t>0 then for s ≤ i < s+t,

    C_i ≥ 2^(i−s−t) − 2(p+q)2^(i−s−g) > 0.

The pair s,t supplies the first term. All negative terms still to come
start at or beyond s+g. Reverse the roles for gaps starting on the other
path and break ties arbitrarily. Since C_i is integral for i≥d, disjointness
gives Σ t ≤ (A+1)(B+1)+d. From t to h' only first-path marks intervene.
The next-mark estimate bounds each advance by t+L, even the last partial
advance. Thus h' ≤ t+(A+1)(t+L), so g ≤ (A+2)(t+L). Summing proves the
second inequality.

As both counts tend to infinity, max(A,B)AB ≤ 4K³/27 gives

    K ≥ ((27/4)^(1/3) − o(1)) N^(1/3)    for dyadic products,
    K ≥ (2/√D − o(1)) √N                  otherwise.

[Exact controls](check_carry_density.py) exercise the finite expansion,
carry count, disjoint intervals and frozen denominators on 206 examples,
including irrational factors with rational product. [Output](carry_density.log).
These checks are separate from the proof and do not certify its asymptotics.
