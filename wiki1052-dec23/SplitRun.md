# Compressing runs across a split prime

This is a local lemma for [selected payment trees](SelectedTrees.md).
All logarithms are binary. Use the [base-2 Artin density input](ArtinForest.md#inputs-and-provenance)
for long runs, and rational abc with exponent 3/2 as in
[Height](Height.md#input-and-scope). These are external inputs.
The two applications of abc below refine the [marked region
argument](ForestMoment.md#why-cheap-split-pieces-are-sparse).

Read a finite path upwards. Its input y and intermediate outputs
are odd integers greater than one. Each step is

    y ↦ (C_v y−1)/J_v,        C_v=2^g_v d_v,

with g_v≥1 and odd d_v,J_v≥1. The numerator X_v=C_v y−1 is
a power of a prime p_v, distinct across steps. The output is a
positive power of that same prime. Thus J_v divides X_v.
Call J_v>1 a split in this lemma. A unit step has C_v=2,J_v=1.
Use β=0.36937 and r=1/β. Put

    W=1+∑_{nonunit v} (log(C_v J_v))^β,         E=W^r.

**Claim.** The whole path costs O(E) in ∑ log(C_v J_v) after
setting aside at most two runs of unit steps. If two runs are set
aside, the intervening affine map fixes 1 and they can be replaced
together with that map by

    z ↦ 1 + λ 2^h (z−1),                                         (1)

where h is their combined length and λ>0 is rational of numerator
and denominator with logs O(E). For a single run take λ=1.
The original maps before and after (1) have total cost O(E).
When h is sufficiently large compared with E, at least c₀h/log h
distinct primes q≤h with 2 primitive divide the original input z−1
for some absolute c₀>0.

In particular the bound is independent of the number of splits.
The case with **two or more** splits actually has entire cost O(E),
with no exceptional runs. An empty path is allowed.

## Consecutive splits force bounded height

A piece with no split has all but one run of cost O(E) by the
[gap induction](FreeStep.md#1-bounding-the-gaps-between-runs).
This uses just the nonunit moment, the inequality
2^r>2+1/0.53949, and the long-run modulus. It works with any
actual input greater than one. The estimate holds locally with W
replaced by one plus the nonunit moment on the piece.

Consider consecutive splits u,v in upward order. Let P=X_u/J_u
be the lower output and Q=X_v the upper full power. Write

    w=1+∑_{nonunit z from u through v} (log(C_z J_z))^β,
    F=w^r.

Apply the preceding estimate strictly between them. Include
the last multiplier C_v, treating the last step as the integer
map to Q. The intervening maps up to the exceptional run have
the form y ↦ B y−b, and those after it up to Q have form
y ↦ U y−v₀, with B,U positive integers, 0≤b<B, 0≤v₀<U,
and log(BU)=O(F). The input BP−b is greater than one. With
h=0 for an empty run we have

    Q = U 2^h (BP−b−1) + R,       R=U−v₀>0,
    Q + C = U B 2^h P,            C=U 2^h (b+1)−R>0.

Here C is positive even at h=0 since there is a final step.
Also log C≤h+O(F) and

    log Q = h + log P + O(F),

since BP−b−1≥P−1 and Q≥2^h(P−1).
The base primes of P and Q divide J_u and J_v, respectively,
so their logs are O(F).

Apply abc with exponent 3/2 to both equations. For clarity,
if x+y=z, without coprimality we have
z ≪ (x rad(yz))^(3/2) by dividing by the common gcd.
In the first equation take x=R. The radical of
U 2^h (BP−b−1) Q has log at most log P+O(F).
In the second take x=C. The radical of QUB2^hP has log O(F).
Consequently

    log Q ≤ (3/2) log P + O(F),        log Q ≤ (3/2) h + O(F).

Adding gives h+log P=O(F). In particular all costs from u
through v, and both endpoint heights, are O(F).

Sum over consecutive pairs. Each split belongs to at most two
pairs and contributes at least one unit of moment. Hence
∑ w=O(W) and ∑ w^r≤(∑w)^r=O(E). Before the first split all
maps are increasing on integer inputs greater than one. In fact
each multiplies the input by at least C_v/2, and the product
of the exact correction factors (X_v+1)/X_v is at most 2 in
the unitary perfect application. Even without that identity,
each integer step multiplies by at least C_v^(1/2), since
y≥3 and C_v≥2. Thus the initial portion up to the first full
split power costs O(E). After the last split, a final piece
without splits has at most one uncontrolled run. The input to
that run has log O(E) by the endpoint height bound and the
other costs. The [run modulus](AllRuns.md#uniform-modulus-by-excluding-two-squares)
bounds its length by O(E) as well.

## One split and the fixed point

With just one split, keep one longest long run on each side.
If both exist let their lengths be h₁,h₂. The intervening map
is (A y−B)/D with A,D positive integers, B≥0 and
log(A+B+D)=O(E). This follows by composing steps, updating

    (A,B,D) ↦ (C_v A,C_v B+D,J_v D)

from (1,0,1). The bound B+D≤AD follows by induction. Both the
output of the lower run and the input to the upper run are
1 modulo a common odd Q₀ with log Q₀≥0.53949 min(h₁,h₂).
Hence Q₀ divides A−B−D, **without any need to invert D**.
If that difference is nonzero then the shorter run costs O(E),
and we keep just the longer one. Otherwise the intervening map
is 1+(A/D)(y−1), proving (1).

For h=h₁+h₂ use the longer of the runs. If this is the second
one, the input z₂ of that run satisfies

    D(z₂−1)=A 2^h₁ (z−1).

Thus every odd prime of the upper run modulus outside the divisors
of A divides z−1. For the lower or a single run the assertion is
immediate. In all cases a run of length at least h/2 supplies
≫ h/log h primitive-root primes by AllRuns. The lost primes
have total log O(E). Discarding primes below a small fixed
multiple of h/log h first, the number lost above that threshold
is O(E/log h), proving the claim for h sufficiently large relative
to E.


## Verification

The [local Lean checks](SplitRun.log) include the two inequalities,
affine identities, fixed-point formula and modulus transfer. The
[finite tests](selected_trees.log) exercise 237 fixed-point merges
and 432 two-cut identities. Neither verifies the analytic inputs.
