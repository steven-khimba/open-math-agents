# A fourth payment or a directed triangle

Let n be unitary perfect. Write e_v=ν_v(n), j_v=ν₂(e_v),
k_v=2^j_v, and draw odd edges v→w when w divides v^e_v+1.
A terminal is an odd vertex with no odd output, equivalently a
simple Mersenne prime. Let M count **actual** terminals of n.
Use natural logs. No size hypothesis on n is imposed.

Consider repeated primes q≡3 mod 4. Call q successful if some
odd r dividing q^(k_q)+1 begins one of the following continuations.

* q→r→s→t with all four vertices distinct.
* q→r→s→q with three distinct vertices.

Thus every successful q reached from any group of at least four
simple suppliers gives either a path of **four edges** from a
simple supplier or a directed triangle entered from a simple
supplier. Choose the supplier to avoid r,s,t.

**Global estimate.** Uniformly in n,

    Σ_(unsuccessful q≡3 mod 4) 1/q ≤ (1/2) log log(3+M)+O(1).             (1)

Here only repeated q are counted. The argument works with the
number of distinct Mersenne primes available to the configuration
and does not require the special pairs of [Escape16](Escape16.md).

For fixed δ>0, 1≤b<exp δ and 0<η<1/10, suppose odd log
abundance at powers ≥T is at least δ as T→∞. In one band
[X,2X) with X≥T^b, the successful q≤X^η with at least X^(1−η)
distinct simple suppliers there satisfy

    Σ 1/q ≥ (1/2) log(log T / log(3+M)) − O_(δ,b,η)(1).           (2)

In fact there is a constant c=c(δ,b,η)>0 such that either
M≥T^c or there are at least T^c vertex-disjoint triples p,q,r
where p is a simple supplier in the band and q,r begin a
successful continuation. The remaining vertices may merge.
All three vertices in each triple may be required to exceed T^c
after reducing c. No assumption on M is needed for the dichotomy.

## A restriction on a two-step dead end

Call an odd prime r closed here if each of its odd successors s
is terminal or pays only r among odd primes. There is an absolute
bound on r for closed r of **even** exponent.

Indeed every such s is 1 modulo four, by the order of r modulo
s. Therefore it is nonterminal, and

    s^f+1=2r^m,      f=e_s,       m≥1.

The exponent f must be a power of two. Otherwise write f=dℓ
for an odd prime ℓ. The factor s^d+1 has an odd divisor since
s≡1 mod 4. The quotient (s^f+1)/(s^d+1) must be a power of r
with valuation ν_r(ℓ) by lifting, yet exceeds ℓ.

