# A retained-core height gap and the signed primitive alternative

## Setup and receipt mass

Use the exact odd-row, retained-spine, and valuation setup of `erdos1052-fixed-giant-support-telescope.md` and `erdos1052-moving-giant-telescope.md`. The retained rows have odd prime bases above 3, dyadic successor cost one, and at most one retained output to the block. The number of rows is at most the binary exponent `a`. Let `B=log(∏D_p)` for the omitted factors, and let `r` count nontrivial omitted rows. Designate `k≥1` actual binary payments `P_i^{v_i}` into this block. Let `J_other` be the product of all genuine and omitted receipts into the retained block after removing exactly the designated payments, and put `M_other=log J_other`. This differs from the total seed mass, which can be of order `a`.

Let `K_core` be the union of forward retained orbits from the designated recipients, keeping all traversed rows, including cycles reached and any sinks. Every retained output from the core stays inside it. A retained input into the core from a row outside it becomes a genuine outside receipt when restricting to the core. Pre-existing omitted receipts into the core remain receipts. The number of retained sources of the core is at most `k`, because every nondesignated row in it has a predecessor along some designated orbit. The retained indegree sum therefore shows the number of core vertices with indegree at least 2 is at most `k`. The number of sinks is at most `k` as well. If a sink has height above `1+B+log 2`, it contradicts `p^e=2D_p−1`, so it will be ordinary in every threshold below.

An off-core retained supplier of a core vertex has a transient ancestor subtree disjoint from all other off-core supplier subtrees. Each vertex of an off-core subtree reaches that particular supplier edge upon first entering the core. None of those ancestors can be a designated recipient. Its supplying payment is at most the product of genuine and omitted receipts on that subtree, by the exact subtree cut. It follows that the product of all ordinary (nondesignated) genuine/omitted receipts into the restricted core, including new outside payments, is at most `J_other`. Pre-existing receipts on the core and those on the disjoint deleted subtrees are counted only once. This calculation makes no assumption on the outbound genuine or omitted payment from any removed component.

Now mark the core's receipt vertices, retained merges, and sinks. For `T>1+B+log 2`, every core mark with `log p≥T` outside the designated vertices and core merges is an actual nondesignated receipt of size at least `e^T`. Thus

```
# {marked p in K_core with log p ≥ T} ≤ 2k + M_other/T.       (1)
```

In particular there are at most `2k` such marks above `max(M_other,1+B+log 2)`. This includes the possibility that a designated recipient also takes some small indirect payment. At large thresholds, no nondesignated receipt can land at a giant prime.

## A gap from bounded designated support

Suppose `k`, `r` and the number `b` of controlled seed cofactor logarithms are bounded by fixed constants. These bounds are on designated binary support, branch rows, and cofactor representation, not on all receipt vertices. Suppose the exact seed form on the designated payments is

```
Σ v_i log P_i + Σ c_ν log S_ν − A log 2 = δ,
```

with nonnegative integer `c_ν`, positive odd integers `S_ν`, and coefficients at most polynomial in `a`. Put

```
H0 = max(10, 4+B, 2+M_other, log(a+3), max_ν(2+log S_ν)).
```

There are at most `2k` marked heights `1+log p` in the core above `H0`. For any fixed `λ>1`, take the adjacent levels `H_i=H0^(λ^i)`, for `0≤i≤2k+1`. At least one of the `2k+1` disjoint open intervals `(H_i,H_(i+1))` contains no marked height. Then every core mark is ordinary with `1+log p≤H_i` or giant with `log p≥H_(i+1)−1`. At all these thresholds the giant-mark count is bounded by `2k`. The forward-closure proof therefore uses only boundedly many giant surrogate steps, in place of its general weighted bound by `(a+B)/F`. Its threshold is bounded by a fixed power of `H_i`, since `B≤H0≤H_i` and `log a≤H0`. Choose `λ` larger than that fixed exponent. This certifies ordinary-to-giant forward closure. The number of giant-to-ordinary terminal spines is then at most `k`. The telescope bound with pooled frontiers likewise is at most a fixed power of `H_i`, because the controlled seed bases are at most `H_i` in log height and each ordinary designated root adds at most one more such logarithm. Enlarge `λ` once to cover both exponents. The case where no designated root is giant is handled directly by Matveev on the controlled seed form, since its error scale exceeds all the same height bounds.

