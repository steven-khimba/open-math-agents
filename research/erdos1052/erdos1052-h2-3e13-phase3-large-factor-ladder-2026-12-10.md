# `3^13`, phase three: large-factor divisor ladders (2026-12-10)

This extends the earlier prime-divisor screen without repeating any index at
or below 239.  Run

```text
python3 -u -B experiments/h2_3e13_phase3_large_factor_ladder.py
```

Suppose `a=8u`, with `u` odd, and the sole repeated odd component is `3^13`.
The replay excludes every `u` divisible by one of the following 28 primes:

```text
251, 263, 269, 271, 277, 281, 283, 307, 313, 317, 331, 347,
353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 433,
457, 461, 587, 991.
```

This is a rigorous collection of new infinite-progression exclusions.  It
does not exclude the first remaining prime index `u=241` and therefore does
not close the phase.

## Certificate method

For each listed prime `d`, the replay stores a known prime divisor `q` of
`2^(8d)+1`.  If `d|u`, then `u/d` is odd and hence `q|2^(8u)+1`.  Starting
from that compulsory simple seed root and from `3^13+1`, the replay follows
only exact divisibility paths until a simple prime is demanded twice.

The factors were used only as discovery hints.  The replay independently:

1. proves every index, root, intermediate node, and collision recipient
   prime by a recursive Lucas certificate using a complete factorisation of
   `n-1`;
2. checks `2^(8d)=-1 mod q`;
3. checks each edge on both forced paths by exact integer divisibility; and
4. checks the full collision multiplicity, including repeated factors such
   as `5^2` and `7^3`.

The largest root is the factor

```text
162572854498429799226432792434768268308737
```

at `d=251`.  It forces two copies of 5 through the same successor path.  A
representative mixed collision occurs at `d=269`:

```text
3^13+1 -> 398581 -> 19
71469409281476993 -> 12653 -> 19.
```

## The `u=241` obstruction

The stronger lower bound `u>=241` from the preceding divisor screen does not
make the generic `257`-root abundance search finite at the current horizon.
With minimum binary exponent 1928, the exact over-inclusive search ran for
190 seconds before reaching the state with current row
`2305843009213693951 = 2^61-1`; its rigorous next-row horizon is
`242185157770664035881`, above the configured `10^20` cap.  This is a search
limit, not a mathematical survivor or exclusion.

For prime `u=241`,

```text
2^(8*241)+1 = 257 * Phi_(16*241)(2).
```

No certified prime divisor of the remaining cyclotomic factor was available
in this probe.  There is nevertheless a rigorous local restriction.  The
replay checks that 3 is a Fermat compositeness witness for the 1,920-bit
cofactor:

```text
3^(Q-1) != 1 (mod Q),  Q = Phi_(16*241)(2).
```

It also checks `Q=1 mod 241`, so 241 is not a nonprimitive factor.  In a
candidate the binary seed must be squarefree, since every odd prime other
than 3 is simple.  Hence `Q` has at least two distinct prime factors.  Every
one has order 3856 for base 2, is `1 mod 3856`, and is therefore an auxiliary
seed root of dyadic cost one.

Moreover each such root must have a new simple odd child.  If its odd
successor were supported only on 3, then `(q+1)/2=3^j=1 mod 1928`.  The
replay proves `ord_1928(3)=120`, forcing `120|j`, whereas the fixed
`3^13,257` closure leaves only seven copies of 3.  A fixed or shared simple
child would already be a capacity collision.  Thus any surviving `u=241`
branch begins with at least two distinct unknown roots and at least two
distinct new simple children.

Bang-Zsigmondy supplies the order statement but does not control those new
children.  The missing input remains either an explicit certified root for
this cyclotomic value, a uniform successor/capacity theorem, or an exact
search that incorporates the two-root/two-child constraint.
