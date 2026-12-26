# What a failure at a fixed power would force

Use [Binary19](Binary19.md) and its inputs. Write L=log₂ a,
X_v=v^e_v, t_v=ν₂(X_v+1) and d_v=(X_v+1)/2^t_v. Let B be
the odd rows branching or paying at least nine binary units.
For an odd prime p count all **distinct odd suppliers** of p.
No restriction is imposed on their payments.

**Proposed dichotomy.** Fix an integer s≥0 and 0<δ<1. There
exist constants η,c>0 such that, for all sufficiently large a,
one of the following holds:

1. The rows v in B with d_v>a^η have Σ log₂ X_v≥c a.
2. There are s+1 multiplicatively independent odd integers
   d in (1,a^η], **each occurring as d_v at least**
   
       √a / 2^(L^δ)
   
   **times at distinct simple odd rows** v with t_v≥√a/L^6.
   Each such row is at the bottom of a whole path from a seed,
   with all earlier binary payments at most eight. Every prime
   dividing any selected d receives at least this many distinct
   odd suppliers. In particular at least s+1 different primes
   p≤a^η have e_p≥√a / 2^(L^δ).

Thus the fixed-power version of Binary19 holds uniformly if
the number of primes receiving that many separate suppliers
is bounded. A failure at every fixed positive power would
require arbitrarily high multiplicative rank of the frequently
repeated outputs. Rank here means dimension after taking
prime valuation vectors over the rationals.

This uses the proposed conditional arguments of Binary16 for
the reduction to a large sum of seed logs. The exceptional
alternative starting from that large sum uses the analytic
inputs of Binary19 and a uniform two-term unit equation bound,
without the geometric merger argument. The dichotomy does not
exclude a growing number of heavily supplied primes.

## A large family of paths

Use the notation of Binary19, including the bounded prefix and
suffix around a run of h ones in the reverse path. Put W=η L.
For a family of whole seed paths terminating at d≤2^W the
large runs h>C₁ W carry o(a) bits in total by the long-run
argument there. We can make its short-progression exponent κ
as small as needed, taking κ<min(δ/4,0.1,1/A). Choose r and
C₁ accordingly, then choose η sufficiently small.

