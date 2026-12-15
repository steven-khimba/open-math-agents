# Critical subsets and the 2389 peak

Status: rigorous elementary identities plus exact finite audits.  This note
does **not** prove a universal defect bound.

## 1. Exact deletion identity

For a nonempty set `J` of odd full prime powers, write its reduced half
abundance as

\[
  \frac{A}{O}=\frac{\prod_{y\in J}(y+1)}{2\prod_{y\in J}y},
  \qquad \gcd(A,O)=1,
\]

and put `d=O-A`.  If `x` is deleted, define

\[
 B_x=\gcd(x,O),\qquad C_x=\gcd(A,x+1),\qquad H_x=B_xC_x.
\]

Then the new defect is exactly

\[
 d(J\setminus\{x\})=\frac{O+xd}{H_x}.                 \tag{1}
\]

Indeed the unreduced new fraction is `Ax/[O(x+1)]`.  The two coprimality
relations `gcd(A,O)=gcd(x,x+1)=1` give

\[
 \gcd(Ax,O(x+1))=\gcd(x,O)\gcd(A,x+1)=H_x,
\]

and `O(x+1)-Ax=O+xd`.  Consequently a deletion stays below a proposed cap
`C` if and only if

\[
 H_x\ge \left\lceil\frac{O+xd}{C}\right\rceil.        \tag{2}
\]

This is an exact local formulation of the missing global obligation.  A
universal peak theorem must force enough shared receiver capacity `H_x`
along a complete deletion path.  Merely bounding the number of collisions
does not yet imply (2), because the capacity has to occur on a row available
at the current cut.

There is a general convex-combination form.  If `H_x<=x`, equation (1)
shows that deleting `x` strictly raises the defect.  If `H_x>x`, define

\[
 Q_x=\frac{O}{H_x-x}.
\]

Then

\[
 d(J\setminus\{x\})
 =\frac{x}{H_x}d+\frac{H_x-x}{H_x}Q_x.               \tag{3}
\]

Thus a deletion with surplus shared capacity is a weighted averaging step
between the old defect and a cut-local capacity quotient.  In particular,
any complete deletion path with `H_x>x` and `Q_x<=L` at every step has peak
at most `max(d_start,L)`.  This is an exact sufficient criterion for a
universal peak bound, valid without assuming a dyadic numerator.

## 2. Pure-dyadic chains

Suppose `A=2^s`, put `t=v_2(x+1)`, and assume `x` divides `O`.  If `s>=t`,
deleting `x` keeps the reduced numerator dyadic and (1) becomes

\[
 d'=\frac{O+xd}{2^t x}.
\]

Thus the absolute defect decreases precisely when

\[
 (2^t-1)xd\ge O.                                      \tag{4}
\]

Here the general capacity quotient is

\[
 Q_x=\frac{O}{(2^t-1)x}.
\]

The recurrence is equivalently

\[
 d'=2^{-t}d+(1-2^{-t})Q_x.                            \tag{5}
\]

Thus the new defect is a convex combination of the old defect and `Q_x`.
A pure-preserving deletion path on which `Q_x<=L` at every step has peak at
most `max(d_start,L)`.  This is a sufficient universal-peak criterion at
the current cut: force a full row divisor of `O` carrying a `1/L` fraction
of the residual denominator after weighting by its dyadic cost.  It is
stronger and more local than a bound on total collision mass.

The normalised defect behaves even more simply.  With
`delta=d/2^s`, a sequence of pure-dyadic deletions `K` from the full odd
part of a unitary perfect number with binary exponent `a` satisfies

\[
 1+\delta=\left(1+2^{-a}\right)
             \prod_{x\in K}\left(1+\frac1x\right).    \tag{6}
\]

So the normalised defect increases monotonically, while the absolute defect
can turn because each deletion also lowers `s`.

## 3. Exact complement identity

More generally, let `J` be any pure-dyadic cut with reduced fraction
`2^s/(2^s+d)`, and let `K` be its complement in the odd full powers.  Taking
the quotient of the full half abundance and the cut abundance gives

