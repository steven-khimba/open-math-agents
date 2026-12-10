# Definitive H2 exclusions for `(1201,32)` and `(1201,47)` (2026-12-10)

## Result

Both formerly incomplete H2 pairs are excluded for every binary exponent:

```text
(z,e) = (1201,32)  EXCLUDED
(z,e) = (1201,47)  EXCLUDED
```

The proof instantiates the
[binary–three collision theorem](erdos1052-h2-binary-three-collision-theorem-2026-12-10.md).
It does not require either resistant composite cofactor to be factored.

## Fixed closure for exponent 32

Exact arithmetic and PARI/GP `isprime` prove

```text
1201^32 + 1 = 2 * P,
P = 175527934042117994664658483884920430661867801034162386865636772884131428018830469370115773797139201
  is prime,
P + 1 = 2 * 37 * Q32.
```

The prime successor chain is

```text
P -> 37 -> 19 -> 5 -> 3,
37+1 = 2*19,  19+1 = 4*5,  5+1 = 2*3.
```

Thus the fixed `1201^32` closure demands simple 3.  The value and
factorisation of the remaining 97-digit `Q32` are irrelevant to this proof.

## Fixed closure for exponent 47

Exact arithmetic and trial-division primality proofs give

```text
1201^47 + 1 = 2 * 601 * Q47,
601 + 1 = 2 * 7 * 43,
43 + 1 = 4 * 11,
11 + 1 = 4 * 3.
```

Thus the fixed `1201^47` closure also demands simple 3.  The value and
factorisation of the 142-digit cyclotomic cofactor `Q47` are irrelevant.

Finally, `1201=1 (mod 3)`.  Both pairs therefore satisfy the theorem and are
excluded for odd and even binary exponent alike.

## Independent replay

From the repository root:

```text
python3 experiments/h2_binary_three_collision.py
python3 -m unittest experiments.tests.test_h2_binary_three_collision -v
```

The replay checks every displayed identity, proves the small primes by exact
trial division, and reruns PARI/GP's rigorous `isprime` for the 99-digit
prime `P`.

The earlier bounded ECM report remains valid evidence about the attempted
factor route, but it is no longer on the proof path.
