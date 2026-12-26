# A quadratic count for paths with small odd outputs at their bottoms

Let n be unitary perfect. Partition the odd full powers into any
disjoint paths with links x ↦ 2^g x−1, 1≤g≤8, allowing singleton
paths. Include the binary power as a singleton. For each odd path
write its bottom as X=2^t d−1 with odd d, w=log(X+1), and take logs
to base two. Fix 0<α<1/2. Count

* m paths with log d≤w^α,
* b other paths, including the binary singleton.

Write k=m+b and H=max_p log(p^v_p(n)). Using the external inputs in
[PathPrices](PathPrices.md) and [DenseDivisibility](DenseDivisibility.md),
we obtain

    log H ≪_α b + √(b m).                                          (1)

Hence bounded b forces m ≫ (log H)², regardless of the total
number of rows on these m paths. This extends the [successor
scale argument](ScaleDensity.md), which used individual rows and
the sum of their odd log costs. The condition here is per bottom.
The product of the odd parts is unrestricted. If the cover is the
one in PathPrices, then k≤2R+9, giving b(R+1) ≫ (log H)². Thus
R=O(log H) forces order log H bottoms with log d>w^α.

## Path factors

Fix 2α<ν<1. For a path among the m, the sum s of the link costs
is O(w^ν) by [PathPrices (4)](PathPrices.md#short-paths-above-nearly-pure-powers-of-two).
Writing P=2^s X−B for the top gives 0≤B<2^s. Its abundance is

    2^s(X+1)/P = (1−y)^(−1),      y=c/(2^(s+t) d),
    c=2^s+B,                     2^(−w)≤y<2^(1−w).

In particular log c and log d are O(w^ν). These bounds will be
used independently. For any path the height estimate gives
log P≤O(w), and the numerator of its abundance has log O(w).

Order paths by increasing bottom, assigning w=log(X+1) also to
the binary singleton. As in PathPrices, the proper prefix value
U/V, starting at 1/2, has

    0<1−U/V≤K 2^(−w),            w≤log U+log(2K),                 (2)

where w is the next bottom size and K=6k. For the second inequality
separate V≤2U from V>2U and use integrality. Reduction is optional.

## An interval of consecutive small odd outputs

Take any contiguous run of l≥1 paths among the m in this ordering,
with U₀/V₀ the prefix before it. Let σ=(1−ν)/4, and set

    J = ⌈log U₀⌉ + ⌈log(2K)⌉ + ⌈(2k)^(1/σ)⌉ + 2.

For any sufficiently large integer j with T=J 2^j at most the last
w on the run, put r=σj, λ=r/T. Consider the paths on this run
with w<T. The resulting prefix is proper and satisfies (2) with T
in place of w. Define f(x)=x for x<1 and 2^(−x) for x≥1. We claim

    ∑_{w<T} f(λw) ≥ r/16.                                         (3)

Otherwise absorb the paths with λw<1 into U₀/V₀ by multiplying
numerators and denominators, obtaining U/V. Write U=2^S H₀ with
H₀ odd. The sum of the absorbed w is below T/16. Since k≤T^σ
and ν+σ=1−3σ, we have

    log U ≤ J + T/16 + O(T^(1−3σ)),
    log H₀ ≤ J + O(T^(1−3σ)).

For the other paths under T expand W=U∏(1−y_i)^(−1) into the
positive series U∑_v ∏ y_i^v_i. The product W/V is the prefix.
For nonnegative integer vectors v write D(v)=∑ v_i w_i.
As in ScaleDensity, since −log(1−x)≤2x on [0,1/2],

    ∑_v 2^(−λD(v)) ≤ 2^(r/8),      #{v:D(v)≤T/2} ≤ 2^(5r/8).

Every vector in this last set has ∑v_i≤r/2. Put
Q=(∏ d_i)^⌈r⌉ over the unabsorbed paths under T. For these vectors
Q clears the odd denominators and

    log(Q H₀ ∏ c_i^v_i) ≤ J + O((1+r)T^(1−3σ)).

The bound uses the sum of at most k log d_i and the largest log c_i.
Fix a uniform constant for this estimate and take L to be the
ceiling of the right side plus ⌈r⌉+3. There exists an integer shift
0≤u≤T/8 avoiding

    0 < ∑ v_i(s_i+t_i) − S − u ≤ L

for every such v. Indeed at most 2^(5r/8)(L+1)=o(T) shifts are
excluded, since J/T=2^(−j) and 2^(5r/8)≤T^(5σ/8). All little-oh
bounds here are uniform as j grows.

Consequently in Q 2^u W each term of degree D(v)≤T/2 is integral
or contributes at most 2^(−r−3), with total fractional contribution
below 1/8 for large j. For higher degrees use y_i<2^(1−w_i)
and w_i≥1/λ to bound their sum by

    Q 2^u U · 2^(−(1−2λ)T/2) · 2^(r/8) < 1/8.

Thus Q 2^u W lies less than 1/2 above an integer. Since W<V,
V−W≥1/(2Q 2^u). Yet by (2), V≤2W and V−W≤K V 2^(−T).
Here W≤U 2^(r/8) since 1−λ≥λ. It follows that

    T ≤ log(2K)+log Q+u+log V ≤ 3T/16+o(T),

a contradiction, proving (3).

## Summing and restarting

Let Z be the last w in the run. Sum (3) through
j=⌊log(Z/J)⌋. For fixed w the arguments σj w/(J 2^j) shrink
by a factor at most 2/3 for j≥3. The sum of f is bounded by 6,
using f(x)≤1/x for x≥1. Therefore Z≤J 2^O(1+√l), with constants
depending on α and the chosen ν. Processing the run increases J
by O(lZ+1), hence log J by O(1+√l). By (2) each exceptional path
increases J by at most a constant factor. There are at most b+1
nonempty runs, so Cauchy–Schwarz bounds the total increase in
log J by O(b+√(bm)). The initial log J is O(log(2k)), absorbed
by the same bound. The largest bottom w is bounded by the final J
using (2) and unreduced products. Since H is at most a constant
times the largest w, this proves (1).

This is a written argument. It does not exclude large b or m.
