# Repeated payments anywhere in the same simple tree

Take an arbitrary integer d→∞, X=d^(2+o(1)), L=log d and a
disjoint forest as in [Graph23](Graph23.md). Its vertices are
distinct odd primes, roots p₀≤X are 1 modulo d, and each child
divides its parent's successor. For each tree T put

    B_T = ∏_{x∈T}(x+1) / ∏_{x∈T, x≠p₀} x.

Thus the integer B_T records the entire output after cancelling
one copy per tree edge. The following estimate is unconditional.

    Σ_T Σ_{q prime, ν_q(B_T)≥2} ν_q(B_T) log q = o(X/φ(d)).           (1)

The two copies need not come from the same row. The proof uses
the general-modulus bilinear estimate through Graph23.

## Consequences for repeated rows

Use the hypotheses and starts of [Graph23 (1)](Graph23.md).
Grow each tree through all its simple odd children. With e the
source exponent and r its base, (1) summed over the orders gives

    Σ_T Σ_{q:ν_q(B_T)≥2} ν_q(B_T) log q = o(e log r).                (2)

Indeed for d≥√e use X=C φ(d)² log r and Σ_{d|e}φ(d)=e.
For d<√e use the same log(r^d+1) bound as there. The corrections
Σ log(1+1/x) across all trees are at most log 2.

Thus, up to o(e log r) weight, every payment from these simple
trees to a repeated odd prime comes from a **different root**
at that target. More precisely, for any fixed c>0 all repeated
odd targets q satisfying

    Σ_{T:ν_q(B_T)≥2} ν_q(B_T) ≥ c e_q

have total height Σ e_q log q=o(e log r). This includes every
repeated row supplied wholly by one tree, even if arbitrarily
many different rows in that tree contribute. One can continue
through any number of further rows supplied entirely from these
targets and their successors, adding rows in an order in which
each new row is fully supplied by already included rows. Their
total **uncancelled output** remains o(e log r) by cancellation
and the log 2 correction. This continuation assertion concerns
boundary output, not the sum of all internal heights.

Initial repeated powers supplied wholly by r can also be admitted
at negligible cost if the **full power** satisfies the start cutoff.
For d≥√e their bases are at most √X and 1 modulo d, hence number
O(1+√X/d)=d^o(1) per order, each costing O(log d). For smaller
d, the base count is at most O(1+√(C log r)) per order and the
full log cost is O(log(e+2)+log(2+log r)) per base, still negligible
after summing over divisors. No bound on repeated powers merely
from a cutoff on their bases is asserted here.

## Reduction to one chain per tree

We give details of the limiting choices. First make an arbitrarily
small allowance in units X/φ(d). Discard the missed-band trees of
Graph23 by choosing β small and the long prefixes by fixing the
successive caps there. The resulting total depth bound K above
d^(1−ε) can be fixed uniformly for all sufficiently small fixed
ε>0, using bands down to 1−λ, where λ is from Graph23. Discarding
a tree costs at most

    log B_T = log p₀ + Σ_{x∈T} log(1+1/x),

and the corrections over the whole forest are O(L).

We can discard all remaining trees meeting [d^(1−ε),d^(1+ε)]
within the allowance by making ε small. Indeed starts below
d^(2−ε) cost O(d^(1−ε)L) by spacing. For any other start and
endpoint x in the strip the multiplier product satisfies

    d^(1−2ε) ≤ p₀/x ≤ A ≤ 2X/x ≤ d^(1+2ε).

Dyadic enlargement of the two selected factors changes A by at
most a factor four. Hence the log coordinates lie in a slab of
width 6ε for large d. At each depth 1≤l≤K use Graph23 (11) with
Q=1, giving O_{β,K}(ε) in the normalised limsup. Depth zero is
excluded by the start cutoff.

In each retained tree the vertices above d^(1+ε) form a chain
of bounded length, since two such children would have product
exceeding X+1. All other vertices lie below d^(1−ε) and cost
O(d^(1−ε)L) together by distinctness. For any prime, if its
multiplicity in the output is at least two but at most one copy
comes from high rows, at least half the copies come from low rows.
It therefore suffices to bound the repeated copies in the raw
product of x+1 over each high chain, including the first copy
whenever the prime occurs at least twice.

For any sufficiently small fixed θ>0, the cost of all payments
to q≤d^θ on these bounded chains is at most

    O_{β,K}(θ) X/φ(d) + o(X/φ(d)).

This is the final prime-power summation of Graph23 with θ<λ/4.
In that argument, each largest power below d^λ is ≥d^(λ−θ),
so even d^θ such tests have negligible total cost. Choose θ
after the caps, and keep it fixed in what follows.

## Elementary progression bounds

Read the chain ending at x in reverse as in Graph23, with
F₀(x)=x, F_i(x)=m_i F_{i−1}(x)−1 and F_l(x)=Ax−C=p₀.
For fixed l the multiplier lists under consideration satisfy

    A≤2X/d^(1+ε),    Σ 1/A ≤ d^o(1),    Σ gcd(A,d)/A ≤ d^o(1).        (3)

The last bound follows by summing s over s|d, s|A and distributing
the prime powers of s among the l factors, as in Graph23 (7).
At depth zero take A=1. For a fixed list and q∤d, imposing
q^j|x+1 leaves at most

    2X gcd(A,d)/(Ad q^j) + 1                                       (4)

choices by the progression x≤2X/A, Ax≡C+1 modulo d.

