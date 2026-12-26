# An odd exponent forces either a specific small prime or distributed supply

Use the [whole-power notation and gap](WholeGap.md). Assume n is unitary perfect and a = v₂(n) is odd and at least 9. A split prime has at least two distinct suppliers, including 2 when applicable.

**If exactly one odd prime is split, only these possibilities remain.**

* The split prime is 3, with v₃(n) ≥ 4. Some odd power X_p has v₃(X_p+1) = 1.
* The split prime is 5, with v₅(n) even. The primes 3, 7, 13, 19 and 31 all occur to exponent exactly one in n, and 3 does not divide a.

In particular when 3 divides a, only the first branch survives. The result is necessary only. Neither branch is known here to be impossible.

**Stronger statement.** For any split q, write T for the sum over all other split r of Z_r/(1+Z_r), using the distinct odd supplier valuations in [the earlier bound](WholeGap.md). If T ≤ 1/3000 the same alternatives apply to q even with arbitrarily many other split primes. In the 5 branch, 19+1 supplies exactly one copy of 5.

## Deleting the other split payments

The odd abundance B = 2−2/(2^a+1) is at least 2−2/513. If q ≥ 109 the total weight S is at most 1/109 + 1/3000. Deleting all split payments as in the earlier argument gives a reciprocal cost D with

    (1/8−2/513)/2 < D ≤ 6S/(1−S),

which contradicts the exact comparison in the script. Here the 1/8 gap applies because 3 divides 2^a+1.

For smaller q mark odd rows supplying any split r other than q, deleting them and their ancestors along whole edges. The cost bound now has one extra factor at most 1+Z_q ≤ 3/2 for the optional q part of a marked successor. The same chain and tuple argument gives

    1−A/B ≤ D ≤ 9T/(1−T) < (1/100−2/513)/2,

where A is the remaining abundance. Hence A > 199/100.

## Exhaustive test of the remaining collection

Each remaining X+1 has the form 2^t q^h times a subset product of smaller full powers, t ≥ 1 and h ≥ 0. No full power can be consumed twice. No power of 3 can be used in the subset since 2 already supplies 3. No power of q can be used there either. The q part is handled entirely by h. All rows have distinct prime bases and q itself cannot occur as a row since it is split.

The [enumerator](check_shared.py) proves abundance below 199/100 in each of these relaxed cases.

* Every prime q from 7 to 107 inclusive.
* Either q = 3 or q = 5 with h = 1 forbidden.
* q = 3 with exponent e = 2 or 3. Only 3^e is allowed at that base and the sum of h is at most e−1 since 2 supplies at least one copy.
* q = 5 with any one of the values 3, 7, 13, 19 or 31 absent.

The tests permit omission of the q row, since deletion might have removed it. When q = 5 the forced 3 row implies 9 does not divide 2^a+1, so 3 does not divide a by the order of 2 modulo 9. Also 5^e+1 cannot be divisible by 3 since 2 has already supplied the only copy. Thus e is even.

### Why the search stops

Process increasing prefixes as in the whole-power proof. Let R be the unused powers eligible for the subset product. If all unseen rows exceed H, chains starting at a row using a visible child cost at most 2|R|/H in reciprocal sum. Every other chain minimum has the form x = 2^t d−1 with d = q^h, since we link each row with a whole child to one such child, preferring an unseen one. Each minimum costs at most 2/(x−1) ≤ 4/(2^t d) for x > H ≥ 8.

For fixed allowed h let t₀ be the first positive t with 2^t d > H+1. The sum for this h is at most 8/(2^t₀ d). Once t₀ = 1 and all subsequent h are allowed, sum the geometric tail as 4q/(d(q−1)). This gives the function cost(H) in the script. Double H from 8 until

    cost(H) + 2|R|/H < 1 − (prefix abundance)/(199/100).

At that point any completion reaching the target must have its next power at most H. Every visited prefix is checked against the target. No assumption on the final number of rows is used.

### Reproduction

Run `python3 check_shared.py` for [34 cases and 17,910 prefixes](shared.log). The maximum cutoff is 4096. Run `python3 replay_shared.py` with SymPy for the [cross-check](replay_shared.log). This [second implementation](replay_shared.py) scans odd integers, factors both y and y+1 and checks the required children directly. It agrees on the counts and maximum cutoffs for each case. Both use the same mathematical tail argument. This is a computer-assisted paper proof without a full Lean formalisation.
