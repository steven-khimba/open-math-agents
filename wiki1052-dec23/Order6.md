# Large exits from the descending trees, and an asymmetric height estimate

Use natural logs, H_p=e_p log p, X_p=p^{e_p} and e_p=ν_p(n).
Write a=ν₂(n) for a unitary perfect n. First we extend the
[Order5](Order5.md) trees at vertices where their exponent has
a very large power of two. Later we give a height estimate
including vertices at which the tree did not stop. Statements
using the rational abc input of [HighCut](HighCut.md) are
labelled separately. The arguments here are written deductions.

## Replacing early stops by large primes

Fix D≥2, 0<β<1/D and 0<ρ<1. Use a simple prime p in a band
[X,2X) outside an exceptional set of reciprocal weight
O((log T)^(−c)) above T, with c>0 depending on the fixed
parameters. This set may depend on n. Write h=log log X.
Use the first tree of Order5 with the extra multiplicity
requirement, retaining exactly B=floor(c' h) children wherever
it branches. We may choose

    q ≤ X^κ,      e_q ≥ X^(1−κ)                                   (1)

for every **child of the root**, where κ is any sufficiently
small fixed constant. At a later level the exponent guarantee
from Order5 is relative to the parent prime, which can be
much smaller than X. We first give a result which uses only
the early stopping condition and then give a variant restoring
(1) throughout.

Let S be the early stops, s=|S|. Thus s≤(B+1)^D, and

    K=2^floor((log X)^β) divides e_q      (q∈S).

We can require that every q∈S has at least one of two types
of exits to odd primes r, with ν₂(r−1)>log₂ K. These exits
are payments to 2 of exactly one copy in the **next** row,
since r≡1 mod 4. Set H=Σ_{q∈S} H_q. The following claims for
nonempty S hold for large X.

* **Unconditionally**, all but O(s²/√K) of H, as a fraction
  of H, lies at stops admitting a simultaneous matching to
  different r with

      ord_r(q) ≥ 2 e_q^(1−κ),    r^ν_r(X_q+1) > e_q^(2−κ).         (2)

  More precisely, the only stops one may have to omit have
  H_q≤C s max_{u∈S} H_u/√K. If even one is omitted, the ratio
  of the largest to smallest stop height is at least √K/(Cs).
  In (2) it is the full payment that exceeds the quadratic
  cutoff.
* **With rational abc** every stop can be matched, with the
  size restriction sharpened to r>e_q^(2−κ) and valuation one
  in X_q+1. In fact each stop either has an eligible exit of
  log size >4H_q/√K or has at least √K/10 eligible exits.
  All exits satisfying the first inequality are private among
  the exits satisfying that inequality. After choosing one per
  stop of this first kind, the others can each receive
  floor(√K/(20s)) distinct prime labels, all disjoint.

The matching is between stops and their exits. Without (1) at
each stop it need not avoid earlier vertices in the tree. We
address this point below. If there is no descending path of D
edges, s≥B, by looking at the children of a deepest branching
vertex.

### Collision bound for the actual prime powers

For any two distinct stops q,u paying the same odd r put
j=ν_r(X_q+1), j'=ν_r(X_u+1) and M=r^min(j,j'). The residues

    q^{e_q/K},       u^{e_u/K}

