# A lower bound on the ordered outside exponents

Use the [cut notation](boundary.md), the sharpened [two-radical proof](two-radicals.md) and its constant-form abc hypothesis. Let D=log₂(1/δ). List the full exponents of outside odd primes receiving any output from J in nonincreasing order e₁,e₂,…, padding with ones. For every integer r≥1,

    D ≪ 2^k (e_r · 2^(2r−k/3))^(1/10321).

Thus for D≥2^(k−o(k)) one needs e_r≥2^(k/3−2r−o(k)) uniformly for 1≤r≤k/6. In particular at least floor(k/12) different outside primes have exponent at least 2^(k/6−o(k)).

## Proof

Use b bad or unused rows, g=k−b good rows and N≤b+1 runs as before. In each run pair consecutive positions disjointly from the start, excluding its final four positions. Select the first productive position of each pair (at least one exists), and from its new output take one prime with destination beyond the next three rows or outside. These destinations are distinct, since a prime is new only once. Internal destinations are heavy. At most g/3+2N good rows can be heavy.

Stop counting at the r-th selected outside destination in chronological order, at index i, or set i=k if fewer exist. Let P be the number of selected positions through i. Within each run even a truncated prefix of length m contains at least m/2−4 selections, since at most four final positions are excluded and at most one pair is incomplete. Therefore

    i ≤ 2P+b+8N,       P ≤ g/3+2N+b+r,
    3i ≤ 2k+43b+36+6r.

Each outside full power x=q^e satisfies (1−δ)(1+1/x)≤1 by the unitary product, hence 2^D≤x+1. For a selected outside destination through i, log₂ q≤log₂(x_j+1)≤9·2^i+1, since its source j≤i is a visited singleton endpoint with G_j≤9·2^j. Among the first r such destinations at least one exponent is ≤e_r. Thus D≪2^i e_r. If fewer exist this holds directly by i=k and the grouped bound.

Put L=log₂ D. We now have

    L ≤ 2k/3+(43/3)b+12+2r+log₂ e_r+O(1),
    L ≤ k−b/720+O(1).

The second inequality uses the integer penalty, including the bounded number of small exceptions. Add 10320 copies of the second to the first to cancel b. This proves the claim. [Escape.lean](Escape.lean) checks the fit, counting and interpolation implications only. Independent review checked the slightly weaker version replacing g by k in the heavy bound, giving 15b and denominator 10801.

The estimate does not control e_r unconditionally. When the exterior is just one prime, the sharper integer penalty already applies by counting destinations directly. This extension addresses arbitrary cuts with growing exterior support.
