# Independent adversarial audit, 15 December 2026

## Outcome

The defect and transfer experiments remain useful necessary conditions, but
none currently supplies the missing uniform bound on `a`.  Three tempting
amplifications are false without additional arithmetic input:

1. `a-o(a)` bits of exact-once cyclotomic mass do not force many prime
   factors or many receivers.
2. A boundary deficit `q^d` does not force `d/O(1)` boundary rows without a
   valuation bound aimed at that same receiver `q`.
3. The prefix-defect formula alone has no universal bound, even when every
   row is an odd prime power.

The audit also validates a new sharpening of the periodic-block argument.
Every block containing a complete cycle has `R <= M+2`, and its complete
cycles have total cost `O(M^2)`.  This removes the exponential factor from
that part of the existing defect reduction.  It does not bound the minimum
peak defect `M` over unitary perfect numbers and therefore does not solve
Erdős 1052.

Run the exact replay with

```sh
python3 -B ten/audit-new/audit_countermodels.py
```

## Countermodel 1: exact-once mass can be concentrated

For `a = 1, 2, 4, 8, 16`, the integer `2^a+1` is prime.  Its entire
exact-once logarithmic mass is carried by one physical prime.  This finite
family does not contradict the asymptotic `a-o(a)` mass theorem.  It proves
that a lower bound for mass, by itself, cannot be converted into a lower bound
for the number of prime factors.  Such a conversion needs a uniform upper
bound on the size of one exact-once factor or another distribution theorem.

There is a second, logically separate issue.  An exact-once factor of the
binary successor need not be a simple component of `n`.  The unitary perfect
number `90 = 2 * 3^2 * 5` has `a=1`; the factor `3` occurs exactly once in
`2^a+1`, while the component of `n` at that base is `3^2`.

Therefore neither the collision bound nor the abc exact-once estimate implies
a growing number of simple rows or receivers.

## Countermodel 2: one row can repay a large target-specific deficit

For every fixed odd prime `q` and demand `d`, Dirichlet's theorem supplies a
prime `p == -1 (mod q^d)`.  The single simple row `p` then pays at least `d`
copies into receiver `q`.  The replay prints explicit examples for `q=3` and
`1 <= d <= 16`.

This does not construct a unitary perfect number.  It shows exactly why the
shared-capacity lemma cannot turn an external deficit into a source count.
The low-multiplicity theorem says that each high-exponent donor has some
low-multiplicity target.  It does not bound its valuation at a prescribed
receiver.  Applying the former as though it supplied the latter would be a
quantifier error.

Any valid source-count deduction must add at least one of the following:

- a target-specific bound for every outside edge into `q`;
- a uniform bound on the number or height of boundary rows;
- an abundance penalty that grows with `v_q(p^e+1)`;
- a global argument showing that concentrated repayment creates more unpaid
  capacity elsewhere.

## Countermodel 3: defect is unbounded on isolated prime-power rows

For a singleton odd row `x`, half its abundance reduces to

```text
(x+1)/2
-------
   x
```

and its defect is `(x-1)/2`.  Odd prime rows are unbounded, so this defect is
unbounded at the level of the formula.  Thus submodularity, monotonicity, an
exchange rule, or a peak bound cannot follow from the reduced fraction alone.
It must use the full closure and balance equations of a unitary perfect
number.  This is also a warning for relaxed-set stress tests: agreement of the
greedy rule on such sets is evidence about the algorithm, while only exact
solution structure can support a universal peak bound.

## Valid sharpening: a cyclic block has `R <= M+2`

Fix a constant-`R` block with odd defects in `[1,M]`.  On a cycle write the
successive costs as

```text
t_i = v_2(R+f_i),       T = sum_i t_i.
```

The cumulative costs give points on the integer circle modulo `T`; the gaps
between consecutive points are exactly the `t_i`.  Extend these phase points
periodically to the integer line and let `h` be the first strictly positive
one.  Its incoming gap `t` obeys `t >= h`, so

```text
2^h <= 2^t = (R+f)/d <= R+M.
```

If `R>M`, the positive odd multiple `2^h+f` of `R` is strictly below `3R`.
It must equal `R`.  Hence

```text
R+f = 2^h+2f.
```

