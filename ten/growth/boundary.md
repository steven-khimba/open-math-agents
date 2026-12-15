# A cut form of the two-radical estimate

Consider any subset J of k odd complete rows of an even unitary perfect n. Let z count distinct odd primes outside J that receive any output from J, equivalently the number of distinct odd prime factors of the numerator in its reduced half-abundance. Let δ be its shortfall from one. With the abc input and the sharpened constants of [the two-radical estimate](two-radicals.md),

    log₂(1/δ) ≪ 2^(k − 2^(−15)·max(0,k−6z)).

Indeed the grouped proof until the stop uses only the ordered rows. When a productive position sends a new prime outside J, charge the exception to that prime. It can be new only once. Therefore g/2−4N−z≤g/3+2N+b, or k≤43b+36+6z. The group product then gives the displayed exponent, with the bounded exceptions in the implicit constant. At stopping δ≥δ_{j*}/2≥1/(2V_{j*}).

This cut formulation allows arbitrary topology, repeated exponents and any fixed fraction z/k below 1/6. It cannot alone control J with too many distinct outside recipients. In particular a hypothetical sequence approaching the unrestricted exponent k in log₂ log₂(1/δ) must have z≥(1/6−o(1))k. The [Lean arithmetic check](Dual.lean) covers the last counting implication, conditional on the three combinatorial bounds.

## Weighting the outside primes

Let B be the binary logarithm of the product of the z distinct outside odd primes, with B=0 for empty support. Write c=1/32768. Under the same assumptions,

    log₂(1/δ) ≪ 2^((1−c)k) (2+B)^c.

In particular, approaching exponent k up to o(k) forces B≥2^(k−o(k)). Counting outside primes alone does not give this.

Use the sharpened proof and set T=max(H₀*,32B), with H₀* the absolute threshold there. Let l be the last visited group endpoint at or before stopping with H_l<T, including the initial endpoint. Then G_l≤min(9·2^l,T+8). If l is the stop we already have the result by taking the weighted geometric mean of these two bounds and using l≤k.

Otherwise count only the k−l remaining rows. Charge the whole first group crossing T as bad. If this is a good singleton, its lost penalty costs one absolute constant. All subsequent good positions start above threshold. For any productive position with four following good positions the new prime product has log at least H/8. The part directed through i+3 has log at most 16η(H+2)+2, and the part directed outside has log at most B≤H/32. Their sum is strictly below H/8. Hence a new prime goes to a later row inside J, necessarily heavy. Every such destination lies after l. The same run count now gives k−l≤43b+36 with b counting only remaining bad and unused rows. The block penalty therefore gives

    G_stop ≪ G_l 2^((1−c)(k−l))
           ≪ (2+B)^c 2^((1−c)k).

The shortfall estimate follows as before. Both boundary bounds apply simultaneously. The argument still leaves unrestricted cuts with very large outside radical.

The Lean lemmas Dual.weighted_escape and Dual.weighted_splice check the two numerical implications, with logarithmic variables for the final interpolation.
