# The contributions at 2 and 3 when prime factors can be very large

Let n be unitary perfect with m=ω(n) tending to infinity. Write
a=v₂(n), b=v₃(n), A=a log 2, B=b log 3, L=log rad(n). Logs are
natural. Set α=3^(−v₃(a)), β=3^(−v₃(b)) for b>0 and β=0 for b=0.
Use x₊=max(0,x). Without any upper restriction on L we get

    L ≥ A+B + (A−B)₊ + (B−αA)₊ − o(L)     for b odd,           (1)
    L ≥ A+B + A + ((1−β)B−αA)₊ − o(L)     for b even.          (2)

Consequently along sequences with (A+B)/L tending to one,

* on the odd branch A/L and B/L both tend to 1/2 and eventually 3∤a,
* on the even branch A/L tends to zero, B/L tends to one and eventually 3∤b,
* on both branches the largest prime factor of n satisfies log P(n)=o(L).

The last conclusion uses Xiao's theorem below. Together with [OrderGap](OrderGap.md)
this forces L/(m log m) to tend to infinity but forbids any one prime
from accounting for a fixed positive fraction of L.

## Accounting on arbitrary subsets

Use the external [abc input](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L461-L467)
and the fixed S-unit gcd estimate exactly as in [OrderGap](OrderGap.md).
For P₂ and P₃ the sets of primes dividing 2^a+1 and 3^b+1 respectively
(take P₃ empty for b=0), the sum of prime logs in their union is
A+B+o(L). This argument only needs A,B=O(L) from abc, independently
of m. The intersection costs o(L).

For any subset R of primes dividing n, let C(R) be the sum of log
parts supported on 2 and 3 in q^e(q)+1 for q in R, with e(q)=v_q(n).
Uniformly,

    C(R) ≤ ∑_{q in R} log q + o(L).                               (3)

Indeed take the initial parts B_q and lifts E(q) of [MovingCapacity](MovingCapacity.md).
Here B_q divides q+1. For s=|R|≥1, ranking within the pairs of
valuations of B_q as in [RadicalPacking](RadicalPacking.md) gives
∑ log B_q ≤ ∑ log q − s log s + O(s log(2+L/s)).
The sum of log E(q) is at most s log(C L) by e(q) log q≤2L+O(1).
The net error is O(s log(2+L/s))=o(L) since m=o(L).
In particular near equality A+B=L+o(L) forces equality up to o(L)
in (3) on every subset by applying it also to the complement.

## Which primes can contribute?

Every odd q in P₂ has q≢7 modulo 8, since otherwise 2 is a square
of odd order. Thus its payment at 2 is at most two copies. For b
even and positive every odd q in P₃ is 1 modulo 4 by the order of
3, so pays just one copy at 2. For b odd every odd q in P₃ is
1 modulo 3. Indeed if q≡2 modulo 3 then q≡5 or 11 modulo 12.
In the first case 3 is a nonsquare and its order is divisible by 4.
In the second it is a square of odd order. Neither divides 2b
with even order. These tests are quadratic reciprocity.

Only q≡2 modulo 3 can pay 3. Such primes in P₂ divide 2^(αa)+1,
since 3∤(q−1) and removing powers of 3 preserves the half-order
condition. Likewise in P₃ they divide 3^(βb)+1 when b>0. Thus
by (3) the maximum payment at 3 from the union is αA+o(L) for
odd b, and αA+βB+o(L) for even b. The maximum payment at 2 is
B+o(L) for odd b and o(L) for even b, since m=o(L).

The total payments are A+log 2 and B by the unitary identity.
Apply (3) outside the union to the sum of the two remaining
nonnegative requirements. This gives (1) and (2). For odd b with
3|a the extra cost is at least (A+B)/3. For even b with 3|b it
is at least 2(A+B)/5, improving to 2(A+B)/3 when also 3|a.

## Excluding an individual prime of positive logarithmic share

Assume A+B=L+o(L) and take a subsequence with log q≥cL for some
prime q dividing n and fixed c>0. Then q belongs to P₂ or P₃,
since the outside log mass is o(L). Apply near equality in (3)
to this singleton. The lift costs O(log L), so q+1 has part
outside 2 and 3 of log size o(L).

For q in P₂ its 2-part in q+1 is bounded. For q in P₃ with b
odd its 3-part is trivial, and for b even its 2-part is bounded.
After passing to a subsequence we therefore have

    q | p^d+1,      q+1 = ℓ^h U,      log U=o(L),
    d log p=Θ(L),  h log ℓ=Θ(L),    p,ℓ in {2,3}.

If p=ℓ, take k nearest to d/h, a bounded nonnegative integer.
Modulo q, p^h U≡1 and p^d≡−1. For d≥kh this gives
q | p^(d−kh)+U^k, and for d<kh it gives q | 1+p^(kh−d)U^k.
Both positive integers have log at most (log q)/2+o(L), impossible.

If p≠ℓ, apply [Xiao, Theorem 1.3](https://arxiv.org/pdf/2110.01751#page=2)
over the rationals with places ∞,2,3 to (u,v)=(p^d,q+1) and
polynomials X+1,Y−1. The log height outside these places is o(L)
and both coordinate heights are Θ(L), so every fixed positive
almost-unit tolerance holds eventually. The gcd has log at least
log q≥cL. Taking a sufficiently small fixed error puts the points
in a fixed proper Zariski closed subset of the torus.

To exclude that subset, clear denominators and remove powers of Y
in a nonzero polynomial vanishing there. We can use integer
coefficients by taking a product of conjugates. Its constant term
in Y is a nonzero polynomial F(X), so ℓ^h divides F(p^d).
This contradicts v_ℓ(F(p^d))=o(d). To see the latter, use
[Schlickewei's theorem, Bilu 2.3](https://arxiv.org/pdf/0907.2098#page=4)
on the vector (1,u,…,u^t) for t=deg F≥1. Use coordinate forms at
infinity and p, and at ℓ replace one coordinate with the linear
form for F having nonzero coefficient there. The infinity and p
products cancel, all coordinates are ℓ-units and the remaining
product is |F(u)|_ℓ. Exponential smallness in d on an infinite
subsequence would put the vectors in finitely many proper linear
subspaces, impossible by the polynomial root bound. Constant F
is immediate. This finishes the exclusion.

## Checks and scope

[Lean](CrossGap.lean) checks four linear inequalities only
([axioms](CrossGap.log)). [Local tests](check_cross_gap.py) cover
the residue restrictions, stripping powers of 3 and the loss
comparisons ([log](cross_gap.log)). The main argument is written
mathematics. The external abc proof was not independently rebuilt.
The two possible near-equality patterns still permit many primes of
individually negligible logarithmic size. No upper bound on a follows.
