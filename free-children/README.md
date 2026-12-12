See [the lower threshold and the two five-unit replays](high-forest.md) and [the Lean proof of path bounds](path-loss.md).

# Bounding the negative children of all binary roots together

Suppose N is unitary perfect with sole repeated odd component 3^19.
For odd A = v₂(N) at least 2^169, the binary seed roots other than 3
have **at most five children congruent to 2 modulo 3 in total**.
Hence at most five roots are 3 modulo 8. This is a local computer-assisted
result conditional on the earlier supply checks. It is not a Lean proof.

## Inputs and parity

Use the odd-layer result that A is prime. The seed 2^A+1 supplies 3
once and the fixed closure of 3^19 spends five more copies. The simple
binary forest contains 17 and has abundance T/(1+2^(-A)) with
T = 3^14/2^22. In increasing order, with multiplicity v₃(p+1), the
13 remaining suppliers p have respective upper bounds 2^b for

    b = 38,38,38,38,38,38,38,38,50,64,96,128,170.

These are inputs. Every root q has ord_q(2) = 2A and exceeds 2^170.
Hence q is 1 modulo 3. As −2 is a square modulo q, it is 1 or 3
modulo 8. Their product (2^A+1)/3 is 3 modulo 8. An odd number of
roots therefore have residue 3. A root of residue 3 has (q+1)/4
odd and 2 modulo 3. A root of residue 1 has (q+1)/2 odd and 1
modulo 3. Thus **the total number of negative children is odd**,
where negative means 2 modulo 3. No child is repeated since its
incoming valuation in 2N is one.

## The count cannot increase

Take an initial segment in increasing order of simple primes. A free
endpoint is a selected prime that has not yet been supplied by another
selected row. Put c equal to the unused charge out of 13 and define

    M = c + number of free negative endpoints.

A new row can create a negative endpoint only by spending at least one
charge. It may consume existing endpoints, so M never increases.
Until the first seed root, every eventual negative child of any root
is either free already or costs a future charge. Thus a search for
at least m such children may discard M < m. This remains valid with
arbitrary branching and makes no assumption on the number of roots.

Start from the 82,478 prefixes through 4095 at target
L = T/(1+2^(-257)). The search free_children counts a branch as
unresolved if its next-prime upper bound exceeds 2^170 after applying
the supply tests. Before that point all selected rows are below
every root, so no relevant child has been consumed by its root.
For m = 7 the search closes all 4,635 eligible prefixes in 707,041
visits. This proves at most six, hence at most five by parity.
The weaker test m = 9 takes 639 visits on 87 prefixes. An independent
Python extension using only the elementary tail bound verifies m = 9
in 359 visits after excluding states with inadequate M.

The product of all negative children is thus at most 2^508 by summing
the five largest entries in the bit list above. Since q ≥ 6A+1, for
A ≥ 2^508 each residue-3 root has a child of residue 1 modulo 3 as
well as a negative child. This improves the earlier 741-bit threshold.

## A second check for A ≥ 2^272

Truncate the forest through H = 2^272, below every root. There are at
most 13 charged leaves and at most 272 distinct Mersenne leaves in
the prefix. Every free endpoint has a distinct leaf below or equal to
it. Above H, decompose into paths by assigning each parent to one
large child if available. A start either takes a free endpoint or
is a Mersenne prime, as all charge has been spent. A path from p has
reciprocal loss at most 2/(p+1), by induction using parent ≥ 2p−1.
The sum over Mersenne starts is at most 4/H by a geometric series.
Thus the retained abundance is at least

    T (1 − 574/H)/(1+1/H) > L.

Search only this finite prefix. If M = m then losing any current
negative endpoint would reduce M below m. Such endpoints can be
removed from the path-cover inventory and carried unchanged through
each extension. The abundance numerator and denominator stay intact.
The restricted search for m = 7 closes in 121,043 visits. This check
shares the path-cover code with the first search. Forward enumeration
and independent disjoint-tree enumeration agree on every prefix.
The controls recover 120 reachable extensions across four thresholds,
including cases where a spare endpoint can be consumed.

## Replay

Use Python with SymPy, C++17, pkg-config and GMP. In the directory
containing these scripts run

    python3 -B h2_3e19_deep_cover.py build
    python3 -B h2_3e19_free_children.py build --build --counts 9 7
    python3 -B h2_3e19_free_check.py 9
    python3 -B h2_3e19_reserve.py build --build --cross --counts 7
    python3 -B h2_3e19_reserve_controls.py build

The runs use exact integer comparisons and retain probable primes.
These tests do not prove the input supply thresholds, exclude every
two-root configuration or establish finiteness.
