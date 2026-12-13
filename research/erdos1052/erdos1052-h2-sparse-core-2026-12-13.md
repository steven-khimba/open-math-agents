# Bounding the binary exponent with arbitrary simple Mersenne factors

For an even unitary perfect n let a=v₂(n), and count by k the odd
full powers other than simple Mersenne primes (including 3 among
the free primes when simple). Repeated powers of Mersenne bases
count towards k. There is no bound assumed on the number, sizes
or indices of the free primes.

The exact search in experiments/h2_sparse_core.py rules out the
following cases. Each row gives the command arguments k A for
python3 experiments/h2_sparse_core.py and excludes a≥A with at
most k counted powers.

| k | A | visited prefixes |
|---|---|---|
| 2 | 16 | 4 |
| 3 | 24 | 18 |
| 4 | 48 | 105 |
| 5 | 92 | 2898 |
| 6 | 256 | 8224592 |

The six-row run used the weaker bound h unchanged in the last
two-power test, with prefix counts 8219686, 4642, 219, 40, 5
at remaining allowances 2 through 6. The current replay can only
prune earlier within that test, which does not call visit.

## Certificate logic

Work in increasing order of full odd powers. A prefix has half
abundance U/V and shortfall d/V=(V−U)/V>0. Its counted powers
multiply to C. In the search k denotes the *remaining* allowance.
By unitary perfection 2^a+1 divides the odd part. A free prime
other than 3 is 7 modulo 8, so 2 has odd order there. Consequently

    2^a+1 ≤ 3C ∏ remaining counted powers.

For 3C<2^A at least one counted power remains. The largest Y is
at least 2^h with h=floor((A−bitlength(3C))/k). The replay checks
h>0 and d/V>8·2^(−h) at each visited prefix. Since

    U/V = (1−1/(2^a+1)) ∏ remaining (1−1/(x+1)),

the binary term and Y together account for at most 2·2^(−h)
of the shortfall by the union bound. There must be a next power
x. The other counted terms cost at most (k−1)/(x+1), and the free
terms at most 2/(x+1) by summing the geometric series starting at
the first index i with 2^i≥x+1. Therefore

    U/d < x ≤ 4(k+1)V/(3d).

The lower bound follows from strict shortfall after adding x.
The upper bound is checked below 2^h, so x cannot be Y. The
search enumerates all prime powers in this interval for k≥3,
with increasing values and distinct bases. For k=2 it branches
on free x in the same interval and uses a separate interval test
if x is counted. Free indices must be prime. Primality tests of
Mersenne values are used only below 2^64, with larger candidates
retained unconditionally when the index is prime.

## Last two counted powers

In the counted branch the only other counted power is Y, and
Y≥2^A/(3C hi) where hi is the upper endpoint for x. Thus h may be
increased to A−bitlength(3C hi) if larger. Include or skip possible
free rows after x, starting at bitlength(low) for the lower endpoint
low. Allow even those below the unknown x, enlarging the search.
With U/V now including the selected free terms but excluding x,
and next index i, we need

    0 < (V−U−U/x)/V ≤ 2^(1−i)+2^(1−h) ≤ 4·2^(−min(i,h)).

The left expression increases with x. Test only the smallest
integer in range making it positive. Its lower bound remains
valid after further inclusions because U/V increases. No integer
survives beyond i=h in a successful replay. This avoids scanning
large prime intervals or assuming a largest Mersenne prime.

Run with Python assertions enabled. Failure of an assertion means
the chosen parameters are uncertified. This finite computation
does not establish bounds uniform in k.