\[
 \prod_{x\in K}\frac{x+1}{x}
   =\frac{2^{a-s}(2^s+d)}{2^a+1}
   =1+\frac{2^{a-s}d-1}{2^a+1}.                       \tag{7}
\]

Equation (7) is a direct bridge from a critical defect to the removed arms.
It is the appropriate starting point for the two-arm interval work and for
extensions to forks.  It also shows exactly what an arbitrary-arm argument
must control: a product of very small rational excesses whose combined
excess is `~d/2^s`.

Taking logarithms gives an exact reciprocal-mass ledger

\[
 \sum_{x\in K}\log(1+1/x)
 =\log(1+d/2^s)-\log(1+2^{-a}).                       \tag{8}
\]

In particular, since a product of positive factors dominates one plus the
sum of their increments,

\[
 \sum_{x\in K}\frac1x
 \le \frac d{2^s}-2^{-a}\prod_{x\in K}(1+1/x)
 <\frac d{2^s}.                                       \tag{9}
\]

Thus every removed arm obeys `x>2^s/d`.  This is useful separation, but it
does not bound the number of arms because their sizes are unrestricted.

## 4. The largest known example

For Wall's fifth unitary perfect number, the three relevant reduced cuts are

```text
all rows                 2^18 / 262145       defect 1
delete 109               2^17 / 132275       defect 1203
delete 109, then 37      2^16 / 67925        defect 2389
```

At the peak, `67925=5^2*11*13*19`.  Formula (4) gives the complete set of
pure-preserving moves

```text
delete 11    next defect 2141
delete 13    next defect 3807
delete 19    next defect 1491
```

Before the peak, every available pure-preserving deletion raises the defect.
At the peak, both 11 and 19 cross (4); deleting 19 gives the greedy minimum.
The capacity quotients along the forced rise are

```text
delete 109    Q = 262145/109 = 2405
delete 37     Q = 132275/37  = 3575
```

The convex-combination identity gives `1203=(1+2405)/2` and
`2389=(1203+3575)/2`.  At the peak, deleting 19 has
`Q=67925/(3*19)`, below 2389, so the defect turns down.
The complement identity is the exact equality

\[
 \frac{110}{109}\frac{38}{37}
 =\frac{4180}{4033}
 =\frac{2^2\,67925}{2^{18}+1}.
\]

This explains the location of the peak without assuming the greedy
conjecture.  It does not bound where the capacity crossing must occur in an
unknown solution.

## 5. Limits of the structural observations

Two tempting deductions are unavailable.

* A critical subset need not have dyadic reduced numerator in the relaxed
  prime-power model.  The distinct-base rows `(41,49,81,125)` have full cut
  `8/15` with defect 7, exact minimax value 89, and an optimal peak
  `100/189` on `(41,49,81)`.  Hence purity of the 2389 peak needs genuine
  unitary-perfect structure or a separate theorem.
* Pure closure alone gives no constant defect bound.  A singleton Mersenne
  row `x=2^m-1` has dyadic numerator and defect `2^{m-1}-1`.  Any successful
  proof must use its embedding in the complete unitary-perfect transfer
  system, rather than closure of the critical subset alone.

## Reproduction

Run from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 ten/peak-new/audit.py
```

The audit checks (1) on all `11*2^10=11264` row/subset incidences of the
largest example, checks the capacity crossing and complement identity with
exact integers and rationals, and independently enumerates every ordering of
the relaxed counterexample.

## Remaining proof obligation isolated by this note

For each reduced cut on a deletion path, force a row `x` whose actual shared
capacity `H_x` satisfies (2), with a cap independent of `a`.  In the
pure-dyadic phase it is enough to bound the capacity quotient `Q_x`
uniformly along a path.  The cyclotomic collision estimate can help only
after it is converted into such cut-local capacity, or into an arbitrary-arm
bound for the product in (7).