All occurrences of q>d^θ dividing d are negligible. They cannot
occur at the root, since p₀+1≡2 modulo d. Otherwise write
F=F_{l−1}, A'=∏_{i<l}m_i. Such a q forces

    m_l F(−1) ≡ 2 modulo q.

There is at most one class for m_l. We have gcd(m_l,d)≤2 by
the root congruence, and m_l≥d^(2β) by the selected factors.
The unrestricted count 2X gcd(A,d)/(Ad)+1 now saves a power
on summation. The harmonic sum over that class of m_l is
O(L/q+d^(−2β)), and gcd(A,d)≤2 gcd(A',d), so use (3) on A'.
The additive errors cost at most d^(1−ε+o(1)) by the product
bound. Only O_θ(1) such q divide d.

If two different high rows y and x pay the same q>d^θ with
q∤d, take y above x. Then y=F_i(x), i≥1, and

    q | F_i(−1)+1.

This integer is strictly negative and has magnitude O(A).
Each list therefore gives O_{K,θ}(1) candidates. Use (4) with
j=1 and (3), again saving a fixed power both in the main term
and the additive errors. Thus different rows on the chain cause
negligible repetition. It remains to handle q²|x+1 at one row.

## Squares away from the transition

At the root, for d^θ<q≤d^(3/4), (4) with j=2 suffices by summing
over q. For q>d^(3/4), write p₀+1=bq², so b≤d^(1/2+o(1)) and

    b q² ≡ 2 modulo d.

Here gcd(b,d)≤2. Dividing by that gcd leaves q² in a fixed unit
class modulo d/gcd(b,d), since q∤d. There are d^o(1) square roots
of a unit modulo this modulus, by at most two at each odd prime
power and four at a power of two. Since q≤√(X+1), the total count
is at most d^(1/2+o(1)).

At positive depth fix 0<δ<λ, to be sent to zero. For q≤x d^(−1−δ)
sum (4) with j=2 over q>d^θ. The main terms cost at most
(X/d)d^(−θ+o(1)), and the additive errors cost at most
Σ 2X/(Ad^(1+δ)) by the bound on x. For q≥x d^(−1+δ) instead
use distinctness of the rows. For each q the number of positive
x with q²|x+1 and x≤q d^(1−δ) is at most (q d^(1−δ)+1)/q².
Summing gives O(d^(1−δ)L). All these counts can be charged
O_K(L) per occurrence even including every other copy of the
prime on its chain.

## Sieve at the transition

Only the range

    q>d^θ,   q∤d,   q d^(1−δ) ≤ x ≤ q d^(1+δ)                       (5)

remains. We use only q|x+1 here. We record explicitly why the
large test Q=q in this range is allowed in Graph23, whose
displayed (11) was stated for Q≤d^λ.

Keep only boxes containing a desired tuple. In the notation
of Graph23 this gives H/q≥d^(1−δ), and for the constant modes

    t=gcd(A'qR,M)=gcd(A'R,M) ≤ R gcd(A',d).

The representative x₀ satisfies x₀≡−1 modulo q as before.
Nothing in the local-density average changes, since the test
prime is coprime to d and is omitted from the small-prime
and square sieves. The estimates for fixed divisor indices
and residues can be summed using

    Σ UV ≤ X d^o(1)/(q d^(1−δ)),    Σ UV t ≤ X d^o(1)/(q d^(1−δ)).

Indeed A'bUV≤2X/(q d^(1−δ)) and the same harmonic argument
as in Graph23 (7) applies, with R=d^o(1). Consequently the
nonconstant modes cost at most

    (X/(qd)) d^(δ−min(κ,σ)+o(1)),

and constant-mode rounding costs at most
(X/(qd)) d^(δ−1+o(1)). The discarded t>d^(β/2) main terms
cost at most (X/(qd)) d^(−β/2+o(1)), using HUV=2X/(A'b)
as there. These bounds precede the factor d^(10λ+o(1)) for
sieve choices, so their sum afterwards is o(X/(qdL))
uniformly in q. The Fourier geometric series bound works for
any step qRB, regardless of its size.

Since p₀≥d^(2−ε) already, we can further discard p₀<d^(2−δ)
at cost O(d^(1−δ)L). For each remaining q in (5), even after
enlargement the log coordinates satisfy

    |Σ_i log m_i/L − (1−log q/L)| ≤ 3δ

for large d, by p₀/x≤A≤2X/x. These slabs can be covered
individually by slabs from a **finite** grid of mesh δ with
width 8δ. Their volumes in [0,2]^l are O_l(δ). This makes the
polytope estimates uniform over q with δ fixed. Thus Graph23
(11) with the modifications just proved bounds the number for
each q by

    (O_{β,K}(δ)+o(1)) X/(φ(d) q L).

The reciprocal sum for d^θ<q≤X+1 is O_θ(1). Charging O_K(L)
per counted occurrence, then sending δ to zero, eliminates the
transition cost. Finally the tiny-prime and initial tree
allowances were arbitrary. This proves (1).

The argument leaves open a repeated target receiving one copy
from each of many distinct trees, even if all those roots are
supplied by the same r.

**Finite control.** For 3≤d<600 I enumerated all 32,147 prime
starts p₀≡1 modulo d up to d² and followed every child at least
d, retaining multiplicity across starts and moduli. There were
25,042 edges and 31,998 pairs of different ancestors and
descendants. In all 5,071 occurrences of a common odd prime
divisor q of y+1 and x+1, the connecting expression y=Ax−C
satisfied q|A+C−1. This checks only the different-row identity.
