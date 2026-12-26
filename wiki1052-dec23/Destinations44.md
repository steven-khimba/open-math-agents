# Separating all subset orders

Continue [Cascade44](Cascade44.md). Here is a uniform argument
also applying to the original case (ii) in [Progressions43](Progressions43.md)
with N=⌈V/100⌉ and k<K, keeping its original K. In that case
take A=1 and Z=exp(L^0.27). For the tree take A the penultimate
layer's upper endpoint (1 at depth one), Z the final layer's
lower endpoint. Thus Z exceeds every fixed power of A and V.
Every selected leaf s≥Z satisfies ord_s(q)=2kr for some r≤A.
We only need this last property, s<T, and s|e_q.

## Almost all middle primes have the required large factors

For nonempty subsets write j for their size, d for their product,
D=kd. We have N=L^o(1), so the number of possible D and their
sizes are both ≤K T^(N+1)=M^o(1), where M=X^(1/t^(1+ε))
as in WideGroups. In a dyadic middle band [B,2B) with B≥M^32/2,
we claim that except for o(B/log B) primes q, **every** D=kd
with ord_s(q)=2kr_s for some r_s≤A at each prime s dividing d
admits a prime z>(2B)^(1−η), η=1/√Z, with ord_z(q)=2D.

The nonprimitive factors of q^D+1 have total log size o(D log B).
Indeed any odd prime of smaller order divides q^(D/s)+1 for
some s|d prime. By lifting, the extra valuation costs at most
log s. Sum over s, using Σ_{s|d} 1/s≤N/Z. The factor at 2
costs O(log B), negligible as D≥Z.

A primitive prime z is 1 mod 2D and coprime to d. First discard
q for which some such z≤(2B)^(1−η) has its power in q^D+1 above
B^(1−η/2). Count solutions modulo the first power above B^(1−η/2)
using at most D roots, even if the modulus exceeds B.
The count is O(B^(1−η) D (B^(η/2)+1)) per D, negligible after summing since √Z log(K T^(N+1))=o(log B).

Now fix d,k. At each s|d there are at most
Σ_{r≤A} kφ(r) ≤ kA² classes possible for q. For each primitive
z≤(2B)^(1−η) and power z^i≤B^(1−η/2) use Brun–Titchmarsh for q modulo
d z^i≤B^(1−η/3), with ≤(kA²)^j D classes. The total log contribution
over these q from all such powers, divided by B/log B, is at most

    O( √Z (kA²)^j D/φ(d) · Σ_{z≤(2B)^(1−η), z=1 mod 2D} (log z)/z )
    ≪ √Z (kA²)^j log B/d.

The factor √Z accounts for the Brun–Titchmarsh denominator.
Here Σ_i 1/φ(z^i)≪1/z. Above (2D)² apply Brun–Titchmarsh
dyadically to z, giving O(log B/φ(2D)). Below it, sum over
integers 1+2Du to get O(log²(2D)/D). We used φ(d)∼d,
φ(2D)∼D and log²(2D)=o(log B). Failure would require at
least half of D log B. Hence the relative failure cost summed
over d for each k is bounded by

    O( √Z (∏_{Z≤s<T prime}(1+kA²/s²) − 1) ) ≪ kA²/√Z.

This is negligible summed over k<K. All estimates are uniform
in the selection of leaves. They do not charge a separate
exception for every possible choice of the whole tree.

## Avoiding collisions

Use the maximal collection and weighted assignment of
[PowerPaths §§3–4](PowerPaths.md#3-assigning-destinations-with-small-total-reciprocal-weight)
with the parameters of [WideGroups](WideGroups.md).
Require each selected q with k<K to have the extra destinations.
Include all previously used vertices in the forbidden set,
as well as prescribed exceptions and primes ≤M. Its size is
M^(1+o(1)) because 2^N=M^o(1). For each eligible middle q
choose its ordinary destination and the extra ones avoiding
forbidden or saturated primes. Require z>q^(1−η) for the extra
ones. All are distinct within one q by order. Only on full
success add 1/q to every chosen destination load, with saturation
threshold 1/M. Total load ≤(1+2^N)O(log t)=M^o(1), so the
union of forbidden and finally saturated primes has size ≤M².

Failures of the ordinary slot cost O(1) reciprocal weight
by PowerPaths (1). For the extra slots, after the above
exceptions, failure implies a prime z in that union above √B
with q^D=−1 mod z for some possible D. Per band this costs at
most M^(2+o(1))(√B+1) primes, by counting roots. This estimate
is uniform even if the union was selected after seeing all q.
It sums to o(1) reciprocal weight. Also omit q in the initial
forbidden set and the o(log t) exceptional reciprocal weight
of the sieve steps.

Each load is ≤2/M. Summing squared loads and the terms load(q)/q
bounds the collision weight Σ 1/(qq') by M^(−1+o(1)).
Thus the same Brun–Titchmarsh collision discard and common
supplier count as in WideGroups still work. Choosing disjoint
simple suppliers at the end costs only M^(1+o(1)) extra vertices
in addition to previously chosen suppliers. This proves the
claim. The selected representatives are disjoint. They do
not exhaust the factors of the successors or preclude other
suppliers to these primes.
