# A three-prime exclusion for Erdős 939

**Computer-assisted result.** If the product of a primitive 4-full triple a+b=c has exactly three distinct prime divisors, its largest prime divisor exceeds 10,000. Exponents are unrestricted above. This calculation is independent of abc, the elliptic calculations and the S-unit tables.

There are 1228 odd primes up to 10,000 and hence 753,378 unordered pairs. Of these, 552,027 satisfy 2pq > 10⁷, outside the radical range in [the S-unit check](support.md).

## Enumeration

Exactly one term is even. Each prime belongs to only one term. For odd primes q<p put E=2ᵃ, Q=qᵇ, P=pᶜ, with the three exponents at least four. Up to interchange of the odd terms the signed equations are

    E + sQ + tP = 0
    EQ + s + tP = 0
    EP + s + tQ = 0
    E + s + tQP = 0

where s,t are signs other than the pair (+,+). Putting all three primes in the even term would leave two units and require E ≤ 2. Thus this covers all cases.

For a period m represent an exponent by an integer from 4 to m+3. Use only prime power moduli ℓʲ with j≤4 and unit group exponent dividing m. A nonunit base gives zero modulo that component. Use m=12 with modulus 65520 and m=60 with modulus 6814407600. The first divides the second. For fixed a,b, signs and placement, solve AP+B=0 modulo 65520 by division by gcd(A,65520) when it divides B, retaining every root. Look up all twelve powers of p. Refine each surviving exponent triple by the 5³ lifts to period 60.

At each of p,q delete the term containing that prime ℓ. For the other signed terms U,V the true ratio −U/V equals 1 modulo ℓ. Relative to the representatives it can change only by a 60th power. Necessarily Uⁿ=(−V)ⁿ modulo ℓ with n=(ℓ−1)/gcd(60,ℓ−1). This leaves 9347 rows. The successive periods 180, 360, 720 and 5040 in lift.cpp check additional prime powers by enumerating every lift. There are 12,010 distinct surviving rows, including 4068 above the prior radical limit. Counts can increase as residue classes split.

## Fermat quotient test

At an odd prime r of the support delete the term containing r. The other signed terms U,V satisfy U≡−V modulo r². On units let

    Fᵣ(x) = (x^(r−1)−1)/r mod r.

Multiplication of the expressions 1+rFᵣ modulo r² shows that Fᵣ is additive on products. It vanishes on −1. Consequently the sum of exponent times Fᵣ(base) over primes of U equals the corresponding sum for V modulo r. **All primes in the deleted term have coefficient zero**, including primes other than r. This necessary linear relation applies to any number of primes.

For three primes it involves at most two exponents. Take L=5040, r not dividing L, and write exponents as eᵢ+Lwᵢ. If the relation is nonzero, solve for one of the two remaining w's in terms of the other modulo r. Iterate the r choices of the free variable. To recover the variable for r itself use an auxiliary prime ℓ=kr+1 with k dividing L, disjoint from the support and rᴸ≠1 modulo ℓ. The order of rᴸ is exactly r. For each free choice the equation is linear in (rᴸ)^w and its coefficient is a unit. A table of powers therefore recovers all possible w modulo r, at most one per free choice. Every other auxiliary prime of the same form tests these candidates directly as ℓ−1 divides Lr. Failure to find a suitable prime or a nonzero relation does not exclude a row.

This eliminates 12,004 rows. In particular (67,83) and (73,89) from [the subgroup test](subgroup.md) are excluded for actual prime support {2,q,p}. The broader residue subgroups still admit modular witnesses.

For each of (3,7), (7,13), (17,71) there are two residual rows. Take r=7,13,17 respectively. At step j enumerate all r³ lifts of each exponent vector from period Lr^(j−1) to Lrʲ. Check modulo r^(j+1) and primes krʲ+1 with k dividing L. This is valid since r−1 divides L here and j+1≤4. The surviving counts per starting row are (1,0), (1,0), (1,1,0), respectively. Thus every row is excluded.

## Replay

From this directory with Python assertions enabled run

    c++ -std=c++17 -O3 sparse.cpp -o /tmp/sparse939
    c++ -std=c++17 -O3 lift.cpp -o /tmp/lift939
    /tmp/sparse939 200000000 0 10000 > box.log 2> box.count
    /tmp/lift939 < box.log > boxlift.log 2>> box.count
    python3 box.py > box_final.log
    python3 box_close.py > box_close.log
    python3 box_controls.py > box_controls.log

The first cutoff is redundant because 2pq≤200000000 in the box. box_close.py checks the totals and applies the last two deeper tests. box_controls.py compares the fast linear step with direct enumeration for ten selected rows, including both residual subgroup pairs and cases where the first lift is insufficient. It compares powers of the surviving terms modulo r², removing the need for r−1 to divide L. The controls are spot checks. The result is computational and has not been formalised in Lean. Only the box logs above are used for this result. The earlier experimental fermat_lift.log predates correction of the deleted-term coefficients and is invalid.

The unrestricted problem allows larger prime factors and an arbitrary number of them. The linear relation remains necessary there, but with more independent exponents the one-variable enumeration no longer suffices.
