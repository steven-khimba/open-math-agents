# Width nine: killer moduli exist for the large candidates, but do not extend past `u = 1` (2026-12-10)

## Killer moduli for `131071`, `524287`, `2147483647`

A *killer modulus* for a Mersenne prime `t` is an odd prime `m` such that for
every prime `f = 7 (mod 8)`, `(H_f(t)+1)/2` is a nonzero nonresidue modulo
`m`.  When the output exponent in `H_{f_x}(t) = a^u` is `u = 1`, this
contradicts "`(a+1)/2` is a perfect square" in case `c = b`.  That is how
`x = 8191` was excluded (Bennett–Levin gives `u = 1` there since
`|t| < 10^4`).

Computed for the remaining candidates (`experiments/w9_killer_search.py`,
all assertions pass; the `t = 8191` control reproduces `[17, 37, 101, 8101]`):

| `t` | killer moduli `< 200000` |
|---|---|
| 131071 | 13, 521 |
| 524287 | 5, 89, 149, 1097 |
| 2147483647 | 5, 41, 733, 1709, 2273, 5113, 7481, 21529, 127217 |
| 8191 (control) | 17, 37, 101, 8101 |

So killer moduli are plentiful for every remaining candidate.  The obstruction
is not their existence.

## The root-killer test fails for general `u`

For `t > 10^4` Bennett–Levin does not give `u = 1`.  One only knows
`a^u = H_{f_x}(t)` with `u` odd; Proposition 1's third bullet gives
`u | t - 1`, and since `t = 7 (mod 8)`, `u | (t-1)/2`.  Modulo a killer
modulus `m`, `a` is then merely a `u`-th root of `H_f(t)`.  The natural
extension would be: *every* such root still makes `(a+1)/2` a nonresidue.
Testing that (`w9_killer_search.py`, exhaustive over all odd
`u | (t-1)/2` and all residues `a mod m`) gives a counterexample for every
tested pair:

| `t` | `m` | `H mod m` | `u` | `a mod m` | `(a+1)/2 mod m` |
|---|---|---|---|---|---|
| 131071 | 13 | 8 | 3 | 5 | 3 (QR) |
| 131071 | 521 | 252 | 771 | 272 | 397 (QR) |
| 524287 | 5 | 3 | 3 | 2 | 4 (QR) |
| 524287 | 89 | 37 | 7 | 77 | 39 (QR) |
| 524287 | 149 | 44 | 3 | 105 | 53 (QR) |
| 8191 | 17 | 5 | 5 | 3 | 2 (QR) |

For example `5^3 = 125 = 8 (mod 13)` and `(5+1)/2 = 3` is a square modulo
`13`.  Hence **no tested killer modulus is a root-killer**, and the
killer-modulus argument does not extend past `u = 1` by this route.

## What this does and does not show

* It does **not** show `131071`, `524287` or `2147483647` can occur.  The
  counterexamples are residue classes modulo small primes; they discard one
  proof technique.
* It does show the missing ingredient for these candidates is a genuine
  replacement for `u = 1`, not a better choice of modulus.  The `u`-th root
  ambiguity modulo `m` is already large enough, at the smallest `u = 3`, to
  destroy every tested modulus.
* One restriction not used above: `u` is not an arbitrary divisor of
  `(t-1)/2`.  From `a^u = H_f(t) ~ t^{f-1}` and the size constraints on the
  branching base `a`, large `u` forces `a` small.  Quantifying that is the
  next step, not a search over moduli.
