# A growing-depth obstruction for residual paths, including mergers

Use [TwoGeneration](TwoGeneration.md) with b even, L=log b,
N=b log 3, S=√(NL), Δ≤C S for fixed C. Thus T=O_C(S).
Keep the individual prime copies in the products Z_p, p>3,
as labelled directed edges. A path may revisit a vertex or edge.
A terminal vertex has Z_p=1. Fix J>1 and 0<ε<1/2.

Start with any label from Q ending at p₀≤b^J, where Q is
the set of simple 3-returning primes in that note. Consider
any continuation through primes above 3, writing

    p_i^f_i+1 = M_i w_i p_{i+1},    f_i=v_{p_i}(n),

where M_i is the full 2,3-part and w_i is the product of
all prime copies above 3 other than the chosen copy. Include
a last step with p_{i+1}=1 and w_i=1 at a terminal vertex.

There is δ=δ(ε)>0 such that, for K=⌊δ L/log L⌋, apart from
O_{C,J,ε}(S/(L K)) starting **labels**, every continuation
of K steps (or terminating sooner) must satisfy at least one of

    ∏ w_i > b^(1/2−ε),             ∏ f_i > L^δ.                    (1)

This includes shorter continuations that terminate. More precisely
the number of labels admitting a length k≤K continuation that
violates both strict inequalities is O_{C,J,ε}(S/(k L)) for
each k, and early terminations violating both have a power saving
in b. A path that voluntarily stops early is tested at its own k.

There are Ω_C(S/L) such starting labels for sufficiently large
fixed J. Indeed by SelfProfile at least N/2−o(N) returning
height has m>√b, while m>b^J costs at most O_C(N/√J)
by H²≤N log m and Σ_Q log m=O_C(S). Every remaining prime
has H≤√J S and supplies a label through z=m/2>1. The proof
below also works with a fixed cap F≥2 on individual exponents
and k=⌊δ log L/log F⌋. In that case the second alternative
is impossible. Thus almost every start must shed a polynomial
product off the path or meet an exponent exceeding F by that depth.

## Counting paths backwards

Set η=1/2−ε and γ=1/2−ε/2. For all but O(b^(1/2−ξ))
distinct starting primes, for some ξ>0, every path with k≤K,
W=∏w_i≤b^η and ∏f_i≤L^δ satisfies

    p₀ ≥ b^γ ∏ M_i.                                              (2)

To prove this fix the entire tuple of w_i,M_i,f_i. Write
B_i=M_i w_i, D_i=∏_{j≥i}B_j and D_k=1. Knowing p_{i+1}
modulo D_{i+1} prescribes p_i^f_i modulo D_i. The number of
unit solutions is at most (2 f_i)^ω(D_i) when f_i≥2 and one
when f_i=1, by the unit groups modulo prime powers and CRT.
If a prime p_i is not a unit it must be one of the prime
divisors of D_i, adding at most ω(D_i) candidates in total
at that step, independently of the number of later classes.
Consequently p₀ lies in at most

    (1+K ω(D₀)) (∏ f_i)^(2ω(D₀))

classes modulo D₀. This also covers a terminal step.
Since D₀ has no prime divisors outside 2,3 and the support of W,
the factorial bound gives ω(D₀)≤3L/log L for large b.
Thus the number of classes is ≤b^(6δ+o(1)).
The number of starts violating (2) is at most this times

    1 + b^γ/W.

For clarity about the uniformity of the tuple count,
log p_i≤(log p₀+K log 2)L^δ by forward induction,
so log M_i=O_J(L^(1+δ)), using the product cap also on f_i.
For δ<1/4 there are ≤L^4 choices of (M_i,f_i) per step
eventually, or ≤b^(4δ) over the path. For any fixed σ>0
the sum of 1+b^γ/W over ordered w-tuples with W≤b^η is
at most

    (b^(η(1+σ))+b^(γ+ησ)) ζ(1+σ)^k,

by comparison with the absolutely convergent product of sums.
Choose σ=ε/8, δ=ε/100. Summing over k≤K costs b^o(1).
The exponent is at most γ+ησ+10δ+o(1)<1/2,
proving (2). Starts violating a path bound have f₀≤L^δ,
so even counting all their incoming labels preserves a power saving.

## Converting this count to a total height obstruction

Take any length k continuation avoiding (1) at a nonexceptional
start. Put F_i=∏_{j<i} f_j. Taking logs and telescoping gives
for each 1≤i≤k

    log p_i / F_i ≥ log p₀ − Σ_{j<i} log B_j / F_{j+1}
                  ≥ (γ−η)L.

In particular no terminal is possible. Choose one such path
per qualifying starting label and charge each of its k edges
after the initial label a fraction 1/F_i at step i.

Even summed over all depths these fractions use at most one
unit of each label. To see this, truncate after depth h and
induct. Labels from Q can occur only initially, because those
primes already receive their unique copy from 3. For any
other label leaving p, its total charge through depth h is
bounded by 1/f_p times the total charges on incoming labels
through depth h−1. There are at most f_p such labels, and
each path occurrence chooses only one outgoing label. This
proves the induction including cycles. Thus all charged logs
sum to at most T. Each path costs at least k(γ−η)L, giving
the asserted bound.

The alternatives can coexist. This does not yet exclude a network
that repeatedly branches, or one in which successive mergers
make the product of exponents grow rapidly.
