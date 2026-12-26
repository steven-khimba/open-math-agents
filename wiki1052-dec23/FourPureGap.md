# The exact classification through four pure paths

Write a=ν₂(n) and X_p=p^ν_p(n) for a unitary perfect n. The identity
∏(X_p+1)=2n implies n is even. For odd n there could only be one
base, and X+1=2X is impossible for X>1. A pure path lists odd full
powers with consecutive entries X′=2^u X−1 for positive integers u.
Allow singletons.

**Classification.** The only unitary perfect numbers with their odd
full powers partitionable into at most four pure paths are

    6, 60, 90, 87360.

**Uniform gap.** Inside any unitary perfect number, take any subset
of odd full powers partitionable into at most four pure paths. Then

    ∏ (1+1/X) < G = 2/(1+2^(−48)).

Thus for a≥49 the odd rows outside any four paths have reciprocal
sum greater than (2^(−48)−2^(−a))/(1+2^(−48)). For five paths
this bounds the largest head uniformly as a grows. The example
146361946186458562560000 has exactly five heads, 3, 7, 19, 79, 109.

These are computer-assisted results using the cutoff method of
[WholeGap](WholeGap.md). Compare [terminal supply](../erdos1052-research/research/erdos1052/erdos1052-primary-chain-terminal-supply.md)
for more general chains.

## Prefix rule

Order the selected rows by increasing value. When the odd part of
y+1 is an earlier selected full power x, connect y above x. The
corresponding base receives its full valuation, so no other supplier
can pay it. These edges form disjoint paths and include all links
of any proposed pure partition. Thus their head count is minimal.
A head is a row not attached above another selected row.

Record the current path tops and all odd payments from heads in a
ledger indexed by recipient prime. An existing row receiving such a
payment must be a top, cannot later be extended, and cannot be paid
more than its exponent. If the recipient has not appeared, record
the payment and check the exponent when it appears. Payments to
recipients outside the selected subset are allowed.

Let f count uncommitted current tops and h the remaining heads
permitted. If y is the next selected value, the remaining rows
consist of at most f+h paths or path suffixes. As X′−1≥2(X−1),
their reciprocal sum is at most 2(f+h)/(y−1). For current abundance
A and final abundance at least G this implies

    1−A/G ≤ 1−∏_{remaining} X/(X+1) ≤ Σ_{remaining} 1/X
         ≤ 2(f+h)/(y−1).

Thus while A<G the next value is at most 1+floor(2(f+h)/(1−A/G)).
When h>0 try all odd prime powers up to this bound above the previous
value. Otherwise enumerate just the allowed pure extensions of the
free tops, including every possible step cost. Reject A≥2, impossible
even on the complete odd set. Every other visited prefix is checked
to have A<G. A counterexample would reach a first prefix with A≥G.
The search asserts that no branch needs an untested cutoff or depth.
For the outside mass use the same reciprocal inequality on the
complement and the exact odd abundance 2/(1+2^(−a)).

## Smaller binary exponents

The uniform gap excludes a≥48 for complete covers. For redundancy
[the small search](check_four_small.py) checks every 1≤a≤63.
Include 2^a+1 in the payment ledger from the start. All ledger bases
are necessarily tops for a complete cover, so more than four rejects.
Use the same cutoff with the exact target 2/(1+2^(−a)). Check equality
before cutting, and enforce the total binary cost a+1.

Once all four heads have appeared the ledger gives the four exact
final powers, since every nonhead payment goes to a nontop. Reverse
each final power above the current cutoff by taking the odd part of
its successor until a visible top is reached. Every new row must
be a full prime power on a fresh base. Check the completed product
exactly. When just one head remains, the next row is either a direct
extension or a possible last head. For a known ledger base whose
payment is short, that last head must pay the difference. For an
unseen ledger base q paid to degree d with q^d at most the last visible
value, a further payment is also compulsory. Hence the last head plus
one must be divisible by twice the product of those bases. This
restriction is not imposed on extensions.

The equality cases can also be checked directly. The respective
odd lists are (3), (3,5), (5,9), and (3,5) together with (7,13).

## Reproduction

Run in this directory with Python 3 and SymPy, assertions enabled.

    python3 check_four_relaxed.py 4 50 25000000
    python3 check_four_small.py

The [gap search](check_four_relaxed.py) uses a sieve for the head
range and exact integer arithmetic throughout. Above the sieve range
it checks inputs below 2^64 before using SymPy factorisation.
The [gap log](four_gap.log) and [small log](four_small.log) give the
prefix counts and cutoffs. The small search shares only the
prime-power sieve and factorisation helpers with the gap search.
