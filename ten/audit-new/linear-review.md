# Adversarial review of the linear defect reduction

Reviewed `ten/frontier-new/linear.md` against the adjacent-cut, defect-only,
closed-run and entropy notes.  The paper deduction

```text
a = O(M)
```

survives this review, conditional on the cited constant-form abc input and the
earlier closed-run reductions.  Here `M` only needs to bound the defects in the
maximal closed suffix and its immediate predecessor.  This is a necessary
peak-growth result.  It does not provide the missing upper bound for `M`.

## First-crossing and Mersenne quotient

In a compatible minimal defect cycle, all cycle defects are at most `R`.
Choose consecutive extended phase exponents

```text
u <= log_2 R < r=u+t
```

with previous and current defects `d,f`.  If `R>1`, then `u<=0` is impossible.
Indeed `2^r<=2^t<=R+f<=2R`, while the odd multiple `2^r+f` of `R` is greater
than `R` and at most `3R`.  Equality with `3R` would require `f=R` and
`2^r=2R`, impossible for odd `R`.  Therefore `u>=1`.

The positive odd multiple `2^u+d` of `R` is at most `2R`, hence

```text
2^u+d=R.
```

Using `R+f=2^t d` now gives the exact virtual quotient

```text
Y=(2^r+f)/R=2^t-1.
```

The three factorisation cases give `O(sqrt R)` complete copies.

- If `Y` has a prime factor `q` outside `R`, the corresponding quotient orbit
  returns to zero modulo `q` in at most `t` turns.
- If every prime factor of composite `Y` divides `R`, take
  `q<=sqrt(Y)<=sqrt(2R)`.  The affine quotient recurrence modulo `q` is a
  permutation and returns to zero within `q` turns.
- If prime `Y` divides `R=mY`, then `d<=2m`.  For `t>=3`, the equality
  `2^u=m2^t-m-d` forces `u>=t`; reducing it modulo `2^t` gives
  `2^t | m+d`, so `Y^2<=3R`.  The cases `t<=2` are bounded.

One wording change is advisable.  A physical interval need not begin at the
virtual occurrence `Y`.  Rather than saying every positive return exceeds
`Y`, say that returns form a residue class with gap at most the stated period,
and two returns would give two distinct physical primes divisible by the same
proper factor.  Equivalently, use the argument already present in the
quadratic note: all physical occurrences of the chosen phase have nonnegative
index because an earlier exponent with `2^S<=R` would give an odd quotient at
most two and hence not a prime.  With that sentence the stronger formulation
is also valid.

The exact replay passed:

```text
1036 cycles 134 compatible 134 phases checked
Counter({'coprime prime': 80, 'shared prime': 33, 'composite': 14})
```

## Nonrepeating stretches

For the backward map `f -> d=(R+f)/2^t`, a positive excess above `R` is at
least halved at each step.  Because defects are integers, after
`O(log(2M))` steps the orbit enters `(0,R]`.

Above this entry point the mod-3 rule makes the costs odd after finitely many
physical exceptions.  The mod-5 rank in the order `4,1,2,3` never decreases
and increases at most three times.  Removing the bounded exceptional
transitions therefore splits a nonrepeating stretch into at most four runs in
which every cost has one fixed residue, `1` or `3`, modulo four.

For a run, omit its final `L=ceil(log_2 R)+1` starting positions.  Every earlier
state has its first `L` binary digits prescribed by subsequent blocks
`0^(t-1)1`.  Distinct states `d/R` differ by at least `1/R`, so their prefixes
are distinct.  The language with gaps `1 mod 4` has rate `rho`, where

```text
rho^4=rho^3+1,  beta=log_2 rho=0.464958417...
```

and the `3 mod 4` language is smaller.  Thus one nonrepeating stretch costs
`O(R^beta log(2M)+log^2(2M))`.  For `R<=4M^2`, summing over the divisor chain
gives `O(M^(2beta) log^2(2M)+log^3(2M))`.  Long periodic portions contribute
`O(M^(1/2+beta))`.  Both are `o(M)` because `2beta<1` and
`1/2+beta<1`.

