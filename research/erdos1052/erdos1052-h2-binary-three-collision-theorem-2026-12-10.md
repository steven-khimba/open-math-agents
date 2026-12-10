# H2 binary–three collision theorem (2026-12-10)

## Theorem

Consider the H2 branch of a unitary perfect number in which `z` is the
unique repeated odd prime and every other odd prime is simple.  Fix an
exponent `e` for `z`.  Suppose:

1. `z = 1 (mod 3)`; and
2. the forced successor closure of `z^e+1` already demands the simple prime
   3.

Then the branch is impossible for every binary exponent `a >= 1`.

## Proof

The binary row contributes every prime divisor of `2^a+1`.

If `a` is odd, then `3 | 2^a+1`.  The fixed `z^e` closure already demands
3, while `3 != z` is simple.  The binary row therefore demands a second copy
of 3, exceeding its capacity.

Now suppose `a` is even and write `a=2^t m`, where `t>=1` and `m` is odd.
Then

```text
F_t = 2^(2^t)+1  divides  (2^(2^t))^m+1 = 2^a+1.
```

Since `t>=1`, `F_t=2 (mod 3)`.  In the prime factorisation of `F_t`, at
least one prime `r` is therefore `2 (mod 3)` (with odd total multiplicity
among primes in that class).  Because `z=1 (mod 3)`, this prime is not `z`
and so must be simple.

If the binary row supplies `r` with multiplicity at least two, simplicity is
already violated.  Otherwise it supplies one copy.  If the fixed closure
already demands `r`, this is a second copy and again violates simplicity.  If
the fixed closure does not demand `r`, the newly supplied simple component
forces its successor `r+1`; but `3 | r+1`.  That successor supplies a second
copy of the already demanded simple 3.  Every case is contradictory.

The proof uses no factorisation of `F_t` and no bound on `a`.

## Scope

This is a reusable conditional H2 theorem.  It applies whenever a fixed
`z^e` cascade supplies 3 and `z=1 (mod 3)`.  It does not apply when `z=3`,
when 3 retains repeated-prime capacity, or when the fixed closure has not
been proved to demand 3.
