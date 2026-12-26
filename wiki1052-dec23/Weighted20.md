# A uniform square-root cut by weighting complementary divisors

Write T(x)=(log(3x)/log log(3x))^(2/3), with natural logs.
In [HighCut](HighCut.md) replace F pointwise for an absolute C by

    F₀(x) = min(F(x), √x exp(C T(x))).

For any finite set G of distinct primes with e_r≥F₀(r) and
E=Σ_G e_r log r tending to infinity, internal first copies weigh
o(E). With the rational abc input in HighCut the same holds with
multiplicities. Thus G accounts for at most (1/2+o(1)) log n in a
unitary perfect number. This limits the loss when τ(r−1) is large.

## Two estimates for one multiplicative weight

Group d by L≤log d<2L, L a sufficiently large power of two.
Put Z=L/log L, U=Z^(2/3). Set w(1)=1 and extend multiplicatively from

    w(p^k) = k^4 b(p),   b(p) = 1                         if p≤√Z,
                                U (log Z / log p)^2       otherwise.

For some absolute A, in every such block,

    Σ_{m≤exp(4L)} w(m)/m ≤ exp(AU),                            (1)
    Σ_{m|N} w(m)^(−1/2) ≤ exp(AU)   for log N≤6L.             (2)

For (1) take logs of the upper bounding Euler product.
Since Σ_{k≥1} k^4/p^k ≪ 1/p, small primes contribute O(√Z).
For the rest use Σ_{p>y} 1/(p log² p) ≪ 1/log² y by summing
Chebyshev's bound over dyadic intervals. For (2) each prime contributes
at most (Σ k^(−2))/√b(p) to the log product. Small primes again
cost O(√Z), the rest at most a constant times

    log N / (√U log Z) ≪ U.

## Delete at the source

Use [the source estimate](HighCut.md#a-uniform-estimate-on-one-source).
It only needs e_r≥√r exp(10(log log(3r))²) for sufficiently large r,
which F₀ ensures. Retain d=ord_s(r)/2≥e_r/V, V=exp((log log e_r)²),
s>d²/(log d)^4 and r<s. For s≤d³ write s=2dm+1 and discard when

    w(m) > (m/d) exp((A+1)U).                                  (3)

For fixed d there are at most d exp(−U) such m by (1), since
m≤d² and each discarded term w(m)/m exceeds exp((A+1)U)/d.
Each costs at most 3 log d in first copies. Uniformly log d∼log e_r
and U≫T(e_r), so Σ_{d|e_r} d≤e_r(1+log e_r) makes this extra
discard o(e_r log r). Nothing is discarded here for s>d³.

## Count the survivors at the target

For fixed odd s each d allows at most d distinct r by r<s and
r^d≡−1 modulo s. The d<s^(1/3) cost at most s^(1/3) τ(s−1)
in total, which is o(√s) by the elementary divisor bound.
For the remaining d we have (log s)/3≤log d≤log s, hence
only a bounded number of blocks and log(s−1)≤6L. Reversing (3),

    d ≤ √((s−1)/2) exp((A+1)U/2) / √w(m).

Each m determines d. Sum over m|(s−1)/2 using (2) with one
common w per block. Since U≪T(s), the retained count is
≤√s exp(B T(s)) for an absolute B. It is also ≤√s (log s)² τ(s−1)
by the original count. Taking C>B+1 gives o(F₀(s)) uniformly.

Sum against log s as in HighCut, with bounded targets contributing
O(1) by r<s and bounded exponents giving bounded sources. For repeated
copies the abc estimate there is unchanged. Alternatively the
[one-supplier argument](HighCutElementary.md#one-supplier-at-the-square-root-threshold)
applies with F₀ throughout, since its remaining steps require only
e_r/√r→∞ and e_r/V>√r for large r. Without abc this leaves the
largest payment per target uncontrolled.

## Different sources and targets

For fixed 0<β≤1/2 suppose sources only satisfy e_r≥r^β. Allow any
targets satisfying e_s≥s^((1/β−1)/2) exp(C_β T(s)). Then first-copy
weight is o(E_source+E_target) as that sum grows, and the same is true
with abc for all copies. The sets may overlap.

Indeed drop r<s from the source estimate and keep its other filters.
For a retained edge e_r≤d exp(O((log log d)²)) and d≤√s (log s)².
Thus each residue class now has at most

    1 + s^(1/(2β)−1) exp(O_β((log log s)²))

possible representatives. This multiplies the preceding root count
and is absorbed by the stated threshold for sufficiently large C_β.
Bounded targets still have bounded retained sources. This covers,
for instance, sources with e_r≥r^(1/3) paying targets of exponent
at least s exp(C_(1/3) T(s)). It does not control circulation among
sources all lying below the square-root range.

## The distribution of height in a hypothetical family

Put x_p=log e_p/log p and let μ be the probability measure assigning
weight e_p log p/log n to x_p. For every fixed 0<β≤1/2, γ>(1/β−1)/2,

    μ([γ,∞)) ≤ μ([0,β)) + o(1).                                (4)

Indeed the rectangular estimate bounds the input from x_r≥β by
o(log n). A bounded set of targets failing the exponential correction
has bounded height if it fails that threshold. The complementary
sources have total output at most μ([0,β)) log n + log 2.
Here and below use the abc input and let n grow.

There is also a sharp way to express the direction of this constraint.
For every fixed ε>0, all but o(log n) of the payment weight entering
targets with x_s≥1/2+ε satisfies

    x_r ≤ 1/(2x_s+1) + ε.                                       (5)

To see this partition [0,1/2] into equal intervals of length <ε,
round min(x_r,1/2) down to the grid, and apply the rectangular
estimate at each positive grid value β. For β=1/2 use γ=1/2+ε.
For smaller values at violating edges we have β>1/(2x_s+1) with
a fixed positive margin (ε minus the mesh), hence x_s exceeds
(1/β−1)/2 by a fixed positive margin too. The discarded zero
grid value cannot violate (5).

For example, up to negligible weight, targets with e_s≥s² must
be supplied by rows with e_r<r^(1/5+ε), for any fixed ε>0 by (4)
and its proof (use a smaller ε if needed). In particular if a fraction
ρ of log n is at x_s tending uniformly to infinity then at least
ρ−o(1) lies at x_r tending to zero, by diagonal selection. This is
compatible with a return via simple primes, the unresolved case.

[Finite controls](check_weighted20.py) compare divisor products and
both sides of the filter at varied cutoffs ([log](weighted20.log)).
They do not certify the asymptotics.
