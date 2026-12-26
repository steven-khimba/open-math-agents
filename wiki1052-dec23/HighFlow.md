# A quantitative loss for total internal flow and arbitrary circulations

Let n be unitary perfect and G a subset of its prime divisors. Use
natural logs, write e_p = ν_p(n), X_p = p^e_p and put

    H_p = log X_p,      E = Σ_{p∈G} H_p,
    M_ps = ν_s(X_p+1) log s,      I = Σ_{p,s∈G} M_ps.

Assume the square-root threshold of [HighCutElementary](HighCutElementary.md)
outside any fixed finite set of bases, so

    e_p ≥ √p τ(p−1) exp(10 (log log(3p))²).

Here τ counts divisors. As E tends to infinity, uniformly in the
number of vertices and without any bound on the cycle lengths,

    E − I ≫ E / (log E)³.                                         (1)

For any real numbers 0≤f_ps≤M_ps with equal incoming and outgoing
sums at each vertex in G, let F=Σ f_ps. Then

    E − F ≫ E / ((log E)² log log E).                             (2)

This includes any superposition of directed cycles respecting edge
capacities, with arbitrary overlaps. In particular (2) also bounds
the amount that can be removed by cancelling such cycles. The
positive losses are smaller than a fixed fraction. The argument
uses classical logarithmic forms. It avoids the abc input used in
[HighCut](HighCut.md) to obtain the stronger I=o(E).

## One incoming edge with a quantified error

Set L=log E. Retain at most one incoming edge at each vertex.
We can arrange for the discarded total to be O(E/L⁶) while
retaining only sources with e_p≥E^(1/5) and odd targets. Here
are details of the quantitative version of the argument in
HighCutElementary.

Discard sources with e_p<E^(1/5). Outside the fixed exceptions
they have p≤E^(2/5), hence their combined log output is
O(E^(3/5)L). For remaining sources p≤E² for large E and there
are O(E^(4/5)) sources. Payments to 2 cost O(L) per source,
by the valuation of an odd power plus one or the even-exponent
case. For an odd target s with a payment from p, write e=e_p,
d=ord_s(p)/2 and j_ps=ν_s(p^d+1). Then d divides e, e/d is
odd and s≡1 mod 2d. The lifting terms ν_s(e/d) beyond j_ps
cost at most log e per source.

Put l=log log e and V=exp(8l²). Discard d<e/V. The primary
weight j_ps log s at each d sums to at most 2d log p, and

    Σ_{g|e, g>V} 1/g
        ≤ V^(−1/l) ∏_{r|e prime} (1−r^(−1+1/l))^(−1)
        ≤ (log e)^(−8+o(1)).

Indeed for r≤log e the sum of r^(−1+1/l) is O(log l) by
Mertens, and above this cutoff there are O(log e) terms each
O(1/log e). Thus the deleted total is O(E/L⁷).
Every remaining incidence has s≥2d+1≥E^(1/6) for large E.
Also p<s², since e/V>√p for large e. In fact

    e²/(V² (log e)^10) > p.

For e≥p this follows directly from V=e^o(1). Otherwise use
l≤log log(3p) and the threshold. Fixed exceptional bases satisfy
the first case eventually.

Count one copy on each remaining edge. For s≤d²/(log d)^10,
spacing in the progression 1 mod 2d bounds the total at fixed
source and d by O(d/(log d)^9). Sum using log d∼log e and
Σ_{d|e} d≤e(1+log e) to obtain O(E/L⁸). Otherwise s>p and
d≤√s (log s)^5. For each d dividing (s−1)/2 the possible p
are distinct roots of x^d+1 modulo s. Hence the number at s is
at most √s (log s)^5 τ(s−1), which is O(e_s/L⁸) by the threshold
and s≥E^(1/6). This proves the first-copy estimate.

