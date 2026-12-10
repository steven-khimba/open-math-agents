# A uniform Fermat-seed LTE obstruction for the `3^11` branch (2026-12-10)

Suppose a unitary perfect candidate has sole repeated odd component `3^11`
and binary exponent

```text
a = 2^t u,  u odd.
```

The following all-phase necessary conditions hold.

1. If `t>=1`, the Fermat number `F_t=2^(2^t)+1` is squarefree and
   `gcd(F_t,u)=1`.
2. More precisely, for every prime `q|F_t`,

   ```text
   v_q(2^a+1) = v_q(F_t) + v_q(u) = 1.
   ```

3. If `t=0`, then `v_3(a)<=7`.  Thus every odd binary exponent divisible by
   `3^8=6561` is excluded.

This is a proof-based infinite restriction in every dyadic phase.  It does
not by itself close the two known global `3^11` frontiers.

## Proof in positive phases

Put `x=2^(2^t)`.  Since `u` is odd,

```text
2^a+1 = x^u+1.
```

Let `q` be any prime divisor of `F_t=x+1`.  LTE for an odd exponent gives

```text
v_q(x^u+1) = v_q(x+1) + v_q(u)
            = v_q(F_t) + v_q(u).                  (1)
```

For `t>=1`, `F_t=2 mod 3`, so `q` is not the unique repeated base 3.  It is
therefore a simple odd prime in the candidate and its valuation capacity is
one.  The binary successor already supplies the full quantity in (1), hence

```text
v_q(F_t)+v_q(u) <= 1.
```

Both terms are nonnegative integers and the first is positive.  Therefore
`v_q(F_t)=1` and `q` does not divide `u`.  Applying this to every prime
divisor of `F_t` proves squarefreeness and coprimality.

Consequently either of the following excludes an entire infinite family:

- a square prime factor of `F_t` excludes the whole phase `v2(a)=t`;
- a prime `q|F_t` excludes every progression `a=2^t u` with `q|u`.

The second statement applies for every `t>=1`, independently of any
factorisation of the rest of `F_t` and independently of the size of `u`.

## The odd phase and the fixed return budget

At `t=0`, the Fermat divisor is 3 itself, so its capacity is eleven rather
than one.  LTE gives

```text
v_3(2^a+1) = 1 + v_3(a).                           (2)
```

The forced closure of `3^11+1=4*67*661` independently returns three copies
of 3:

```text
67 -> 17 -> 3^2,
661 -> 331 -> 83 -> 3.
```

Column balance at the repeated base therefore requires

```text
(1+v_3(a)) + 3 <= 11,
```

which is exactly `v_3(a)<=7`.

## Uniform successor consequence

There is a second, non-numerical restriction.  In a positive phase, every
prime divisor of `F_t` is already demanded once by the binary row.  Its
forced simple-successor closure must therefore:

- avoid every fixed simple prime in the `3^11` core;
- avoid every other Fermat seed root;
- remain disjoint from the closure of every other seed root; and
- together with all other binary descendants, use at most eight copies of
  3, because the fixed core has already used three.

Any overlap or any repeated non-3 factor is an immediate capacity
contradiction.  This packages all exact Fermat-root collision certificates
as instances of one all-phase rule, while (1) adds the new index-coprimality
condition that successor-only screens do not see.

## Replay and scope

Run

```text
python3 -u -B experiments/h2_3e11_uniform_fermat_lte.py
```

The replay checks the fixed three-copy return, the valuation formula at
certified roots in six consecutive positive phases, two successive lifts at
each root, and the odd-phase cutoff.  Prime checks use recursive Lucas
certificates.  These computations illustrate the theorem; the infinite
scope comes from LTE and the simple-column capacity argument above.

The result does not exclude an odd prime exponent `a=1 mod 6`, since then
`v_3(a)=0`, and it is vacuous for the pure Fermat branch `u=1` beyond the
squarefreeness requirement.  Those remain the genuine `3^11` frontiers.
