# Erdős 938 construction route

Research status, 12 December 2026.

## Conclusion

No infinite construction of consecutive powerful three-term progressions was
obtained.  The known Pell construction produces infinitely many progressions
of powerful numbers, but consecutiveness is a genuinely separate simultaneous
avoidance problem.

For an integer `x >= 3`, the progression

```
(x - 2)^2, (x - 1)^2, x^2 - 2
```

has common difference `2x - 3`.  If

```
x^2 - p^3 y^2 = 2,
```

then its third member is powerful.  It is consecutive precisely when there is
no other canonical powerful integer `a^2 b^3`, with `b` squarefree, in
`((x-2)^2,x^2)`.

The condition for an unwanted term from a fixed squarefree `b > 1` other than `p` is

```
{x / b^(3/2)} < 2 / b^(3/2).
```

Thus avoiding every unwanted `b` at the same Pell index is the missing
quantifier.  A positive-density result for unrestricted `x`, or infinitely
many good indices for each fixed `b`, does not supply that simultaneous
avoidance.

## The obsolete p = 7 family

The November 2026 update on the Erdős Problems discussion reports a systematic
intruder in van Doorn's original family.  Every solution is parametrised from
`t^2 - 7s^2 = 2` by

```
x = 8t^7 - 28t^5 + 28t^3 - 7t.
```

The integer

```
Q = (8t^4 - 16t^2 + 1)^2 (t^2 - 1)^3
```

is powerful and lies inside the relevant interval.  At the first parameter
`t=3`, this is `Q=130572800`, one of the explicitly enumerated intruders.
Consequently this family cannot resolve Problem 938.

The discussion page currently prints the last term of the polynomial as
`-7t^2`; direct substitution in its first Pell solution `x=11427` shows
that this is a typographical error and the term must be `-7t`.

## The p = 23 family

The next proposed family starts with `t^2 - 23s^2 = 2`.  Its least solution is
`t=5,s=1`.  Taking the real and irrational coefficients of

```
(t + s sqrt(23))^23 / 2^11
```

gives a solution to `x^2 - 23^3 y^2 = 2`.  At `t=5`,

```
x = 15191131279719638885
y = 137720427724123513.
```

Exact integer arithmetic verifies the Pell equation.  The discussion reports
that this parameter gives a consecutive triple, but that full interval
certificate has not been independently replayed here.

Writing `P(t)=x`, the exact polynomial is

```
P(t) =
  2048 t^23 - 23552 t^21 + 117760 t^19 - 335616 t^17
  + 600576 t^15 - 700672 t^13 + 535808 t^11 - 263120 t^9
  + 78936 t^7 - 13156 t^5 + 1012 t^3 - 23 t.
```

The Pell parameters satisfy

```
t_0 = 5,  t_1 = 235,  t_(k+2) = 48 t_(k+1) - t_k.
```

A local exact search for unwanted squarefree cores `b <= 2,000,000` found no
intruder at `t_0`, but found cores `7`, `2`, and `5` at `t_1`, `t_2`,
and `t_3`, respectively.  A search through `b <= 5000` found an intruder
at every index `1 <= k <= 29`.  These finite checks neither disprove nor
prove infinitude, but they show that the new family is highly constrained.

### A universal composition obstruction

There is a rigorous universal obstruction on one seventh of this family.
Define the normalised odd Pell polynomials by

```
P_n(u) = Re((u + sqrt(u^2-2))^n) / 2^((n-1)/2).
```

They have integer coefficients for odd `n` and obey
`P_m(P_n(u)) = P_(mn)(u)`.  In particular,

```
P_7(u) = 8u^7 - 28u^5 + 28u^3 - 7u.
```

For every integer `u >= 2`, put

```
A = 8u^4 - 16u^2 + 1,
B = u^2 - 1,
Q = A^2 B^3.
```

Then `Q` is powerful and

```
(P_7(u)-2)^2 < Q < P_7(u)^2.
```

The key exact identity is

```
P_7(u)^2 - Q = 7u^6 - 21u^4 + 14u^2 + 1.
```

The right side is positive and is less than `4P_7(u)-4` for `u >= 2`,
which proves both inequalities.  Hence every Pell parameter whose odd
composition index is divisible by seven has an explicit intruder.
For completeness, positivity follows from
`7u^2(u^2-1)(u^2-2)+1 > 0`.  For the upper bound, subtracting the
right side from `4P_7(u)-4` gives

