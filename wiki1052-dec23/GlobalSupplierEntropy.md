# A geometric bound on the entire supplier network

Assume the fixed-loss rational abc inequality in [Height](Height.md).
Logs are binary. For unitary perfect n let X_q=q^e_q be its full
prime powers, H_q=log X_q. Let S consist of 2 and every odd prime
with multiple suppliers, optionally including any further primes of n.
Set d_q=log q, J_q=H_q+[q=2], B=Σ_S H_q, D=Σ_S d_q.

Count all individual positive payments w=ν_q(X_v+1)d_q to q in S,
including those from outside S. Each column sums to J_q. Each
omitted column has just one supplier and zero entropy.

**Conditional results.** For any fixed p>1 and ε>0,

    ||w||_p ≤ ((2^p−1)^(−1/p)+ε) ||H||_p + C(p,ε) ||d||_p.       (1)

For incoming entropy E=Σ w log(J_q/w), for every ε>0,

    E ≥ (2−ε) B − C(ε) D.                                        (2)

H,d are indexed by S. The coefficient 2 applies to the sum of
heights. No optimality for integers is asserted. The binary column
is included. To omit it subtract at most (a+1) log(a+1), a=e₂,
since its payments are positive integers.

Let L_q be the total weight beyond the three largest payments at q.
For p=3/2, Hölder gives ||H||_p ≤ ||L||_p + 3^(1−1/p)||w||_p.
Since √3 < 2^(3/2)−1, substitution yields

    ||H||_p ≪ ||d||_p + ||L||_p.

Compare [GlobalFive](GlobalFive.md) which reaches five using a
stronger geometric input. Here we get three and the full moment
and entropy inequalities using only rational abc.

## Charge each payment one copy of its target prime

From each s in S follow edges to vertices outside S. They receive
their entire powers from unique parents. No cycle lies outside S
since an odd child of an odd parent has power at most (X_parent+1)/2.
This partitions the vertices into rooted trees. The list of payments
to S from the tree of s, keeping sites separate, has total

    T_s = H_s + Σ_{v in tree} log(1+1/X_v)

by cancellation. The excesses over H_s sum to one. Each odd vertex
pays at least one bit to 2, so the tree has at most H_s+2 vertices.

Replace each w to q by z=w−d_q. In any one tree select any nonempty
subset of payments and let u be the smallest selected w. Retain the
sending vertices and all ancestors, including s. Then

    P = X_s ∏_{retained v}(1+1/X_v)

is an integer divisible by the product of the selected prime parts,
by cancellation. Thus log rad P ≤ log P−Σ z over the selection,
even with coincident targets. Each retained X_v≥2^u−1 except
possibly the binary root, which can lose one further unit since
its first child can equal X₂+1. Thus X_v≥2^u/4 throughout and

    X_s < P ≤ 2X_s,    0 < (P−X_s)/P ≤ 4(H_s+2) 2^(−u).

Apply abc after dividing X_s+(P−X_s)=P by g=gcd(P,X_s).
The three log radicals are at most d_s, log(P−X_s)−log g,
and log P−Σ z. The residual term −η log g can be dropped, giving

    u + Σ z ≤ (1+η)(H_s+1) + d_s + log(4(H_s+2)) + O_η(1).

For any fixed λ>0 the right side is at most
A_s=(1+λ)H_s+C_λ d_s, with η sufficiently small and C_λ≥1.
Sort z decreasingly. Apply this bound to its first i entries,
using u≥z_i. For Z_i their sum, 2Z_i≤A_s+Z_{i−1}. Hence

    Z_i ≤ (1−2^(−i)) A_s.                                         (3)

For any increasing convex f vanishing at zero this gives
Σ f(z) ≤ Σ_{j≥1} f(A_s 2^(−j)). Indeed it holds for (x−t)_+
by maximising prefix sum minus i t, hence for piecewise linear
convex functions and by approximation in general.

## Moments

