# The case v₃(n)=6 forces all the suppliers of 3

Let n be unitary perfect, X_p=p^v_p(n), a=v₂(n), e=v₃(n) and f=v₅(n).
Say q splits if it divides at least two rows X_p+1, counting the binary
row. Assume e=6. Let S be the sum of 1/q over split primes q>5.

**If S≤1/100000**, the following primes occur exactly once in n.

    7, 11, 13, 17, 19, 23, 29, 31, 37, 43, 61, 67, 73, 79, 103, 127, 157

Exactly one of 47 and 59 occurs to exponent one. The entire supply of
3 comes from 11, 17, 23, 29 and that last prime, with multiplicities
1, 2, 1, 1, 1 respectively. Thus a and f are even, a≥42, f≥6,
a is neither 6 modulo 12 nor 4 modulo 8, and f is divisible by 4
but neither 8 modulo 16 nor 36 modulo 72.

**If only 3 and 5 may split**, write a=2m. Then m is odd, 3∤m and

    7|m  ⇔  v₅(m) is odd.
    5|m  ⇒  v₄₁(m) is odd.
    7|m  ⇒  v₁₁₃(m) is odd.

These are restrictions on a fixed value of e. The argument does not
cover every e≡6 mod 12, and does not settle even this fixed case.

## Deleting additional split payments

The product of odd abundance factors is B=2/(1+2^(−a)). No prime
below 100000 other than 3 or 5 may split. Since 730=2·5·73, the
forced rows are 729, 73, 37, 19. They pay two copies of 5 between
them, so f≥2. They and the row at 5 pay at least six copies of 2,
so a≥5.

Mark odd rows paying split primes above 5. Delete these and their
ancestors along edges to unsplit primes above 5. As in
[WholeGap](WholeGap.md), the reciprocal sum D of deletions is bounded by

    D ≤ 3·2·(3/2)·(5/4)·S/(1−S) = (45/4)·S/(1−S).

Indeed a mark X and its chain of ancestors cost at most 2/(X−1)
≤3/(X+1). Sum over the factorisations of X+1. The positive binary
exponents give reciprocal sum 1. Subsets of whole unsplit powers
give a product at most B<2. Arbitrary powers of 3 and 5 give 3/2
and 5/4. The nonempty products of additional split prime powers
give at most ∏(1−1/q)^(−1)−1≤S/(1−S). The retained abundance
is at least B(1−D) by expanding the loss in its reciprocal factors.

Set aside the four forced rows and 5^f, granting their full abundance
even if deleted. No further retained row can pay 73, 37 or 19.
Every remaining row therefore pays a positive power of two, powers
of 3 and 5, and a subset of whole remaining powers. Each such whole
power is used at most once. There are at most six copies of 3 and
at most f−2 copies of 5 available. We sometimes ignore the latter
bound, permitting all nonnegative valuations of 5.

## Maximising with two valuation constraints

Link each row with whole children to the smallest such child. This
partitions the remaining rows into disjoint chains. Each minimum x
has x+1=2^t 3^i 5^j with t≥1. Any next row y up the chain has
y+1 divisible by 2x, and all other whole powers in y+1 exceed x.
In particular y−1≥2(x−1). The abundance from x upwards is at most
1+2/(x−1), by telescoping the inequality

    (1+1/x)(1+2/(y−1)) ≤ 1+2/(x−1).

The [exact rational checker](check_six_budget.py) uses H=200000.
For each admissible power x≤H and remaining budgets, score multiplies
1+1/x by the largest continuation bound. A continuation beginning
above H costs at most 1+2/H. Otherwise try y in increasing order,
deducting the valuations in y+1. The telescoping bound permits
stopping once no larger y can improve the maximum. Candidate powers
are tested by [integer trial division and exact roots](check_whole.py).
Powers of a base already known to be simple are forbidden except
for that base itself.

Process each possible minimum through H once. For each budget pair
either omit it or allocate part of the budgets to the chain, deduct
the minimum's costs and use score for the rest. The previous table
bounds all other chains with the complementary allocation. Ignoring
conflicts between hypothetical chains can only increase the bound.

For fixed i,j let k be the first successor 2^t 3^i 5^j above H+1.
For each such successor w the sum of reciprocals in that chain is
at most 2/(w−2)≤4/w. Doubling w gives total at most 8/k.
Once t=1, summing over this and all larger j gives 10/k.
Add the bounds over i to obtain T. The omitted chains have abundance
at most 1/(1−T) by the same reciprocal loss inequality as before.
All comparisons use fractions. The [log](six_budget.log) rounds upper
bounds up and lower bounds down in millionths.

## Order of the deductions

1. Even granting f=2 in the abundance factor and unlimited payments
   to 5, omission of 7 fails. Its three binary copies give a≥8.
   With the exact 5 budgets, f=2 and f=3 now fail.
2. With f≥4, omission of 11 and then 13 fails, giving a≥10 and
   then a≥11. Exclude f=4 using the exact budget. With f≥5,
   omission of 31 fails, giving a≥16.
3. With these four simple bases, at most five copies of 3 give
   abundance below 1.979, whereas the retained product exceeds 1.9997.
   Thus the remaining rows spend all six. Neither 2 nor 5 pays 3,
   so a and f are even. In particular f≥6.
4. The omission tests now force 17, 23, 29, 43, 61 and 79. With those
   bases simple they force 67, 103, 127 and 157. Omitting both 47
   and 59 fails. The 3 budget proves uniqueness and the binary
   valuations give a≥42. Since 103 pays 13, 67 pays 17 and 729
   pays 73, the rows at 2 and 5 must avoid these targets.
   The final modular checks give the stated congruences.

## The binary row when S=0

An odd prime dividing 2^a+1 is 1 modulo 4 since a is even. For
q>5 its valuation there equals its full exponent. An odd valuation
at q≡2 mod 3 would therefore give a supplier of 3. Of the five known
suppliers only 17 and 29 are 1 modulo 4, and 17 is already supplied
by 67. Since 2^a+1≡2 mod 3, at least one of 5 and 29 must occur
to odd valuation. Their orders at base 2 are 4 and 28, so either
forces m odd. The exclusion of a≡6 mod 12 gives 3∤m.

The 5 valuation is 1+v₅(m) by lifting, while 29 occurs exactly once
if 7|m and otherwise is absent. Their sum must be odd. Finally
2^10+1=25·41 and 2^14+1=5·29·113. Neither 41 nor 113 can supply 3,
so when present each has even exponent. Lifting gives the two
remaining assertions.