```
u^5(32u^2-7u-112)
  + 21u^4 + 112u^3 - 14u^2 - 28u - 5,
```

which is positive at and beyond `u=2`: the first parenthesis is positive
and increasing there, while the remaining terms can be grouped as
`7u^2(3u^2-2) + 28u(4u^2-1)-5`.

For the `p=23` sequence,

```
x_k = P_(23(2k+1))(5).
```

Therefore every index satisfying `2k+1 = 0 (mod 7)`, equivalently
`k = 3 (mod 7)`, fails.  This is an infinite, density-`1/7` subsequence,
including `k=3`.  It does not decide the other six residue classes.

The polynomial-approximation mechanism that kills the `p=7` family does not
transfer integrally.  The polynomial part of
`P(t)/(t^2-1)^(3/2)` is

```
2048t^20 - 20480t^18 + 86272t^16 - 198656t^14
+ 271472t^12 - 223904t^10 + 108770t^8 - 29192t^6
+ (61003/16)t^4 - (1483/8)t^2 + 151/128.
```

For Pell parameters `t` it has denominator `128`, preventing the direct
construction of an integer `A^2(t^2-1)^3` analogous to the `p=7` intruder.

A symbolic search over every odd outer composition index `3 <= n <= 33`
and every odd cube exponent `3 <= e <= n` tested candidates of the form
`A(u)^2(u^2-1)^e`.  The only candidate whose square root lies below
`P_n(u)` by `O(1/u)` and whose `A` is integral was `(n,e)=(7,3)`.
For indices `15,23,31`, which have the same favourable sign, the respective
denominators are `8,128,1024` and remain present when evaluated at the odd
Pell parameters.  The integral-coefficient filter misses the degree-15 construction: the
denominator 8 is absorbed by replacing the cube base with (u²−1)/4.
See [density.md](../density.md) for the combined density 1/5 exclusion.
The stricter direct search is retained only for reproducibility.

Run `python3 check_composition.py` to replay the exact identity and this
finite symbolic search.

## Remaining plausible route

For every finite set of unwanted squarefree cores, the recurrence can be regarded as a
hyperbolic toral orbit.  A proof of simultaneous equidistribution would give a
positive density of indices avoiding that finite set.  Completing the argument
would additionally require controlling cores above B among the survivors.
An unrestricted vanishing tail is impossible by [the density argument](../density.md).  Existing fixed-`b` results do not give
this uniformity.  This is the sharp unresolved point for this construction
route.

Scaling a fixed powerful progression cannot yield an infinite consecutive
family.  Its interval length grows linearly with the multiplier while gaps
between perfect squares grow only as the square root, so sufficiently large
multiples necessarily acquire a square intruder.

## Sources checked

- Wouter van Doorn, *Three-term arithmetic progressions of consecutive
  powerful numbers*, arXiv:2605.06697.
- Erdős Problems discussion for Problem 938, including the 23 November 2026
  correction to the `p=7` proposal.
- Fabian Arevalo, *A census of consecutive powerful numbers, to 10^19*.

## Excluding a subsequence in the 23 family

For odd j put P_j(t) = √2 T_j(t/√2), with T_j the Chebyshev polynomial of the first kind. Then P_1(t)=t, P_3(t)=2t³−3t, and the recurrence on odd indices has coefficient 2(t²−1) and constant coefficient −1. In particular P_j(5) is an increasing sequence of integers. Chebyshev composition gives P_i(P_j(t))=P_{ij}(t).

Thus the parameter at index k is t_k=P_{2k+1}(5), with x_k=P_{23(2k+1)}(5). Whenever k ≡ 3 mod 7, write u=P_{23(2k+1)/7}(5). Then x_k=P_7(u), so the explicit extra term Q from the 7 family applies even though the third term here has core 23. In fact (x_k−1)² < Q < x_k²−2. Both differences are polynomials in u−2 with positive coefficients. This excludes every index in this residue class, leaving six classes unresolved.

The exact finite check in [pell.py](../pell.py) records a witness (k,b,a) for k=1 through 29 in [intruders.csv](../intruders.csv). Each a²b³ lies strictly between (x_k−2)² and x_k²−2 and is not the middle square. No completeness conclusion for k=0 follows from that search.

**Update.** [The full check at k=0](../exact23.md) now establishes
consecutiveness independently of the limited scan in pell.py. It covers
all positive square and cube coefficients, including nonsquarefree ones.
