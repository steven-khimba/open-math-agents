# An unconditional bound of one exponential per two chains

With the notation and chain count of [Defect30](Defect30.md), let
n be unitary perfect, let H be the largest binary logarithm of
an exact prime-power block, and let b count maximal odd chains.
Then, unconditionally,

    log* n ≤ b/2 + O(log* (b+2)),
    2K ≥ Ω(2^a+1) + 2 log* n − O(log* (2+log* n)),

where a=ν₂(n), K=Ω(n)−2ω(n)+3, and log* counts binary logarithms
until the argument is at most one. In particular the first estimate
also holds with H in place of n. This uses the chain method of
[lania980 with OpenAI Codex, Unitary.md, Sections 1–3](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md)
and the prefix calculation in [Defect30](Defect30.md). It requires
no primitive-root density estimate.

## The elementary length bound

Include the binary block as a singleton and order the B=b+1 chains
by increasing head x_i. Write h_i for the number of steps,
y_i=1+2^{h_i}(x_i−1) for the last term and L_i=log x_i.
For an odd head x_i=p^e, the term at index ord_p(2) would be
divisible by p. Only one exact block of n has that base, so

    h_i < ord_p(2) ≤ p−1 < x_i.

In particular h_i≤2^{L_i} holds for every chain.

Before chain i write P_i=N_i/D_i for the product of the preceding
ratios 2^{h_j}(x_j+1)/y_j, with D_i the product of those y_j.
Put g_i=2D_i−N_i, s_i=log D_i and z_i=log(D_i/g_i).
For i≤B the prefix is proper, hence g_i is a positive integer.
Writing c=log(4B), the elementary prefix estimates of Defect30 give

    L_i ≤ z_i+c ≤ s_i+c,
    g_{i+1} = 2^{h_i}[g_i(x_i+1)−4D_i] + 2D_i.

We prove for 2≤i<B, with C=100 B 2^B,

    L_{i+1} ≤ 2^{C(1+L_{i−1})}.                         (1)

## When the bracket is nonzero or the chain is short

If h_i≤s_i+1, including the binary singleton, then
z_{i+1}≤s_{i+1}≤2s_i+L_i+1. Otherwise 2^{h_i}>2D_i.
A nonzero bracket must then be positive, giving
g_{i+1}≥2^{h_i} and z_{i+1}≤s_i+L_i. Thus in either case

    L_{i+1} ≤ 3s_i+2c+1,
    s_i ≤ B(L_{i−1}+2^{L_{i−1}}),

which implies (1).

## When the bracket vanishes at an odd head

Here

    P_i = 2(x_i−1)/(x_i+1),
    P_{i+1} = 2(y_i−1)/y_i.

The remaining product y_i/(y_i−1) has even reduced denominator.
It must include the binary singleton, so every earlier chain is odd.
Let S be the sum of all earlier h_j. Taking binary valuations gives

    S ≤ ν₂(P_i) = 1+ν₂(x_i−1)−ν₂(x_i+1) ≤ ν₂(x_i−1),
    2−P_i = 4/(x_i+1) ≤ 2^{2−S}.                       (2)

Put M=L_{i−1} and A=10+B(1+M). Relabel only the earlier chains
as (u_j,d_j,v_j) for head, length in steps and last term, sorted
by d₁≥⋯≥d_{i−1}. We claim for every t that

    d_t ≤ 3A + Σ_{j>t} d_j.                            (3)

Suppose this fails. Replace the first t ratios in P_i by their
limits (u_j+1)/(u_j−1), forming P*. Its denominator divides the
product of the replaced u_j−1 and the unchanged v_j. This product
is at most 2^{A+Σ_{j>t} d_j}. Also

    P*/P_i = ∏_{j≤t} (1+1/(v_j−1)) ≤ exp(B 2^{−d_t}).

Since B 2^{−d_t}<1, the change in the product is at most
4B 2^{−d_t}. By (2) we have

    |P*−2| ≤ (4B+4) 2^{−d_t} < 2^{−A−Σ_{j>t}d_j}.

Rational spacing forces P*=2. If t=1 this gives
P_i=2(v₁−1)/v₁, hence x_i=2v₁−1, contradicting maximality of
the earlier chain. For t≥2 we have S≥2d_t and

    2−P_i = 2(1−∏_{j≤t}(1−1/v_j)) ≥ 2/v_t ≥ 2^{1−d_t−M}.

This exceeds 2^{2−S} because d_t>3A>M+1, contradicting (2).
This proves (3).

Summing backwards by (3) gives S≤3A(2^{i−1}−1). In consequence

    s_i ≤ BM+S,   L_i ≤ s_i+c,
    L_{i+1} ≤ s_i+L_i+2^{L_i}+c ≤ 2^{s_i+c+2}.

Since s_i+c+2≤C(1+M), this proves (1) also at an exact step.

## Iterating in pairs

Let W_i=2C(1+L_i). By (1) and 4C≤2^C we have
W_{i+1}≤2^{W_{i−1}}. Initially L₁≤c and, if present,
L₂≤2c+4B. Thus both initial W values have log* at most
log* (B+1)+O(1). Iterating separately on the two parities yields
log* L_B≤B/2+O(log* (B+1)).
Now H≤L_B+2^{L_B}, and each chain contains at most 1+H terms,
so log n≤B(1+H)H. These operations cost at most an additive
constant in log* starting from max(B,L_B,2), proving the first
bound. For the second, combine b+Ω(2^a+1)≤2K with the first
bound when b<2 log* n. When b≥2 log* n the count alone suffices.
