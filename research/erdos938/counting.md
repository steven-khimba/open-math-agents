# A subpower counting bound for Erdős 938 under abc

Local research note. No claim of priority or a full resolution. The counting argument below is a mathematical proof conditional on the constant form of abc. Only the two indicated arithmetic lemmas have been formally verified here.

Let N(T) count triples of consecutive positive powerful numbers in arithmetic progression with first member at most T. Assuming abc, for each ε > 0,

    N(T) ≪_ε T^ε.

The same argument counts all positive powerful triples x−d, x, x+d with x ≤ T and 0 < d ≤ C√x, for any fixed C, with constants allowed to depend on C. Thus the argument cannot by itself prove finiteness. Van Doorn's [Theorem 1](https://arxiv.org/abs/2605.06697) provides infinitely many triples satisfying that weaker condition.

## Why this range suffices

Write the triple as x−d, x, x+d. The next square strictly above x is at most x+2√x+1 and is powerful, so d ≤ 3√x. For x ≥ 36 this implies x−d ≥ x/2. It suffices to count centres x ≤ 2T plus finitely many exceptions. A possible initial zero in the Lean indexing affects finiteness by at most one triple.

## Valuations

Let g = gcd(x,d), u = x/g, v = d/g, S = (x−d)x(x+d) and R = rad(S/g³). Write κ(n) for the squarefree integer with n/κ(n) a square, and K for the product of the three κ values. Put E = S/(g²R²).

We have K | E and g | E². Indeed for any prime, write a,b,c for its exponents in the three terms and m = min(a,b,c) for its exponent in g. No exponent equals 1. Set s = a+b+c, r = 1 if s > 3m and 0 otherwise, and k equal to the number of odd exponents. These are the exponents in S, R and K respectively. Then

    k + 2m + 2r ≤ s,       5m + 4r ≤ 2s.

For m=0, if any term has positive valuation its largest even contribution is at least 2. For m≥2 and r=0, use k≤3 and k=0 for even m. For m≥2 and r=1, s≥3m+1 proves the second inequality. For the first, the sum of the three valuations rounded down to even integers is at least 3m for even m and at least 3m−1 for odd m, since at least one exponent is larger than m. These bounds suffice. See E938.valuation in Separation.lean.

## ABC controls the kernels and gcd uniformly

The triple (u²−v², v², u²) is positive and pairwise coprime. Its radical is at most Rv. For any δ > 0, the constant form of abc gives

    (x/g)² ≤ Cδ (Rv)^(1+δ).

As d ≤ C√x, this yields

    R² ≥ c(δ,C) (x/g)^(4/(1+δ)) g²/x,
    E ≤ C'(δ,C) (x/g)^(4δ/(1+δ)),

where S ≤ x³ was used. Therefore E ≪ x^η for every η>0 on choosing δ=η/4. In particular g ≤ E² and each kernel is at most E.

## Separation inside a fixed set of four parameters

Fix g and the ordered triple of kernels. Take two distinct progressions with centres x,y in [Y,2Y) and differences d,e. Since x/g,d/g and y/g,e/g are reduced pairs, d/x ≠ e/y. Matching kernels make the three positive numbers

    A = √((x−d)(y−e)),   B = √(xy),   C₁ = √((x+d)(y+e))

integers. For Y ≥ 2C² we have 2de ≤ xy. The identity

    (2B−A−C₁)(2B+A+C₁)(xy−de+AC₁) = 2(xe−yd)²

makes the first factor a positive integer. The second is at least 2B and the third at least B²/2. Hence B³ ≤ 2(xe−yd)², verified in E938.separation. Dividing by 2B⁴ gives

    |d/x−e/y| ≥ 1/√(2B) ≥ 1/(2√Y).

All ratios lie in (0,C/√Y], so at most floor(2C)+1 distinct progressions are possible for these parameters in the block.

## Count and limitation

In each block there are at most O(Y^(2η)) choices for g and O(Y^(3η)) choices for the ordered kernels. Thus there are O(Y^(5η)) triples. With η=ε/5, summing the geometric series over dyadic blocks up to 2T proves the claim. All exceptional small blocks are finite.

Even one triple per dyadic block indefinitely would be compatible with this estimate. A proof of finiteness needs an eventual exclusion, whereas a disproof needs an infinite sequence for which every potential intervening powerful number has been excluded.
