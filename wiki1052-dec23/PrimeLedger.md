# A growth bound from the prime factors of the reduced denominator

**Proposed theorem.** Assume rational abc in the fixed form

    (1−η) log z ≤ log rad(xyz) + Z,    η=10⁻⁷,

for coprime positive x+y=z, with Z≥1 fixed. Logs are binary, and
rad takes distinct prime factors. See [Height](Height.md) for the
external input and its status. I checked the [OpenAI Lean statement](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L19-L26)
and the [Alpöge–Anonymous–Claude statement, §4](https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/).
I have not rebuilt the external proofs. The proof below uses no higher
dimensional inequality.

For any n>1 put m=ω(n), and let B be the reduced denominator of
σ*(n)/n, where σ* is the sum of unitary divisors. Then

    log n ≪ (log B + log(2m)) 2^((23m−4ω(B))/25).                  (1)

The implicit constant depends only on the abc constant. In
particular, among **all** integers with integral unitary abundancy,

    log log n ≤ 0.92 m + log log(2m) + O(1).

For problem 1052, B=1. The number of distinct odd prime factors is
therefore at least (25/23−o(1)) log log n, hence at least
(25/23−o(1)) log a with a=ν₂(n). This strengthens the coefficient
in [FixedAbundancy](FixedAbundancy.md), with a stronger abc input.
The error is small even when ω(n) is comparable to log a.
The argument adapts [GrowthPrice](GrowthPrice.md) and
[Follow](Follow.md), incorporating 2 into the ordering and keeping
track of the loss of radical at every step. The bound also applies
to the product of **any subset** of the full prime powers.

## Reduced fractions and prime counts

Order all full prime powers X_i=q_i^e_i by increasing size. Put
T_i=X_i+1 and H_i=log X_i. In lowest terms write

    L_i/I_i = ∏_{j≥i} T_j/X_j,     D_i=L_i−I_i.

We have I₁=B and I_{m+1}=L_{m+1}=1. In calculations suppress
the subscript i and use primes for subsequent steps. Set

    J=gcd(I,X),    A=gcd(L,T),    K=JA,    U=T/A.

Cross cancellation in L X/(I T) gives exactly

    K I'=I T,    K L'=L X,    D X=I+K D',    D T=I+D+K D'.         (2)

Every prime of I occurs in the suffix, and every prime of U
occurs in the **strictly later** suffix since U divides I'.
Thus J is the full q_i-part of I. Put h_i=ω(I_i). Call the
base new if J=1, and let v be the number of primes in U that
do not divide I. Use four labels

    label         J       v       weight w
      A          >1      ≥1          0
      F           1       0          0
      B           1      ≥1          1
      Z          >1       0         −1.

The labels are separate from the integers A,B and the abc constant.
In fact

    h'−h = v−1_{J>1} ≥ w.                                          (3)

This identity accounts for all transfers, including primes dividing
the numerator or denominator of the original abundancy ratio.

## Growth and the radical

Take c=2 log(m+2), C=10⁹(c+Z+10), and put

    b=log I+C,   f=2b−b',    p=f/b,   g=b−log rad I,   u=g/b,
    d=log D,     k=log K.

Here D>0 on every nonempty suffix. Since X_j are distinct integers,
L/I≤∏_{r=2}^{m+1}(1+1/r)≤m+2. Also 1−I/L≤m/T by the product
bound. Thus D T≤2^c I. This and (2) give

    d+k ≤ f−C+c,     b−f+k=log T,     b−f+k−1≤H≤b.
    0≤p<2,           0≤u≤1,           b'=(2−p)b.                   (4)

No lower bound on the sizes of the individual rows is needed.

For a row with label F or Z, rad I' divides rad I. For label A,
log rad I'≤log rad I+log U, and for label B also J=1. Therefore

    F,Z   u' ≥ max(0,(u+1−p)/(2−p)),
    A     u' ≥ max(0,(u−p)/(2−p)),
    B     u' ≥ u/2.                                                 (5)

