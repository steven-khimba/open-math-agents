# A uniform bound on the weight of short unary returns

Write X_s=s^e_s for the full power at each prime of a unitary
perfect number. Use binary logs in this section. Fix an odd v
and D with e_v/D an odd integer. Set a_y=ν_y(v^D+1) for odd
prime divisors y of v^D+1. Thus y^a_y divides X_y even when y
is split. The following bounds concern actual copies from the
divisor v^D+1, counting each y once.

Call y a unary return of length l if starting at X_y there are
l successive equations

    x_i+1=2 x_(i+1),      x_0=X_y,   x_l=v^d,   d≥1,

with the intervening x_i full odd powers. The final payment may
be partial. For any positive integer L,

    Σ_{y returning in ≤L steps} a_y log y < D L(L+1).                (1)

Indeed X_y=2^l v^d−(2^l−1). Modulo y^a_y raise 2^l v^d≡2^l−1
to power D and use v^D≡−1. For a fixed l both parities of d
are covered by the same nonzero integer

    2^(2lD) − (2^l−1)^(2D).

The product of all such y^a_y divides it by coprimality. Taking
logs and summing proves (1). In particular when D is even, the
whole odd output has log weight >D log v−1. For L=o(√log v)
the proportion on short unary returns tends to zero as v grows,
uniformly even in the supplies entering y from other sources.

## A sharper estimate using the power of two

Let J=ν₂(D)≥1, b=ν₂(v²−1)−1 and L≤J. Every y above is 1 mod
2^(J+1) by multiplicative order. A chain through whole powers
starting at X_y, with only one odd output prime per row, must
have binary multiplier two for its first L steps, as long as
it continues. Indeed x_i≡1 mod 2^(J+1−i). Before step L the
modulus is at least four, ruling out a pure binary leaf.

If this chain returns at l≤L, then v^d≡1 mod 2^(J+1−l).
Since ν₂(v^d−1)≤b+ν₂(d) by repeated squaring, we have

    2D/gcd(2D,d) ≤ (D/2^J) 2^(b+l).

The order of v modulo y^a_y divides 2D. Raising the same
congruence to power m=2D/gcd(2D,d) gives

    y^a_y | 2^(lm) − (2^l−1)^m.

For D=2^J in particular, m divides 2^(b+l). Thus all the
returns at length l together have log weight <l 2^(b+l).
Even one such return forces

    J+1 < l 2^(b+l),                                                (2)

since y≥1+2^(J+1). For general D one can use the common
multiple (D/2^J) 2^(b+l) in the same argument, since the odd
part of m divides D/2^J.

## Allowing side factors and extra supplies

More generally choose any path from X_y to a payment v^d and
write x_i+1=m_i x_(i+1)/c_i. Here c_i is the full power over the
path payment at the next vertex, the final c_i=1, and m_i is the
even side multiplier. Backwards substitution gives

    C X_y=A v^d−B,

with C=∏c_i, A=∏m_i, and B positive odd for a nonempty path. Indeed start with
(A,B,C)=(1,0,1) and replace these by (m_i A,m_i B+c_i C,c_i C).
Hence y^a_y divides A^(2D)−B^(2D), nonzero by parity. For any
collection of code pairs (A,B), assign each covered y one witnessing path and code pair. The total entering weight covered
by those paths is at most

    2D Σ_{distinct (A,B)} log max(A,B).                              (3)

In particular paths with A,B≤U together carry at most
2D U² log U, with no bound on path count or on the extra inputs
at the first vertex. At one step write X_y+1=2W v^d with d≥0
and v not dividing W. The same proof works even if d=0. When
D is even, all such W≤U together account for at most

    2D U log(2U).                                                   (4)

Thus for U=o(log v / log log v), almost all weight at the first
step goes to rows spending odd product >U outside the start.
This controls the product, not the size of its largest prime.

## A distinct exit not forced straight back

Use natural logs for band heights as in [DistinctExits](DistinctExits.md).
Its conclusion holds with the extra requirement that every selected
exit y at a high stop v has **no unary return to v within**
L_v=floor(h_v^0.09) steps. In particular at least one odd prime
other than v divides X_y+1, even if y is split. This further prime
is not asserted distinct across all branches.

