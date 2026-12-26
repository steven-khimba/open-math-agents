# Many shared primes must receive most of their exponent from above

**Later update.** [SquareLedger](SquareLedger.md) excludes the range m≤1.10 L for sufficiently large n under the same abc input. The following records the earlier matching argument.

This is a refinement of [PrimeLedger](PrimeLedger.md) for problem
1052. Assume the same rational abc bound with η=10⁻⁷. Write
m=ω(n), L=log₂ log₂ n and order all full prime powers X_i=q_i^e_i
of a unitary perfect n by size. Put T_i=X_i+1 and H_i=log₂ X_i.
For odd q_j write

    x_j = (∑_{i<j} ν_{q_j}(T_i)) / e_j.

Thus x_j is the fraction supplied by all smaller powers combined.
The fraction supplied by larger powers is exactly 1−x_j,
including the binary power where applicable.

## Consequence for the sparse case

For sufficiently large n with m≤1.10 L, there is a matching of
odd suppliers to distinct odd recipients with all the following
properties.

* Each i→j goes from a smaller full power to a larger one, and
  i is the **first** supplier of q_j in the ordering.
* The base satisfies log₂ q_j≥10⁻¹⁰ H_i.
* More than m/4 pairs satisfy the stronger log₂ q_j≥H_i/1000.
* More than 0.13m pairs have 0<x_j<1/4, so e_j≥5.
* In the **same matching**, more than 0.05m pairs have
  0<x_j<1/5, so e_j≥6.

This also applies under m≤1.10 log₂ a, where a=ν₂(n). The
later suppliers need not be distinct across recipients. The
same rule below selects all three families. The two conditions
on x_j are nested. The stronger base-size condition may select
different members of the matching.

## Allowing small new factors

Use the reduced suffix notation of PrimeLedger. Let S_i be
the sum of log₂ q over primes q in U_i that do not divide I_i.
As proved in UpwardMatching each such odd q occurs for its
first payment. Every base counted in an S_i belongs to a later
row j, and occurs in no other S. It divides I_j, so J_j>1.

Put λ=10⁻⁷. Change the column condition v≥1 in PrimeLedger to
S_i>λ b_i (marked), and v=0 to S_i≤λ b_i (unmarked).
The condition on J is unchanged. The new weight is

    w_i = 1_{marked}−1_{J_i>1}.

All inequalities of that certificate still hold with one
relaxation. When unmarked, r'=log rad I'≤r+S, giving

    u' ≥ max(0,(u+1−p−λ)/(2−p)).

This bound is used in all three runs of [the program](check_prime_ledger.py).
Here are the changes to the local estimates. In (6) the J>1
estimate does not change. At an unmarked step allow S extra
bits in the D T equation. For Z similarly allow S extra in
the bound for log rad(X T), since each prime of U either
divides gcd(I,U) or is counted in S. For FA and FF we now
have g'≥b−f−S and pay at most S' extra in the second row in
FF. For AF allow S' extra in the estimate for R. AA is
unchanged. Since b'≤2b, these additions total at most 3λb.
Together with the original errors, at most
4ηb+2Z+5 before these additions, they still fit in τ b=10⁻⁵ b.
Here Z in the error formula is the abc constant.

## Two further finite inequalities

Write d_i^*=−log₂(1−p_i/2), and P_i for the upper endpoint
of the capped p_i bin in PrimeLedger. For t=4 or 5 let

    z_i(t) = 1_{J_i>1 and t P_i<1}.

The two further [integer certificates](prime_ledger.log) give

    ∑ (d_i^* + π w_i + β z_i(t) − ρ) ≥ −O(1),

    t       ρ         π         β
    4      0.105     0.145     0.100
    5      0.096     0.132     0.098.

The potential method applies up to i=m−2. Adding the final two
rows costs at most a bounded term since each d_i^* is nonnegative
and all label charges are bounded. This gives the stated all-row sums.
Every indicated z_i(t)=1 at an odd row implies 0<x_i<1/t.
Indeed J_i is precisely the product supplied from below for
that odd prime. If x_i≥1/t then log K_i≥H_i/t and

    b_i−f_i = log T_i−log K_i ≤ (1−1/t)H_i+1 ≤ (1−1/t)b_i,

since H_i≤b_i−C+c. This contradicts p_i≤P_i<1/t.

For m≥2, log b_m≥L−log m and b₁=C. Telescoping as before yields

    L ≤ (1−ρ)m + π∑ w_i + β∑ z_i(t) + O(log(2m)).                  (1)

## Distinct supplier and recipient accounting

Put R=#{j : J_j>1} and let M be the number of marked rows.
From each marked row choose the largest new prime contributing
to S_i. This gives M distinct recipients among the R rows, and
∑ w_i=M−R. At most R−M of the rows with z_j(t)=1 can be missed.
Since π≥β, the last two explicit terms of (1) sum to at most
β times the number of selected recipients with z_j(t)=1.

If the chosen prime has log less than 10⁻¹⁰ b_i, the marked row
has more than 1000 distinct new primes. There are at most m/1000
such rows since the new primes of different rows are disjoint.
Discard those rows and at most two pairs involving 2. Denote the
remaining count with 0<x_j<1/t by N_t. Then

    N_t ≥ (L−(1−ρ)m)/β − m/1000 − O(log(2m)).                      (2)

The selection and deletion rules do not depend on t. For the
stronger base-size condition use (5) of [UpwardMatching](UpwardMatching.md)
with η=10⁻⁷ and δ=1/1000. A row having a new prime of log at
least b_i/1000 is marked here too. Our choice of the largest
new prime keeps this property and survives the size deletion.
Discarding at most two binary incidences leaves more than m/4
pairs because

    20/11 − log₂(3+10⁻⁷) − 0.002 > (log₂(15/8))/4.

At L/m≥10/11,
the two linear coefficients on the right of (2) exceed 0.139
and 0.0509 respectively. This proves both asserted bounds.
The argument leaves open how many of the later payments can
come from one much larger row.

Only the finite inequalities are certified by the program.
The use of abc and the transfer to a matching are written
arguments. No result here implies finiteness.

[Four local Lean checks](LateSupply.lean) cover the transfer from
counts to the matching, the two exponent tests and the numerical
margins ([axioms](LateSupply.log)). The [finite controls](check_late_supply.py)
check the log bounds by rational series, test 20,000 price and
selection examples and inspect all five standard numbers
([results](late_supply.log)). They contain only one odd first
payment to a larger full power. Those small examples do not test
the asymptotic conclusion.

The [separate C++ check](PrimeLedger.md#independent-implementation)
also certifies both weighted inequalities.
