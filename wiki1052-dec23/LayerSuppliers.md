# Large prime bases on paths to repeated recipients

Let n be unitary perfect. Use the stops, set S of r odd stops
and outside input H of [MultiplicityLayers](MultiplicityLayers.md).
Fix p in S with ν_p(n)=bℓ^J, ℓ odd prime, and set

    A_i=bℓ^i log p,        G_i=A_(i−1),       1≤i≤J.

Logs are binary. Use the J layers of that note. For a payment
from an unsplit row v in layer i to q in S excluding p put

    d=ν_v(n),    k=ν_q(v^d+1),    B=k log q.

When k>0 let f=ord_q(v)/2. Then f is an integer dividing d,
d/f is odd, and

    B ≤ f log v + 1 + log d,      f ≤ (q−1)/2.                 (1)

The following consequence retains the scale of each layer,
even when the receiving primes are allowed to vary.

## Quantitative statement

For T>0, discard at most

    (r−1) + ((log λ)(H+1)+J log(256r(1+(H+1)/J)))/T

layers, where λ=276/167. Every remaining layer with
G_i>2^T A₀ has an
unsplit supplier v paying some q in S excluding p with

    B ≥ G_i 2^(−T),          log X_v ≤ A_i+1.                  (2)

For any such layer with G_i 2^(−T)≥2(1+log(A_i+1)),

    log v ≥ 2^(−T) G_i/(q−1),       d/f ≤ 4ℓ·2^T.              (3)

All the suppliers obtained in different layers are distinct.
The estimates hold for arbitrary branch lengths, and the same
lower bound on log X_v applies to every unsplit ancestor of v.

## Proof

Discard every layer where p pays a member of S other than p
directly. Each such recipient occurs in just one layer, costing
at most r−1 layers. Write M_i for the outgoing product outside
S, m_i for the number of unsplit rows, and δ_i for the correction
in MultiplicityLayers. Put B_i equal to the largest B from
an unsplit supplier in the layer, or zero if none.

The sum of log weights of cross payments is at most
(r−1)m_i B_i. We have log δ_i≤A₀+1 and m_i≤log M_i.
The local inequality of [LayerResidues](LayerResidues.md) thus gives

    G_i ≤ 128 λ^m_i (1+log M_i+log δ_i+(r−1)m_i B_i)
        ≤ 256r λ^m_i (1+log M_i) max(1,A₀,B_i).

Summing the positive logarithms of G_i/max(1,A₀,B_i),
using concavity and ∑log M_i<H+1, gives the stated budget.
Discard layers where that logarithm exceeds T. Whenever
G_i 2^(−T)>A₀, the maximum must then be B_i.

The full power at each unsplit root divides the assigned
product F_i/δ_i. All subsequent whole powers decrease, so
log X_v≤A_i+1. For (1), v^d≡−1 modulo q implies that
ord_q(v) is even and d is an odd multiple of f. Lifting gives
k=ν_q(v^f+1)+ν_q(d/f), proving (1).
Since log d≤log(A_i+1), (2) and the extra condition give
f log v≥G_i 2^(−T)/2. Using f≤(q−1)/2 proves the lower
bound in (3), and dividing log X_v≤A_i+1 by this bound
on f log v gives d/f≤4ℓ·2^T.

## Fixed receiving primes

Suppose r is bounded, J grows and H=o(J² log ℓ).
Choose T=o(J log ℓ) with the discarded count o(J).
For example if the numerator of the fraction in the budget
is Z, use T=√(Z log ℓ). For all but o(J) indices,
G_i 2^(−T)>A₀ and G_i 2^(−T)≥2(1+log(A_i+1)).
Indeed G_i=A₀ℓ^(i−1), and the ratio
(1+log(A_i+1))/G_i is O((1+i log ℓ)/ℓ^(i−1))
uniformly for A₀≥1. Thus the supplier has

    log X_v ≥ A_i ℓ^(−o(J)),       d/f ≤ ℓ^o(J).

If the receiving primes are fixed, or even
max_{q≠p} log q=o(J log ℓ), the bounds strengthen to

    log v ≥ A_i ℓ^(−o(J)),          d ≤ ℓ^o(J).

In particular there are J−o(J) different large prime bases,
one from each of these layers. If the recipient is 3, then
f=1 and d is odd. The result still permits simple suppliers.