Taking f(x)=x^p gives ||z||_p ≤ (2^p−1)^(−1/p) ||A||_p.
There are at most J_q/d_q suppliers per column, so

    ||w−z||_p^p ≤ Σ J_q d_q^(p−1) ≤ ||J||_p ||d||_p^(p−1).

Now ||J||_p≤||H||_p+1 and ||d||_p≥1. Young's inequality with an
arbitrarily small coefficient on ||H||_p and small λ prove (1).

## Entropy without differentiating a nonuniform estimate

For an integer r≥1 use f(x)=max(0,x(r+log x)) with f(0)=0.
On [0,1] the function h(x)=rx−f(x)=x min(r,log(1/x)) is
Lipschitz with constant r+2. With z normalised by A_s, (3) gives

    Σ A_s h(z/A_s) ≥ (2−2^(1−r)) A_s − r(A_s−Σ z),

since Σ 2^(−j) min(j,r)=2−2^(1−r). As A_s≥T_s, replacing z
by w loses at most (r+2)Σ(w−z). Replacing A_s by T_s in
Σ w log(A_s/w) costs at most (A_s−T_s)/ln 2. Therefore

    Σ_{trees} Σ w log(T_s/w) ≥ (2−2^(1−r)) B
                              − O(r+2) (λB+C_λ D+Σ(w−z)).

Incoming minus outgoing entropy is Σ(J_s log J_s−T_s log T_s).
Both J and T are H plus nonnegative increments totalling one,
so this difference is bounded below by −log(B+1)−1/ln 2.

For fixed K>1, payments w≥J_q/K cost at most K D in total
removed weight w−z. All smaller payments together weigh at most
E/log K. Substitute these two bounds and move the E term to the
left. Choose r large, then K large and λ small, and absorb the
logarithmic error into εB and a constant times D. This proves (2).

## Remaining gap

Small D/B forces an average of nearly two bits of incoming entropy.
Four equal suppliers give two bits exactly. Arbitrarily many small
payments can give much more. No matching upper bound or exclusion
of networks with large prime-log terms follows from this argument.
[Finite checks](global_supplier_entropy.log) test cancellation and
numerical inequalities only. They do not verify abc or finiteness.

## A second test at each height threshold

There is a complementary restriction that does not average across
scales. This time use S consisting of 2 and **all** odd repeated
primes. For odd q in S put

    U_q=(e_q+1)d_q,     V_q=(2e_q−1)d_q.

For any fixed 0<γ<1 and every sufficiently large real t,

    Σ_{odd q : U_q≤t<(1−γ)V_q} H_q
        ≤ a+1 + Σ_{odd q,j : (1−γ)(2j−1)d_q≤t<(1−γ)V_q} j d_q.   (5)

Here j runs through the positive payment exponents at q, with
multiplicity. Thus an excess of powers in a band requires payments
in specific intervals at the receiving end. Very small recipients
cannot help at that threshold.

Indeed the single-payment version before absorbing the error in
(3) gives for any odd source tree s paying q

    (2j−1)d_q ≤ U_s + η H_s + O_η(log(H_s+2)).

Take η sufficiently small in terms of γ. Thus U_s≤t implies
(1−γ)(2j−1)d_q≤t uniformly for t large. Sum all outputs of the
odd source trees with U_s≤t. They weigh at least Σ_{U_s≤t} H_s.
At most a+1 goes to 2. Columns with (1−γ)V_q≤t take at most
their H_q. The remaining payments are counted on the right of
(5). Subtraction gives (5), even if some columns subtracted had
U_q>t. This proof includes the cost of the binary column only once.

For example, integrate (5) against dt/t over any interval above
the cutoff. Each payment contributes at most

    j d_q ln((2e_q−1)/(2j−1)) ≤ (log₂ 3) j d_q ln(e_q/j).

Indeed (2j−1)/j^(log₂ 3) is equal at 1 and 2 and decreases for
real j≥2. The binary cost is just (a+1) times the natural log of
the ratio of the endpoints. The same calculation works on any
finite union of intervals using their total logarithmic width.
