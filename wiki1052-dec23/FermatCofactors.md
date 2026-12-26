# A fourth unit of log size for one large binary prime

Let n be unitary perfect, a=ν₂(n), m the number of distinct odd
prime factors of n. Write X_p=p^ν_p(n) and use binary logs. Let

    L=max(0,log(m²/(a+1))),       H=L+log(1+L).

Suppose either P=2^a+1 is prime, or a is odd and P=(2^a+1)/3
is prime. For sufficiently large a,

    log n ≥ 4a + (m−1) H − O(m).                                   (1)

If P occurs more than once, replace 4a by 5a. If m is comparable
to a/log a, including in the simple case,

    log n ≥ 4a + m log a + Ω(m √(log a · log log a)).                (2)

The results impose no restrictions on the other exponents or on
chain count. The one-row descent used below already appears in the
[earlier work on incomparable primes](../erdos1052-research/research/erdos1052/erdos1052-incomparable-large-binary-primes.md).
The estimates combine that identity with the new size bounds.

## A general source estimate

Put t_p=ν₂(X_p+1), h_p=(X_p+1)/2^t_p and choose any subset U
of the odd rows. Let B be the set of odd nonseed primes q
(dividing n but not 2^a+1) receiving at least one payment from U.
Then

    log n ≥ 3a + (m−|U|)H + Σ_U log h_p − Σ_B t_q − O(m).            (3)

Indeed assign one copy of each nonseed prime to a supplier, as
in [GeneralPayment](GeneralPayment.md), using one factor per row.
Each row contributes log h_p plus log((q+1)/q)−t_q for each of
its assigned targets. Keep the lower bound log h_p minus the
assigned costs on U. For the other rows charge log((q+1)/2^t_q)
for each assigned target if occupied, or log((p+1)/2^t_p)
if empty. Each prime is charged at most twice. The packing
estimate in GeneralPayment gives H per such row up to O(m)
total loss. This proves (3), including arbitrary overlap among
the primes paid by U. In particular if no prime 7 modulo 8
outside the seeds divides the h_p in U, the subtraction is O(m).

## Applying the estimate

By the unitary perfect identity P divides n. For exponent one,
h_P equals 2^(a−1)+1 or (2^(a−2)+1)/3 respectively. Every odd
prime dividing either value has even order for 2 and hence cannot
be 7 modulo 8. Therefore t_q≤2 for each of its recipients.
For even exponent at P, every odd prime dividing X_P+1 is
1 modulo 4, since −1 is a square modulo it, so t_q=1.
Use (3) with U={P} and log h_P=ν_P(n) log P−O(1) in these cases.
For odd exponent at least three, use Σ_B t_q≤a+1 in (3).
This proves (1) and the repeated-prime improvement.

For exponent one an exact descent gives (2). Let d=1 or 2
respectively. Then (2^d−1)P=2^a+1 and

    (P+1)/P = (1+2^(−(a−d)))/(1+2^(−a)).

Thus n/(2^d P) is unitary perfect, with binary exponent a−d
and m−1 odd primes. Apply [NarrowChains](NarrowChains.md) and
add back d+log P=a+O(1). For repeated P, (1) with 5a suffices
since H=log a+O(log log a) and m log log a=o(a) in this range.

In particular any hypothetical infinite sequence with log n
below (4−ε)a for fixed ε>0 avoids both types of P, since m=o(a)
under that cap by the factorial bound. This is a restriction on
solutions and does not imply that either type of prime is finite.

## Variable complementary factors

There is a wider test that needs no descent. For each prime
P dividing F=2^a+1 put K_P=F/P. Form U of all such P satisfying

    K_P + 1 = 2^j y² for positive integers j,y.

Then, uniformly and allowing any exponents in n,

    log n ≥ 3a + Σ_U log P + (m−|U|)H − O(m).                       (4)

Indeed every prime q≡7 modulo 8 has 2 a square and −1 a
nonsquare. Consequently q cannot divide P+1, since then it
would divide K_P(P+1)=2^a+2^j y², a sum of two squares modulo q
with the first nonzero. Even for a repeated P we can keep one
full log P in the row estimate. If the exponent is odd, P+1
divides X_P+1. All assigned q with t_q≥3 are coprime to P+1,
so their product divides (X_P+1)/(P+1). Their total t_q costs
at most the log of this quotient plus one per assigned q.
The remaining targets cost at most two each. Thus the original
source charge log h_P minus assigned costs is at least log P
up to a bounded loss per target and per source. For even exponent
all targets already have t_q=1. Summing and charging the remaining
rows as in (3) proves (4).

The test includes K_P=1,3,17 and allows growing K_P. In particular
if log n=3a+o(a), all such P together contribute only o(a) bits
in first copies. The [finite checks](check_fermat_cofactors.py)
verify the local congruence and descent identities on small indices
and the exact source estimates on the five known examples.
[Output](fermat_cofactors.log).
