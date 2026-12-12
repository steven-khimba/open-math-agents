# A compulsory small child and a collision test for odd binary exponents

Suppose N is unitary perfect with sole repeated odd component 3^19,
and A = v₂(N) is odd and at least 2^169. This application uses the
earlier local computer-assisted odd-layer and supply results below.
The Lean file checks the arithmetic implications with explicit inputs.

## Why some roots need a small child

The odd-layer argument gives prime A. The seed 2^A+1 contains one
copy of 3. Its other prime factors, called roots, are distinct and
have order of 2 equal to 2A, since order 2 would force the factor 3.
They exceed B = 2^170. A simple prime has only one supplier in the
product of successors, which equals 2N.

The fixed closure of 3^19 has spent five copies of 3. Of the 13 left
after the binary seed, all 13 come from simple primes at most B by
the completed cap-12 search. A simple prime outside the fixed closure
congruent to 2 modulo 3 will be called negative. All negative primes
are therefore at most B. Every root is 1 modulo 3. The quotient
(2^A+1)/3 is A modulo 3 by expanding (−1+3)^A, so A is 1 modulo 3.

For each root q, −2 is a square modulo q since (−2)^A is 1 and A
is odd. Thus q is 1 or 3 modulo 8. The product of the roots is 3
modulo 8, forcing an odd number of roots of residue 3. For each such
q, (q+1)/4 is odd and 2 modulo 3, hence has a negative prime factor r.
This r is outside the fixed closure because its unique incoming supply
comes from q. Distinct roots require distinct such r. Terminal 17
already pays twice, so at most 12 distinct negative primes are possible.
The number of roots of residue 3 is therefore odd and at most 11.

## The two-root exclusion

Suppose 3pq = 2^A+1, with q the root of residue 3 modulo 8. For every
negative child r of q we have q = −1 modulo r. If 2^(A−1) = 1
modulo r, the seed identity gives −3p = 3 modulo r. Thus r divides
both p+1 and q+1, impossible. In particular **r−1 cannot divide A−1**,
by Fermat's little theorem. The sharper check uses the order of 2.

This rules out two roots whenever A is 1 modulo B!, or more economically
modulo the least common multiple of the orders at all possible negative
children up to B. The uniform progression is extremely sparse. The local
test applies directly to a proposed child without building that modulus.
Together with the earlier one-root contraction this forces at least
three roots on the indicated progression. It does not bound A.

## A second child for every root of residue 3 at very large A

List the 13 suppliers in increasing order with multiplicity equal to
the copies of 3 they pay. Their upper bounds in bits are
38 (eight times), 50, 64, 96, 128 and 170. Delete the two entries for
17 from the first eight, which is valid because 17 is the smallest
possible negative prime outside the closure (5 and 11 are occupied).
For the product R of all negative children of any one root we get

    R ≤ 17 · (2^38)^6 · 2^50 · 2^64 · 2^96 · 2^128 · 2^170 < 2^741.

Indeed we need 17 at most once, and may overcount the others.
Now q ≥ 6A+1 by the order and q = 1 modulo 3. When A ≥ 2^741,
writing q+1 = 4 R D forces D > 1, so at least one child is 1 modulo 3.
This is in addition to the compulsory negative child. It applies for
any number of roots.

## Scope and replay

H2TwoRoot.lean proves the root residue lemma, existence of a negative
child in the residue-3 case, the two-root obstruction, the factorial
progression exclusion, the root lower bound and the numerical branching
inequality. The transfer to N, counting and earlier computational inputs
are separate from the Lean proof. From Formal Conjectures at
9097e2f90e66d2f6244209cb1c07f7120d17ec53, Lean 4.33.1, run

    lake env lean -DautoImplicit=false /absolute/path/to/H2TwoRoot.lean
