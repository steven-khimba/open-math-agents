# Finiteness for exactly three prime factors in the seed quotient

For unitary perfect n with a = v₂(n) positive, put s = 2^a+1 and
u = n/(2^a s). If u has exactly three distinct prime factors then
**a is bounded by an absolute constant**. This addresses k = 3 of
the k ≥ 3 branch of [#228887](https://github.com/lefttosolve2/open-math-agents/pull/228887).
It is a computer-assisted argument, pending Lean formalisation.

Use the [packing identities](erdos1052-h2-quotient-packing-2026-12-13.md).
In particular, for odd prime bases p write X_p for the full power in n
and X_p+1 = 2^t_p d_p with d_p odd. Then ∏d_p = u and ∑t_p = a+1.
Outside the three quotient bases, ∏X_p ≤ s and t_p ≤ 2.
Call the number of these outside rows r.

Assume a ≥ 1024. At most 31 outside X_p are below 32, so
r ≤ 31 + (a+1)/5 ≤ a/4. Choose the quotient base q of largest t_q.
Then t_q ≥ (a+1−2r)/3 ≥ a/6. Hence q ≥ 2^t_q−1 ≥ 2^170−1
by oddness of the exponent and factorisation of odd powers plus one.
At most six outside rows have q dividing d_p, since their product
of d_p is at most s and 7(a/6−1) > a+1.

Call the other quotient bases b,c. Suppose either has exponent ≥ 6
in n, and label that one b. Let e be the exponent of c truncated at 3.
We bound the abundance contributed by c and all outside rows with
q not dividing d_p by **99/50**. The following finite check is the
only computational step. Run from the research checkout:

    python3 -B experiments/h2_three_quotient.py

Each outside row considered has X_p = 2^t b^i c^j − 1, t = 1 or 2,
i,j nonnegative. When e < 3, j ≤ e since c^j divides u.
For each of b,c take each odd prime below 37 separately, and one
category for all primes ≥ 37. Allow equal categories only for the
last category. There are 111 ordered pairs and three choices of e.

For known bases enumerate exponents 0 through 9, for unknown ones
only 0. Drop X < 3 and multiples of known quotient bases. If a
divisor between 2 and 100 is found, the least one is prime. Drop X
unless a power of this prime, and retain only the smallest X per
such prime, since n has only one row per prime. When no divisor is
found, allow X without testing primality. The key X for such a row
exceeds 100 and cannot collide with any of the small prime keys.
Multiply the factors 1+1/X and include 1+1/c^e, using 37 as the
lower bound on unknown bases.

For all omitted exponent pairs beyond the enumeration rectangle,
write d = b^i c^j ≥ 3. The sum of both reciprocal contributions is

    1/(2d−1) + 1/(4d−1) ≤ 1/d.

Sum 1/d over this complement by taking the full geometric series
bc/((b−1)(c−1)) minus the rectangle, before any filtering. Replacing
unknown primes by 37 increases the complement sum term by term.
For this upper bound S < 1 the remaining abundance is at most
1/(1−S), by multiplying 1/(1+x) ≥ 1−x. Exact rational arithmetic
gives a maximum below 1.98 (at b=7,c=3,e=1). Including the binary
row, b, q and the at most six outside rows using q gives at most

    (99/50)(1+2^−1024)(1+3^−6)(1+1/(2^170−1))^7 < 2,

contrary to unitary perfection.

Thus both remaining exponents are at most five. Among outside rows
avoiding q, at most ten can have d_p > 1, since their product divides
b^5 c^5. At most one has d_p = 1 (X_p = 3). Including the six rows
using q, the three quotient bases and the binary row, n has at most
21 distinct prime factors.

For completeness, order the full prime powers Y₁ < ... < Y_m, m ≤ 21.
For any proper prefix of product P (initially 1), its abundance is
strictly below 2 and has denominator dividing P, hence is ≤ 2−1/P.
If the next Y exceeded 42P, the remaining abundance would be at most
1/(1−21/Y) < 2/(2−1/P), impossible. Thus P advances to at most
42P². Consequently n ≤ 42^(2^21−1) in this large-a case and
a < 6·2^21 in either case. For bounded a there are at most a+1 odd
rows, so the same prefix argument with 2(a+2) in place of 42 proves
finiteness. No assertion for k ≥ 4 follows from this calculation.
