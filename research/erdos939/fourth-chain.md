# A divisibility chain for a difference of fourth powers

Suppose a primitive 4-full solution has odd terms x⁴ and y⁴, x>y, and even term E=5z². Equivalently, 5 is the only odd prime of odd valuation in E and the valuation at 2 is even. Primes of valuation 2 modulo 4 are unrestricted. Then **at least 158 distinct odd primes divide E and log c > 10^974** (natural logarithm, c=x⁴). This is a finite computer-assisted lower bound. It gives no contradiction with the current abc bound.

## A point and its denominator

The even term must be the difference modulo 16. As in [the descent](descent.md), let m,n be the odd and even members of (x+y)/2,(x−y)/2. Put W=m²+n². Then E=8mnW, and m,n,W are pairwise coprime. Each odd prime in any of them occurs at least four times. Since mnW=10(z/4)², there is a rational point P on

    Y²=X³+100X,    X(P)=10m/n,    Y(P)=100(z/4)/n².

Write B=2Q for Q=(5,25), so B=(9/4,−123/8). GP gives rank one and torsion of order two. Write P=aR+T, Q=bR+T' with R a generator modulo torsion. Both a,b are nonzero. We use b(2P)=aB.

By duplication

    X(2P)=5(m²−n²)²/(2mnW).

At an odd prime dividing mnW the numerator factor m²−n² is a unit. In particular 2P reduces to infinity at 5, since 5 divides E to an odd exponent at least five. At every other odd q, 2P reduces to infinity exactly when q divides E. Whenever it does, its formal depth −v_q(X(2P))/2 is at least two. This depth uses 4-fullness of mnW at odd primes. It would fail if mnW were only powerful.

At 5 the reduction of B is (1,4) of order five on the smooth part of Y²=X³, whose additive parameter is X/Y. Thus 5 divides a.

## Forcing new primes

Maintain M dividing a, initially 5. At a good odd prime q let N be the curve order and r the order of B modulo q. The following conditions suffice to include a new prime q in M.

1. r divides M.
2. b is coprime to N/gcd(N,2M).
3. rB has formal depth one at q.

Indeed b(2P) reduces to infinity by condition 1. The order of 2P modulo q divides N/gcd(N,2M), since 2P=2aR. Condition 2 therefore gives 2P reducing to infinity, so q divides E and 2P has depth at least two. But (a/r)(rB)=b(2P). Multiplication by a q-adic unit preserves formal depth and integer multiplication never decreases it. Hence q divides a/r, as required.

Condition 2 is checked prime by prime. For each required prime l, a good auxiliary reduction shows neither Q nor Q+(0,0) belongs to l times the finite group, proving l does not divide b. The first four new primes are 13,17,19,29, all with r=5. The 157 steps in fourth_chain.log give a 488-digit divisor M of a. There is no assumption that this procedure continues indefinitely.

## Height

Let h be the logarithm of the maximum of the absolute reduced numerator and denominator of X. Let λ be the quadratic height in the convention λ(V)=lim h(2^j V)/4^j. For X=A/D positive in lowest terms, the unreduced duplication pair is

    ((A²−100D²)², 4AD(A²+100D²)).

For H=max(A,D) its maximum is between H⁴/5 and 10201 H⁴. For the lower bound use the numerator when A≤D or A≥20D and otherwise use the denominator.

Put S=10R. To check S is in the formal group at 5, first 2R reduces to a smooth point. Indeed for v=v₅(X(R))≤0 the doubled abscissa has valuation v. For v≥2 its valuation is 2−v, and for v=1 the equation forces v₅(X(R)²+100)≥3 so the doubled abscissa has valuation at most zero. Thus multiplication by five takes 2R into the formal group. Throughout the doubling sequence of S, 5 divides D, so the duplication pair has no common factor at 5. No odd prime other than 5 can divide both entries by coprimality. At 2, odd A gives odd numerator, 4 dividing A gives numerator valuation four, and A twice odd gives denominator valuation six. The cancellation is therefore at most 64.

Consequently λ(S) ≥ log 25 − (log 320)/3 > 1 by summing the geometric series of duplication errors. For P the upper bound needs no cancellation estimate. Since m,n<x,

    (M/5)² ≤ (a/5)² < λ(2P) = 4λ(P)
                       ≤ 4(log(10x) + (log 10201)/3) < log c + 22.

The replay checks (M/5)² > 10^974 + 22. Hence the stated result.

## Verification

Run python3 fourth_chain.py > fourth_chain.log and python3 fourth_replay.py. The first uses GP curve orders and Python addition modulo q². The replay verifies primality, rank bound, torsion, finite orders, saturation witnesses, divisibility dependencies and depth via GP p-adic multiplication, with a precision check. The argument is outside Lean.
