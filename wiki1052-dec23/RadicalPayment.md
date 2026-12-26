# A radical charge for bounded orders with arbitrary sharing

Let n be unitary perfect, a=ν₂(n), e_p=ν_p(n), t_p=ν₂(p^e_p+1)
for odd primes dividing n. Logs are binary. Let S be the seed primes
dividing 2^a+1 and T all other odd primes of n. Write

    R=log rad(n),       R₀=log rad(2^a+1),
    s=|S|,              m=s+|T|.

The [distinguished seed variant](#including-every-supplier-by-choosing-one-distinguished-seed) below also admits seed suppliers and gives a square-root gain over 2a for prime 2^a+1 under bounded odd exponents.

**Unconditional result.** Choose any collection of arrows p→q
within T such that q divides p^e_p+1 and t_q≥2. Each target may
be selected at most once. There is no bound on the number of
outgoing arrows, and a target may be a source. For each arrow
write d=ord_q(p)/2, f=φ(d), and let k_p be the number of selected
arrows out of p. Define

    M = Σ_{arrows} (t_q−8 f²)₊ / (f √k_p).

Then

    R ≥ a+R₀+2−2s−log(m+1) + M²/(32(a+1)).                         (1)

Here 2s may be replaced by Σ_S t_p and log(m+1) by
Σ_T log(1+1/p). The bound uses the **actual** radical of the binary
successor. No conjectural radical estimate, size hypothesis, path
bound or restriction on the exponents e_p is used.

In particular, if for some fixed D and ε>0 there is a matching
of weight Σ t_q≥εa with d≤D, then for all sufficiently large a,

    R ≥ a+R₀+ε² a/(40 D²).                                         (2)

To see this it suffices to consider R≤3a, as R₀≤a+1 and ε≤1+1/a.
Then m=o(a) by the factorial bound, and M≥(εa−8D²m)/D.
The same reasoning allows any fixed maximum outdegree K for a
further factor 1/K in the gain. This is a partial elementary analogue
of [DiffuseMatching](DiffuseMatching.md). It retains less of the
matched weight but imposes no height comparison between the ends
of an arrow. Large outdegree or large order may still defeat it.

## A local estimate at every order

Put b_p=log((p+1)/2^t_p)≥0. Write v=t_p and u=t_q. We claim

    u ≤ 8 f² (1+b_p+(1+v/u)b_q).                                    (3)

Since u≥2, q≡3 modulo 4 and its exponent is odd. The order of p
modulo q divides 2e_p but not e_p, hence is 2d with d odd dividing
e_p. Thus e_p is odd and

    p+1=A 2^v,     q+1=B 2^u,     log A=b_p,     log B=b_q.

If d=1, q divides A and u≤1+b_p. Otherwise q divides Φ_(2d)(p),
since the order is exactly 2d and q does not divide 2d.

By the pigeonhole principle there are integers 1≤j≤2f, l≥0 with
r=jv−lu satisfying |r|≤u/(2f). Indeed take the 2f+1 fractional
parts of iv/u for 0≤i≤2f and split the unit interval into 2f parts.
The polynomials

    F(X)=Φ_(2d)(X−1),
    G(X)=B^l 2^max(−r,0) X^j − A^j 2^max(r,0)

have the common root p+1 modulo q, using B 2^u≡1 modulo q.
Their integer resultant is nonzero. Otherwise irreducibility of
F over the rationals implies that 1+exp(πi/d) is a root of G.
But its argument is π/(2d), and 1≤j≤2φ(d)<2d, so its j-th power
is not positive real.

The resultant is divisible by q. As F is monic of degree f with
all roots of modulus at most two, the product over these roots gives

    u−1 ≤ log q ≤ log |Res(F,G)|
        ≤ f(1+j+j b_p+l b_q+|r|)
        ≤ u/2 + f(1+2f+2f b_p+(1+2fv/u)b_q).

This proves (3). The argument extends the small-cofactor obstruction
of [CubicDescent](CubicDescent.md) to all odd half-orders.

## Accounting at both ends

For any threshold h≥0 let c_p=(b_p−h)₊, U_p=Σ_{p→q} t_q and

    w_pq = (u−8f²(1+(2+v/u)h))₊,
    M_h = Σ_{arrows} w_pq / (f √k_p).

Multiplying (3) after removing the threshold terms gives

    u w_pq / (8 f²(U_p+v)) ≤ u c_p/(U_p+v) + c_q.

The first term sums to at most c_p per source. The second sums to
at most c_q per target. Since w_pq≤u, Cauchy–Schwarz gives

    M_h² ≤ (Σ w_pq²/(f²(U_p+v))) (Σ (U_p+v)/k_p)
         ≤ 16 (Σ_T c_p) · 2(a+1).

Indeed the second sum counts U_p+v once per active source, and
the binary budget Σ_{p odd} t_p=a+1 bounds each part separately.
Finally

    R = a+R₀+2−Σ_S t_p−Σ_T log(1+1/p)+Σ_T b_p.

Every seed has t_p≤2, because a prime 7 modulo 8 has odd order
for 2 and hence cannot be a seed. Also ∏_T(1+1/p)≤m+1 by spacing.
Taking h=0 proves (1).

At h=H from [GeneralPayment (3)](GeneralPayment.md#packing-the-small-odd-parts)
the total deficit below H is O(m). This gives a simultaneous bound

    R ≥ a+R₀+(m−s) H + M_H²/(32(a+1)) − O(m).                       (4)

When d=1 one can separately retain full weight with no outdegree
penalty. Use any subset of the selected arrows with d=1. Each
source satisfies b_p≥Σ_{p→q} log q≥Σ_{p→q}(u−1+b_q), because
the product of those distinct targets divides A. Thus

    Σ_T (b_p−H)₊ ≥ Σ_{d=1} (t_q−1) − O(m)

by retaining the b_q of one chosen child at each occupied source
and applying the same deficit bound to those distinct children.
Consequently in (4) the gain may be replaced by the maximum of
the displayed gain and Σ_{d=1} t_q, up to the stated error.

## What remains near equality

Suppose R≤a+R₀+o(a). Then m=o(a) and M=o(a) simultaneously for
all choices. Fix D and let Q consist of all q in T with t_q≥2
admitting at least one source in T with d≤D. If Σ_Q t_q≥εa, assign
each q in Q to one such source. For each fixed K, the targets
assigned to sources with at most K assigned children have total
binary weight o(a). Thus a positive fraction of the budget on
these bounded orders must pass through sources with unbounded
branching, in every assignment. This does not yet exclude that
case or force the required targets to have a nonseed supplier.

## A gain without restricting the number of children

Under the same positive weight hypothesis Σ_Q t_q≥εa with d≤D,
even if every target chooses the same supplier,

    R ≥ a+R₀−Σ_S t_p + Ω_{ε,D}(√a).                                (5)

If the qualifying targets with b_q=0 alone carry weight at least
εa/2, the gain improves to Ω_{ε,D}(√(a log a)). The seed subtraction
matters for these finer scales.

Indeed put G=Σ_T b_p. We may assume R≤3a, so m=o(a). For targets
with b_q=0 the prime q=2^u−1 has prime index u, and (3) gives
u≤8D²(1+G). There is at most one such target for each u. Hence
their weight is O_D((1+G)²/log(2+G)) by the elementary prime
count bound. This proves the stronger assertion by the exact
identity above and log(m+1)=O(log a).

Otherwise the remaining targets carry weight at least εa/2.
Each has b_q≥1, so at most G such targets remain. Use only these
arrows in (1). We have k_p≤G and hence M≥εa/(3D√G) for sufficiently
large a, since m=o(a). Thus G≥M²/(32(a+1))≫_{ε,D} a/G. This
proves (5). In particular s=o(√a) makes the seed subtraction
negligible, as does s=O(1).

[Finite arithmetic controls](check_radical_payment.py) check
201 local pairs through half-order 21, including the integer
resultants at nontrivial half-orders, and the exact radical identity
on the five known examples. See [output](radical_payment.log).
The general bounds are written proofs.

## Including every supplier by choosing one distinguished seed

Choose a prime P dividing 2^a+1 and put K=(2^a+1)/P. Allow **all**
odd primes as sources and keep the targets distinct with t_q≥3.
Such targets are automatically nonseeds. Use the same definition
of M. Then

    R + 2 log K ≥ 2a + M²/(48(a+1)) − log(m+1).                     (6)

If a set of these targets carrying at least εa binary units admits
suppliers with d≤D, for fixed D and ε>0, then

    R + 2 log K ≥ 2a + Ω_{ε,D}(√a).                                 (7)

This holds, for example, if all odd-exponent odd rows have bounded
exponent. Thus when 2^a+1 is prime it gives an unconditional
square-root gain over 2a under this exponent condition. The
condition need only hold at one supplier per selected target.
If the targets admit such a selection of bounded outdegree,
the gain is linear. Large K weakens these statements.

### The changed polynomial

For arrows from P replace b_P by log K and v by a in (3).
The same pigeonhole choice works. If d=1 take j=1 and l a
nearest integer to a/u, so |r|≤u/2. Now take

    F(X)=K^f Φ_(2d)((X+1)/K),
    G(X)=B^l 2^max(−r,0) X^j − 2^max(r,0).

The primitive order at q gives a common root 2^a modulo q.
Here q does not divide K since u≥3. The first polynomial is
integral, monic and irreducible over the rationals. For d=1
its root −K−1 is negative, unlike the root of G. For d≥5, its
roots include K exp(πi/d)−1 and K exp((d−2)πi/d)−1. They have
different moduli since d is odd and d−2 is coprime to 2d.
All roots of G have one modulus, so F cannot divide G.

For d=3 the root K exp(πi/3)−1 has argument in (π/3,2π/3].
With j≤4 a positive j-th power requires argument π/2 or 2π/3.
The first would give K=2, impossible since K is odd. The second
gives K=1 and j=3. The root then has modulus one, so a common
root forces B^l=2^r, hence r=0 and l>0 and B=1. Thus u divides
3a. But a is a power of two since 2^a+1=P is prime, and u is
prime since 2^u−1=q is prime. Hence u=3 and (3) is immediate.

In all other cases use the nonzero integer resultant as before.
The roots of F have modulus at most 2K, so the former bound
for its log absolute value applies with b_P replaced by log K.

### The new sum

Put G*=log K+Σ_{p≠P, p odd} b_p. The second Cauchy–Schwarz
factor in the previous accounting is now at most 3(a+1), since
v increases at just one source by at most a. Thus

    G* ≥ M²/(48(a+1)).

Also, summing log p=t_p+b_p−log(1+1/p) outside P gives

    R ≥ a+2−t_P+log P+G*−log K−log(m+1).

Apply t_P≤2 and log P≥a−log K to obtain (6). For (7) we can
suppose R≤3a and hence m=o(a). Apply the same two cases as
for (5), using G* to bound each source cost and the number of
targets with b_q≥1. They give G*≫_{ε,D}√a, or G*≫_{ε,D}a for
bounded outdegree by the direct lower bound on M. Finally, when
all odd-exponent odd rows have exponent ≤D, the targets with
t_q≥3 carry at least a+1−2m bits. Each has an odd supplier of
odd exponent by the order argument, giving the stated example.

The [same controls](check_radical_payment.py) exercise this second
resultant on 454 seed cases with a≤50, including five occurrences
of the exceptional common root. See [the final line](radical_payment.log).
Neither the lack of a large seed nor a concentration on high-order
arrows is excluded by (6).
