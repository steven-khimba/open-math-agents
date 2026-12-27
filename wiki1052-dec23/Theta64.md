# A restriction on the location of a split relative to a merge

Measure binary logarithms in units H→∞. Consider a simple directed
configuration of physical payments. Two internally disjoint paths
run from a splitting row Z to a merging row X on base p. A common
return path runs from X to Z and has no other row on the two paths.
Write y,z for payments leaving Z and D,r for their respective
last payments into X. Thus D and r are powers of p. Write
X=L D r, and Z+1=C y z. The two paths have at least one internal
row each. The equations after composition are

    a D=P y+R,      m r=I z+S,       l Z=Q D r+N.             (1)

Here a,m,l are products of positive even row multipliers, P,I,Q
are products of extra incoming factors, with L included in Q.
The common path includes X and excludes Z. R,S,N are positive
integers. For instance, for successive rows U_i d_i+1=c_i d_{i+1}
the additive term is Σ_i (∏_{h<i}c_h)(∏_{h>i}U_h).
All terms in (1) are actual integers. In particular P and y
are coprime to p because they come from the other bases.

## Size assumptions

Assume the main cycle (common path, splitter and y path) has
minimum row log at least 1−o(1), and the z path has minimum
internal row log at least 1/2−o(1). The total row count has
log o(H) in unnormalised units. Assume the following limits of
normalised logs, with all parameters nonnegative.

    r → 1/2,       D → 1+x,       P → x,        Q → 1/2−x,
    a → b,         m → c,         l C → d,      I → 0,
    b+c+d=1/2.

Assume log L=o(H) in unnormalised units. Also assume log N/H ≤ 1/2+o(1). This last condition follows
if the substantial factors of Q precede those of l along the
common path. More precisely, if one can divide its rows into
two consecutive segments with total log multipliers o(H) on
the first and total log extras o(H) on the second, each term
in N has normalised log at most max(1/2−x,d)+o(1).

**Conclusion.** If x>0 then d≤x. If x=0 and d>0, the
two leg offsets obey the exact identity

    T' m R = T I λ a S,       λ=D/r²,                         (2)

where T,T' are the positive integer defects below. In particular
the powers of two dividing a and m are exactly equal, as all
other factors in (2) are odd (λ is an odd rational).

## Proof

Define

    T=l C a z − P Q r,       T'=l C a m − P Q I.

These are positive odd integers of unnormalised log o(H).
Indeed the ratios of the displayed positive and subtracted terms
are respectively the products of (1+1/row) on the main cycle and
on the entire configuration. Subtract one and use the minimum
heights and the displayed denominator sizes 1 and 1/2.
Eliminating z gives

    T' r=I T+l C a S.                                          (3)

Eliminating y from the splitter and common path equations gives

    T D=l C z R + P(N+l).

Consequently, using the numerator and denominator of λ in lowest
terms, the rational

    J=T I λ r−l C m R

satisfies

    r J=I P(N+l)−l C S R.                                     (4)

The denominator of λ has unnormalised log o(H), since D and r
are powers of the same prime and log D/H→1+x≥1. Its numerator
has normalised log x+o(1). The same denominator clears J.
Each term of R has normalised log at most b+x+o(1), and each
term of S at most c+o(1). Thus (4) gives |J|≤2^((x+o(1))H).

Combining the definition of J with (3) gives

    T' J−I² T² λ = l C (T I λ a S−T' m R).                    (5)

If d>x, clear the subexponential denominator. The left has
absolute value at most 2^((x+o(1))H), strictly smaller than l C.
Thus it vanishes, proving (2).

If x>0, λ is an integer power of p of log (x+o(1))H.
But p does not divide R by (1), and the p-part of m has log
o(H). The internal z path has already supplied r, the y path
supplies D, and all other incoming copies at X together divide
L. Thus (2)
would force λ to divide T' m, impossible. This proves the claim.
