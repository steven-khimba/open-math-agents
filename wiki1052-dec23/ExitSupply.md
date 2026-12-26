# A further odd payment beyond the terminal suppliers

Use the paths, binary logs and notation of [SeparatedSupply](SeparatedSupply.md).
In particular a=ν₂(n), t=log log a, G is the odd-divisor factor,
B=a+1−Σh+2J, and h is the binary payment of a path's last row.
Write e_q=ν_q(n). Simple primes have exponent one, repeated primes
have exponent at least two.

Suppose B≤(3/√5−ε)G√(at) with ε>0 fixed. Put

    L=floor(log t/(10 log log t)),     K=2^ceil(2 log log t).

Let S be **any** list of at most L odd primes, with no restriction
on their sizes. Let T be any list of at most floor(t^(11/4)) primes.
For large a there are ≫_ε G√(a/t) paths as in SeparatedSupply
whose last row pays at least 0.01t bits to odd primes q outside
T and above t² satisfying all the following.

1. q≤2^(1.55t) and at least √a/(log a)^12 distinct simple terminal
   suppliers pay q.
2. Write k=2^ν₂(e_q). There is an odd prime r outside S reached
   from q, with first receiving prime dividing q^k+1, in one of two ways.
   * For k<K the path to r has only simple interior primes and
     **r is repeated**. All its vertices after q are ≤q^k+1.
   * For k≥K this is a direct payment, with ord_r(q)=2k and
     r≡1 modulo 2K. Here r need not be repeated.

For 1<k<K, r=q is allowed, giving a return. For k=1 all steps decrease. In both cases
the first prime divides q^e_q+1 because e_q/k is odd. The actual
payment on that edge can include extra copies.
The 0.01t counts payments **into** the q, not the amount reaching r.
For k≥K we can even require r outside an additional prescribed
list of up to floor(K/8) primes. There is no requirement that r exceed t².

In particular, on the full collection of terminal suppliers, more
than floor(t^(11/4)) distinct q have such an exit for every fixed
choice of S. Greedily taking S to contain all previously used q,r
gives at least floor(L/2) routes with mutually disjoint sets of
vertices from q onwards. Indeed choose each new q outside all
earlier routes using T, which is possible since first-case routes
have length O(Kt) by descent. Simple interior vertices cannot
collide between two roots by uniqueness of their suppliers,
including when a direct final r is simple. A later simple vertex
also cannot equal an earlier repeated one. No disjointness of
the earlier paths *into* q is needed for this assertion.

## A finite bound for the small powers of two

In any unitary perfect n take repeated odd roots q, and at each
root expand just the odd divisors at q^k+1 (the distinct prime
bases). Continue at simple odd primes via the odd factors of
their successors and stop at repeated primes. Call a root confined
if every stop belongs to S. This includes an empty set of stops.

To a confined root attach one integer Y. If the root has no simple
child take Y=q^k+1. Otherwise follow simple children until a simple
prime x with no simple child and take Y=x+1. Each simple child is
smaller than its parent's successor, and after the first step
children are ≤(x+1)/2. The simple portions at distinct repeated
roots are disjoint, since each simple prime has a unique supplier.
Thus the chosen Y are distinct. In fact Y−1 is either the prime
x at a simple leaf or the power q^k of a repeated base, and these
possibilities cannot coincide even for k=1.

Every Y is supported on {2}∪S. For q<2^(j+1) and k<K we have
log Y≤1+K(j+1). The number of confined roots in this band is
therefore at most

    (2+K(j+1))^(|S|+1).                                           (1)

This injection works without a height bound on the full q^e_q.
The restriction to q^k+1 at the first step is essential.

## A finite bound for large powers

For k≥K call the root confined if all odd divisors of q^k+1 have
prime bases in the enlarged list, of size b≤K/4 eventually.
The [exponent detection argument](PowerPaths.md#large-powers-of-two-by-detecting-the-exponent)
bounds the number in [2^j,2^(j+1)) by O(b³(j+1)).
For clarity, if b=0 none is possible. Otherwise one divisor r
of (q^k+1)/2 has

    1+log k ≤ ν₂(r−1) ≤ ν₂((q^k−1)/2) ≤ log k+2(j+1).

The first inequality follows from the order, the second by
multiplication, the third by repeated squaring. There are O(b(j+1))
possible k. Some odd prime power in q^k+1 is ≥2^(jk/(2b)).
For each k and chosen base take its least power M reaching this
threshold. With D the least power of two ≥4b, D divides k.
Now q^(k/D)<M and its D-th power is −1 modulo M. There are
at most D choices by cyclicity at odd prime powers. This gives
the stated estimate. Every unconfined root has the required exit.

## Counting the exceptional terminal labels

Put σ=16/25. Over both kinds of confined roots,

    Σ q^(−σ) ≤ t^(1/5+o(1)) + O(K³) = o(t).                     (2)

Indeed sum (1) against 2^(−σj). For m=L+1, the maximum of
(j+2)^m 2^(−σj/2) is at most (C m)^m by differentiation.
To obtain (2), count the exponent vectors in
(1) by their total sum instead. Each coordinate consumes at
least one bit. This gives at most binom(1+K(j+1)+m,m)
≤(C K(j+2)/m)^m since K≥m. The factor m cancels on summing.
The large-power bound sums to O(K³).

Use as exceptional prime alphabet the confined roots plus all primes
≤t² and the list T. The latter sets contribute O(t^(99/100))
to the sum of inverse σ-powers by comparison with the first
O(t^(11/4)) integers. Thus the Euler product at σ has log o(t).
The number of u≤2^(1.55t) with at most 0.01t bits off this
alphabet is at most

    2^((1.55σ+0.01(1−σ))t+o(t)) = 2^(0.9956t+o(t)).

To see this sum the inverse σ-powers on the alphabet and sum
d^(−σ) for the unrestricted outside part d≤2^(0.01t).

Apply the cheap-path argument of SeparatedSupply, retaining its
internal payment condition and log u≤1.55t. The last label u
identifies a path at fixed z, so the preceding exceptional count
costs o(ηZ) per divisor group there. There are still ≫_ε G√(a/t)
paths. Finally discard paths paying even one prime in u with
fewer than √a/(log a)^12 simple terminal suppliers. At most
2^(1.55t)√a/(log a)^12 paths are lost by disjointness. This
also removes all simple q left out of the confined-root count.
This proves the result.

The new constraint is on where some terminal payments continue.
No contradiction follows yet from many different exits or returns.
[Lean](ExitSupply.lean) checks local divisibility, descent and numerical
bounds ([axioms](ExitSupply.log)). The argument above is a written proof.
[Finite controls](check_exit_supply.py) check the terminal-label
construction on the five known examples, plus exponent detection
and short modular representatives on synthetic powers ([output](exit_supply.log)).
The examples have only two repeated odd roots in total.