For completeness, the first-stop argument at the end of
[Binary18](Binary18.md#combining-the-bounds) gives constants
c,c₁>0, independent of sufficiently small η, such that failure
of alternative 1 forces disjoint whole seed paths with d≤a^η
and

    Σ log P ≥ c₁ a,                                                 (1)

where P is the top supplied in full by 2^a+1. Indeed, follow
the payment from 2 up to its first split, B row or sink.
The sum to splits outside B is bounded by a constant times
one plus the log radical of B actually reached from those
splits via the tracing of Binary16. A member of B with d≤a^η
and t>a^0.4 cannot be reached this way: the reverse strings
ending there contain only simple rows, by the abc calculation
of Binary18. The members of B with d≤a^η and t≤a^0.4 have
total height O(a^(0.8+η)). The rest of B cost O(ca) in the
radical bound. Whole seed paths reaching them directly also
cost O(ca) by the EightSteps height bound at their last packets.
Sinks outside B cost O(1). Since the seed logs sum to at least
a, (1) follows on reducing c. The constants for these comparisons
are independent of the later Fourier parameters.

We now work just with (1). Discard t≤a^0.4, paths on top
bases dividing a, and the large runs above. For each of the
finitely many fixed pairs of bounded words write as before

    P = 2^T d−C,      C+1=α 2^h−γ,      T=t+h+O(1),

with α>0, γ≥0 fixed. For h≤C₁W we have T,log P≪√(aW).
Discard T<√a/L^5 at cost o(a), using spacing ≫L for
each fixed h as in Binary19. The γ=0 case and the bounded
h before ν₂(C+1) stabilises for γ>0 cost O(η a)+o(a).
All these comparisons are uniform in sufficiently small fixed η,
with constants possibly depending on δ. Fix a surviving pair of
words carrying a positive fraction of a and γ>0. Then the
surviving t are at least √a/L^6 and the rows are simple by
the same abc calculation.

## One short period controls all odd outputs

For a fixed T all remaining entries have the same rational

    b_T=(C+1)/d.

Indeed the cross-product spacing comparison of Binary19 would
otherwise force distinct T separated by ≫L. There are only
O(L) possible entries per T, since for fixed h the integer d
is then uniquely determined. Every entry satisfies

    2^T d ≡ C+1   (mod g_T),      g_T|a,       g_T≥a/L^13,

where g_T is odd and may depend on the entry. This is the odd
part of half the order of 2 modulo P. Write B₀=(C₁+3)W and
take η small enough that 4rB₀<L/3. In particular d,C+1≤2^B₀.

As in [Binary19 (8)](Binary19.md#a-fixed-power-outside-a-sparse-set-of-binary-exponents),
a family of the retained size forces an odd divisor g of a
with g≥√a and

    2^v≡1 (mod g),       log v = O(L^(κ/2) (log L)²).              (2)

To recall why, retain one entry per T. Unless some interval
of length M=⌊2^(L^κ)⌋ has at least M/L³ values, the total
log including multiplicity O(L) is O(a/L)+o(a). On a dense
interval use the progression lemma there. The uncancelled
coefficients give g₀|D₁(2^v−1) with g₀|a, g₀≥a/L^(26r)
and 1≤D₁≤2^(rB₀). Take g=g₀/gcd(g₀,D₁). The bound on v
is precisely the quantitative conclusion of the lemma.

Now if T≡T' modulo v, any two selected entries give

    d'(C+1) ≡ d(C'+1)    modulo gcd(g,g_T,g_T').

The modulus is at least √a/L^26, since each g_T has index
at most L^13 in a. The two positive integers are ≤2^(2B₀),
so **equality holds in the integers**. Thus b_T depends only
on T modulo v across the whole family, regardless of which
short interval gave (2). For each residue and each h this
determines d. In particular the entire family has at most

    O(v L) ≤ 2^(L^(δ/2))

distinct odd outputs, for all sufficiently large a.

Discard each d occurring fewer than √a / 2^(L^δ) times
in this family. Since log P≪√(aL), the lost total is at most

    O(a √L · 2^(L^(δ/2)−L^δ)) = o(a).

A positive fraction of a therefore remains. The support of
all retained d together contains at most L 2^(L^(δ/2)) primes,
each receiving the indicated number of separate suppliers.

## Large multiplicity in a cluster forces large rank

Suppose these retained d generate a group of rank at most s.
At any fixed T the equation C+1=b_T d gives

    (α/γ) 2^h − (b_T/γ) d = 1.

The pairs on the left lie in the subgroup of the product of
two multiplicative groups generated by (α/γ,−b_T/γ), (2,1)
and the pairs (1,d). Its rank is at most s+2, independently
of T, the size of the generators and the number of primes
dividing the different d. By [Beukers and Schlickewei,
Theorem 1.1](https://bibliotekanauki.pl/articles/1390978.pdf#page=1)
there are at most 2^(8(s+2)+8) solutions in this group.
Each determines h and d and hence the entry by disjointness.
This use of the unit equation works even if rank at most s
holds only within each separate T.

Distinct T for these fixed words have spacing ≫L. Indeed a
vanishing cross-product would force identical T by the fixed
valuation of C+1 and oddness of d. Consequently the retained
family costs at most

    O_δ(2^(8s+24) (1+√(aW)/L) √(aW))
      = O_δ(2^(8s+24) η a) + o(a).

Taking η sufficiently small in terms of δ and s contradicts
the surviving positive fraction. Thus some single T already
contains s+1 independent retained d. Their common t+h is
fixed and every selected d occurs often across the family.
An odd d=1 has zero valuation vector and cannot enter an
independent set. This proves the claimed alternative.

The proof bounds the number of labels using a period of a
large divisor of a. It does not assert that the seed primes
or the full trajectories themselves are periodic.

## Local check

For odd 25≤g<1600, v the order of 2 modulo g, odd d≤19,
k in {1,3} and 1≤j≤5, take the least residues c of 2^j d
and c' of 2^(j+v) k d modulo g. Retain the cases in which
the largest of c,c',d,kd has square below g. Direct integer
checks gave kdc=dc' in all 13,571 cases, including 2,002
with gcd(d,g)>1. This tests the period comparison only.
