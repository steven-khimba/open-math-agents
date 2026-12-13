# A compulsory split at the cubic size scale

Write a = v₂(n) for a unitary perfect n. Use the notation of the
[weighted bound](erdos1052-h2-weighted-size-2026-12-13.md).
All logarithms below are base two. A seed row is a prime r dividing
s = 2^a+1, and its full power in n is X_r. Each odd prime q outside
the seed is assigned to one odd row whose successor contains q.
An assignment uses just one copy of q. Call a seed row split if at
least two different primes are assigned to it.

**For every fixed K, in any family with a tending to infinity and
n ≤ K·8^a, the primes assigned to split seed rows contribute
a−o(a) of the total dyadic cost a+1.** This holds for every choice
of assignment. In particular a family with an assignment avoiding
all splits must have n/8^a tending to infinity. In fact its logarithm
is at least a positive constant times √a for sufficiently large a.

## Local inequality

For a prime q assigned to seed row r put t = t_q, D = (q+1)/2^t,
U = (X_r+1)/q, P = r^v_r(s), w = X_r/P. Thus

    P w = U D 2^t − (U+1),     P | 2^a+1,     P w ≥ 2^t.

The last inequality follows from U ≥ 2 and q ≥ 3. Put A = UD,
B = U+1, a = kt+j with 0 ≤ j < t. Modulo P we have A2^t ≡ B.
Using 2^a ≡ −1, both positive integers

    2^j B^k + A^k,        B^(k+1) + 2^(t−j) A^(k+1)

are multiples of P. Neither congruence requires cancelling a possibly
noninvertible coefficient. Taking the smaller exponent j or t−j yields

    t² ≤ 2t(1+log w) + 2(a+t) log max(A,B).                 (1)

Indeed P ≤ 2^(1+t/2) max(A,B)^(a/t+1). For a singleton of the
exceptional type J in the weighted bound, U=2, D=w=1. Thus even
the Mersenne indices in this group are O(√a).

## Global accounting

Write T for the nonseed odd primes, D_q = (q+1)/2^t_q and

    R = 1 + |T| + log W + Σ_{q in T} log D_q.

Every D_q is integral. Each seed row other than possibly X_r=3 uses
at least one odd copy, so there are at most 1+|T|+log W seed rows.
Their total cost C is at most 2R. The nonseed successors satisfy

    ∏_{q in T} d_q ≤ W ∏_{q in T} D_q,

because (X_q+1)/(q+1) ≤ q^(e_q−1) and the product of those powers
divides W. All primes assigned to nonseed rows therefore have combined
cost at most R, by t_q ≤ 1+log q. This leaves at least a+1−3R cost
assigned to seed rows.

Take any subset of occupied seed rows and choose one assigned q per
row. Let H be the sum of log q' over all other assignments q' in those
rows. Let L be the sum of costs of the chosen q. The product of w over
the rows divides W. Also

    Σ log max(A,B) ≤ Σ (1+log U+log D_q) ≤ 3R+H.

In fact the powers of two in U cost at most C, unassigned odd copies
in U have product dividing W, and the remaining factors in U are the
other assignments. Summing (1), using t ≤ a+1, a ≥ 1 and at most R
chosen rows, gives

    Σ t² ≤ 22aR+6aH,      L² ≤ R(22aR+6aH).                (2)

Apply (2) to all singleton seed rows with H=0. Together with the
nonseed charges, the cost outside split seed rows is at most
3R+√(22a)R. Alternatively take one leader from every occupied seed
row. The other children have total cost at most H+|T|, but the
previous R bound for nonseed assignments already included the
allowance |T| for rounding logarithms across all such primes.
Thus L ≥ a−3R−H. If 3R+H ≤ a/2, (2) implies a ≤ 88R²+24RH.
The latter inequality also holds when 3R+H > a/2 because R ≥ 1.

## Consequences

Let E = max(0,log(n/8^a)). The weighted bound gives
N + log W = O(1+M+E). Also

    log(n/8^a) = log(s/2^a) + log W + 1−C
                  + Σ_{q in T} log(q/2^t_q).

Here C ≤ 2(1+|T|+log W), and replacing q by q+1 costs at most
|T| in the sum. Thus R = O(1+M+E). The M distinct Mersenne indices
are primes with sum ≤ a+1, so M = o(√a) by the elementary zero
density of primes (at least half the indices exceed any fixed multiple
of M once M is large). Hence if E = o(√a), then R = o(√a).
This proves the assertion and forces H ≥ a/(48R) eventually for
any choice of leaders. Conversely if no split is needed then H=0,
so R ≥ √(a/88) and E is at least a positive multiple of √a eventually.

This leaves families with substantial splitting or faster size growth.
No inference of finiteness is made for those cases.

## Replay

Run python3 -B experiments/h2_seed_forks.py. All five known examples
pass the exact arithmetic checks. None needs a split. The two sides
of the rounding choice in (1) were exercised by 1,014 and 2,112
synthetic congruence controls respectively. These controls test just
the local identity, not unitary perfection or the asymptotic proof.