Consequently there is an effective `C=C(k,r,b)` such that, if the seed correction has a strictly positive sign and `0<δ≤C0 exp(−T_seed)` with `T_seed>H0^C`, this setup is impossible for sufficiently large `a`. The telescope nonvanishing argument for a positive seed is unchanged. For example, a polylogarithmic nondesignated receipt mass and omitted mass, and fixed designated/branch complexity, are incompatible with a near-dyadic positive exact seed of negative-log scale exceeding every power of `log a`. This no longer needs a certified height gap supplied as a separate hypothesis. The same proof permits `M_other,B` to grow as sufficiently small powers of `T_seed` when `r` stays bounded.

For the full seed `2^a+1`, the correction is positive of scale `T_seed≈a log 2`. If a proposed block includes all significant seed support through a bounded number of designated direct recipients, every undesignated binary receipt has product bounded by the residual binary cofactor `S`. If all other true incoming odd payments have product `I`, then

```
M_other ≤ log S + log I + B.
```

Thus with fixed `k,r,b`, either one controlled-mass hypothesis is violated at a power scale, or the prescribed near-dominant block cannot exist. In a source component of the original odd payment graph there is no odd outside input `I`. For a primitive-only block that isolates the top layer, proper lower layers do not directly pay a top-primitive prime. The same bound then holds with the residual **top** layer factor in place of `S`, but `I` must include indirect arrivals from lower-layer descendants and any other outside odd donors. This is the point where indirect support bounds can be used without requiring the complementary lower factors themselves to be small.

## Signed correction and pure resonance

Suppose instead `|δ|≍exp(−T_seed)` with either sign, still with `T_seed>H0^C`. If a giant-to-ordinary terminal exists, the initial joint form is nonzero by its positive odd terminal power. Every centred form is nonzero by the exact Fermat-to-3 argument in the fixed-support note. Peeling therefore gives the same contradiction regardless of seed sign. When there are no ordinary terminal spines, the initial form has no frontiers or endpoint powers. If it is nonzero, its error is bounded by `O(a exp(−F)+exp(−T_seed))`, below the Matveev lower bound. If it vanishes, its exact shape is

```
(Σ L_i−A)log 2 + Σ log D_i + Σ_ν c_ν log S_ν
+ Σ_(ordinary designated i) v_i log P_i = 0.
```

All odd terms are nonnegative contributions, so every retained giant spine is pure, every controlled odd cofactor equals 1 when occupied, and no designated ordinary seed contribution is present. The giant subsystem is closed and the sum of its strictly positive inverse corrections is exactly `−δ`. Thus `δ<0`. If a pure spine of length `L_i` pays `Q_i=q_i^{u_i}`, its correction is `−log(1−(1−2^(−L_i))/Q_i)`, between `1/(2Q_i)` and `2/Q_i`. Consequently

```
log Q_i ≥ T_seed−O(1) for every giant-spine payment,
min_i log Q_i ≤ T_seed+log a+O(1).
```

This leaves a pure subsystem whose payment scale matches the signed complementary layer scale. The dyadic count below excludes it under the additional phase condition.

## Excluding a single isolated payment in the top-primitive case

For `a=M m` with `M` a power of 2 and `m` odd, a raw top-layer factor has normalised ratio

```
R = Φ_(2a)(2)/2^(M φ(m)) = ∏_(d|m)(1+2^(−Md))^μ(m/d).
```

Suppose `μ(rad(m))=−1`, let `t=M m/rad(m)`, and put `x=2^(−t)`. The next allowed odd multiple after the leading divisor exponent is at least `3t`. Geometric tail bounds give

```
R = (1+x)^(−1) (1+ρ),  |ρ| ≤ (1+o(1)) x^3.
```

Assume every giant mark in the pure resonance subsystem is top-primitive, i.e. `ord_q(2)=2a`. Its exact product identity is `∏_i (1−C_i/Q_i)=R`, with `C_i=1−2^(−L_i)`. Suppose all but one spine payment satisfy `Q_i≥a² 2^(3t)`. There are at most `a` spines. Their product is `1+O(x^3/a)` and hence the remaining spine satisfies

```
Q = C(2^t+1)+O((1+o(1))2^(−t)),  C=1−2^(−L).
```

