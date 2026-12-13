# Extending the exceptional prime set to 11

This local calculation uses [the base argument](restricted.md) and its notation. It aims to exclude a solution whose prime exponents are divisible by four at all primes above 11. There is no bound on the fourth-power factors. The extension, like the base calculation, uses PARI/GP and exact rational and finite-field arithmetic outside Lean.

## Descent within the enlarged set

Take a solution of least height under the enlarged prime restriction. If its odd terms are fourth powers, the descent in [descent.md](descent.md) still preserves the restriction. Thus E=16mhW with W=m²+4h² ≡ 5 modulo 8, m and h odd and m,h,W pairwise coprime. Every prime of W is 1 modulo 4. Only 5 can be exceptional there. Hence W=5ᶠz⁴ for f=1 or 3, with 5 dividing z. Since W is a square modulo each prime of mh, neither 3 nor 7 divides mh. Neither does 5 by coprimality. If m and h are fourth powers we already have a contradiction by Sophie Germain. Otherwise the only possible exceptional prime in mh is 11.

Write m=M u⁴, h=H v⁴ with (M,H) either (11ʲ,1) or (1,11ʲ), j=1,2,3. We must have

    4H²(v²)⁴ − 5ᶠ z⁴ + M²(u²)⁴ = 0.

Each odd prime of a coefficient divides its own coordinate, but this time all coordinates are odd. Use the sum of all three signed coefficients modulo 16. The 12 initial patterns reduce to (4,−125,121), (4,−5,14641), (58564,−5,1) and (4,−125,1771561). For these four tests we omit the formal group condition at 2. In particular we do not infer an even coordinate just from the first coefficient being even.

## Further patterns

For odd terms not both fourth powers, the base case already excludes coefficients prime to 11. There are (12·10⁴+4·4⁴)/2 = 60,512 signed patterns before restrictions. The fixed points of interchanging the two odd terms have coefficients B=C=−1. For the new patterns with 11 present and the two odd terms not both fourth powers, 295 survive local tests and 147 survive the three rank-zero checks.

Use the same finite coset sieve as in the base calculation, with index tests for 2,3,5,7 and 11. The coefficient modulus divides 110880. For the higher ranks, localgraph.py generates the finite group spanned by the chosen points modulo Hₚ. It identifies two rational representatives exactly when their difference belongs to Hₚ, and computes the action of adding each basis element. This avoids computing high multiples as large rational coordinates. The tests discard a coset only through a necessary condition.

The final pattern (20,−77,−3) has quotient ranks 3,3,2. For each curve and good prime q we choose h dividing both the number N of points and 110880. We test every free coefficient vector modulo h and both torsion choices. A previous restriction modulo k is imposed only after projection to gcd(h,k) with the same torsion choice. Multiplication by N/h on the reduced point kills the uncertainty in free coefficients. The common quartic images at each step must exist on all three curves. A surviving vector is retained if its image occurs in any compatible triple, so the projection may enlarge the answer but cannot lose a global point. The good primes 19,43,23,47,13,17,29 give successively 2,2,8,4,8,16,0 surviving projective points in the respective fields. These counts are not nested since the fields differ.

Run python3 restricted11.py to regenerate all cases including the base calculation. This is separate from the unrestricted existence question.