At fixed s the total of the j_ps after omitting the largest
is at most twelve times the number of incidences plus O(√s).
Indeed p^(s−1)≡1 modulo s^j whenever j_ps≥j. Products of such
bases are also roots, and there are only s−1 roots modulo s^j.
Two valuations ≥4 floor(√s) would give more than s−1 distinct
products below that modulus by using both exponents from zero
to floor(√s), since p<s². Three valuations ≥6 floor(s^(1/3))
are impossible in the same way. Products of exactly six bases
with repetitions from those having j_ps≥12 are distinct up to
permutation and below s^12. Thus there are O(s^(1/6)) such
bases. The second largest costs O(√s) and the other high
valuations together cost O(s^(1/3+1/6)), proving the assertion.
Again √s=O(e_s/L⁸). Retain the whole edge with largest j_ps
at each target, restoring its lifting terms. All stated discards
together cost O(E/L⁶).

## A bound on the largest share in every retained row

Write h_p=log(X_p+1). The sum S=Σ_G h_p satisfies
E≤S≤E+log 2 by unitary perfection. For a retained payment
m=M_ps=g log s set C=(X_p+1)/s^g. Then

    p^(−e_p) s^g C − 1 = p^(−e_p).

Apply the weighted form of Matveev's estimate in
[Bugeaud, Theorem 2.2, p. 318](https://ocu-omu.repo.nii.ac.jp/record/2010686/files/00306126-55-2-315.pdf#page=6)
with the rational numbers p,s,C in that order. Take their log
height parameters to be max(1,log p), max(1,log s) and
R=max(1,log C). The exponent parameter is the maximum of one
and the three absolute exponents multiplied by their respective
log height parameters and divided by R. It is O(h_p/R).
Thus, as p,s≤E²,

    h_p/R ≪ L² log(2h_p/R),      h_p/R ≪ L² log L.

For the last implication use monotonicity of x/log(2x) at large
x, testing a sufficiently large constant times L² log L.
Since e_p≥E^(1/5), we must have R=log C for large E.
For some absolute c>0, putting δ=c/(L² log L), we obtain

    m ≤ (1−δ)h_p.                                               (3)

## Total flow

Use only the retained edges and let J be their total weight.
Their outgoing weights at p sum to at most h_p. The incoming
weight m_s at each s is a single edge or zero, and m_s≤h_s
by the exact valuation identity at odd targets. Put D=S−J.
With 0 log 0 interpreted as zero, the entropy sum satisfies

    Σ m log(h_p/m)
       ≤ Σ_p h_p log h_p − Σ_s m_s log m_s
       ≤ (1+log S)D.                                             (4)

The first inequality uses h_p>1, and the second integrates
the derivative of x log x up to h_s≤S.

If D≥δS/4 we already have the required loss. Otherwise the
sources sending at least (1−δ/2)h_p have combined h_p at
least S/2. In such a row let x be the largest retained fraction
m/h_p. When x≤1/2 the entropy divided by h_p is bounded below
by (1−δ/2)log 2. Otherwise put y=1−x∈[δ,1/2]. The other
fractions sum to at least y−δ/2≥y/2 and each is at most y.
They contribute at least (y/2)log(1/y)≫δ log(1/δ), by concavity
and the two endpoints. Summing and applying (4) gives

    D ≫ δ log(1/δ) S/L ≫ E/L³.

Restoring the discarded edges and replacing S by E costs only
O(E/L⁶)+O(1), proving (1).

## Arbitrary circulations

On all edges combined, conservation gives exactly

    Σ f_ps log(h_p/h_s)=0.

The discarded edges contribute O((E/L⁶)log S) in absolute value.
On the retained edges let J' be the sum of f_ps. By (3),

    δ J' ≤ Σ_retained f_ps log(h_p/f_ps)
          ≤ Σ_retained f_ps log(h_s/f_ps) + O(E/L⁵)
          ≤ S−J' + O(E/L⁵).

The last step uses x log(y/x)≤y−x for 0<x≤y and at most
one retained edge per target. Zero flow contributes zero.
Consequently S−J'≫δS. Restoring the omitted flow proves (2).
