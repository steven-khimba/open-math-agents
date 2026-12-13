# A test at primes of arbitrary size

This section uses the notation of restricted.md. It gives a necessary condition, not a proof of nonexistence.

For a coefficient prime p>3 in a primitive diagonal presentation A x⁴+B y⁴+C z⁴=0, assume p divides its own coordinate. On each quotient Y²=X³+D X with D=ABC², the image P satisfies 2P ∈ Hₚ. This follows from the bad-prime calculation of restricted.md. The reduced equation is Y²=X³. Its nonsingular points, including infinity, form the additive group of the residue field under t=X/Y and t(O)=0. Indeed they have coordinates (t⁻²,t⁻³) for t≠0, and a line intersects the cubic in three parameters summing to zero, with multiplicities. Points reducing to this smooth locus form a subgroup with kernel Hₚ.

Let G₁,…,Gᵣ and the rational torsion span a subgroup of index prime to p. Suppose the torsion has exponent two and each 4Gᵢ reduces to a smooth point. If an index multiple of P is ∑ nᵢGᵢ + T, then

    ∑ nᵢ t(4Gᵢ) = 0 modulo p.

Thus even if the group modulo Hₚ is expensive to enumerate, one can test a linear constraint over the field of p elements. The code only applies this test when it verifies the smoothness and saturation conditions. It ignores a zero row. In rank one a nonzero row forces P to be in pE(Q). Indeed the index is prime to p, the coefficient of G is divisible by p, and multiplication by p fixes the 2-torsion.

## A consequence at a second prime

Suppose q=4p−1 is prime and q does not divide ABC. On any such quotient the curve over Fq has 4p points. The character sums for X and −X cancel since q is 3 modulo 4. Thus if P is p-divisible, its reduction is killed by 4.

If this holds on two different cyclic quotients, then **q divides xyz**. To see it, suppose that no coordinate vanishes modulo q. The ordinate of each image is nonzero, so each of the two images has exact order four. A group of order 4p containing an element of order four has a unique nonidentity point of order two, necessarily (0,0). By duplication the first image then satisfies X²=D, or A x⁴=B y⁴. The second gives equality with the remaining term. The three equal nonzero terms cannot sum to zero since q>3.

Consequently any such q must divide a fourth-power factor of the original solution. For q not dividing the coefficients this also requires that the negative ratio of the two remaining coefficients be a fourth power modulo q. These necessary conditions work for arbitrary p under the stated hypotheses. There is no proof that every candidate supplies such a prime or two such quotient images.

## Check

The file variable_cusp.py uses the first argument with the finite-field sieve of restricted.md. It does not assume the existence of q=4p−1. For example (2,−31,−1) is excluded at 619=20·31−1 by matching all three quotient images. The second-prime observation above explains why small multiples of p can be useful.