If f≥4 and m≥2, apply the Schinzel–Tijdeman finiteness input of
[BranchEscape3](BranchEscape3.md#excluding-all-proper-prime-powers-at-once)
to the squarefree polynomial (Z⁴+1)/2 at Z=s^(f/4).
This bounds r absolutely. Otherwise all f≥4 have m=1, so at
most one such s occurs since s^f=2r−1. For the other s we have
s²≡±1 modulo r. Squaring

    r^e_r+1=2 ∏ s^ν_s(r^e_r+1)

modulo r gives 4≡±1 if there is no exceptional s, bounding r.
If there is one, with incoming multiplicity g, it gives

    4s^v ≡ ±1 mod r,       v=2g mod f,       0≤v≤f−2.

But s≥5 and 4s^(f−2)<(s^f+1)/2−1=r−1, impossible. This
proves the restriction, including arbitrary incoming multiplicities.

For closed r≡1 mod 4 of odd exponent, any odd s dividing r+1
is terminal or equals 3. Indeed if it returns solely to r then
ν₂(s^e_s+1)=1 by [direct reciprocity](DirectReturns.md#reciprocity),
so 1≡2(−1)^m modulo s. If 3 returns solely to r this determines
r uniquely in the whole n. Excluding that one r, (r+1)/2 is
a product of distinct terminal Mersenne primes. It exceeds one.

## The small dyadic labels

For unsuccessful q, every s paid by an r as in the definition
with s≠q has all odd recipients in {r,q}. In particular if
three distinct unsuccessful q use the same r then r is closed.
Indeed for any s at least two of these q differ from s, so
the intersection of their two allowed sets is {r}.

Work in a band [W,2W), h=log W. Among targets r≡1 mod 4 in

    exp(h^0.2) ≤ r ≤ exp(h^0.8),

omit closed r. For large W every omitted r except possibly one
has (r+1)/2 a product of distinct Mersenne primes as just proved.
The number of these r is exp(O(h^0.4)), since the index subsets
have total sum O(h^0.8). For clarity, if their sum is ≤L,
weight every subset by exp(−Σ i/√L). The count is at most
exp(√L)∏_(i≥1)(1+exp(−i/√L))≤exp(O(√L)).

This count by itself is insufficient at the lower end of the
target range. Instead apply the same bound on each doubling band
[U,2U) separately, obtaining exp(O(√(log U))) possibilities.
Hence even after multiplying by 2^j for any j≤h^0.1, the
omitted reciprocal sum is o(1), by summing
exp(O(√(log U))−log U+h^0.1) over these bands.

All remaining targets receive from at most two unsuccessful q.
Thus at most 2 exp(h^0.8) unsuccessful q hit one of them.
Apply the [small-label sieve of Escape16](Escape16.md#small-dyadic-labels-give-a-summable-exception)
to the rest with these omissions. Its weighted target sums
change by o(1), so the count with j_q≤h^0.1 is O(W/h^1.19).
Their total reciprocal sum is bounded absolutely.

## The large dyadic labels

Discard also c_q=ν₂(q²−1)−1>h^0.1/4 at summable cost as in
Escape16. The remaining large labels j=j_q satisfy j>2c_q+6.

For every odd r dividing q^(2^j)+1 we have r≡1 mod 2^(j+1).
Since q is unsuccessful, each odd s paid by r other than q is
terminal or pays only r. Indeed a payment to q gives the triangle,
and any further prime gives the four-vertex path. If e_r is even,
r cannot pay q because q≡3 mod 4, so r is closed. This is
impossible for large W by the even-exponent restriction.

Thus e_r is odd. Each odd s≠q dividing r+1 is terminal or 3
by the same direct reciprocity calculation used above. A
nonterminal 3 in this role determines one r globally. Put that
r in an exception list. For all other r, the odd part of r+1
is a product of a power of q and distinct terminals. It cannot
be a pure power of q by the [bare-return congruence in Escape13](Escape13.md#a-return-to-q-cannot-be-the-only-odd-output),
since j>2c_q+6. Every remaining r therefore pays at least
one terminal. Different r use different terminals by uniqueness
of the incoming payment.

It follows that the **union** of the odd supports of q^(2^j)+1
over all these unsuccessful q has cardinality at most M+1.
For any finite set R of odd primes, the unrestricted-exponent
support estimate of [PowerPaths](PowerPaths.md#1-restricting-destinations-at-all-powers-of-two)
bounds the reciprocal sum of q≥B⁴ all of whose odd factors of
q^(2^j)+1 lie in R for some j by O(1), where B=max(16,|R|).
Below B⁴ use Mertens for the progression 3 modulo four. This proves (1).

## Selecting the band and disjoint first pairs

In the [unconditional band argument of OrderTail](OrderTail.md#selection-of-the-band)
choose κ sufficiently small that 2κ≤η. The missing reciprocal
weight through X^κ is at most 2 log(1+t)+O_(δ,b,η)(1), where
t=log(log X/log(T^b)). The primes 3 mod 4 in this range have
weight (log log T+t)/2+O_(δ,b,η)(1) by the fixed-progression
prime number theorem. The difference is at least
(log log T)/2−O_(δ,b,η)(1) since t/2−2 log(1+t) is bounded
below. Subtract (1) to obtain (2).

For the disjoint conclusion let S be any forbidden list of odd
vertices. We claim that the weight of the q≡3 mod 4 having
no successful continuation with r outside S is at most

    (1/2) log log B + O(1),          B=max(16,M+|S|+1).           (3)

Here the sum includes unsuccessful q. Up through q≤B^16 this
is immediate from the same fixed-progression estimate. For
higher bands put h=log W and v=h/log B. First take j≤v^0.1
and set D₀=(log B) v^0.2. Sieve using the targets with

    exp(2D₀) ≤ r ≤ exp((log B) v^0.8),

omitting S and the closed targets as above. It suffices to do
this for v sufficiently large, since any fixed bounded range
v≥16 costs O(1) total reciprocal weight. The omitted weighted
reciprocal sum is o(1) uniformly as v grows, using |S|≤B.
The progression estimate gives weighted sums
(0.6+o(1))log v for positive j and (0.3+o(1))log v for zero.
The upper sieve is uniform since its target range lies below
W^o(1) and the progression moduli have log size O(v^0.1).
In the argument using three sources at a shared r, only r
is forbidden, so the same proof applies to r outside S.
Consequently the reciprocal cost in this band is
O(1/(h v^0.19)), including the at most 2 exp((log B)v^0.8)
sources with an actual hit. Summing with v advancing by
log 2/log B costs O(1).

Above that label range, c_q>v^0.1/4 costs
O(exp(−Ω(v^0.1))/h) per band by Brun–Titchmarsh at the
two classes ±1 modulo 2^floor(v^0.1/4). This too is summable
uniformly. For all remaining q, the large-label proof shows
that every odd factor r lies in S, is the one exception
determined by 3, or pays a terminal. The union has size at
most B. Applying PowerPaths above B^16 proves (3).

Now choose a maximal family of continuations from the selected
band with disjoint q,r pairs. Let S comprise their q,r and
let m denote the family size. Every unused q has no successful
continuation with r outside S. The used q have weight at most
(1/2) log log(3+m)+O(1), but adding that bound would lose a
factor. Instead include all q≤B^16 in the first part of (3)
once, with B=max(16,M+2m+1). Above B^16 the used q cost at
most m/B^16. Thus the original band weight forces

    M+2m+16 ≥ T^c

for some c=c(δ,b,η)>0, decreasing c as necessary. If M<T^(c/2)
we can discard pairs using primes ≤T^(c/3) at cost at most T^(c/3)
pairs. Since m≤X^κ, the X^(1−η) available simple suppliers per
q suffice for greedy choice of distinct p avoiding all the q,r
and the at most two later vertices of the chosen continuation
for that q. This proves the claimed dichotomy after reducing c.

The argument leaves directed triangles, large terminal sets and
mergers beyond the first two vertices uncontrolled. It gives no
uniform bound on the abundance by itself.

## Locating the terminals on the paths

The alternative with many terminals can itself be localised.
After reducing c, **either** the successful triples above exist
in the claimed number **or** there are T^c mutually vertex-disjoint
paths p→q→r→s with p,q in the same ranges as above,
r>T^c, r dividing q^(k_q)+1 and s a terminal. In this alternative
we may require s to divide r+1 and its Mersenne index to exceed T^c.

To prove this allow a q,r pair if successful as above or if
some terminal divides r+1. Repeat the maximal disjoint-pair
proof. For an unused q, every r outside the used list fails the
success test and has no terminal at r+1. The proof of (3)
therefore works with B=max(16,2m+1), since in the large-label
step only the exception determined by 3 can occur outside
the list. It follows that m≥T^c for a fixed positive c after
adjusting constants. Either at least half the pairs are
successful or at least half have the second property. In the
latter case choose one terminal at each r. Terminals cannot be
shared. None is among the selected q or r in this subfamily,
since q is repeated and r has an odd recipient. Removing small
q,r and small terminal indices costs at most 2T^(c/3) paths.
Greedy supplier choice as above can also avoid the m chosen
terminals. This establishes the assertion.
