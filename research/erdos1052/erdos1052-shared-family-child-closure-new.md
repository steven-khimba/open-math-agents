# A second closure step in the `3^e -> 61` shared family

Assume the admissible closed case of
`erdos1052-shared-family-fixed-closure-new.md`. Thus

\[
 (f_7,f_{19},f_{31},f_{37},f_{271},f_{387631},f_{755551})
 =(3,2,2,2,1,1,1),                                      \tag{1}
\]

the binary exponent is `a=9s`, with `s` odd and `19` not dividing `s`,
and the fixed rows force the eight distinct bases

\[
 C=\{5,13,17,43,137,181,3373,3461\}.                    \tag{2}
\]

Each member of `C` receives exactly one copy from the rows in (1). None
divides `3^e+1`, and `61+1=2*31`, so neither the root nor the row `61`
supplies a member of `C`.

This note proves the following necessary alternative. Either an odd row
with base outside

\[
 \{3,61\}\mathbin\cup Q\mathbin\cup C
\]

supplies a member of `C`, or

\[
 \boxed{\quad
  v_{43}(2^a+1)>\frac{5^{239}}2,
  \qquad
  63\cdot43^{(5^{239}-1)/2}\mid a.
 \quad}                                                   \tag{3}
\]

This is a finite-closure obstruction, not a contradiction for the whole
family.

## Binary input to the child set

The orders of two at the eight bases are

\[
\begin{array}{c|rrrrrrrr}
r&5&13&17&43&137&181&3373&3461\\ \hline
\operatorname{ord}_r(2)&4&12&8&14&68&180&1124&3460.
\end{array}                                               \tag{4}
\]

Since `a` is odd, only `43` can receive binary input. Put

\[
 b=v_{43}(2^a+1).                                        \tag{5}
\]

If `b>0`, then `a=7u` for an odd integer `u`. Since
`v_43(2^7+1)=1`, LTE gives

\[
 b=1+v_{43}(u)=1+v_{43}(a).                              \tag{6}
\]

Together with `9 | a`, this will give the divisibility in (3).

## Exact transfers within `C`

For distinct `q,r` in `C`, record `(d,c)` when
`ord_r(q)=2d` and `c=v_r(q^d+1)`. The nonzero pairs are

\[
\begin{array}{c|rrrrrrrr}
q\backslash r&5&13&17&43&137&181&3373&3461\\ \hline
5&&(2,1)&(8,1)&(21,1)&(68,1)&&(1686,1)&\\
13&(2,1)&&(2,1)&&(68,1)&&(1686,1)&(865,1)\\
17&(2,1)&(3,1)&&&(34,1)&(18,1)&(1686,1)&(1730,1)\\
43&(2,2)&(3,1)&(4,1)&&(68,1)&&(562,1)&\\
137&(2,1)&(6,1)&&(7,1)&&(45,1)&(1686,1)&(865,1)\\
181&&(1,1)&(8,1)&&(34,1)&&(1686,1)&(1730,1)\\
3373&(2,1)&(6,1)&(8,1)&(21,1)&(68,1)&(90,1)&&\\
3461&&&(8,1)&&(34,1)&(10,1)&&
\end{array}                                               \tag{7}
\]

LTE says that a displayed pair contributes

\[
 v_r(q^f+1)=c+v_r(f/d)                                   \tag{8}
\]

when `d` divides `f` with odd quotient, and contributes zero otherwise.

Assume now that no odd row outside the displayed fixed rows and `C`
supplies a member of `C`. Let

\[
 F=\max_{r\in C}f_r.
\]

For a target other than `43`, summing the actual baseline constants in
(7), together with its one fixed input, gives at most eight. There are at
most seven logarithmic valuation terms. Hence

\[
 f_r\le8+7\log_5F\qquad(r\in C,\ r\ne43).                \tag{9}
\]

Only `5`, `137`, and `3373` can feed `43`; their baseline constants are
one. Including the fixed input and the binary input gives

\[
 f_{43}\le b+4+3\log_{43}F.                              \tag{10}
\]

These deliberately coarse estimates permit every internal edge at once.

## The repeated row `3373`

Closure at `Q` already proves `4 | f_3373`: the base is `-1 mod 7`, so
its exponent must be even, and `ord_37(3373)=4` excludes an exponent
congruent to two modulo four. Its fixed parent supplies only one copy of
`3373`. The binary and root rows supply none. Hence at least one row in
`C` must supply another copy under the present no-outside-input
assumption.

The `3373` column of (7) shows that the internal thresholds are `1686`,
apart from the threshold `562` at the row `43`. The latter cannot occur:
if `f_43/562` is odd, then

\[
 f_{43}/2=281(f_{43}/562)
\]

is odd. Since `ord_37(43)=4`, that row would supply `37`, contrary to
closure at `Q`. Thus a non-`43` row has exponent at least `1686`.
Equation (9) now gives

\[
 1686\le8+7\log_5F,
 \qquad F>5^{239}.                                       \tag{11}
\]

For `F>=1686`, the right side of (9) is strictly smaller than `F`.
Consequently the maximum is attained at `43`, so `F=f_43`. Also

\[
 4+3\log_{43}F\le F/2
\]

throughout this range. Equation (10) therefore implies

\[
 b\ge F/2>5^{239}/2.                                    \tag{12}
\]

As `b` is an integer and `5^239` is odd,
`b-1 >= (5^239-1)/2`. Equation (6) yields the power of `43` in (3),
while `7 | a` from the binary input and `9 | a` from the fixed-`Q`
case give `63 | a`. This proves the alternative.

## Scope

The conclusion does not exclude the exceptional binary valuation in (3),
and the required outside input in the other branch could come from a
primitive-layer row already forced elsewhere in the family. The argument
also depends on exact closure at `Q`, on `gcd(m,P)=1`, and on the
exact-one binary input to `19`. Higher binary valuations or outside
returns to `Q` require a different closure calculation.
