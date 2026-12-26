# Audit of the six-path final search

**Finding.** I find no missing case in the unrestricted final-head
argument of [SmallerModulus](SmallerModulus.md). The relaxed search
below goes further. It uses no restriction on the number of bounded
recipients and does not exclude payments to 17, 257 or 65537.
It establishes these computer-assisted bounds for a=ν₂(n).

* With at most five paths, a≤127.
* With six paths and a≥129, the largest head is at most 2^478.

See [the direct argument](#direct-consequences-of-the-relaxed-replay).
Together with [SixBounded](SixBounded.md), these bounds imply the
six-path finiteness conclusion, bypassing the binary-index, signed
factor and Wieferich arguments. I reviewed the final search and
reran variants. I have not independently verified every upstream
computation in SixBounded or formally proved these results.

## Inputs and coverage in the original search

The final search needs five ordinary paths with heads below 2^52
whose combined abundance tends to two from below. It uses 3 simple,
exactly one other exceptional row 5 or 11, and all other ordinary
rows 1 modulo 3. Those are the conclusions at the start of
[SixMoving](SixMoving.md) using [SixBounded](SixBounded.md) and
the profile tests. It also needs the following restrictions.

* Each base paid by an ordinary head is a top on an ordinary path.
  In the [MovingIndex](MovingIndex.md#counting-bounded-tops) extraction,
  the top above the escaping head has growing base, so receives
  nothing from the ordinary heads. A bounded base at a growing
  ordinary top is Mersenne. This last assertion also follows directly
  from [lifting](FixedPowerArms.md#2-small-bases-on-a-pure-path)
  at a nonhead, because the ordinary heads are bounded.
* At most two bounded top powers receive ordinary head payments.
  This follows in the original argument from
  [SixFermat](SixFermat.md) and [SixPeriodic](SixPeriodic.md).
  The elementary counting argument of MovingIndex alone gives
  at most **three** bounded tops. The distinction matters.
  After extraction all growing fixed-base powers exceed 2^64.
  The unseen list contains every Mersenne prime between 7 and
  2^52, which can be checked by testing 2^j−1 for 3≤j≤52.

The words “unseen” and “bounded” perform different jobs. A bounded
Mersenne power may remain unseen and thus use no slot yet. This
only enlarges the search. An already seen Mersenne recipient while
a head is missing is necessarily bounded in the extracted family.

## Prefix and suffix checks

In [the prefix script](check_smaller_frontier.py), every actual
prefix must pass the following tests.

1. With rows sorted increasingly, oddpart(y+1) equal to an existing
   full power requires a pure extension of that row. It has to be
   a free tip since no other payment can then reach it. Otherwise
   the new row starts a path. A later pure extension cannot revisit
   a prime base or absorb an already committed tip. The head
   valuation checks exclude only overpayments or payments to
   nontips.
2. With h heads missing and k free tips, all possible future rows
   are covered by h+k tails, each of reciprocal mass at most
   2/(y−1) for next row y. This gives exactly the integer cutoff
   in line 54 by [FourPureGap](FourPureGap.md#prefix-rule).
   A missing head permits the cap 2^52−1 on the next value.
   The assertions bound the pooled prime-power calls, and all
   test arguments used for integer factorisation are below 2^64.
3. With all ordinary slots used, iteration over the growing Python
   list of products includes every multiplicity of each allowed
   prime up to the cap. Odd part one is included. Filtering the
   resulting head candidates to 1 modulo 3 loses neither 5 nor 11
   since each must extend 3. The starting 3 could not still be
   missing when the slots are filled.
4. For four heads and unseen forced non-Mersenne q, if q^f lies on
   a path already represented, then the **first** true reverse row
   at or below the prefix maximum is the free tip of that path.
   If no candidate f allows such a hit, q^f is on the last path
   and its reverse list contains the missing head. Intersecting
   lists over such q is therefore necessary. The storage bound
   2^53 exceeds both the prefix maximum and the last head.
   Discarding q^f=3 in the reverse code is harmless since 3 is the
   first row of any genuine prefix. Pure extensions before the
   last head are explored separately in every case.
5. The strict lower bound on the final head is A/(2−A) at prefix
   abundance A. Each emitted lower endpoint exceeds 11, verified
   by the suffix assertions, so the subsequent residue filter is
   valid. The suffix permits more choices than actual completions.
   In [the exact check](check_six_exact.cpp), the positive deficit
   uses arbitrary-precision integers. The sieve covers every
   unrestricted interval. Above its bound the perfect-power test
   includes all odd prime powers because 3^41>2^64 and the prime
   exponents up to 37 suffice. The integer trial powers fit below
   2^(64+37). A failed Fermat test cannot exclude a prime. The
   128-bit stepping variable is checked against a cutoff below
   the 64-bit limit before conversion. The branch for A≥2 is
   legitimate since the omitted binary factor alone exceeds one.

## Removing the last modulus dependency

The relaxed prefix replay checks that every base queried by the
reverse-list test is at most 14,005,207. There is no circular dependence
on an extraction of exponents. At the first possibly wrong query
in a true prefix, q already obeys this bound, so the following
independent finite lemma applies.

Let q be any odd prime up to that bound. Suppose q^(2^j) occurs
on an ordinary path for j≥15. Its first j+1 reverse vertices are

    1 + (q^(2^j)−1)/2^i,       1≤i≤j+1.

Indeed ν₂(q^(2^j)−1)≥j+2 by lifting, and even the last vertex is
larger than 2^53 by q≥3. No vertex can be a head before these steps.

For j≥115 these steps include two complete periods of the powers
of two modulo each of 3,5,11,13,19,29,37,53,59. At each such
prime l the order is l−1. If q^(2^j) is not one modulo l, the
two periods give two distinct vertices divisible by l, impossible.
Hence q raised to the largest power of two dividing l−1 must be
one modulo l. Successive filtering of 910,381 odd primes leaves
910380, 910379, 182123, 60691, 6797, 979, 100, 7 and finally zero.

For 15≤j<115, a prime r≤10,000 dividing one of the displayed
vertices exactly once is impossible since that vertex exceeds r.
Divisibility at two positions also excludes the base. The following
replay checks every q and j in this range. The table shortcut uses
only dependence on q modulo r². Run with Python 3 and SymPy,
assertions enabled.

```python
from sympy import primerange
Q = list(primerange(3, 14005208))
print(len(Q))
R = Q[:]
for l in (3, 5, 11, 13, 19, 29, 37, 53, 59):
    assert len({pow(2, j, l) for j in range(l-1)}) == l-1
    R = [q for q in R if pow(q, (l-1) & -(l-1), l) == 1]
    print(l, len(R))
assert not R
for j in range(15, 115):
    R = Q[:]
    for r in primerange(3, 10001):
        if not R:
            break
        t = r*r
        def ok(q):
            z = pow(q, 1 << j, t)
            hits = 0
            for i in range(1, j+2):
                v = z - 1 + (1 << i)
                if v % r == 0:
                    hits += 1
                    if v % t or hits > 1:
                        return False
            return True
        if len(R) > t:
            good = [ok(q) for q in range(t)]
            R = [q for q in R if good[q % t]]
        else:
            R = [q for q in R if ok(q)]
    assert not R, (j, R[:10])
    if j%10==0 or j==15: print(j, r, flush=True)
```

## Relaxed frontier replay

Remove both restrictions on the payment bases. The literal threshold
100 below is vacuous. While a head is missing, four or fewer heads
have paid an odd product below 2^208. Even 100 distinct integers
greater than one have product at least 101!>2^208. Therefore no
occupied-slot pruning or product generation is used. Before four
heads the pooled sieve suffices by the existing assertions. With
four heads all unseen forced non-Mersenne bases other than 3 are
subject to the reverse test. The Mersenne list already includes
all possibilities between 7 and 14,005,207. For every other queried
prime the preceding lemma justifies the exponent list at a nonhead,
using [ordinary lifting](FixedPowerArms.md#2-small-bases-on-a-pure-path)
to obtain a power of two in the first place.

Save the following driver as `/tmp/SixAuditAll.py` and run the
commands below in this directory. The input file names refer to
the Python and exact-integer C++ code linked above.

```python
from pathlib import Path
src = Path("check_smaller_frontier.py").read_text()
def replace(old, new):
    global src
    assert src.count(old) == 1
    src = src.replace(old, new)
replace(" or any(q in forced for q in (17, 257, 65537))", "")
replace("allowed = set()", "assert q <= 14005207\n                allowed = set()")
src = src.replace('len(more) > 2','len(more) > 100').replace('len(more) < 2','len(more) < 100').replace('len(more) == 2','len(more) == 100')
replace("assert counts[\"fixed\"] + counts[\"free\"] == 9806", "print('total',counts['fixed']+counts['free'])")
replace('assert target <= 112629913', 'if target > 112629913 and target > mx["new"]:\n                        mx["new"] = target\n                        print("big",rows, target,forced,flush=True)')
exec(src)
```

```sh
PYTHONPATH=. python3 -B /tmp/SixAuditAll.py /tmp/SixAuditAll.dat
shasum -a 256 /tmp/SixAuditAll.dat
sed 's/lines==9806/lines==10843/' check_six_exact.cpp >/tmp/audit-three.cc
clang++ -O3 -std=c++20 -I/opt/homebrew/include /tmp/audit-three.cc -o /tmp/audit-three
/tmp/audit-three < /tmp/SixAuditAll.dat
```

The driver emits 10,843 records consisting of 9,415 lists and 1,428
intervals. The file digest is
`b8f6ca7ee8b51faedff7b7392f696bffea0d224ca5d5d370cdab9e701011bc84`.
There are 2,461,275 visits with one head missing. The C++ replay
gives 12,636,710 final heads, 22,178,449 subcritical prefixes and
no hit. Its assertions check that the intervals fit the sieve.
I ran the exact replay on the variant with threshold three and
verified by `cmp` that the unrestricted driver yields the identical
file. This reuses the original prefix and suffix machinery, so it
does not amount to an independent implementation.

## Direct consequences of the relaxed replay

Put G=2/(1+2^(−128)). Take any five canonical paths whose abundance
is at least G. By [FourPureGap](FourPureGap.md), the largest head
x of the five is below 2^52. Indeed its reciprocal sum is at most
2/(x−1), and deleting it creates a relative loss of at least
(2^(−48)−2^(−128))/(1+2^(−48)). Modes zero and one of the
[profile search](check_six_profiles.py) force the simple 3 and
one of 5 or 11 among the five paths. I reran the profile script
and reproduced [its log](six_profiles.log) exactly. Thus all the prefix conditions
hold, except that a queried prime q might have its top outside the
five paths. The failed relaxed search proves this exception must
occur. In particular **some odd prime q≤14,005,207 paid by one of
these five heads has a top outside the five paths**. This statement
does not assume any bound on the number of outside paths.

When these five paths are the entire odd set and a≥128, their
abundance is 2/(1+2^(−a))≥G. There is no outside top, a
contradiction. Four or fewer paths already satisfy the stronger
bound in FourPureGap.

Now take six paths with a≥129 and suppose their largest head
Y exceeds 2^478. The other five have abundance above G, since

    (1+2^(−a)) exp(2/(Y−1)) < 1+2^(−128).

Thus a queried q has full top X=q^f on the remaining path. To bound
its binary input, all primes of 2^a+1 are top bases, so there are
at most six. For any odd q write a=d q^t with q∤d. For j=1,…,t
the successive quotients

    (2^(d q^j)+1)/(2^(d q^(j−1))+1)

each have q-valuation at most one by lifting. Each exceeds q
except possibly q=3,d=j=1. A prime other than q dividing an earlier
factor cannot divide a later quotient, by evaluating the alternating
sum at −1. Thus t≤7, as in [ThreeArms](ThreeArms.md). The local
check below gives ν_q(2^(q−1)−1)≤2, so the binary valuation
is at most nine by lifting 2^(2a)−1 at the order of 2 modulo q.

```python
from sympy import primerange
Q = list(primerange(3, 14005208))
print([q for q in Q if pow(2,q-1,q*q)==1])
assert all(pow(2,q-1,q**3)!=1 for q in Q)
```

This checks all 910,381 odd primes in the range. Only 1093 and 3511
pass the square congruence, and neither passes the cube congruence.

Write X=2^s Y−V with 0≤V<2^s, allowing s=0. The contribution from
Y to X divides 2^s+V by eliminating Y. Each of the other five
heads pays less than 2^52, and nonheads never supply a top. Hence

    2^s(Y−1) < X ≤ q^9 · 2^260 · 2^(s+1).

Since q<2^24 this gives Y<2^478, contradicting Y>2^478.
This completes the direct bounds. Finiteness for the remaining
bounded-head families still uses SixBounded, and bounded a gives
finiteness by [the recursive abundance bound](FixedPowerArms.md#1-fixed-bottoms-and-growing-roots).

## Direct replay without editing the prefix source

The [simplified driver](check_six_relaxed.py) omits the occupied-slot
branches altogether. [The local script](check_six_local_bounds.py)
combines both number-theoretic checks above. The driver generated
the same intermediate file byte for byte. The [local log](six_local_bounds.log)
and [search log](six_relaxed.log) include the extra replay.

    python3 -B check_six_local_bounds.py
    python3 -B check_six_relaxed.py /tmp/six-relaxed-clean.dat
    shasum -a 256 /tmp/six-relaxed-clean.dat
    sed 's/lines==9806/lines==10843/' check_six_exact.cpp >/tmp/audit-three.cc
    clang++ -O3 -std=c++20 -I/opt/homebrew/include /tmp/audit-three.cc -o /tmp/audit-three
    /tmp/audit-three < /tmp/six-relaxed-clean.dat
