# A modular restriction from all the other seed rows

Write a=ν₂(n) for a unitary perfect n and use binary logs.
Call the primes dividing F=2^a+1 seeds. Assign each odd nonseed
prime to any odd supplier of one copy of it. A child below means
a nonseed assigned to a seed. Put t_q=ν₂(q+1), b_q=(q+1)/2^t_q.
There are no restrictions on numbers of children, paths, or powers.

**Main result.** Suppose log n≤3a+o(√a). For a child q of p, use
only the children i of seeds **other than p**, written i∈I(q).
Put

    k_i = floor(log((i+1)/2) / log(q+1)),
    R_q = Σ_{i∈I(q)} (log(i+1) − k_i log(q+1)).

Then for every choice of assignments

    Σ_q t_q = a+o(a),           Σ_q (t_q−R_q)₊ = o(a).             (1)

Thus, up to o(a) bits in total, each child requires another full
share of its own size in remainders outside its entire parent row.
The same outside children can serve in many tests. Their costs
cannot simply be added as disjoint demands. The bound applies
even when every t_q is o(a).

There is also a signed version. Put

    W_q = Σ_{i∈I(q)} dist(t_i, t_q ℤ).

For a Mersenne child, if W_q falls short of t_q, either an
explicit height cost covers the shortfall or t_q divides one of
a short list of integers built from the other rows (§3). With a dominant parent p, let
D=Σ_{i∈I(q)} t_i, the same for every child q of p. If D=o(a/log a),
then on the Mersenne children of that parent

    Σ_{q of p, b_q=1} (t_q−W_q)₊ = o(a).                          (2)

The same conclusion includes **all** its children if in addition
D log V=o(a), where V is the product of extra seed powers below.
In particular V=1 suffices. Section 4 gives a count in each band.

Unlike the simultaneous approximation in
[AggregateSpacing](AggregateSpacing.md), here the modulus is the
child prime itself. Its siblings can have completely arbitrary
sizes and do not enter its modular test.

## 1. Costs and notation

Let X_r=r^ν_r(n), V=(∏_{r seed} X_r)/F, and write

    X_r=U_r ∏_{i assigned to r} i − 1                  (r seed).

Then V is an odd positive integer and the U_r are even with
1≤ν₂(U_r)≤2, since a seed cannot be 7 modulo 8. Indeed 2 has odd
order at such primes by the supplementary law. Use the cost

    Z=3+log V+Σ_{r seed} log(2U_r)+Σ_{i child} log(1+b_i).