The error constant here tends to 1 from above, by solving exactly `1−C/Q=(1+x)^(−1)(1+ρ')` with `|ρ'|≤(1+o(1))x³`. If `L<t`, the target is an integer minus `2^(−L)`, at distance at least `2·2^(−t)` from the closest integer. If `L=t`, it is within `2^(−t)` of the even integer `2^t`, which cannot equal the odd prime power `Q`. If `L=t+1`, it is within `2^(−t)` of a half-integer, again impossible. If `L≥t+2`, the only integer within the given error of the target would be `2^t+1`. A top-primitive prime dividing that integer would have order dividing `2t<2a`, contradiction. All cases are impossible for sufficiently large `t`.

Thus at least two distinct giant-spine payments occur below `a² 2^(3t)`, allowing the same marked prime to receive them on distinct spines. Together with the lower bound they both have `log Q` in `[t log 2−O(1),3t log 2+2 log a]`. This uses the exact raw top layer in the pure zero case and the primitive order at the endpoint. Mere congruence `q≡1 (mod 2a)` does not suffice for the last rounding contradiction.

## Relation to H2

`R1.H2` places no bound on nondesignated incoming mass, omitted complexity or the number of designated primitive recipients. In a phase-1-mod-4 block the result forces one of the masses or complexities to grow. Without that phase, a negative top correction can leave a pure subsystem with two comparably scaled retained payments under the stated primitive-order assumption. H2 does not supply the small-mass hypotheses of this analysis.

## Closing the pure signed case by a dyadic count

The pure signed case above is itself excluded under the bounded-core hypotheses if every giant mark is `1 mod 4`. This includes the intended top-primitive case at even binary exponent. It avoids any isolated-payment assumption. Keep the more explicit two-payment resonance alternative for a pure subsystem where this phase assumption or the weighted exponent bound below is unavailable.

Let `G` be the set of giant marks in the closed pure subsystem, and write `g=|G|`. For each pure compressed spine of length `L` and delivery `q^u` its affine equation is exactly

```
p^e−1 = 2^L(q^u−1).
```

For `φ_p=v_2(p−1)`, LTE and the phase assumption give

```
L = φ_p + v_2(e) − φ_q − v_2(u).
```

Sum over all giant spines. Every giant mark has one outgoing spine. The zero-form condition gave `Σ L=A`, so, writing `G0` for vertices of indegree zero in the compressed giant graph and `E2=Σ_(p∈G) v_2(e_p)`, one obtains

```
A = Σ_(p∈G)(1−indeg(p))φ_p + E2 − Σ_spines v_2(u)
  ≤ Σ_(p∈G0) φ_p + E2.
```

Every root in `G0` is a designated recipient, since its whole full power must be supplied by a designated receipt. Conversely, a designated vertex can initially be a nonroot. The exact negative seed identity in the zero case has no ordinary designated terms and no occupied odd cofactors. Hence

```
Σ_(designated p) v_p log₂ p = A + δ/log 2 < A.
```

The preceding two identities yield

```
Σ_(p∈G0)[(v_p−1)log₂ p + (log₂ p−φ_p)]
+ Σ_(designated p outside G0) v_p log₂ p < E2.
```

All summands are nonnegative. At bounded core complexity `E2=O(g log a)=O(k log a)`. The certified giant floor `F` exceeds this bound after translating logarithm bases. There can therefore be no designated recipient outside `G0`, and each `v_p` at a root is 1. Put `d_p=(p−1)/2^φ_p`, a positive odd integer. Then `D=∏_(p∈G0) d_p` satisfies `log₂ D<E2`. Furthermore the exact seed form becomes

```
log D + (Σ_(p∈G0) φ_p−A)log 2
   = δ − Σ_(p∈G0) log(1+1/(p−1)) < 0.
```

The right side is bounded in absolute value by `O(exp(−T_seed)+k exp(−F))`. The left is the logarithm of `D/2^j` for an integer `j`, and it is strictly negative. When its absolute value is at most 1, `2^j≤eD` and the integer gap `2^j−D≥1` gives `−log(D/2^j)≥1/(eD)>e^(−1)2^(−E2)`. This contradicts the preceding exponentially small upper bound, since `F,T_seed` exceed `E2 log 2+log(k+1)` by arbitrarily growing margins. In particular it closes the signed top-layer case outright under the same small-mass and bounded-complexity hypotheses as the positive seed case, whenever the giant block has phase `p≡1 mod 4`.

The last argument also applies in a moving-complexity pure case without a bound on `g` if the observed dyadic exponent mass `E2` satisfies `E2 log 2+log(k+1)=o(min(F,T_seed))`. Thus a surviving negative zero-form case amid genuine moving complexity would have to pay a substantial dyadic exponent mass or leave the stated phase.
