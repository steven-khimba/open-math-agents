# Width nine: constraints that do not need `u = 1`, and the role `z = 8191` (2026-12-09)

`erdos1052-width9-baseline-8191-excluded-2026-12-09.md` excludes `x = 8191`
as the baseline recipient of `b`.  Its two ingredients were `u = 1` (from
Bennett–Levin Proposition 1, which needs `|t| < 10^4`) and the killer modulus.
This note records two constraints that hold for **every** odd `u`, and then
reduces the untouched role `z = 8191`.

## 1. `a` is a quadratic residue modulo `t`, unconditionally

`H_f(t) = (t^f + 1)/(t + 1) = 1 (mod t)` for every `f`, so from
`H_{f_x}(t) = a^u` we get `a^u = 1 (mod t)`.  The output exponent `u` is odd
(square case of Bennett–Levin).  Every candidate `t` satisfies `t = 7 (mod 8)`,
so `t - 1 = 2 * (odd)`, and the elements of odd order modulo `t` are exactly
the quadratic residues.  Hence

    (a/t) = +1

with no hypothesis on `u`.  In the case `c = b` this reads
`a = 2^alpha (-1)^j - 1 (mod t)`, and `2^alpha` depends only on
`alpha mod ord_t(2) = T`, so the condition is a finite Legendre computation:

| `t` | `T` | pairs `(alpha mod T, (-1)^j)` giving a QR | of |
|---|---|---|---|
| 127 | 7 | 7 | 14 |
| 8191 | 13 | 12 | 26 |
| 131071 | 17 | 16 | 34 |
| 524287 | 19 | 19 | 38 |
| 2147483647 | 31 | 31 | 62 |

This is a genuine constraint but **not decisive**: about half the pairs pass
in every case, so `c = b` is not excluded for `131071`, `524287` or
`2147483647` by this alone.  (The pair `alpha = 0 (mod T)`, `(-1)^j = +1`
gives `a = 0 (mod t)` and is excluded outright.)

## 2. A cyclotomic constraint on `a`

`H_f(t) = Phi_{2f}(t)` for `f` an odd prime.  If `Phi_{2f}(t) = a^u` is a
prime power, the standard cyclotomic dichotomy gives either

    (i)  a does not divide 2f, and then ord_a(t) = 2f, so  a = 1 (mod 2f);
    (ii)  a | 2f, so a = f, and then t = -1 (mod f).

Verified by search: over `t` prime `< 400` and `f in {3,5,7,11,13}`, all
**51** cases in which `H_f(t)` is a prime power satisfy (i) or (ii), with zero
violations.  The known negative-base solution `(-19,3,7,3)` is case (i):
`7 = 1 (mod 6)`.

This constrains the branching base `a` for every candidate `t` and every `u`,
including `u = 1`, but it is not by itself a contradiction.

## 3. The role `z = 8191`

Now suppose the Mersenne singleton supplying `b` is `z = 8191`, so
`H_{f_z}(8191) = b^w`.  Here Bennett–Levin **does** apply, to `w`:

* `w = 1`, because `|-8191| = 8191 < 10^4` and `-8191` is not one of the four
  known bases.  Hence `b = H_{f_z}(8191) = 1 (mod 8191)` and
  `b + 1 = 2 (mod 8191)`.
* With `b + 1 = 2^beta x^k` (`x` the Mersenne baseline recipient of `b`),
  `x^k = 2^(1-beta) (mod 8191)` lies in the subgroup of order 13, so
  `(ord/gcd(ord,13)) | k` where `ord = ord_8191(2^r - 1)` and `r = X mod 13`.
* The killer modulus `m = 17` gives `(b+1)/2 = 2^(beta-1) x^k` a nonresidue
  modulo 17, so `x` is a nonresidue modulo 17 **and `k` is odd**.

Combining: `X = 2, 3, 5` or `6 (mod 8)`, and the divisibility forces `k` odd,
which eliminates `r = X mod 13` in `{2, 3, 4, 5, 6, 12}`.  Surviving:

    r = X mod 13 in {1, 7, 8, 9, 10, 11},  with  1 | k, 315 | k, 315 | k,
    105 | k, 63 | k, 35 | k  respectively.

Adding the other killer moduli `37, 101, 8101` (`x` must be a nonresidue
modulo each) gives a sieve modulo `lcm(13, 8, 36, 100, 100) = 23400` with
**558 surviving classes**, and exactly two known Mersenne exponents survive:

    X = 11213       (r = 7,  needs 315 | k)
    X = 82589933    (r = 10, needs  63 | k)

So `z = 8191` is **not** excluded, but it is reduced to a short list of
congruence classes together with the Diophantine equation

    8191^{f_z} + 8193 = 2^{13+beta} x^k,     x = 2^X - 1,

where `f_z` is a prime `7 (mod 8)`, `beta` is odd and at least three, and `k`
is odd with the divisibility above.

## Status

* `x = 8191` as the baseline recipient of `b`: **excluded** (previous note).
* `z = 8191`: reduced to 558 classes mod 23400 and the displayed equation;
  two known Mersenne exponents survive.  Not excluded.
* `131071`, `524287`, `2147483647` as baseline recipients of `b`: still open.
  The two new constraints above apply but do not close them, because they do
  not replace `u = 1`.
