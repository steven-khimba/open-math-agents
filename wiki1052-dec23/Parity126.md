# Two residues replace the polynomial division

Within the entropy-equality draft the largest incoming row now has
height **at most 59/136**, accounting for at most **59/68** of all
incoming mass. The proof uses the short row offset twice, modulo
the physical return and modulo its paired departure. It needs no
polynomial divisibility argument. General finiteness remains open.

Use [Near124](Near124.md) and [Margin125](Margin125.md) notation.
By Strict123 it suffices to exclude a long row of height 7−h in
sixteenth units with 0<h<1/17. The physical locations up to the
question of which leg contains W follow as in Margin125. In fact
2h<2 and 4h<1 suffice for the two missing cut budgets there, and
1+2h<2 keeps the smaller payments below the second cut.

## A sharper estimate if W is not short

Write ht W=1+u and ht y=1+v. If W is not short then u≤h since
the total nonshort mass outside W₈ is at most 1+h. Also 0≤v≤h.
In the notation of Margin125, A,B,J have heights u,u+v,v.
Write λ=n/d in lowest terms. Its denominator divides the denominator
of b/y⁸. Since b and y are powers of the same prime and ht b≥8,
ht d≤8v. Moreover

    ht λ = w−1−9v

by the equation for m₁ r, since ht r=8+w and ht S₁≤h.
The exact odd integer divisible by W is

    t n B⁹−m₁ I₀ T d B A⁸+t S₁ d A⁹.

The first term has height ht d+w−1+9u. So does the second
since ht I₀=w−1−v. The last has at most this height because the
segment offset S₁ involves only the other extras and negligible
multipliers. Thus divisibility gives

    1+u ≤ 8v+h+9u,    hence    1 ≤ 8v+h+8u ≤ 17h.

This is impossible. W and V therefore lie on distinct short rows.

## Two equations at small cost

Use the integers D,N,C,E,H,F₁,G,L of Margin125. The estimates
through its first payment order remain valid. Indeed C costs six,
E seven, and the final right side in the sign test costs sixteen,
strictly below the height of y since 16h<1. The error in D Z−N
still has upper height −4+h since l≤1+h and l+k≤1+2h.
Thus only the forward order W then V needs consideration.

Set β=H D−C y. The exact integer relation is

    β W V+D y(F₁ W+G)=E.                                  (1)

Here β is negative of cost at most seven as in Margin125. In the
row sum G is odd since it contains the initial term with only odd
extras left after extracting y, and all later terms have an even
preceding multiplier. Both F₁ and H are even since they include
the multiplier from the W row with only odd factors removed.
In particular F₁ W+G is odd.

First reduce (1) modulo y. We have J W=A y−B and
T'₄ V=m₄ T₄+B₄ N₄, where y divides N₄ since its receiver is
a selected row and R₄ is a different payment. Thus

    y divides J T'₄ E+β B m₄ T₄.

The two terms cost at most eight and twelve respectively, since
m₄ costs at most two. This yields exact equality to zero. Write
ν for the binary valuation. The odd factors J,T'₄,B,T₄ and even
m₄ give

    ν(E)=ν(β)+ν(m₄)>ν(β).                                 (2)

Next multiply (1) by H A² and use H D=C y+β. Modulo W this gives

    W divides H E A²−G B(C B+A β).

The first term costs at most 3+7+4=14. The second costs at most
3+3+max(6+3,2+7)=15. Again this is an equality to zero. By (2)
and oddness of G,B,

    ν(C B+A β)=ν(H)+ν(E)+2ν(A)>ν(β).

Since A is even, ν(C)>ν(β). As y is odd we conclude

    ν(H D)=ν(β+C y)=ν(β),    so    ν(D)<ν(β).

But (1) and (2) give ν(D)=ν(β) since W,V,y and F₁ W+G
are odd. This contradiction proves the bound (7−1/17)/16.

The two-residue argument itself works whenever the displayed
costs clear the heights of W and y. The remaining numerical
bottleneck here is the case W outside the short leg.

Run `python3 check_parity126.py` and compare with
[parity126.log](parity126.log). The tests check exact identities,
height arithmetic and valuation implications. The placement
arguments and earlier entropy reductions remain informal.
