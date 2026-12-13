# Elliptic quotients of the diagonal quartic

Write each signed term uniquely as A x⁴ with |A| fourth-power-free, and likewise for B y⁴ and C z⁴. Here A is positive and corresponds to the even term, and B ≤ C. We negate the equation if necessary. The signs in A x⁴ + B y⁴ + C z⁴ = 0 are mixed. Primitivity gives pairwise disjoint prime support of the three terms. Every prime of A divides x, and similarly for the other terms, by 4-fullness. Hence a root equal to 1 forces the corresponding absolute term to be 1.

Fix C and put u=x/y, v=C(z/y)². Then v²=−ACu⁴−BC. The point

    X = −AC u²,       Y = −AC u v

lies on Y² = X³ + ABC² X. We can choose y>1 by interchanging the first two terms, since two terms of magnitude 1 would force 2 or 0 as the third. The rational coordinate X has denominator y² in lowest terms, since y is coprime to ACx. The Nagell–Lutz integrality theorem therefore makes the point nontorsion. Isolating A and B in turn gives the same conclusion for each of the other two curves. Removing fourth powers from the last coefficient preserves rank by rational isomorphism. The nonintegral coordinate argument is applied before removal.

The program twists.py enumerates the coefficients when odd primes occurring to exponents not divisible by four are confined to the supplied list. Unrestricted fourth powers may still contain primes of any size. It tests necessary residue conditions and discards a class only if a local condition fails or PARI/GP ellrank reports an upper bound of zero on at least one curve. A positive upper bound is inconclusive. The counts are exploratory computations outside Lean.

For 3,5,7 the 6,128 signed patterns give 299 local survivors and 63 after the three elliptic tests. Of these, 40 have both odd terms fourth powers and are excluded for a globally least solution by descent.md. The other 23 are listed in least357.log. These are restrictions on a global minimum if its exceptional primes belong to this set. They do not prove that the set of solutions is empty. Run python3 twists.py 3 5 7 and python3 least.py 3 5 7 with PARI/GP on PATH.
