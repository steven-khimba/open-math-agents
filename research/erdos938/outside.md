# Bounding the outside roots at 23 for longer covers

Use the notation of [the low-degree calculation](small-covers.md).
Assume d≥4. The unit-root conclusion holds for n=12 and 14≤n≤22
as well. The argument leaves one possible outside pattern at n=13.

In fact the selector proof works up to the point where the total
weight outside must be divisible by 23. Since 2n<46 this weight is
exactly 23 if positive. Write π=√23. Let r>0 be the largest negative
valuation in absolute value, normalising v(π)=1. Scale every root by
an element of valuation r in a finite extension. The positive moments
of orders 1 through n−1 are still zero. In reduction, the number of
distinct nonzero residues is at most 11, since only outside roots can
contribute and each carries weight at least two. The Vandermonde
matrix on powers starting at 1 forces each nonzero residue group
to have weight divisible by 23. Hence there is exactly one such group,
and it contains all the outside roots.

Let a and b count the outside F and D roots with multiplicities.
Then 2a+3b=23 and (a,b) is one of (10,1),(7,3),(4,5),(1,7).
Their gcd is one. The two outside factors are defined over the local
field by invariance of the valuation, so ar and br are integers by
their constant terms. Thus r is integral. Use π^r as the scaling.
The common nonzero residue has a unit lift β in the ground field,
since it is unique and hence fixed by residue Galois. At n=12
there is only weight two left after counting both outside and inside
roots. No unit root of D is then possible, so d≥4 excludes (10,1).

For the scaled outside roots z_i consider the functional

    L(H)=Σ w_i H(z_i),   w_i=2 or 3.

We have L(1)=23 and L(Z^j)≡0 mod π^j for 1≤j<n because the
remaining roots after scaling are divisible by π. Write A(T),B(T)
for the products of 1−(z_i−β)T within the two groups. Their
nonconstant coefficients are divisible by π. Then

    Σ_{j≥1} L((Z−β)^j) T^j = −T(2A′/A+3B′/B).

Modulo π² this polynomial has degree at most h=max(a,b). Thus L
modulo π² depends only on the Taylor polynomial through degree h at β.
The powers Z²,…,Z^(h+2) span these Taylor polynomials, as β is a unit.
Since h+2≤n−1 in the cases considered, L vanishes modulo π².
In particular, at each index j>min(a,b) through h the sole possible
coefficient of A or B there is zero modulo π², by the displayed
identity since 2j and 3j are units.

Modulo π³, expansion of the logarithmic derivatives now bounds the
degree by H=max(h,2min(a,b)). Indeed quadratic terms can only use
two indices at most min(a,b), and cubic terms vanish. When H+3≤n−1
the powers Z³,…,Z^(H+3) span the required Taylor polynomials and
force L(1)≡0 mod π³. This contradicts 23=π².

The bound H≤10 suffices for n≥14. For n=12 and 13 all patterns
except (10,1) have H≤8, completing the stated cases. The exception
at 13 would require two unit D roots and no unit F root, since the
remaining weight is six and d is even and at least four. Thus d=4.
No claim of a full classification beyond the enumerated degrees is made.
