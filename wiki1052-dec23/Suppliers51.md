# Many separate seed suppliers of simple Mersenne primes

Use binary logs, a=ν₂(n), Y=2^a+1, R=n/8^a and E=max(0,log R).
For odd prime bases write X_p=p^ν_p(n), X_p+1=2^t_p h_p
with h_p odd. Write s for the number of primes dividing Y,
called seeds. Let Q range over nonempty products of distinct
Mersenne primes ≥31 occurring to exponent one in n.
Count seed blocks dividing Y in the following disjoint classes.

* G counts X_p=2Q−1 with at least two factors in Q.
* F counts X_p=2Q−1 with one factor in Q.
* C counts X_p=12Q−1.

There is an absolute constant such that

    log R + G + F + (log(4/3)) C ≥
        δ (s−G−F−C) − O(1),                                  (1)

where δ=log(5/4) for odd a and δ=log(3/2) for even a.
In particular the number of **different supplier blocks** matters.
Every row counted by G or C is an active singleton chain. Choosing
one Mersenne recipient each gives a matching of size G+C.
Every G or F block is prime. F is zero unless a is twice odd,
and C is zero for even a. For odd a every C row also sends a
copy to 3, so C≤ν₃(n)−ν₃(Y).

To see the chain claims, a block whose base divides Y has no
follower, which would already supply its entire power. Half
the successor at G or C has at least two distinct odd primes,
precluding a predecessor. The Mersenne primes in the products
are disjoint even across rows, since each receives just one
copy. At G or F an even exponent is impossible since −1 is
a nonsquare modulo the Mersenne primes. With odd exponent
the base p is 1 modulo four. Apply [UnitExponent](UnitExponent.md).
At F the prime is 5 modulo eight, forcing the two-part of
ord_p(2) to be four. Every seed at even a is 1 modulo four,
so C requires odd a. The assertion at three follows from
the odd valuation identity.

## Keeping the discount only at whole binary powers

Use f from [SeedWeights](SeedWeights.md), so f(q)=q below 25,
then 1 for simple nonseed Mersennes, 9 for simple nonseeds
with h_q=3, and 25 otherwise. Put V=∏_{p|Y} X_p/Y and
H=∏_{q odd nonseed} h_q. The multiplicative estimate there
and the exact size identity give

    Σ_{p seed} (log f(h_p)−t_p) + log(V/f(V)) ≤ log R + 156.

Distribute the last term by base. Each share is nonnegative.
Discard the bounded number of p≤125, at cost O(1) since
t_p≤2 by the order of two. At larger p with X_p not dividing
Y this share alone is at least log(p/25)>log 5. This covers
t_p+δ, since t_p=1 for even a.

For the other seeds f(h_p)<5 requires h_p=Q or 3Q, since
all factors with weight one are the simple Mersenne primes
above 25. An empty Q would imply X_p≤11. If t_p=1 the only
cost below log(3/2) after subtraction is h_p=Q. If t_p=2,
h_p=Q would make X_p divisible by three, since each Mersenne
factor here is 1 modulo three. Thus the only cost below
log(5/4) is at h_p=3Q. These are precisely the discounts
in (1). Restoring the bounded exceptions proves the inequality.

## Coupling to the number of levels

Let T=τ(oddpart(a)), L=log T. As T grows,

    E + F + G + C ≫ T L log L.                                (2)

Indeed s≪1+E+F+G+C by (1), and log(VH)≤E+2s. Apply
[ManySeed2](ManySeed2.md), or replace the right side by T L²
under [LargeGroupCost](LargeGroupCost.md). These written
deductions use no abc, Artin or geometric input.

In particular at bounded R, except for twice-odd a, a bounded
matching between active heads and odd recipients implies bounded
s, bounded VH and bounded T. For twice-odd a the same holds
when the odd part is supported on a fixed finite set of primes,
by [Orders47](Orders47.md). The implication does not require
a bound on the number of recipients at any one head.
