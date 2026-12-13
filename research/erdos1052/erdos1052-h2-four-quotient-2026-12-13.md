# Four distinct primes in the seed quotient

Use the [three-prime notation and identities](erdos1052-h2-three-quotient-2026-12-13.md).
For k = 4 we obtain a < 6·2^26. This is a computer-assisted argument,
not a verified Lean submission. The last section gives a necessary
condition even with arbitrarily many quotient primes.

## A bound for three retained coordinates

Retain three quotient primes B and suppose all omitted quotient
primes exceed 41^4+1. Assume some retained exponent in n is at least 5.
Consider only the three retained rows and outside rows with d_p
supported on B. Their abundance is less than 999/500.

Run `python3 -B experiments/h2_four_quotient.py` from the checkout.
The first check treats primes below U = 37 individually, replacing
each other retained prime by the lower bound U. Sort the categories,
allowing repeats only at U. Enumerate exponents E in n truncated
at 5. For each known prime with exact exponent below 5, factor its
successor. Its odd factors must be in B, since omitted primes are too
large. Allow unknown categories to take any prime at least U. Subtract
the known contributions from the corresponding exact capacities E,
since ∏d_p = u divides n. Negative capacities are impossible.

Enumerate d as a monomial in B with exponents below N = 6 on exact
bases and zero on unknown ones. Use the same reciprocal tail as in
the three-prime proof for the complement. For X = 2d−1 or 4d−1
require a prime power p^f with p outside the known bases. Necessarily
p divides 2^a+1, so the order of 2 modulo p is even and its valuation
at 2 is 1+h where h = v₂(a). Group by h, including a separate empty
group for any unlisted phase. Drop rows individually exceeding a
capacity. For each p allow its smallest remaining X. Multiply by the
three retained abundance bounds and the tail bound. All comparisons
are rational. SymPy supplies integer factorisation and modular orders.

Seven initial bounds reach 1.9999. All have B = (3,7,b), exponents
(1,1,≥5) and h = 1. For these enumerate subsets of the candidate
rows, allowing use of 3 and 7 only once apiece. Start at the exact
abundance 32/21 of 3 and 7. Drop partial products ≥ 2 because
the binary row still contributes strictly more than 1. In this phase
4 divides p−1, so only X = 2d−1 occurs. If m,n are the used capacities
at 3,7, the omitted monomials have b exponent at least J, where J=N
for exact b and J=1 for the unknown category. With D=b^J the sum
of omitted reciprocals is at most

    S = D/(2D−1) · b/(b−1) · (1+(1−m)/3) · (1+(1−n)/7) / D.

Indeed d/(2d−1) decreases, and the remaining sum of 1/d is geometric.
Use the factor (1+1/b^5)/(1−S). The lower endpoint U is conservative
for unknown b. The maximum over 9,123 bounds is 1.997351809 rounded.
A second run with U=41 and N=5 strips the odd part of p−1 from the
order by exponentiation and counts squarings to −1. Its 10,465 bounds
peak at 1.994469443 rounded. Both runs share the enumeration logic.

## Application to k = 4

For a ≥ 1024, r ≤ a/4 as before. The largest quotient t_q is at least
a/8, so q ≥ 2^128−1 and at most eight outside rows use q because
9(a/8−1)>a+1. Delete q. If any remaining quotient exponent is at
least five, total abundance is bounded by

    (999/500)(1+1/(2^128−1))^9 (1+2^−1024) < 2.

Otherwise at most 12 outside rows avoiding q have d_p > 1, by the
total capacity of the three retained primes. At most one has d_p=1.
Counting the binary row, four quotient rows and at most 8+12+1
outside rows gives m ≤ 26. The prefix argument gives n ≤ 52^(2^26−1)
and the stated bound. Bounded a implies finiteness by the same argument.

## A restriction for arbitrary k ≥ 4

There is no sequence with a tending to infinity and the sum δ of
reciprocals of all quotient primes except the three smallest tending
to zero. Indeed all omitted primes eventually exceed 41^4+1.
Their own abundance is at most 1/(1−δ). For outside rows involving
any omitted coordinate, sum both possible reciprocals per monomial,
bounded by 1/d. Distinct rows cannot repeat the same (d,t). Summing
the geometric series gives a bound

    (3/2)(5/4)(7/6) · δ/(1−δ)

on this sum since the product of (1−1/q) over omitted primes is at
least 1−δ. Thus all omitted contributions tend to one, as does the
binary contribution. The retained abundance must tend to two. The
calculation above therefore forces all three retained exponents ≤ 4.
But then at most 16 rows remain, counting the three retained primes,
12 positive-degree rows and at most one with d=1. Along a subsequence
fix the count and let each integer prime power be constant or tend
to infinity. The product of the constant factors must equal two,
impossible since they form a proper subset in every solution.
This does not yet exclude a positive lower bound on δ.
