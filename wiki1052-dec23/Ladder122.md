# A second input row must reach one sixteenth

In the entropy-equality draft at least two rows carry input
extras of height ≥1/16 each. At equality in the largest-row
bound of Quarter121, only the long-quarter case with w=1 in
sixteenth units can remain, and the short input is then a
single physical return up to negligible factors.

The argument below is informal. In particular it uses the
simultaneous physical cuts of Layers64.

## The three departures

Keep sixteenth units and e=1. Both placements in Quarter121
have one output row jump four, one two, and remaining mass
two in jumps ≤1. For the long quarter this follows from
j=3, g=2, l+d=1. For the short quarter the common jump is
two and the long total is two, with no jump ≥2. In the latter
case we must check even the jumps after the first reverse
long jump of size one. Their total is at most one.

The four and two are single physical payments up to negligible
factors. Otherwise they would exceed the already exhausted
budgets below four and two respectively. The selected rows
exhaust the output below eight, four and two, retaining at
each step just the payments strictly below that threshold.
Use endpoint filling and the negligible aggregate estimates
as in Distance66. Thus the Layers64 departures W₂,W₄,W₈
have heights 1,2,4. The corresponding exterior multiplier
products m₂,m₄,m₈ are small even integers.

Suppose that the product of the earlier long extras P₀ and
short extras I, of combined height one, crosses below two
outside the physical return R₂ up to small factors. This
holds if p,w<1. If w=1, p=0, it also holds unless R₂
supplies I. We derive a contradiction under this supposition.

## Persistent input and the path formulas

Write Y for the physical complementary input below two.
It has height one, R₂ has height one, and Y consists up
to small factors of the persistent inputs in P₀ I. Hence
it stays intact at the higher cuts. Ignore only factors
of negligible total height, keeping their exact ratios as
positive small coefficients. For input products these
ratios are odd over odd.

At each level s=2,4,8 write N_s for the complementary input,
i_s for the exterior path extras, B_s for its offset, and
T_s,T'_s for the two small odd defects. Then

    T'_s W_s=m_s T_s+N_s B_s,       m_s R_s=i_s W_s+B_s.

For s=4,8 the product N_s i_s consists of the previous
input labels, each allocated to one of these two products,
up to small odd factors. To justify this, after adding the
path the expanded output has height s/2 and contains the
selected outputs of sizes strictly below s/2, of total
height s/2. Those outputs cross the lower cut. Thus any
remaining rows between the cuts receive negligible total
from the expanded core. From below they can receive at most
s/2−1 since Y already crosses to the selected rows. This
contradicts the subset lower bound s/2 for any nonempty
remainder. Additional internal factors divide the small
expanded defect, as in Lift70. Physical payments are never
split in this bookkeeping. Y always belongs to N_s.

All polynomial identities below use the physical Y as the
argument. Coefficients are small rationals, degrees bounded,
and a polynomial of this kind vanishing at Y must vanish
identically by leading-term dominance. Put b_s=ν₂(m_s)>0.
Since N₂=Y and i₂ is small, W₂ is affine with even constant
and odd slope over odd denominators. R₂ is affine with
positive coefficients, both of valuation −b₂.

## A test at the first new extra

At s=4 or 8 suppose an earlier physical return R supplies
the first substantial extra of the new path and is the
only substantial extra on that row. Let n=(s/2)/ht R be
an integer. The incoming selected payment there and R
have the same prime base, so the former is γ Rⁿ for a
small odd ratio γ by their heights. Compose up to that row:

    i₀ W_s+B₀=m₀ γ Rⁿ.

Here i₀ is odd small. If the row is first then m₀=1,B₀=0.
Otherwise m₀ is small even and B₀ small odd. In the uses
below W_s(0) is even and R(0) has negative valuation.
Thus the first-row option is impossible by constant terms.
Otherwise the left constant is odd. Comparing the leading
and constant valuations gives the necessary identity

    ν₂(lc W_s)=n [ν₂(lc R)−ν₂(R(0))].                     (1)

Here lc denotes the leading coefficient. When there is a
nonempty prefix, the leading term of B_s is B₀ times the
product of the extras from the marked row onwards. Indeed
all later offset terms omit at least that first substantial
extra. Thus its leading valuation is the sum of the leading
valuations of the substantial return labels used in i_s.

## Apply the test twice

If R₂ enters i₄, then N₄ is proportional to Y. Hence W₄
has even constant and leading valuation −b₂ by the preceding
offset rule. But (1) for R₂ requires zero. Therefore i₄ is
small and N₄ is proportional to Y R₂. In particular

    W₄=c₁+c₂ Y R₂,      R₄=c₃+c₄ Y R₂

with positive small coefficients. W₄ has even constant and
leading valuation −b₂. The constant and leading valuations
of R₄ are −b₄ and −b₂−b₄ respectively.

Now N₈ i₈ is proportional to Y R₂ R₄. The two returns cannot
be powers of the same prime since that would give R₄ equal
to a small multiple of R₂², impossible at the root of R₂.
Thus they cannot supply the same row. If i₈ uses at least
one return, W₈ has even constant and leading valuation
−2b₂−b₄. This follows by counting each label once in N₈
or the leading term of B₈. The first marked row test requires
zero for R₂, or −2b₂ for R₄. Both are impossible.

Thus i₈ is small as well. R₂ and R₄ therefore both persist
into the input below eight. Outside Y the only substantial
input there is the marked row U of height seven, by e=1
and q=s=0 in Quarter121 (s here denotes the later long
input mass). Both returns must be powers of its prime,
the contradiction just proved.

It follows that w=1 and R₂ supplies I. This forces a second
row of height one, as needed. The remaining endpoint and
general finiteness are not settled.

## The remaining departure is short

For completeness the remaining W₂ must be on the short leg.
Indeed the marked short row gives m₁ r=λ I⁹+S₁ as in Origin69,
with m₁ even small, λ an odd small ratio, and S₁ odd small.
If W₂ divided M a, then T' r=I T+M a S would force

    T' λ I⁹−m₁ T I+T' S₁ ≡ 0 modulo W₂.

Here I is a small odd multiple of R₂, and m₂ R₂=i₂ W₂+B₂
has all coefficients small with B₂ odd. The resulting argument
at W₂=0 has even reduced denominator, impossible for a rational
root of a polynomial with odd leading coefficient after clearing
small odd denominators. As in Origin69, divisibility forces
exact equality at this argument because all quantities there
are small and W₂ has positive height. Since all outputs at
this cut come from the selected rows, W₂ must be short.
The short output thus consists of payments of sizes two and
one up to negligible factors. This last observation does not
show that the two payments come from distinct rows on its own,
but Quarter121 gives a row jump of exactly two and total three.
