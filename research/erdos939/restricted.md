# A restricted exclusion for Erdős 939

Local research note, 12 December 2026. This is a computer-assisted argument, separate from the Lean finiteness proof. No public claim or submission.

**Proposed conclusion.** Any positive primitive 4-full solution a+b=c has a prime p>7 whose exponent in abc is not a multiple of four. In particular that exponent is at least five. This does not bound p above. The restriction permits arbitrarily large prime divisors with exponents divisible by four.

## Reduction

Assume a solution with the stated restriction on exponents above 7, and take one of least c *among such solutions*. The two odd terms cannot both be fourth powers. Indeed the descent in [descent.md](descent.md) produces a smaller solution if 32 divides the even term. For primes above 7, the exponents in its product m²n²W are either unchanged, doubled or zero, by pairwise coprimality in 8mnW. Hence minimality applies within the restricted set. Otherwise v₂(E)=4. The last section of that note forces the sole exceptional prime of W to be 5 and rules out 3 and 7 from mh. Then m,h are fourth powers, so the Sophie Germain argument in part 3 gives a contradiction.

Apply the coefficient normalisation and elliptic quotients in [twists.md](twists.md). All fourth-power-free coefficients are supported on 2,3,5,7. In each signed triple (A,B,C) the term A x⁴ is even and positive after choosing a global sign. B and C are odd with B ≤ C. Opposite or equal odd residues modulo 16 are enforced by B+C ≡ 0. For each tested odd prime the local test asks for a point modulo that prime with at most one zero coordinate. Where one coefficient vanishes, only the other two coefficients enter that test. At a prime not dividing ABC, the check tries one zero coordinate or scales the third coordinate to 1.

The implementation enumerates the coefficients twice and checks the lists agree. There are 6,128 signed patterns, 299 after necessary congruences, 63 after the rank-zero tests, and 23 after removing the 40 remaining patterns with odd fourth powers. The rank tests use PARI/GP ellrank upper bounds. The argument does not use the analytic rank or BSD.

## The finite coset calculation

For each retained quartic, use one or more of its three cyclic presentations, tracking which coordinate carries the even term. On the quotient

    Y² = X³ + D X,    D = A B C²,
    X = −AC (x/y)²,   Y = −AC² xz²/y³,

write O for infinity and T=(0,0). At a prime p in {2,3,5,7}, use Hₚ consisting of O and points with vₚ(X)<0. This is the formal group at infinity of the displayed integral Weierstrass model, including when that equation is not minimal. It is a subgroup. The formal parameter −X/Y lies in pℤₚ and the formal addition law has integral coefficients. We use no group law on the singular part of a special fibre.

At 2, the even coordinate is divisible by 2. At an odd prime dividing a coefficient, the associated coordinate is divisible by that prime by 4-fullness. No other coordinate is divisible by it. Skip odd primes dividing no coefficient. These give necessary conditions on the image P.

* If p divides y, then P lies in Hₚ by its X coordinate.
* If p divides x, then P+T lies in Hₚ since X(P+T)=D/X(P).
* If p divides z, neither P nor P+T lies in Hₚ, but 2P does. Indeed X(2P)=(X²−D)²/(4Y²). With e=vₚ(C), the two terms X² and D have valuation 2e, and X²+D=Y²/X has valuation 3e+4vₚ(z). Therefore vₚ(X²−D)=2e+vₚ(2) and vₚ(X(2P))=−4vₚ(z).

In every case the image modulo Hₚ has order dividing two.

The rank-one checks use M=10080. For the one rank-two triple (14,−225,1) the three moduli are 210, 210 and 420. The programs use rational points Gᵢ with the torsion subgroup obtained from elltors. For each prime ℓ dividing M they test independence modulo ℓ in the free part by reduction at good primes. Each nonzero projective vector of coefficients over the field of ℓ elements must produce a sum that, even after any torsion translation, is outside ℓE(Fq) at some good q. This rules out divisibility in E(Q) modulo torsion. Together with the rank upper bound this gives a subgroup of index r coprime to M.

To see why this suffices, write rP in that subgroup and multiply by the inverse of r modulo M. This represents P for all the tests simultaneously. At the bad primes the true class has order dividing two, and M is even. Each generator has period dividing M modulo each Hₚ used, checked by exact rational addition. Thus reducing generator coefficients modulo M preserves every tested condition. In the rank-one implementation, a local test whose period is not found within the stated bound is skipped. Skipping can only retain extra candidates.

At a good prime q, write N=#E(Fq) and multiply the reduction by N/gcd(N,M) to obtain an image killed by M. Enumerate every projective quartic point modulo q by setting y=1 or, if y=0, x=1. The quotient map gives O in the latter case for that presentation. Keep only projected images coming from a single quartic point compatible with all the active quotients. Remove a coset only if no such matching point exists. The original rational point, if present, must survive each step by reduction of its primitive coordinates. An empty set for any quotient excludes that pattern.

## Replay

Run python3 restricted.py in this folder with PARI/GP 2.19.1 and Python 3. This starts from the coefficients and regenerates the rank and coset checks without reading the saved verdicts. The search bound 10²¹ and the abc finiteness theorem are not used in this exclusion. The log [restricted.log](restricted.log) records the zero-rank values, saturation primes, surviving counts and 23 final verdicts. The mathematical descent is on paper. This computation has not been kernel-checked.

The principal open step is uniform control of coefficients carrying primes above 7. Increasing a finite prime list by itself cannot establish the unrestricted assertion.
