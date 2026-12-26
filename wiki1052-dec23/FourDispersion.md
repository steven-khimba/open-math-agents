# Four suppliers force dispersion across height scales

Assume the fixed-loss rational abc inequality used in
[GlobalSupplierEntropy](GlobalSupplierEntropy.md). Let n be unitary
perfect and let S contain 2 and every odd prime with more than one
supplier. Any other prime factors of n may be included. Use binary
logs and set

    H_q = ν_q(n) log q,     d_q = log q,      q∈S.

Each positive payment to q has weight w=ν_q(X_v+1) log q, where
X_v is the full power of v in n. Count all suppliers individually,
including those outside S. Let L_q be the total beyond the largest
**four** payments to q. No equality among the first four is assumed.

## A uniform bound on the number of large roots

Fix λ>0. Take the constant C_λ≥4 from the geometric prefix bound
in [GlobalSupplierEntropy, (3)](GlobalSupplierEntropy.md), increasing
it if necessary. For 1≤p≤3/2 put

    N = ||H||_p,       η = λ + (C_λ ||d||_p + ||L||_p)/N,
    x = p−1 + √η.

Then uniformly in these choices,

    sup_{t>0} t^p #{q∈S : H_q≥t} / N^p ≤ 80 x.                    (1)

At p=1 the upper bound can be replaced by 8√η+8η. Only C_λ
depends on the quantitative abc input. In particular there is no
factor depending on the number of roots or on the range of heights.

With probability weights H_q^p/N^p, every interval [t,2t) has
mass at most 2^p·80x. More generally the k largest roots together
have mass at most 80x(1+ln k), by ordering their heights and applying
(1) to each. Thus if x tends to zero, any fixed positive share
requires both Ω(1/x) different dyadic bands and exp(Ω(1/x)) roots.

For example, suppose for each fixed p>1 sufficiently close to one
there is no uniform bound of ||H||_p by a constant times
||d||_p+||L||_p. Choose p=1+u tending to one, λ=u³, and for each
p take a violation large enough that η≤2u³. Then every fixed
positive fraction of the pth moment requires a height ratio at
least 2^Ω(1/u). This strengthens the finite-depth patterns in
[FourInputs](FourInputs.md) by counting the spread of the full
moment. It does not exclude solutions with that spread or show
that a four-supplier norm bound holds.

## Keep the threshold in the geometric estimate

For a payment to q put z=w−d_q. Use the trees rooted at S obtained
by following whole payments to vertices outside S. Each sending
vertex belongs to one tree. The arithmetic input is that for every
increasing convex function φ with φ(0)=0,

    Σ_{payments from tree s} φ(z) ≤ Σ_{j≥1} φ(2^(−j) A_s),
    A_s = (1+λ) H_s + C_λ d_s.

This follows from the prefix bound by weak majorisation. At a
target q, keep the four largest w and pad with zeros if necessary.
Their z values, also padded with zeros, have sum at least

    h_q = (H_q−L_q−4d_q)₊,

since the total receipt is H_q+[q=2]. Jensen's inequality, followed
by summation over the source trees, gives

    4 Σ_q φ(h_q/4) ≤ Σ_{all payments} φ(z) ≤ Σ_s Σ_{j≥1} φ(2^(−j) A_s).   (2)

Fix t>0. For every integer i define

    f_i = Σ_s (H_s^p − (2^i t)^p)₊ / N^p,
    g_i = 4^(p−1) Σ_{j≥1} 2^(−jp) f_(i+j−2).

Both sequences are nonnegative and nonincreasing. Also f_i≤1 and
g_i≤4^(p−1)/(2^p−1)≤2. We claim

    f_i ≤ g_i + 6η.                                                (3)

When x>1 we have η>1/4, so (3) follows from f_i≤1. At p=1
this case has η>1 and also permits error 2η. Now assume x≤1.
Use φ(y)=(y^p−(2^(i−2)t)^p)₊ in (2) and multiply by 4^(p−1)/N^p.
This gives exactly the desired comparison with h in the numerator
on the left and A in place of H on the right, with unchanged N.
For any two nonnegative vectors v≤w the cost of replacing v by w
in a sum of thresholded pth powers is bounded by

    Σ (w_s^p−v_s^p) ≤ p ||w||_p^(p−1) ||w−v||_p.

Use Hölder for p>1 and the sum itself at p=1. Here ||H−h||_p≤η N,
||A−H||_p≤η N and ||A||_p≤2N. The cost on the left is at most pη
and that on the right at most 2p·2^(p−1)η. Their sum is at most
6η for p≤3/2. For p=1 the geometric weights sum to one and the
combined error is at most 2η.

## The recurrence at four inputs

Put q=2^(−p) in this section only, and b=2^(p−1)=1/(2q).
Separating the first geometric summand gives the identity

    g_i = f_(i−1)/(4q) + q g_(i+1).

It is the four-input scaling in (2) that gives this particular
coefficient. With error e=6η in (3), or e=2η at p=1, the identity
implies

    g_(i+1) ≥ 2b g_i − b² g_(i−1) − b² e.

The two characteristic roots coincide. Put G_i=b^(−i)g_i.
Then

    G_(i+1) − 2G_i + G_(i−1) ≥ −e b^(1−i).

For each positive integer m, apply this at i=0,−1,...,1−m.
Each right side is at least −e b^m. Summing the consecutive
differences with weights m,m−1,...,1 gives

    G_(−m) ≥ G_0 + m(G_0−G_1) − e b^m m(m+1)/2.                  (4)

On the other hand monotonicity of f gives

    G_0−G_1 ≥ g_0−g_1 ≥ (f_(−1)−f_0)/(4q)
            ≥ (1−q) t^p #{s∈S : H_s≥t} / (4q N^p).               (5)

Indeed each H_s≥t contributes exactly (1−q)t^p before normalising
the difference of the two f values. All other contributions are
nonnegative.

For x≤1 choose m=floor(1/x), so m≥1/(2x), m+1≤2/x and b^m≤2.
We have G_(−m)≤4. Therefore (4) gives

    G_0−G_1 ≤ 4/m + 6η(m+1) ≤ 20x.

Since q≤1/2, (5) proves (1). For p=1 take m=ceil(1/√η) instead.
Now b=1, G_(−m)≤1 and the slope is at most
1/m+η(m+1)≤2√η+2η. This gives the stated endpoint estimate.

## Checks and limitations

A temporary Python script checked (2) on all five known examples,
using every admissible choice of S. For each tree it took the
maximum of H_s and all the prefix sums divided by their respective
factors 1−2^(−j) as the finite prefix bound A_s. It checked the
two inequalities in floating point at p=1, 1.001, 1.01, 1.25, 1.5
and at 17 dyadic thresholds. All 89,080 paired comparisons across 1,048
root sets passed.

A second in-memory test used exact rational arithmetic on 60
synthetic lists of H_s^p, with b equal to 1, 17/16, 9/8, 5/4 or
7/5. It used the maximum positive discrepancy f_i−g_i on the
relevant indices as the error. The test checked 29,040 recurrence
steps, 1,680 backward sums and the threshold lower bound in (5).
The scripts were temporary. Neither test establishes an abc
constant or proves the asymptotic arithmetic input.
