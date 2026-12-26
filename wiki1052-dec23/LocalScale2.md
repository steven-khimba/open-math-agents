# A simultaneous return bound at the individual orders

Here the scale for a seed prime p dividing F=2^a+1 is

    d_p = ord_p(2)/2,       L_p = log₂ p^ν_p(F).

In particular d_p divides a with odd quotient. All logs below are
binary. Let n be unitary perfect with a=ν₂(n) tending to infinity
and log n=3a+o(a). Assign each nonseed odd prime to one supplier
of a copy. For a seed p consider the nonseed children q assigned
to it, writing t_q=ν₂(q+1). For ε>0 let B_p(ε) be the sum of
those t_q with t_q≥ε L_p.

**Simultaneously across all seeds**, for every fixed ε>0,

    Σ_p [ B_p(ε) − L_p + L_p²/d_p ]₊ = o(a).                    (1)

Consequently at least

    Σ_p L_p²/d_p − o(a)                                          (2)

bits come from children smaller than ε times their own seed in
binary height. One can instead delete the k largest children
**at every seed**, for fixed k, with the same lower bound on
the remainder. The number of orders and the number of selected
children in total are unrestricted. The little-oh is ineffective.
This argument uses the draft [reciprocal strip](ReciprocalStripCase.md).

## Localising the costs

Put X_p=p^ν_p(n), V_p=X_p/2^L_p, b_q=(q+1)/2^t_q. Then

    Σ_p log V_p + Σ_{q child} log b_q = o(a),
    Σ_p L_p = log F = a+o(1).

Indeed [GlobalResonance](GlobalResonance.md) bounds the product
of the V_p and all odd parts of nonseed X_q+1. For odd exponents
b_q divides the latter odd part, and for even exponents
b_q≤(q+1)/2≤(X_q+1)/2. Also the total log of odd payments by
nonseeds is o(a), as is the total log of payments from any row
other than the binary row into seeds. Excess copies at nonseeds
have total log o(a) since q^(e−1)≤2(X_q+1)/2^ν₂(X_q+1)
for exponent e, by 2^ν₂(X_q+1)≤q+1. The number of odd rows is
o(a) by the factorial bound. Hence the assigned children of seeds
have Σ t_q=a+o(a), using 0≤log(q+1)−log q≤1.

Lifting gives the crucial row-specific divisibility

    X_p divides V_p p^ν_p(a/d_p) (2^d_p+1).

The total log cost of the new factors is at most log a because
the primes are distinct. Put

    E_p=1+log V_p+ν_p(a/d_p) log p+Σ_{q child of p} log b_q.

Thus Σ E_p=o(a), L_p≤d_p+1+E_p, and the sum of all child
t_q at p is at most 2(L_p+E_p), by the product dividing X_p+1
and q+1≤q². Even if L_p/d_p is large the square term is harmless.
Indeed p divides 2^d_p+1 so log p≤d_p+1, and

    Σ_p [L_p²/d_p − L_p]₊ = o(a).

To check this, write L_p=L'_p+c_p with L'_p≤d_p+1 the log
of the exact p-power in 2^d_p+1 and Σ c_p≤log a. Expanding
the square costs O(1+c_p+c_p²) per row.

## Uniformity by contradiction

Choose η=η(a) tending to zero slowly enough that Σ E_p=o(η a).
Rows with E_p>η L_p have total L_p=o(a) and contribute o(a)
to (1) by the preceding estimates. On the other rows L_p→∞
uniformly and the number selected by the threshold is bounded
in terms of ε. The same holds for any choice of at most k children.

The positive part in (1) is uniformly o(L_p) on these rows.
Otherwise choose one offending row per member of a subsequence
and extract a limit x of L_p/d_p in [0,1]. If x=0, the product
bound sharpens to Σ_selected t_q≤log(X_p+1)+O_ε(1)=L_p+o(L_p)
since the list is bounded. If x>0, apply the reciprocal strip
with a there replaced by d_p, Z=X_p and multiplier
V_p p^ν_p(a/d_p). Its log and all log b_q are o(d_p). Extract
limits for the selected rates, discarding zero limits. The
strip gives Σ_selected t_q/d_p≤x(1−x)+o(1), contradicting
the offending choice. Summing proves (1) and (2).

## A quantitative concentration test

Choose any set S of seeds, even varying with a. Suppose that at
most r of them have each given order and that Σ_S L_p≥δa.
The total mass **within S** below the relative threshold ε,
or beyond the first k at each seed, is at least

    δ² a / (r Σ_{h|a, h odd} 1/h) − o(a).                         (3)

Indeed the per-row difference between total child weight and
L_p has absolute sum o(a). Its positive part sums to o(a)
by log(X_p+1)+Σ log(1+1/q) and the negative part then follows
from the total. Apply (1) on S and Cauchy–Schwarz with
Σ_S d_p≤r a Σ_{h|a, h odd} 1/h. The divisor sum is at most
a_odd/φ(a_odd), where a_odd is the odd part.

For example, if the odd divisor sum of reciprocals stays bounded
by C and each seed has at most k children, then **every** fixed
r largest seeds per order together have log weight o(a), since
(3) would otherwise leave positive mass beyond k. More generally
if the mass beyond k per seed is at most θa, any r choices per
order have total weight at most (√(r C θ)+o(1))a. This applies
when all participating seeds individually have log size o(a).
When many primes share each order or the divisor sum diverges,
(3) may give no positive limiting fraction. The estimates permit
arbitrarily many much smaller children.