For the conclusions in (1) and (2) we have Z=o(√a), and the number
m of odd primes of n is o(√a). Here are details of that input.
Put E=max(0,log n−3a). The estimate in
[AggregateSpacing, All seed children](AggregateSpacing.md#all-seed-children)
bounds m, log V, the sum of log U_r and the sum of log odd parts
of X_i+1 over nonseeds by O(1+E+√(a/log a)).
Our b_i divides the odd part of X_i+1 for odd exponents. For even
exponents b_i≤(i+1)/2≤(X_i+1)/2, the latter already odd. This
proves the cost bound. Multiplication over the seed equations
gives Σ log i=a+O(Z) over children, since ∏(1+1/X_r)≤2.
Thus Σ t_i=a+O(Z), also proving the first assertion of (1).

## 2. A signed reduction for a single child

In this section no size assumption on n is needed. Fix q of p,
write t=t_q, b=b_q, and abbreviate I=I(q). The exact congruence is

    ∏_{r seed, r≠p} X_r + V(1+2^a) ≡ 0 mod q,                     (3)

because X_p≡−1 modulo q. Choose any nonnegative integers k_i and put

    δ_i=t_i−k_i t,   N=Σ (−δ_i)₊,   P=Σ (δ_i)₊,    K=Σ k_i,
    L=floor((a+N)/t),   j=a+N−Lt,    M=max(K,L),   J=Z+M log b.

All sums here range over I. Replace i in each outside row by

    i′=(i+1)/(q+1)^k_i−1 = b_i 2^δ_i / b^k_i − 1,

writing X′_r=U_r ∏ i′−1. Denominators involve only 2 and b, so
reduction modulo q is legitimate. Clear them to obtain integers

    C=2^N b^M ∏_{r≠p} X′_r,   G=C+2^N b^M V,    H=V b^(M−L).

In particular H is odd. Using b 2^t≡1 modulo q in (3) gives

    q | G + 2^j H,      |G|≤2^(N+P+J),      H≤2^J.                (4)

The size bounds use |i′|≤(1+b_i) 2^((δ_i)₊) and the factors
2U_r in Z. Consequently

    t ≤ N+P+2J+4       or       C = −V(2^N b^M + 2^j b^(M−L)).    (5)

Indeed assume the size inequality fails. If j≤t−J−3 the sum
in (4) has absolute value below q≥2^(t−1) and must vanish.
Otherwise multiply by 2^(t−j) b modulo q. We get a multiple
of q equal to 2^(t−j) b G+H, which is odd and has absolute
value below q. Indeed t−j<J+3 makes the first term smaller
than b 2^(t−1), while H≤2^J<2^(t−2) and q≥3b 2^(t−2). This
is impossible.

For the k_i of (1), i′≥1, hence C is positive. Write
ρ_i=log(i+1)−k_i log(q+1)≥1. Then

    Σ |δ_i| ≤ Σ ρ_i + Σ log b_i + K log b,

because δ_i=ρ_i−log b_i+k_i log b. Also N≤Σ log b_i.
Under the hypothesis of (1), K≤Σ log(i+1)/t=O(a/t) and
L=O(a/t). Thus

    (t−R_q)₊ ≪ Z+(a/t)log b.                                     (6)

For t≤√a charge at most √a per child. For larger t the sum of
the right side is O(m Z+√a Z)=o(a). This proves (1).

## 3. Exact exceptions for nearest multiples

Choose k_i to be a nearest nonnegative integer to t_i/t, using
the lower choice in a tie. Now N+P=W_q, K≤2D/t, N≤D, where
D=Σ_{i∈I} t_i. In particular M≤(a+2D)/t. Under the hypothesis
of (1), the first alternative of (5) again costs only o(a) in
aggregate shortfall by the summation following (6).

For b=1 the second alternative of (5) requires at least one
δ_i≤0, since otherwise all i′≥1. For every b the second
alternative implies

    b^max(0,L−K) divides V.                                       (7)

Indeed if L>K then M=L and b^(L−K) divides C by clearing the
original denominators. The first term on the right of (5) is
divisible by this power too, and b is odd.

For b=1, first set aside t dividing some t_i+h for h=0,1,2.
For all other t, a nonpositive δ_i must be ≤−3. Let A be the
nonempty set of indices with δ_i<0 and let B be the set of
their seed parents. Then

    t divides a − Σ_{i∈A} t_i − Σ_{r∈B} ν₂(U_r).                  (8)

To prove this, put N_r=Σ_{i assigned to r}(−δ_i)₊. In a row
of B, N_r≥3. Every positive δ_i makes i′ a 2-adic unit, while
a negative one gives valuation δ_i. Hence ν₂(X′_r)=ν₂(U_r)−N_r
on B and zero elsewhere. Therefore ν₂(C)=d=Σ_{r∈B}ν₂(U_r)<N.
Equation (5) forces j=d. Substituting N=Σ_{i∈A}(k_i t−t_i)
in j≡a+N modulo t gives (8). This calculation also works for
odd b>1 when A is nonempty and the same three offsets are
excluded. When A is empty and b>1, the divisibility (7) still
holds, but positivity is not automatic.

## 4. Counting the exceptional indices

Assume D≤a/4. The number in (8) lies between a−3D and a,
since |B|≤|A|≤D. For any T≥√a, the number of Mersenne children
of p with T≤t<2T satisfying the second alternative in (5) is

    O(D/T)                                                        (9)

for large a. Indeed t is prime by the primality of 2^t−1.
Every t_i+h≥T in the discarded cases has t_i≥T−2 and at most
two prime divisors ≥T by size, costing O(D/T) choices. For
the other cases, as the real variable t runs through [T,2T],
membership of i in A changes only when t_i/t crosses an integer
or half-integer. Only t_i≥T/2 matter. Each such i has O(t_i/T)
crossings. Thus there are O(1+D/T) different sets A, including
the values at the crossings. Since A is nonempty we need T≤2D.
Each set gives at most two prime divisors ≥T in (8). This proves
(9). For T>2D no negative offset is possible.

Summing the weight bound O(D) from (9) through the dyadic bands
costs O(D log a). The smaller indices and the first alternative
of (5) already cost o(a), proving (2).

Finally suppose D=o(a/log a) and D log V=o(a). For sufficiently
large a, a non-Mersenne exception is impossible when t≤2D, since
L−K≥(a−2D)/t−1≥a/(2t), so (7) implies log V≥a/(4D).
If t>2D, every nearest k_i vanishes, and all i′=i are positive,
also impossible. This includes D=0 directly.

These arguments constrain the spread of outside indices. They
allow many widely spaced children, and give no finiteness proof.


## Numerical checks

For each a from 2 through 90 I used X_r=r^ν_r(F) and then
X_r=r^(2ν_r(F)), taking each distinct nonseed odd factor once
per row and leaving repetitions in U_r. These local tests allow
the same child to occur in two different rows. Both choices of
k_i gave 2,130 congruence checks in total, including three exact
zeros in (4), all with nearest multiples. Every reduced C was
integral, all three zeros satisfied (7), and none reached the
nontrivial case of (8).

For a separate example of (8) at the level of the congruence
alone take q=131071, t=17, i=129023, t_i=11, U=2, V=1 and
a=29. Then i′=−1/64 gives X′=−33/32, N=6, j=1 and
C+2^N+2^j=−66+64+2=0. Indeed 17 divides 29−11−1.
This example tests exact cancellation, without claiming an
actual seed configuration. The asymptotic statements are written
proofs.