For the middle bound use g'≥g−log J≥g−f. At B, g'≥g.
These bounds are the reason to retain u in the calculation.

## Local inequalities

Put τ=10⁻⁵, t=1−τ. At every i≤m−2 the following hold.

    A,Z       g ≤ f+f'+τ b
    F,Z       g ≤ 2f+f'+τ b
    Z       t b ≤ 2f+f'.                                          (6)

For consecutive labels, reading Z as A, we have in addition

    AA      t b ≤ 2f+2f'   or   2t b ≤ 3f+2f'+f''
    AF      t b ≤ 2f+3f'+f''
    FA      t b ≤ f+f'+f''
    FF      t b ≤ f+2f'+f''.                                      (7)

No pair constraint is imposed when either label is B.

To verify these inequalities, in applying abc to three nonzero
signed terms of sum zero we may charge one term by its full
absolute value and the other two by their combined radical.
Indeed the full term contributes its size divided by the common
gcd after reduction, so restoring the gcd only helps.

For J>1 apply abc to D X=I+K D', charging K D' in full. Since
q_i divides I we get

    (1−η)(d+H) ≤ d+log rad I+k+d'+Z.

For v=0 apply it to D T=I+(D+K D'), charging the parenthesis in
full. Here all primes of U divide I, so

    (1−η)(d+log T) ≤ d+log rad I+log A+1+max(d,k+d')+Z.

Use (4), d,H,log T≤b, to get the first two bounds of (6).
In label Z, rad(X T)≤K gcd(I,U) and gcd(I,U) divides D+K D'.
Apply abc to X+1=T to get the last bound. For FA or FF use the
first or second inequality of (6) at the next row with its
actual error ≤2ηb'+Z+2, and g'≥b'−b=b−f. The error is ≤τ b.
The estimates in (6) at i+1 need only D''>0.

For AA and AF take s=0 or 1 respectively. Eliminating I and I'
in (2) gives

    K D'(X'+s)=D X²+E,
    E=(D−K D')X + K(K'D''−(1−s)D').

If E=0 then X² divides K D' A'. Indeed q_i cannot divide X'
or U', so any q_i in X'+s must occur in A'. Hence 2H≤k+f',
which gives 2b≤2f+f'+2 and is sufficient in either case.
This handles even rows and arbitrary abundancies without a
parity assumption.

Otherwise log |E|≤f+f'+max(H,f'')+2 by (4). Since q_i divides
K, charging E in full gives, with R=log rad(X'+s),

    2H ≤ k+d'+R+f+f'+max(H,f'') + 3ηb+Z+2.

In AA, d'+R≤f' because q_{i+1} divides J'. In AF, every prime
of U' divides gcd(I',U'), hence divides D'+K'D''. Thus
d'+R≤2f'+f''+1. If H≥f'' subtract H and apply the lower bound
in (4). Otherwise use it on 2H. The AA alternatives in (7)
follow immediately. In AF we get either the displayed bound or
2t b≤3f+3f'+2f'', which suffices too. All additive errors fit
in τ b since b≥C.

## The finite certificate

For indices in any interval [r,s) with 1≤r<s≤m−1, we claim

    ∑_{r≤i<s} (−log(1−p_i/2) + 0.16 w_i − 0.08) ≥ −1.             (8)

[The certificate](check_prime_ledger.py) verifies this by integer
arithmetic. Here is its precise interpretation. Bin u,p,p' by
flooring 128 times the value and capping the result at 127. A state
is the current label and these three bins. Let G be the lower
endpoint for u and P,Q,R the upper endpoints for p,p',p'',
using 1 in the last bin.

Test (6) after dividing by b, using G on the left and P,Q on
the right. In Z the second constraint is implied by the third.
For (7) test each bound of the form

    λ t ≤ xP + y(2−P)Q + (2−P)(2−Q)R,

omitting the last term when appropriate. These relaxations include
every actual triple. On the unit cube each expression is affine
in each variable separately. For the three-variable tests, moving
P or Q up to 1 from a smaller value preserves feasibility since
extrapolating to 2 gives 2x or xP+2y(2−P), both sufficient.
Moving R upwards only helps. If a true p or p' exceeds one,
the capped test passes because x≥λ and y≥λ, or directly
at Q=1 for the AA alternative. For the AA two-variable test
2P+2(2−P)Q the same reasoning applies. A last bin for R also
suffices since the three-variable expression at R=1 is ≥λ
at all four corners in P,Q. Thus the permitted third bins form
a suffix whose first index is computed by integer division.

For (5) take G in place of u and P in place of p, flooring the
result to its bin. The program also subtracts 10⁻⁷ in the
numerator of the F,Z expression, a relaxation needed for
[LateSupply](LateSupply.md). These substitutions give lower bounds since
the fractions are nondecreasing in u and nonincreasing in p
on the unit square. Allow bin zero whenever p is in the last bin.

The cost in millionths uses the first ten terms of the series for
−ln(1−x) at x equal to half the lower p endpoint. Divide by the
upper bound on ln 2 from the atanh series at 1/3 with a geometric
tail, then round down. Add 160000w−80000. The program finds an
integer potential V between −10⁶ and 0 such that for every
allowed transition

    V(current) ≤ cost(current) + V(next).

It checks the inequality by minimising over next labels and the
permitted suffix of p'' bins. The final potential is checked to
be nondecreasing in the u bin, so the lowest allowed next u bin
suffices. States failing (6) are irrelevant and get a prohibitive
cost. All arithmetic in arrays is signed 64-bit, with bin tests
below 100·10⁵·128³ and potential operations below 10⁹ in absolute
value. The log calculations use exact rational numbers.
[The run](prime_ledger.log) covered 8,388,608 states.
Summation proves (8).

## Telescoping and summation

Since log(b'/b)=1+log(1−p/2), (3) and (8) imply

    log(b_s/b_r) ≤ 0.92(s−r) + 0.16(h_s−h_r) + O(1).              (9)

This also holds for s=m since the last extra step has b'≤2b
and h'−h≥−1, so at most 0.24 extra is needed. For r=1 we have h₁=ω(B), h_s≤m−s+1.
Consequently

    H_s ≤ b_s ≪ b₁ 2^(0.92m−0.16ω(B)−0.76(m−s)).

Summing the geometric series and using b₁=log B+C proves (1).
The case m=1 follows from B=n directly. To apply (1) to a subset, take the
integer formed by the selected full prime powers. Its abundancy
is the product of the selected factors. Reduce this fraction
before taking B, even if several suppliers pay the same prime.

This still allows an unbounded number of distinct primes.
The all-prime inequality and the applications of abc are written
arguments. The finite certificate covers only (8).

[Five Lean checks](PrimeLedger.lean) cover the quadratic elimination,
a radical transition, two telescoping steps and the AA alternative
([axioms](PrimeLedger.log)). [Exact fraction tests](check_ledger_rows.py)
cover 18,643 lists, including every nonempty selection from each of
the five standard examples. They exercise 130,956 eliminations
including five with zero error ([results](ledger_rows.log)).

## Independent implementation

[The C++ checker](verify_ledger.cpp) tests the allowed third bins
directly, enumerates the grid for the radical transition, and
minimises over both successor bins. It needs no assumption that
the final potential is monotone. All three certificates passed.
With [alternate rational bounds for the log](verify_ledger.log)
the second minimum is −305259. Using [the same series](verify_ledger_same.log)
it is −305258 as in Python. Both are safely above −1000000.
This difference only concerns the auxiliary potential.

From this directory, with Boost headers available, run

    python3 check_prime_ledger.py
    clang++ -O3 -std=c++17 -I/opt/homebrew/include verify_ledger.cpp -o /tmp/verify_ledger1052
    /tmp/verify_ledger1052

Add -DSAME_SERIES to the compilation command for identical
rounding. Keep assertions enabled.