both satisfy z^K=−1 modulo M. Products of powers of these two
residues therefore lie in the subgroup of order at most 2K
cut out by z^{2K}=1, using cyclicity for an odd prime power.
With L=floor(√(2K)) there are (L+1)²>2K products with both
exponents between 0 and L, distinct as integers. Thus

    min(j,j') log r ≤ √(2/K)(H_q+H_u).                            (3)

This adapts [DivisorPacking](DivisorPacking.md) and
[Capacity](Capacity.md), using the smaller actual prime power
even when the two payments have different multiplicities.

For (2) the [unconditional order and prime-power calculation](OrderPowers.md)
retains at least H_q/2 in eligible payments, uniformly since
e_q≥K→∞. For a stop with fewer than s eligible exits pick
one of largest payment. Its weight is at least H_q/(2s).
Where two or more such choices coincide keep the stop u of
largest height. By (3) every other stop q in this group has

    H_q ≤ 4√2 s H_u/√K.                                          (4)

These are the only omissions needed. Each stop with at least
s choices can then pick one greedily avoiding all earlier
labels. Summing (4) proves the elementary assertion, even
with the sum of the retained stop heights on the right in
place of H. No bounded height-ratio assumption was used.

With abc, [OrderTail](OrderTail.md) retains at least H_q/2 in
distinct prime exits above the claimed prime cutoff and of
valuation one. If no eligible exit exceeds 4H_q/√K in log
size, there are at least √K/8 choices. Two stops cannot both
pass the large-exit test at the same prime, since then
√(2/K)(H_q+H_u)<log r in (3). The disjoint assignment
follows by greedy choice as s=K^o(1).

## Restoring the original scale throughout

In the preceding argument one can also impose (1) at **every**
non-root vertex, with the same conclusions on the exits, by
using the following variant. Its weaker stopping threshold is

    K = 2^floor(c₀ log₂ h),                                      (5)

where c₀ is a fixed constant in (0,1). At this threshold one
must also reduce the branching before using (3). Take any
fixed A>0. Outside simple primes of reciprocal weight
O_{A,D,ρ}((log log T)^(−A)) above T, there is a tree of
depth D with branching

    B=floor(h^γ),       0<γ<c₀/(4D),

stopping only at vertices with K|e_q. Its vertices are all
distinct and all non-root vertices meet (1). In particular
the terminal matching now has s²/√K=o(1). Since every
selected r satisfies r≥1+2e_q^(1−κ)>X^κ, it is distinct
from all non-root vertices. It cannot equal p either, since
its full incoming power in (2) exceeds 2X for sufficiently
small κ. Thus these are genuinely new vertices of the graph.
The prime-power threshold exceeds X^(2−ρ) if
(1−κ)(2−κ)>2−ρ. With abc the primes themselves exceed
X^(2−ρ).

To check the variant, use the common recipients of Order5
receiving >X^(1−κ) simple payments in the band, up to the
cutoff X^min(κ/3,κ₀) there. Outside the stated exceptional
bands their missing prime weight is O_A(log h). Choose D
descending intervals above h/4 on the log log scale as there,
each of width λ_D h for a sufficiently small fixed λ_D>0.
For each u<log₂ K the prime progression 1 mod 2^(u+1)
in each interval has weight (1+o(1))λ_D h/2^u by (4) of
Order5. Even the smallest such weight is ≫_D h^(1−c₀).
Consequently the missing fraction tends uniformly to zero.
Apply (6) of Order5 with V=log₂ K−1 and B as above. The
relative losses are exponentially small in h. Equations (7)
and (8) there give the stated exception and distinctness.
The constants can depend on c₀ and γ. The optional shared
order refinement in Order5 still applies with its ERH input.

For example, if no path of D steps is available, either the
largest stop height is at least

    X^(1−κ) h^(c₀/2−Dγ) / C_D,

or there are ≥B disjoint pairs q→r as in (2), and **each**
q has >X^(1−κ) simple suppliers at the original scale.
With abc the second alternative always holds. This is a
cost for failure of the descending construction, rather than
a bound on its possible depth.

## How large can the receiving exponents be?

Here is a separate estimate for all highly powered vertices,
without any requirement that their exponents have a common
factor. It refines the symmetric threshold of [HighCut](HighCut.md)
by letting the thresholds on the two ends of an edge differ.

Fix an integer l≥1 and ε>0. Let P,Q be arbitrary finite sets
of primes, possibly overlapping, with exponents e_p satisfying

    e_p ≥ p^(l/2+ε)          for p∈P,
    e_r ≥ r^(1/(2l)+ε)       for r∈Q.

Take Q odd and write E_P=Σ_{p∈P} H_p and similarly for Q.
Write m_pr=ν_r(X_p+1) and consider payments from P into Q.

1. With **rational abc**, as E_P+E_Q→∞,

       Σ_{p∈P,r∈Q} m_pr log r = o(E_P+E_Q).                     (6)

   More precisely the first copies satisfy an elementary
   inequality, for some δ>0 depending only on l,ε,

       Σ_{p∈P,r∈Q} [m_pr>0] log r
          ≤ o(E_P) + C Σ_{r∈Q} min(e_r, r^(1/(2l)−δ+ε)) log r,   (7)

   for actual n, with an additive bounded allowance if E_P is
   bounded. The exponent in (7) can be taken strictly between
   1/(2l) and 1/(2l)+ε.
2. **Unconditionally**, (6) holds after removing at most 2l−1
   of the largest payments at each r. For l=1 this is the
   one-supplier phenomenon of [HighCutElementary](HighCutElementary.md).

### First copies and bounded multiplicities

Put d=ord_r(p)/2 at a paying incidence. Thus e_p/d is odd
integral, r≡1 mod 2d. Write e=e_p. For small fixed η>0
discard all d<e^(1−η). The cost including all copies is
at most

    O(τ(e) e^(1−η) log p + log e) = o(H_p)

by grouping at d and lifting as in OrderPowers. The lifting
parts ν_r(e/d) may also be discarded at every other d, with
cost at most log e per row. For the moment count at most J
copies per remaining edge, J fixed. Choose θ>1/2 so close
to 1/2, and η so small, that

    θ/l < 1/(2l)+ε/2,      θ < (1−η)(l/2+ε)/l.

At d>r^θ there are at most d^(1/θ)/(2d) bases r for fixed
p,d, by the progression. Their bounded copies cost at most

    O_{θ,J}(τ(e) e^(1/θ−1) log(2e)) = o(H_p)

at the source. These row errors sum to o(E_P) as E_P grows,
since bounded exponents imply bounded bases.

In the rest, p^l<r by the displayed choices. At fixed r,d
take all products of exactly l supplying primes, with
repetition. They are distinct below r and satisfy
z^d=(−1)^l modulo r. Hence if t primes occur,

    binom(t+l−1,l) ≤ d,         t ≪_l r^(θ/l).

There are at most τ(r−1)=r^o(1) choices of d. Thus at each
large r the number is at most r^(1/(2l)+3ε/4), proving (7)
with δ=ε/4 since the actual incoming count also cannot exceed
e_r. For arbitrary P,Q without unitary perfection the same
bound without the minimum holds. For first copies no paying
edge is lost by ignoring the lifting extras. With the fixed
coefficient J this contributes o(E_Q) as E_Q grows, with
bounded cost on bounded r. The abc estimate of HighCut
bounds all copies beyond the first by o(E_P), proving (6).

### The largest valuations without abc

Keep d≥e^(1−η), now without an upper restriction. Thus
p<r², by taking η sufficiently small in terms of ε.
Put j_pr=ν_r(p^d+1). Whenever j_pr≥j, we have
p^(r−1)≡1 modulo r^j. These residues lie in a group of
order r−1. By taking products of L such primes with
repetition, all below r^(2L), we see that at most
O_L(r^(1/L)) suppliers have j_pr≥2L. Choose L>4l.

At most 2l−1 suppliers have j_pr≥4l floor(r^(1/(2l))).
Indeed with 2l such suppliers the products with all exponents
between zero and floor(r^(1/(2l))) would be distinct integers
below that common prime power, and would number more than
r−1. This is impossible in the group. After omitting these
few extreme suppliers, the remaining j_pr≥2L cost

    O_l(r^(1/(2l)+1/L) log r)

at r. Increase L if needed so 1/L<ε. This is o(H_r)
uniformly as r grows. Bounded r have bounded retained
suppliers and bounded j_pr. The previous paragraph with
J=2L covers all remaining copies. Removing the largest actual
payments saves at least as much as removing the selected
extreme ones, as required.

## Consequence for size and its limitation

In a unitary perfect n, all payments between odd vertices
enter with total capacity H_r at r. Thus (6) implies

    E_P + E_Q ≤ (1+o(1)) log n,                                 (8)

even when P and Q overlap. Indeed the total passing out of P
is at least E_P and the complementary incoming capacity is
log n+log 2−E_Q. The binary row can be included in P with a
large exponent. In particular for every fixed α>0, take l
large and κ small. All non-root vertices satisfying (1) can
be included in P, and Q can contain every odd recipient with
e_r≥r^α. Under abc, either log n dominates the height of these
vertices by an unbounded factor along a subsequence, or almost
all their outgoing log weight goes to rows of exponent <r^α.
In the latter case the first copies counted at their
recipients have at most the threshold in (7).

The estimates leave open a large supply of simple or relatively
low-exponent recipients. They also allow arbitrary height jumps
and trees of increasing depth. They do not prove unrestricted
finiteness.

## Additive size charge at the original scale

There is a direct unconditional size consequence. Use a band
[X,2X) with X^(1−o(1)) simple odd primes P. Let Q be any set
as in (1), with κ small. Write F=Σ_P H_p, E=Σ_Q H_q and
E_even for the part of E with e_q even. Then

    log n ≥ (3−o(1)) a log 2 + (1−o(1))(F+E+E_even).             (9)

Indeed a≥|P|−1=X^(1−o(1)). Apply OrderPowers at 2 and Q,
retaining prime-power payments of size >X^(2−ρ) for fixed
0<ρ<1 with (1−κ)(2−κ)>2−ρ. The receiving bases avoid
P and Q by the full power and order cutoffs. Keep only the
binary and even-exponent sources for this calculation. The
receiving rows have combined height at least
(1−o(1))(a log 2+E_even) by column balance, including when
payments overlap. Each such row pays at most two binary
copies, since binary seeds are never 7 mod 8 and recipients
of even powers are 1 mod 4. Their number is O((a+E_even)/log X).
The Q rows return at most O(|Q| log X)=o(E) bits. The P rows
return o(F) bits, because for fixed ε>0 only O(X^(1−ε))
integers in the band are −1 mod 2^ceil(ε log₂ X). Hence
the remaining odd rows have height at least
a log 2−o(a+E+F), by the binary valuation identity and
Σ log(1+1/X_r)≤log 2. Adding the disjoint sets proves (9).

With rational abc we can use **all** the sources 2 and Q,
obtaining for fixed α>0 and sufficiently small κ=κ(ρ,α)

    Σ_{r>X^(2−ρ)} min(e_r,r^α) log r ≥ (1−o(1))(a log 2+E).     (10)

Indeed retain first copies by OrderTail and take l large
so 1/(2l)<α. Choose ε small and then κ so the sources
meet the exponent requirement in (6). The counting proof
of (7) applies without the target exponent hypothesis and
gives at most r^α copies at each remaining large target after
o(a+E) losses at the sources. The other cap follows from
column balance. Neither (9) nor (10) gives an upper bound
on n in terms of the abundance scale.