To see this, work in the parent band of log height H, with candidates
v between exp(H^0.15) and exp(H^0.7), and parent k=2^j, j≤H^0.1.
First remove from its sieve pool the primes with
b=ν₂(v²−1)−1>H^0.11. Such v are ±1 modulo 2^floor(H^0.11).
Their k/v sum is o(1) even over integers in these progressions,
by summing the harmonic series over their indices. The lower
endpoint exceeds twice that modulus for large H. This fits the
omitted-weight allowance in SupplierTrees by choosing the earlier
induction error below 1/2.

At a high v write J=j_v and D=2^J. Keep only the eligible y,
those not returning as above. By (1) their total log weight in
(v^D+1)/2 exceeds (D/2) log₂ v uniformly for large H. Candidates
with at most B=ceil(log H) eligible prime exits need labels.
If every exit is eligible, keep the old ordered pair of labels.
Otherwise, by (2),

    J < L_v 2^(b+L_v) ≤ exp(O(H^0.11)),

since L_v≤H^0.063. In this case label the candidate by just
one eligible prime z whose power is at least v^(D/(2B)).
For each fixed z and J the [large-power argument](DistinctExits.md#two-labels-for-candidates-with-few-exits)
allows O(B) bases per dyadic band. Hence each such single label
has at most exp(O(H^0.11)) preimages over the whole interval.

Repeat the sibling collision test separately for the two label
types. Its cost divided by the progression length is at most

    exp(O(H^0.11)−H^0.15)=o(H^(−2)),

by the same sum over pairs. With F the forbidden set at a greedy
step, at most |F|²+|F| candidates can now have all eligible exits
in F. The old strict asymptotic list margin absorbs this increase.
All remaining counting and grouping steps are unchanged.

## The full exponent and the next step

Here the exponent at v can be much larger than its power-of-two
part. Let the parent band be [X,2X) with H=log X and take any
high children v from the supplier tree. Write e=e_v. Thus

    e≥exp(H−H^0.8),     exp(H^0.15)≤v≤exp(H^0.7).

Apply (1) and (4) with **D=e**, L=floor(h_v^0.09) and U=h_v^0.8.
Their combined discarded fraction is
O((L²+U log(2U))/log v)=o(1). Intersect with the retained
payments of [OrderPowers](OrderPowers.md). Uniformly, a fraction
1−o(1) of e log v goes to prime powers y^a_y satisfying all of

* y≥X^(1−o(1)) and y^a_y≥X^(2−o(1)),
* the odd part of X_y+1 outside v exceeds h_v^0.8,
* no unary whole path from X_y returns to v in ≤L steps.

Indeed take ε=(log H)^(−1/2). The explicit loss estimates there give y≥2e^(1−ε)
and y^a_y>e^(2−ε) outside a vanishing fraction, since
log τ(e)=O(log e/log log e)=o(ε log e). The signs in (1) and (4) use v^e≡−1
modulo the entire payment, including any lifted copies.

For a first generation with N common simple suppliers and high
children Q, let E=Σ_{v∈Q} e_v log v. The retained recipients
are disjoint from Q by their base sizes and from the N suppliers
by their full powers. They may coincide with each other, but the
sum of all payments into each is bounded by its full log height.
Thus log(n/2^a)≥NH+(2−o(1))E, where a=ν₂(n). The argument
does not force their next payments outside the entire set Q.

## A collision or a long chain

For the selected y start at X_y even when y itself is split.
In the next L_v transitions either a row has two distinct odd
recipients, a single odd recipient is split, or all L_v transitions
continue through whole powers. No binary leaf is possible. In
the split case after l completed whole transitions the payment q^t satisfies q≠v and

    2^(J+1−l) ≤ (q²−1)t

by the congruence and valuation bound used above. For distinct
sending rows ending at the same q the left sides therefore sum
to at most (q²−1)e_q. In the last case the L_v+1 full powers
on the path have total binary log greater than

    (L_v+1)(J+1)−L_v(L_v+1)/2.

This is a per-path bound. Add it only over disjoint paths.

The [integer controls](check_unary_budget.py) check the divisibilities
and the grouping over initial prime powers, also allowing higher
full exponents at y. They allow unrestricted intermediate odd
integers in the unary calculation. The [results](unary_budget.log)
are arithmetic tests, not a verification of the asymptotic sieve.