For odd `f`, the right side has 2-adic valuation one whenever `h>=2`,
contradicting the incoming cost `t>=h`.  Therefore `h=1` and
`R=2+f<=M+2`.  Together with the case `R<=M`, every cyclic block satisfies
`R<=M+2`.

A maximal state on the cycle is at most `R`: if its predecessor were `g`,
then `2f<=R+g<=R+f`.  Consequently `T=O(R)` by summing the valuations of the
distinct even integers `R+f`.

Now choose consecutive compatible phase points `u<=log_2 R<r`.  Their gap is
one of the transition costs.  Since every cycle state is at most `R`,

```text
2^r <= R 2^(r-u) <= 2R^2.
```

Thus `Y=(2^r+f)/R` is an odd integer satisfying `1<Y<=2R+1`.

At corresponding transitions in successive cycles, put

```text
p_j = (2^(S+jT)+f)/R.
```

These integers obey the affine recurrence

```text
p_(j+1) = 2^T p_j - ((2^T-1)f/R).
```

Modulo odd `Y` this is a permutation.  One phase index has `p_j=Y`, so the
orbit returns to zero modulo `Y` within at most `Y` steps.  Any interval of
`2Y` complete cycles would therefore contain two distinct physical component
primes divisible by `Y`, impossible.  The block has `O(R)` cycles, each of
cost `T=O(R)`, for a total of `O(R^2)`.

For comparison, the replay also verifies the earlier prime-divisor lift.  If
`q|Y`, then `(2^T)^(q(q-1)) == 1 (mod Rq)`, including the case `q|R`.

The replay enumerates cycles of the backward defect map for several `M` and
all odd `R <= 299`.  It checks `R<=M+2`, the phase construction, the bound
`Y<=2R+1`, the affine return, and the lifted modular period exactly.

## Residue refinement of the cycle cost

For physical primes above three, reduction of
`p_next=2^t p-1` modulo three forces all costs in a sufficiently repeated
defect cycle to be odd.  For primes above five, the resulting modulo-five
automaton, labelled by `t mod 4`, is

```text
1 --1--> 1      1 --3--> 2
2 --1--> 3
3 --3--> 3
4 --1--> 2      4 --3--> 1.
```

A mixed label word cannot be traversed three consecutive times.  Since the
physical primes 3 and 5 can each appear only once, any block with at least
nine complete cycles has every cycle cost congruent to one fixed class modulo
four.  Shorter blocks contribute only constant overhead.

The nonterminating binary expansion of `f/R` is the periodic concatenation of
the blocks `0^(t_i-1)1`.  Its bit period is exactly the total cycle cost `T`.
A shorter bit period would end immediately after a one, hence at another
defect boundary, and repeat a state before the minimal defect cycle closes.
All `T` binary shifts are therefore distinct rationals with denominator `R`.
Their first `ceil(log_2 R)+1` bits are distinct.

For gaps `t == 1 (mod 4)`, the number of admissible prefixes has exponential
rate `rho`, where

```text
rho^4 = rho^3 + 1,       rho = 1.380277569...
```

The `3 mod 4` language has the smaller rate given by `rho^4=rho+1`.
Consequently

```text
T = O(R^log_2(1.380277569...)) = O(R^0.464958418...).
```

Together with `O(R)` complete cycles, this sharpens the cyclic-block cost to
`O(R^1.464958418...)`.  Strict divisor descent preserves this exponent when
the cyclic blocks are summed.  This improves the peak-defect reduction; it
still gives no upper bound for the minimum possible `M`.

## Status of the main proof obligations

- The collision estimate `log_2 C(a)=O(sqrt(a))` survives this audit.
- The abc exact-once mass deduction survives as a conditional asymptotic
  statement under the cited constant-form abc input.
- The shared weighted-capacity identity survives, including shared receivers.
- The existing reduction from peak defect to an upper bound on `a` remains
  plausible.  The polynomial periodic-block refinement strengthens its final
  segment, but the earlier transition into that segment still has to be
  included in the global quantitative bound.
- No universal peak-defect theorem, target-specific valuation theorem, or
  unrestricted branching exclusion was obtained.

This directory records an adversarial result, not a resolution or a Lean
proof.
