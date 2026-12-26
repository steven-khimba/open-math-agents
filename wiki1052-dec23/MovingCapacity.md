# A bound on exponent lifts from a changing set of primes

Let n be unitary perfect, e(q)=v_q(n), m=ω(n), L=log rad(n),
a=e(2), b=e(3). All logs are natural. For any odd prime ℓ and j≥1 put

    D=ℓ^j,    k=#{r prime dividing n : r ≡ 1 mod D},
    J(q)=v_ℓ(e(q)),    W=∑_{q|n prime, J(q)≥j} (1+(1−1/ℓ)(J(q)−j)).

Then uniformly as D grows,

    (1−1/ℓ−o(1)−2k/D) W ≤ (1+o(1)) k.                          (1)

In particular for D sufficiently large and D≥12k we have W≤3k.
The primes r, their number, and ℓ may all change with n. This uses
the [external abc inequality](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L461-L467)
at each fixed positive error, checked at statement level only.

## Proof

Write e(q)=u ℓ^J with ℓ not dividing u. Use the rows q^(u ℓ^i)+1
for j≤i≤J. Each divides q^e(q)+1 since ℓ is odd. Give the last row
weight 1 and every earlier row weight 1−1/ℓ, totalling W over all bases.

At height H=u ℓ^i log q the sum of logs of distinct odd prime factors
is at least (1−o(1))H by abc applied to the row, since log q≤H/D.
Every odd factor prime r outside the k allowed recipients divides
q^(u ℓ^(i−1))+1. Indeed the order divides 2u ℓ^i and r−1, hence
divides 2u ℓ^(i−1), and the smaller power cannot be +1 modulo r.
The deleted weight is at most H/ℓ+log 2. Thus summing log r/H with
row weights over allowed incidences gives at least (1−1/ℓ−o(1))W.

Fix an allowed r. At each base q where it occurs, let i₀ be its first
index. It persists to the last row. Its entire weighted contribution
from this base telescopes to

    w_q = log r / (u ℓ^i₀ log q).

Now z_q=q^(u ℓ^i₀/D) satisfies z_q^D=−1 modulo r. The
[column estimate](Capacity.md) applies to these different first
indices because the z_q are powers of distinct primes. Those w_q>2/D
sum to at most 1+9D^(−1/4)+8D^(−1/2)+O(2^(−D)). The final error
allows q=2 where r may equal the entire row. The others sum to at
most 2W/D since each selected base contributes at least one to W.
Summing over r proves (1).

## A consequence at 2 and 3

For ℓ=3 let h count prime bases q with 3 dividing q^e(q)+1, and
let K=m−h. Every r≡1 modulo 3 lies among those K bases. Choose
j minimal with 3^j≥max(D₀,12K), for a sufficiently large absolute D₀.
By (1), ∑(J(q)−j)_+ ≤ 9K/2. With E(q) as in
[RadicalPacking](RadicalPacking.md) for S={2,3}, it follows that

    ∑ log E(q) ≤ (m−K) log(K+1) + O(m)
               ≤ m log m − m log log m + O(m).                 (2)

Indeed for K+1≤m/log m the last bound is immediate. Otherwise set
x=(K+1)log m/m. Then K log(K+1)≥xm/3 for large m and log x−x/3
is bounded above. This saves an extra m log log m over the crude
individual height bound in the regime L=O(m log m).

In that regime we obtain the following finer estimate as m grows,

    a log 2 + b log 3 ≤ L − m log log m + m log(1+a/m) + O(m). (3)

In particular if a=O(m), the loss below L is at least
m log log m−O(m). Even without that extra assumption the right side
is at most L+O(m) since a log 2≤L+O(m) by the elementary bound
v₂(q^e(q)+1) log 2 ≤ log(q+1). Constants can depend on the bound
for L/(m log m).

### Counting the initial contributions

Write B_q=(q^e(q)+1)_{2,3}/E(q)=2^s 3^t. By lifting, B_q divides
q+1. The mean of s is (a+1)/m and the mean of t is O(log m)
by ∑ log B_q≤L+m log 2. Rank the q increasingly within each label
(s,t), starting at i=1. By [Brun–Titchmarsh](https://en.wikipedia.org/wiki/Brun%E2%80%93Titchmarsh_theorem)
in the progression −1 modulo B_q, with B_q/φ(B_q)≤3,

    q/B_q ≫ i log(2i).

Indeed q/B_q≥i−1/B_q and for i≥4 apply the inequality at q
(or just above it), then use log(q/B_q)≥log(i−1). For smaller
ranks use q/B_q≥2/3. Modulus one uses the ordinary prime count.

Put U=1+(a+1)/m and V=1+log m. Weight each label by
w=exp(s/U+t/V). The sum of 1/w over all labels is O(UV) by
geometric series and ∑_q log w=O(m). At most O(TUV) pairs
(label,i) have wi≤T. Hence

    ∑ log i ≥ log(m!)−m log(UV)−O(m).

Here U=O(log m). Consequently at most O(m log log m/log m)
ranks are below √m, by summing log(m/i). Thus
∑ log log(2i) ≥ m log log m−O(m). Combining the last estimates,

    ∑ log B_q ≤ L−m log m + m log U + O(m).

Add (2) and use ∏ B_q E(q)=2·2^a·3^b to obtain (3).

## Scope

The result allows L to grow without restriction in (1) and (2).
Equation (3) assumes L=O(m log m). It permits unbounded a.
[Lean](MovingCapacity.lean) checks only the geometric identity and
two inequalities ([axioms](MovingCapacity.log)). [Finite checks](check_moving_capacity.py)
cover first occurrences, excluded primes and telescoping for prime
recipients below 50000 on synthetic rows ([counts](moving_capacity.log)).
The general estimates are written arguments.

## Arbitrary common divisors

The same argument also improves the aggregate threshold in
[DivisorPacking](DivisorPacking.md) from D≥m^(2+ε) to D/m→∞.
For any D dividing the exponents of selected bases q, write
e(q)=D b_q u_q with b_q a power of two and u_q odd. Put

    F=∑_{selected q} ∑_{t|u_q} φ(t)/t.

Then (1−o(1)−2m/D)F ≤ (1+o(1))m as D→∞. Indeed use the rows
q^(D b_q t)+1 for t dividing u_q, with weights φ(u_q/t)/(u_q/t).
Retain all odd primes, so the 1/ℓ loss disappears. For each q and
recipient r the relevant divisors are exactly the multiples of
t₀=ord_r(q²)/gcd(ord_r(q²),D b_q) among divisors of u_q, since
the full power is −1 and every quotient u_q/t is odd. The weighted
charge is log r/(D b_q t₀ log q) by the totient sum. Apply the same
column bound at z_q=q^(b_q t₀). This gives F≤(1+o(1))m when
D/m→∞. It bounds the total and does not assert disjointness of
the individual sets constructed in the earlier result.
