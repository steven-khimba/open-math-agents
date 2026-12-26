# A squared logarithm for large binary factors

Use the notation and deletion identity of [ManySeed2](ManySeed2.md).
Let a=bc with c odd, T=τ(oddpart(a))→∞, L=log₂ T.
Suppose for fixed η>0 and 0<ρ≤1/4,

    τ(c)≥ηT,       b≥T^ρ,       log₂ p ≤ T^(ρ/4) for all p²|c prime.

Then the elementary deletion argument gives

    log₂(JH) ≫_{η,ρ} T (log₂ T)².

In particular it suffices that the odd part is squarefree and
either the binary part or a single prime factor of a is ≥T^ρ.
Move that factor to b, losing at most half the divisors.
More generally, a prime power p^e exactly dividing the odd part
with p^ceil(e/2)≥T^ρ suffices if the repeated primes obey the
displayed size condition. No restriction is needed on simple
prime factors of c. There is no cap on log n.

## Keeping the loss prime in the precision budget

Use the groups in ManySeed2, discarding the O(L) gain and first-loss
indices. At least ηT/2 divisors are ≥√c≥√(ηT), so we may take d>1.
At every retained index a loss prime P is either 1 or satisfies
P²|d, hence log P≤T^(ρ/4). Also g_d≥b. These two inequalities
are what allow more rounds without counting divisors of U.

Take groups with both J_d and V_d at most 2^M, M=ρ L²/1000.
Do **not** assume J_d=1. The corrected identity throughout deletion is

    A f_d = 2^t P U / J_d,

since initially the root product is J_d F_d/P. Here J_d stays
fixed even when roots are removed. Write R for the common value.
We claim R≠1 throughout. After any deletion, a removed root's entire
power divides U and exceeds the part of J_d on that prime. If no
root has yet been deleted, a removed leaf divides U but not J_d.
Either way PU=J_d is impossible.

Initially J_d=1 is covered by the real comparison of ManySeed2.
Otherwise assume R=1, hence PU=J_d by oddness. Every vertex X
then satisfies 1/X≤A−1=O(2^(−g_d)). Take the least prime p
dividing J_d. It is an augmented root with p≤2^M and p>3.
If its full exponent is even, h_p=(X_p+1)/2 exceeds 2^M.
All odd prime divisors of X_p+1 are 1 modulo 4 in this case.
Any attached leaf q would have t_q=1 and so h_q=(q+1)/2>2^M
as well. With or without such a leaf the formula for U contradicts
U≤2^M. For odd exponent, the odd part of p+1 divides h_p.
It is nontrivial since a Mersenne prime above 3 has odd order
for 2 and cannot be a seed. Its prime factors are smaller than p
and too small to be attached leaves, so they divide U and hence
J_d. This contradicts minimality of p.

## Many rounds

Set D₀=T^(ρ/3), D_i=10^i D₀, and r=ceil(ρ L/10).
Then D_i≤T^(3ρ/4) for i≤r and T large. At the start of round i
we have log U≤D_i. Since 1/2≤R≤4, clearing the binary denominator
in R=2^t PU/J_d gives

    |R−1| ≥ 1/max(J_d,2PU) ≥ 2^(−3D_i).

Indeed if t<0 the denominator before reduction is at most 2PU.
The error |f_d−1|=O(2^(−g_d)) is negligible. Hence A−1≥2^(−4D_i).
There is a remaining terminal, and by (9) of ManySeed2 the smallest
one has log(X+1)≤5D_i. Its removal preserves the next U bound.

At each round discard groups whose chosen terminal has h<√T.
There are at most 5D_i√T such groups by distinctness of the
pairs (t_X,h). Over all rounds this is o(T). Any group surviving
r rounds has removed at least r/2 original terminals. Their h
multiply to a divisor of the original V_d, implying

    log V_d ≥ r L/4 > M.

Thus all but o(T) of the retained groups cost more than M in
log J_d or log V_d. Summing by (5) of ManySeed2 proves the claim.
As before, this is a written argument and leaves bounded T open.

[Exact arithmetic replay](check_large_group_cost.py) tested the
identity and the post-deletion exclusion PU≠J_d on 360 synthetic
groups, including 240 with extra powers and 78 with cyclotomic losses.
[Output](large_group_cost.log) covers 2,155 stages. These tests do
not establish the asymptotic estimates.
