# The baseline of the branch at `b` cannot be 8191 (2026-12-09)

Continuation of `erdos1052-width9-three-singleton-arithmetic.md`, which leaves
the candidate least Mersenne bases `127, 8191, 131071, 524287, 2147483647`
and excludes `127` and `y = 8191`.  **This note excludes `x = 8191`**, that
is, `8191` cannot be the baseline recipient of the branching base `b`.

Everything below is replayed by
`experiments/w9_three_singleton_baseline.py` (all assertions pass).

## The exact baseline-recipient residue classes

If `t = 2^T - 1` is the baseline recipient of `b`, then `b = -1 (mod t)` and
the Mersenne singleton `z` supplying `b` has odd output exponent, so

    H_{f_z}(z) = b^w == -1 (mod t),    i.e.    z^{f_z} == -z - 2 (mod t),

with `f_z` prime and `f_z == 7 (mod 8)`.  Since `z == 2^Z - 1 (mod t)` and
`ord_t(2) = T`, this depends only on `Z mod T`.  Solving it exactly by
baby-step giant-step (sympy's `discrete_log` returns wrong answers when given
an explicit `order`; verified against the note's own `T = 7` replay) gives:

| `t` | `T` | `Z mod T` | `z mod t` | `ord_t(z)` | `f_z` class | primes? | `(z/t)` |
|---|---|---|---|---|---|---|---|
| 7 | 3 | — | — | — | none | — | — |
| 31 | 5 | 2 | 3 | 30 | `95 (mod 120)` | no (`gcd = 5`) | — |
| 127 | 7 | 3 | 7 | 126 | `143 (mod 504)` | yes | `-1` |
| 127 | 7 | 5 | 31 | 63 | `159 (mod 504)` | no (`gcd = 3`) | `+1` |
| 8191 | 13 | 6 | 63 | 8190 | `30239 (mod 32760)` | yes | `-1` |
| 8191 | 13 | 8 | 255 | 4095 | `22639 (mod 32760)` | yes | `+1` |
| 131071 | 17 | 2 | 3 | 131070 | `384383 (mod 524280)` | yes | `-1` |
| 131071 | 17 | 5 | 31 | 65535 | `20135 (mod 524280)` | no (`gcd = 5`) | `+1` |
| 131071 | 17 | 6 | 63 | 65535 | `224775 (mod 524280)` | no (`gcd = 15`) | `+1` |
| 131071 | 17 | 8 | 255 | 131070 | `462599 (mod 524280)` | yes | `-1` |
| 131071 | 17 | 14 | 16383 | 131070 | `103183 (mod 524280)` | yes | `-1` |
| 524287 | 19 | 3 | 7 | 524286 | `1180423 (mod 2097144)` | yes | `-1` |
| 524287 | 19 | 4 | 15 | 262143 | `444439 (mod 2097144)` | yes | `+1` |
| 524287 | 19 | 9 | 511 | 74898 | `47303 (mod 299592)` | yes | `-1` |
| 524287 | 19 | 11 | 2047 | 262143 | `429607 (mod 2097144)` | yes | `+1` |
| 524287 | 19 | 14 | 16383 | 524286 | `2075359 (mod 2097144)` | yes | `-1` |
| 524287 | 19 | 17 | 131071 | 262143 | `164479 (mod 2097144)` | no (`gcd = 7`) | `+1` |
| 2147483647 | 31 | 3 | 7 | 2147483646 | `8173740783 (mod 8589934584)` | no (`gcd = 3`) | `-1` |
| 2147483647 | 31 | 5 | 31 | 2147483646 | `6073279775 (mod 8589934584)` | yes | `-1` |
| 2147483647 | 31 | 11 | 2047 | 2147483646 | `653773535 (mod 8589934584)` | yes | `-1` |
| 2147483647 | 31 | 12 | 4095 | 1073741823 | `3198570455 (mod 8589934584)` | yes | `+1` |
| 2147483647 | 31 | 15 | 32767 | 34087042 | `96763215 (mod 136348168)` | yes | `-1` |
| 2147483647 | 31 | 17 | 131071 | 1073741823 | `4701646735 (mod 8589934584)` | yes | `+1` |
| 2147483647 | 31 | 18 | 262143 | 2147483646 | `3178031719 (mod 8589934584)` | yes | `-1` |
| 2147483647 | 31 | 23 | 8388607 | 2147483646 | `1223683271 (mod 8589934584)` | yes | `-1` |
| 2147483647 | 31 | 27 | 134217727 | 2147483646 | `8313104311 (mod 8589934584)` | yes | `-1` |

Two consequences worth recording on their own:

* the note's `t = 7` and `t = 31` exclusions are reproduced *with a reason*:
  `t = 7` has no class at all, and the only class for `t = 31` forces
  `5 | f_z`, so it contains no prime exponent;
* the note's replay for `t = 127` sees only `(Z, f) = (3, 143)` because the
  second class `(5, 159)` forces `3 | f_z` and therefore contains no prime.

## The exclusion of `x = 8191`

Suppose `x = 8191 = 2^13 - 1` is the baseline recipient of `b`, so
`b + 1 = 2^beta x^k`, `H_{f_x}(x) = a^u` and `H_{f_z}(z) = b^w`.

**Step 1 (`u = 1`).**  `H_f(x) = ((-x)^f - 1)/((-x) - 1)` for odd `f`, so
`a^u = H_{f_x}(8191)` is a Nagell–Ljunggren equation with base `-8191`.
Bennett–Levin's Proposition 1 (arXiv:1312.4037, checked against the paper)
says that any solution outside the four known ones has `|x| >= 10^4`.  Since
`8191 < 10^4` and `-8191` is not one of `3, 7, 18, -19`, a solution with
`u >= 2` is impossible.  Hence `u = 1`, so

    a = H_{f_x}(8191) == 1 (mod 8191),    a + 1 == 2 (mod 8191).

**Step 2 (the subgroup of order 13).**  `ord_8191(2) = 13`, so `2^(1-alpha)`
lies in the unique subgroup of order 13.  The baseline recipient `c` of `a`
is `b` or `z`, and `a + 1 = 2^alpha c^k` with `alpha = v_2(a+1)` odd, so

    c^k == 2^(1-alpha) (mod 8191)   lies in that subgroup of order 13.

**Step 3 (case `c = b`).**  `b == -1 (mod 8191)` has order 2 and `-1` is not
in the subgroup of order 13, so `k` is even.  Then

    (a + 1)/2 = 2^(alpha-1) b^k

is a perfect square.  But modulo 17, for every prime `f == 7 (mod 8)`:

    f == 7  (mod 16):  H_f(8191) == 5,   (H_f(8191)+1)/2 == 3,
    f == 15 (mod 16):  H_f(8191) == 11,  (H_f(8191)+1)/2 == 6,

and both `3` and `6` are nonresidues modulo 17.  So `(a+1)/2` cannot be a
square.  Contradiction.  (The killer moduli for `t = 8191` are `17, 37, 101`;
for `t = 127` the same search returns `5`, reproducing the note's argument.)

**Step 4 (case `c = z`).**  Write `a + 1 = 2^alpha z^j`, so `j` is the
exponent of `z` in the baseline part of `a`'s emission.  By the table there
are exactly two possibilities, and the order argument of Step 2 gives:

* `Z == 6 (mod 13)`: `z == 63 (mod 8191)`, `ord = 8190 = 13 * 630`, so
  `630 | j`;
* `Z == 8 (mod 13)`: `z == 255 (mod 8191)`, `ord = 4095 = 13 * 315`, so
  `315 | j`.

In particular `j >= 315 >= 2`.  It remains to show `f_z = j`; the row at `z`
is *not* automatically fully supplied, since exterior deficits are allowed.

**Step 4a (which Mersenne base is least).**  The least base is a Mersenne
base.  It is not `z`: the only Mersenne primes below `8191` are
`3, 7, 31, 127`, none of which is `63` or `255` modulo `8191`.  It is not
`y`: the note's own section *"When `y` is least, the branch at `a` cannot
have baseline `z`"* excludes exactly this configuration.  Hence **`x = 8191`
is the least base**, so `y, z >= 131071 > 4x`, `a >= 8z - 1` and
`b >= 8x - 1 = 65527`.

**Step 4b (`b` is fully supplied).**  With `x + 1 = 2^X`, `y + 1 = 2^Y`,
`z + 1 = 2^Z`, `a + 1 = 2^alpha z^j`, `b + 1 = 2^beta x^k`,

    N/(ab) = (x+1)(1+1/y)(1+1/z)(1+1/a)(1+1/b) / (x^(k-1) z^(j-1))
           < 8193 / 131071^314  <  1.

If `b` had a positive exterior deficit then `D_S >= ab` (because `a` always
has one), so `N > D_S >= ab`, contradicting `N/(ab) < 1`.  Hence `b` is
fully supplied.

**Step 4c (`z` is fully supplied).**  The exact identity for the exterior
input product is

    D_S = x^(f_x-k) y^(f_y-l) z^(f_z-j) a^(e-u-v) b^(g-w-i),

so with `b` fully supplied and `a` carrying a positive deficit,
`D_S >= a z^(f_z-j)`.  Since `A_S = N/D_S > 1` and `N/(ab) < 1`,

    a z^(f_z-j) <= D_S < N < ab,

so `z^(f_z-j) < b`.  But `b >= 8x - 1 = 65527 < 131071 <= z`, so
`f_z - j = 0`, i.e. **`f_z = j`**.

**Step 4d (contradiction).**  Now `630 | f_z` or `315 | f_z`, while

* `f_z == 30239 (mod 32760)` gives `f_z == 629 (mod 630)`, and
* `f_z == 22639 (mod 32760)` gives `f_z == 274 (mod 315)`.

Both are contradictions.

Hence **`x = 8191` cannot be the baseline recipient of `b`.**

## Scope

* The exclusion is of the *role* `x = 8191` (baseline recipient of `b`).  The
  note already excludes `y = 8191` by a different argument.  The role
  `z = 8191` is not treated here.
* The structural inputs from the note used without re-derivation are: the
  all-high three-singleton graph (five fixed repeated rows, `x, y, z`
  Mersenne, `a, b` non-Mersenne branching bases, `H_{f_x}(x) = a^u`,
  `H_{f_y}(y) = a^v`, `H_{f_z}(z) = b^w`, `b + 1 = 2^beta x^k`), that all five
  costs are odd and at least three, that all five exponents are `7 (mod 8)`,
  that `a` has a positive exterior deficit, that the least base is a Mersenne
  base, and the note's exclusion of the configuration "`y` least and `a`'s
  baseline is `z`".
* Step 1 uses Bennett–Levin Proposition 1 as published; the statement was
  read from the paper, not from memory.

## A correction to the first version of this note

The first version of Step 4 asserted `f_z = j` directly, on the grounds that
"the row at `z` receives only from `a`".  That is not justified: exterior
deficits are allowed, so only `j <= f_z` follows.  The identity

    D_S = x^(f_x-k) y^(f_y-l) z^(f_z-j) a^(e-u-v) b^(g-w-i)

obtained from `A_S = prod (q^{e_q}+1)/q^{e_q}` and `D_S A_S = 2^{C_S}` shows
that the valuation of `D_S` at each fixed base is exactly that row's remaining
capacity.  Steps 4a–4c above supply the missing argument: the least base is
`x`, so `N/(ab) < 1`, which forces `b` to be fully supplied and then forces
`f_z = j` because `b < z`.  The conclusion is unchanged, but it now rests on
the deficit identity rather than on an unjustified equality.

## Correction to `erdos1052-width9-three-singleton-candidates-2026-12-09.md`

That note reported the surviving candidate least Mersenne bases as
`524287` and `2147483647`.  That conclusion is conditional on the least
Mersenne base being a *primitive* recipient, which is not established.  The
table above shows that `131071` **can** be a baseline recipient (three viable
classes), so it is not excluded by the residue test.  The unconditional
statement is: `127` and `8191` are excluded as baseline recipients of `b`,
and `131071, 524287, 2147483647` remain.
