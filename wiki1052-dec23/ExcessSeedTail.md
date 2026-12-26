# A fixed-list bound above the minimum size regime

Assume the draft [mixed-order bound](MixedSeedOrders.md).
Let n be unitary perfect, a=ν₂(n)→∞, F=2^a+1, S the set of its
prime divisors. Use binary logs. For p in S write e_p=ν_p(n),
f_p=ν_p(F), g_p=gcd(e_p,f_p). Set

    D = log n − 3a + Σ_{p in S, e_p>f_p} (f_p−g_p) log p.

The last correction vanishes if F is squarefree, and more generally
whenever each f_p divides e_p. There is no bound on e_p. Let
U₀=0, U₁=1/4, U_k=1−1/k for k≥2.

For any fixed k choose at most k odd primes q of n such that
log oddpart(q+1)=o(a). With t_q=ν₂(q^ν_q(n)+1),

    Σ t_q ≤ max( U_k a, U_(k−1) a + D ) + o(a).                 (1)

Thus for D≤a/4+o(a) each selected return is at most a/4+o(a),
and any two together at most a/2+o(a). For three the original
two-thirds bound persists up to D≤a/6+o(a). In particular when
F is squarefree the quarter bound extends through log n≤13a/4+o(a)
for the specified returns. This does not assert that F is squarefree
or that all large returns have small odd cofactors.

## Proof

Pass to positive limiting shares, ignoring zero contributions.
Then q is outside S because a seed has binary payment at most two.
The exponent at q is odd and t_q=ν₂(q+1). Assign each q to one
odd supplier. Group the selected q by supplier.

For p in S with e_p=f_p, apply the ordinary single-parent
[reciprocal strip](ReciprocalStripCase.md) to p^e_p dividing F.
Writing x_p=f_p log p/a, this group contributes at most
a x_p(1−x_p)+o(a). Over r such groups the x_p sum to at most
1+o(1), so Cauchy gives U_r a+o(a) in total. The number of
groups is bounded by the number of selected primes.

For p in S with e_p>f_p use Z=p^g_p and E=e_p/g_p>1.
If E is even there is no positive-rate child since q≡7 modulo 8.
If E stays bounded and odd, apply MixedSeedOrders with this Z.
The order of Z at q equals twice a divisor of E. With
x=g_p log p/a its entire selected group therefore contributes at most

    φ(E)x(1−x)a + o(a) ≤ (e_p−g_p) log p + o(a).

If E tends to infinity, then g_p log p=o(a) provided log n=O(a),
so the same last bound follows from the size of p^e_p+1 alone.
Larger log n/a tending to infinity makes (1) trivial. The
subsequence alternatives suffice for arbitrary varying E.

For suppliers outside S the selected distinct primes divide the
product H of odd parts of their successors, taking all odd
nonseed rows. Their contributions sum to at most log H+O(k).
Put V=∏_{p in S} p^(e_p−f_p). By the
[exact identity](ScaleDensity.md#exact-size-identity-and-a-growth-alternative)

    log(VH) ≤ log n−3a+2|S| = log n−3a+o(a),

since |S|!≤F. Thus all groups apart from those with e_p=f_p
contribute at most D+o(a) together. If any such group is used,
there are at most k−1 groups with e_p=f_p. Otherwise use U_k
directly. This proves (1).

In fact the small odd cofactor assumption is only needed on
selected children assigned to unchanged seeds or to changed
seeds with bounded E. The proof leaves arbitrary large cofactors
at those seeds and unbounded numbers of small payments unresolved.