Blocks with `R>4M^2` remain governed by the independently proved closed-run
halving estimate.  Combining the two ranges gives an added suffix cost

```text
O(sqrt(s_0 log(2M)) + M^(1/2+beta)).
```

## Grouped entry estimate

In the simple-closing case, sort the `k` preceding full powers and set

```text
V_j=2 product_{h<=j} x_h.
```

The `j`-prefix shortfall is at least `1/V_j`.  Dividing the full half-abundance
by the missing abundance factors gives the upper bound

```text
d/O + sum_{h>j} 1/(x_h+1).
```

When `O>2M V_j`, the tail sum exceeds `1/(2V_j)`.  If every
`x_(j+i)>4i^2 V_j`, its whole reciprocal tail would be less than
`sum i^-2/(4V_j)<1/(2V_j)`, a contradiction.  Hence some group length `i`
satisfies

```text
V_(j+i) <= (4i^2)^i V_j^(i+1).
```

After taking logarithms and dividing by `2^(j+i)`, the old coefficient is
`(i+1)/2^i<=1` and the added term is `O(2^-j)`.  The visited indices strictly
increase, so these additions sum absolutely.  Consequently
`log_2 V_j=O(2^j)` at every visited point.  At the stopping point

```text
log_2 O <= log_2(2M)+O(2^k)=O(M),
```

because `k<=s+1` and `2^s<M`.  The first closed denominator divides `O`, so
the entry cost is `s_0=O(M)`.

Substitution in the suffix estimate proves `a=O(M)`.  The constants are
absolute within the accepted abc and closed-run inputs.  The argument is
still a paper proof and has not been formalised end to end in Lean.

## Stronger 15015-spectrum estimate

The unary-word lemma inside
`erdos1052-three-terminal-abundance-spectrum.md` applies to a constant-`R`
physical prime chain independently of the later three-terminal forest
hypothesis.  The recurrence `p_next=2^t p-1` is exactly its digit automaton.
After discarding the finitely many physical primes at most 13, every marked
state is coprime to

```text
15015 = 3*5*7*11*13.
```

The exact automaton calculation gives at most `W` words per 256 bits, with
`W<2^(256*0.32)`.  Therefore the number of admissible length-`L` suffixes
from any starting residue is `O(2^(0.32L))`.

For a cyclic block with `R>1`, retain the first-crossing quotient
`Y=2^t-1` and let `q` be its least prime factor.  If `q` does not divide `R`,
the quotient orbit returns modulo `q` within `t` complete copies.  Suppose
`q|R`.  The earlier factor cases give

```text
q <= sqrt(3R).
```

Count all bit shifts of the minimal cycle, rather than only defect
boundaries.  A shifted numerator `z` satisfies
`z == -2^S (mod q)`.  Since `2^t==1 (mod q)`, shifts in one cumulative
position class modulo `t` have the same residue modulo `q`; their normalised
values `z/R` are separated by at least `q/R`.  For

```text
L=ceil(log_2(R/q))+1,
```

their length-`L` binary prefixes are distinct.  There are `t` classes, so

```text
T = O(t (R/q)^0.32).
```

The affine quotient recurrence has at most `q` complete copies before a
composite return.  Their total cost is therefore

```text
O(q t (R/q)^0.32)
 = O(R^0.32 q^0.68 log R)
 = O(R^0.66 log R).
```

For a finite nonrepeating stretch, all bit shifts with at least `L` remaining
digits are distinct rationals with denominator `R`.  The same automaton count
with spacing `1/R` gives `O(R^0.32)` controlled bit positions.  Charging the
last `L` defect boundaries separately costs only `O(log^2(R+M))`.  Across
the divisor chain with `R<=4M^2`, transient cost is
`O(M^0.64 polylog M)`.  Combining this with the existing large-`R` estimate
sharpens the closed-suffix increment to

```text
O(sqrt(s_0 log(2M)) + M^(2/3)).
```

This estimate survives the audit.  A final presentation should emphasise
that it invokes only the spectrum note's unary automaton count and that the
objects counted are all binary shifts.  The at-most-three-terminals theorem
is not being assumed for the unitary-perfect closed suffix.
