# Exact fixed-row closure in the `3^e -> 61` shared family

This note continues `erdos1052-shared-family-global-new.md` and
`erdos1052-shared-family-primitive-new.md`.  It gives an exact closure
calculation at the seven fixed primes.  The calculation first allows their
final exponents to be arbitrary; the original shared family then adds the
essential hypotheses that `7` and `19` are repeated.  Under those original
hypotheses, two of the three low-binary-valuation cases cannot close and
force a return edge from outside the fixed set.  Only the remaining case
closes uniquely, and its explicit children must receive further outside
input.  These are global necessary conditions, not a contradiction for the
whole family.

Put

\[
 e=45m,\qquad m=122t+1,
\]

and suppose that the simple row selected by the local family is `61`.  Write

\[
 Q=\{7,19,31,37,271,387631,755551\},\qquad
 P=\prod_{q\in Q}q.                                      \tag{1}
\]

Throughout the exact calculation assume

\[
 \gcd(m,P)=1.                                             \tag{2}
\]

The root `3^e` then supplies exactly one copy of every prime in `Q`, and
the simple row `61` supplies one further copy of `31`.

Call the system **closed at `Q`** if, apart from the root `3^e`, the binary
row, the simple row `61`, and rows whose bases lie in `Q`, no odd row
supplies any prime in `Q`.  Rows outside `Q` may still exist and may receive
edges from `Q`; closure only forbids them from feeding back into `Q`.

## The exact transfer rule

For distinct `q,r in Q`, let `2d=ord_r(q)` when `q^d=-1 mod r`, and put
`c=v_r(q^d+1)`.  Then LTE gives

\[
 v_r(q^f+1)=
 \begin{cases}
 c+v_r(f/d),&d\mid f\text{ and }f/d\text{ is odd},\\
 0,&\text{otherwise}.
 \end{cases}                                               \tag{3}
\]

The nonzero pairs `(d,c)` are

\[
\begin{array}{c|rrrrrrr}
q\backslash r&7&19&31&37&271&387631&755551\\ \hline
19&(3,3)&&&(18,1)&(15,1)&&(377775,1)\\
31&(3,2)&(3,1)&&(2,1)&&(12921,1)&(75555,1)\\
37&&(1,1)&(3,1)&&&(193815,1)&\\
271&(3,1)&&(5,1)&&&&\\
387631&(1,1)&(3,1)&&(18,1)&(135,1)&&(377775,1)\\
755551&(1,1)&&&(3,1)&(15,1)&&
\end{array}                                                \tag{4}
\]

and the row `7` has no internal target in `Q`.

The binary row can supply only `19` or `37` among the primes in `Q`:

\[
\begin{array}{c|cc}
r&\operatorname{ord}_r(2)&2^a\equiv-1\pmod r\\ \hline
19&18&a=9s,\ s\text{ odd},\\
37&36&a=18s,\ s\text{ odd}.
\end{array}                                                \tag{5}
\]

All the other orders are odd.  Moreover

\[
 v_{19}(2^9+1)=v_{37}(2^{18}+1)=1,                        \tag{6}
\]

so LTE identifies exactly when the binary contribution is one.

## A rigorous finite reduction

Let `f_q` be the final exponent at `q in Q` and put
`F=max_{q in Q} f_q`.  In each of the three cases considered below the
binary contribution to a member of `Q` is at most one.  Formula (3), with
the root and `61` contributions included, gives the deliberately coarse
bounds

\[
\begin{array}{rcl}
f_7&\le&9+5\log_7F,\\
f_{19}&\le&5+3\log_{19}F,\\
f_{31}&\le&4+2\log_{31}F,\\
f_{37}&\le&6+4\log_{37}F,\\
f_{271}&\le&4+3\log_{271}F,\\
f_{387631}&\le&3+2\log_{387631}F,\\
f_{755551}&\le&4+3\log_{755551}F.
\end{array}                                                \tag{7}
\]

Every right side is below `F` at `F=30`, and its derivative is below one
there and thereafter.  Hence `F>=30` is impossible, and

\[
 \boxed{F\le29.}                                           \tag{8}
\]

This makes the remaining calculation elementary.  The large thresholds in
(4) first give

\[
 f_{387631}=f_{755551}=1.                                  \tag{9}
\]

`erdos1052-fixed-closure-replay.py` independently checks the order/LTE
table and enumerates the bounded systems after these reductions. The
replay does not prove the preceding bound `F≤29` or an unrestricted
unitary-perfect-number statement.

Only the edge `19 -> 271`, with threshold `15`, remains capable of changing
`f_{271}`, so

\[
 f_{271}\in\{1,2\}.                                       \tag{10}
\]

It follows that the `271 -> 31` threshold `5` is inactive.  Consequently

\[
 f_{31}=2+[f_{37}\in\{3,9,15,21,27\}].                    \tag{11}
\]

These observations prove the following three conclusions without a search.

## The closure trichotomy

### 1. No binary input to `19` or `37`

Here (11) and the `37` equation give

\[
 f_{37}=1+[f_{19}=18]+[f_{31}=2].                         \tag{12}
\]

If `f_31=2`, then `f_37` is `2` or `3`; the latter activates (11), a
contradiction.  Thus `f_37=2` and `f_19` is not `18`.  If `f_31=3`, then
(11) requires `f_37>=3`, whereas (12) gives `f_37<=2`, again a
contradiction.  The remaining equations now determine every exponent:

\[
 \boxed{(f_7,f_{19},f_{31},f_{37},f_{271},f_{387631},
 f_{755551})=(3,1,2,2,1,1,1).}                            \tag{13}
\]

This is a fixed point only for the broader arithmetic calculation.  The
original shared family requires `19` to be repeated.  Therefore (13) is
inadmissible there, and closure at `Q` is impossible:

\[
 \boxed{\text{if the binary row supplies neither }19\text{ nor }37,
 \text{ an outside odd row must supply a prime in }Q.}     \tag{13a}
\]

### 2. Exactly one binary copy enters `19`

This is the congruence condition

\[
 a=9s,\qquad s\text{ odd},\qquad19\nmid s.                \tag{14}
\]

The proof above is unchanged except for one added copy at `19`, and gives

\[
 \boxed{(f_7,f_{19},f_{31},f_{37},f_{271},f_{387631},
 f_{755551})=(3,2,2,2,1,1,1).}                            \tag{15}
\]

This vector is compatible with the original requirements that `7` and `19`
are repeated.  Further closure consequences are derived below from its
explicit children.

### 3. Exactly one binary copy enters `37`

This is

\[
 a=18s,\qquad s\text{ odd},\qquad37\nmid s.               \tag{16}
\]

Now the analogue of (12) is

\[
 f_{37}=2+[f_{19}=18]+[f_{31}=2].                         \tag{17}
\]

If `f_31=2`, then `f_37=3` or `4`.  The value `3` activates (11), while
the value `4` requires `f_19=18`; but in that case the `19` equation has
right side only `1`, a contradiction.  If `f_31=3`, equations (11) and
(17) force `f_37=3` and `f_19=18`.  The `19` equation then has right side
`1+1+1=3`, supplied by the root, `31^3`, and `37^3`, again a
contradiction.

Therefore in this binary congruence class the system cannot be closed:

\[
 \boxed{\text{some odd row with base outside }Q\text{ must supply a
 prime in }Q.}                                             \tag{18}
\]

This is a genuine return-edge obstruction for every `e` satisfying (1)--(2)
and every `a` satisfying (16).  It does not assert nonexistence of the full
unitary perfect number: an already-forced primitive-layer row may provide
the required outside input.

## Explicit children in the two arithmetic fixed points

The unique vector (13) has the exact outgoing factorizations

\[
\begin{array}{rcl}
7^3+1&=&2^3\cdot43,\\
19+1&=&2^2\cdot5,\\
31^2+1&=&2\cdot13\cdot37,\\
37^2+1&=&2\cdot5\cdot137,\\
271+1&=&2^4\cdot17,\\
387631+1&=&2^4\cdot7\cdot3461,\\
755551+1&=&2^5\cdot7\cdot3373.
\end{array}                                                \tag{19}
\]

Thus the seven distinct rows

\[
 5,13,17,43,137,3373,3461                                \tag{20}
\]

occur in the broader closed fixed point (13), which is excluded by the
repeated-`19` hypothesis of the original shared family.  In the admissible
closed case (15), replace the second line of (19) by

\[
 19^2+1=2\cdot181,                                        \tag{21}
\]

so the eight distinct outside rows are

\[
 5,13,17,43,137,181,3373,3461.                            \tag{22}
\]

These eight rows are all disjoint from the support of
`T=(3^e+1)/(4*61)`.  The primes `5,17,137,3461` are `2 mod 3`, whereas
every odd prime divisor of `3^e+1` is `1 mod 3`.  The orders of `3` at
`13,181,3373` are respectively `3,45,281`, all odd, so no power of `3`
is `-1` there.  Finally `ord_43(3)=42`; divisibility of `3^e+1` by `43`
would require `21 | e`, hence `7 | m`, contrary to (2).

Closure at `Q` forces three of these child rows to be repeated.  Namely

\[
 13\equiv181\equiv3373\equiv-1\pmod7,                    \tag{22a}
\]

so each of their final exponents must be even.  In addition
`ord_37(3373)=4`; an exponent congruent to `2 mod 4` would make the
`3373` row supply `37`.  Therefore

\[
 f_{13}\ge2,\qquad f_{181}\ge2,\qquad4\mid f_{3373}.      \tag{22b}
\]

Together with `f_7=3` and `f_19=f_31=f_37=2`, this exhibits seven
distinct repeated odd bases.  The rows displayed before (22) supply only
one copy of each of `13,181,3373`.  They cannot receive the missing copies
from the binary or root rows: the orders of `2` there are `12,180,1124`,
whose half-orders are even while `a` is odd, and the orders of `3` are the
odd numbers just listed.  Thus odd rows outside the root, `61`, and `Q`
must collectively supply at least one further copy of `13`, one of `181`,
and three of `3373`.  These suppliers may be among the other child rows;
this valuation statement alone does not force three new physical bases.

The missing copy of `181` has a useful localisation inside the forced child
set.  The bases `5,13,43` have odd order modulo `181`, so they never supply
`181`.  The remaining half-order conditions are

\[
\begin{array}{c|rrrr}
q&17&137&3373&3461\\ \hline
f_q\pmod {\operatorname{ord}_{181}(q)}
 &18\pmod {36}&45\pmod {90}&90\pmod {180}&10\pmod {20}.
\end{array}                                                \tag{22c}
\]

The first three alternatives simultaneously make the same row feed a
member of `Q`: respectively `37`, `31`, and `37`.  They are forbidden by
closure.  Therefore

\[
 \boxed{\text{either }f_{3461}\equiv10\pmod {20},
 \text{ or a row outside the eight children supplies }181.} \tag{22d}
\]

The first alternative is genuinely compatible with closure at its least
value `f_3461=10`; (22d) is a localisation dichotomy, not another
contradiction.

## A ninth-input or enormous-binary dichotomy

The admissible closed case has a stronger one-layer consequence.  Let

\[
 C=\{5,13,17,43,137,181,3373,3461\}.                     \tag{22e}
\]

Assume, in addition to closure at `Q`, that no odd row with base outside
`{3,61} union Q union C` supplies a prime in `C`.  The root supplies none
of `C`, and the fixed rows supply exactly one initial copy of each member
of `C`.  Since `a` is odd, the binary row can supply only `43` in `C`:
the half-orders of `2` at the other seven bases are even, whereas the
half-order at `43` is `7`.  Put

\[
 K=v_{43}(2^a+1).                                        \tag{22f}
\]

Thus `K=0` unless `a=7 mod 14`, and in the latter case LTE gives

\[
 K=1+v_{43}(a/7).                                        \tag{22g}
\]

The extra copies required at `3373` cannot come cheaply from inside `C`.
For `q=5,13,17,137,181`, one has

\[
 \operatorname{ord}_{3373}(q)=3372,qquad
 v_{3373}(q^{1686}+1)=1.                                 \tag{22h}
\]

The order at `43` is `1124`, but an exponent `562` times an odd number is
`2 mod 4` and therefore makes the same `43` row supply `37`; closure at
`Q` forbids it.  Finally `ord_3373(3461)=843` is odd.  Since (22b) needs
three copies beyond the fixed parent, absence of an outside input implies
that at least one of the five possible internal donors has reached its
half-order:

\[
 F':=\max_{q\in C\setminus\{43\}}f_q\ge1686.             \tag{22i}
\]

This large exponent can only be driven by a huge binary valuation.  Put
`F=max_{q in C} f_q`.  The internal half-order table and LTE give the
coarse simultaneous bounds

\[
\begin{array}{rcl}
f_5&\le&7+5\log_5F,\\
f_{13}&\le&7+6\log_{13}F,\\
f_{17}&\le&7+6\log_{17}F,\\
f_{43}&\le&K+4+3\log_{43}F,\\
f_{137}&\le&8+7\log_{137}F,\\
f_{181}&\le&5+4\log_{181}F,\\
f_{3373}&\le&7+6\log_{3373}F,\\
f_{3461}&\le&5+4\log_{3461}F.
\end{array}                                                \tag{22j}
\]

Every non-`43` line in (22j) is at most `8+7 log_5 F`.  Hence (22i)
gives

\[
 1686\le8+7\log_5F,
 \qquad F\ge5^{1678/7}>5^{239}.                           \tag{22k}
\]

At `F=1686`, the common non-`43` bound is already below `F`, and its
derivative is below one thereafter.  Thus the overall maximum in (22k)
must occur at `43`: `F=f_43`.  Also
`4+3 log_43 F <= F/2` at `F=1686` and thereafter.  The `43` line in
(22j) therefore gives

\[
 K\ge\frac F2>\frac{5^{239}}2.                            \tag{22l}
\]

Since `5^239` is odd, integrality and (22g) imply

\[
 v_{43}(a/7)=K-1\ge\frac{5^{239}-1}{2}.                  \tag{22m}
\]

Combining this with the factor `9` in (14) gives the explicit dichotomy

\[
 \boxed{
 \begin{array}{l}
 \text{either an odd row outside }\{3,61\}\mathbin\cup Q\mathbin\cup C
       \text{ supplies a prime in }C,\\
 \text{or }63\cdot43^{(5^{239}-1)/2}\mid a.
 \end{array}}                                             \tag{22n}
\]

The second branch is not declared impossible.  It records the scale at
which the binary row would have to replace every ninth-row input into the
forced child set.

There is also a sharper multiplicity statement before that scale.  If all
five exponents at `5,13,17,137,181` are below `1686*3373`, each active row
in (22h) supplies exactly one copy of `3373`.  Thus, in the no-outside-input
branch, at least three of those five exponents are at least `1686`.

The dyadic ledger gives the same useful constant bound in both arithmetic
fixed points.  The root and simple row cost `2+1` units.  The seven rows in
(13) cost `20` units and their seven distinct children cost at least `7`;
the seven rows in (15) cost `19` units and their eight children cost at
least `8`.  Hence

\[
 \boxed{a+1\ge30,\qquad a\ge29.}                          \tag{23}
\]

The primitive-layer count sharpens (23) substantially in the admissible
case.  The support of `T` has at least `tau(e)+1` bases.  Relative to one
dyadic unit for each such base, the fixed vector (15) has parity excess

\[
 E_Q=2+3+3+4=12.                                         \tag{24}
\]

The root and `61` cost three units, and the eight children in (22) are
disjoint from `T`.  Consequently

\[
 a+1\ge3+(\tau(e)+1)+12+8=\tau(e)+24,
 \qquad \boxed{a\ge\tau(e)+23.}                          \tag{25}
\]

Condition (14) also says that `a` is an odd multiple of `9`; in particular
(25) implies `a>=45`.

There is a corresponding improvement in the capacity for supplying the
missing copies of `3`.  Put

\[
 b=v_3(2^a+1)=1+v_3(a),                                  \tag{26}
\]

where (14) makes `a` odd.  Of the eight forced children, only
`5,17,137,3461`, the four bases that are `2 mod 3`, can supply `3`.
After the forced cost `tau(e)+24`, the number of further rows is at most
`a-tau(e)-23`.  Hence at most

\[
 4+(a-\tau(e)-23)=a-\tau(e)-19                           \tag{27}
\]

odd rows can supply `3`.  If `e>b`, the denominator in (27) is positive
and some odd row `y` therefore satisfies

\[
 \boxed{
 v_3(y+1)\ge
 \left\lceil\frac{e-b}{a-\tau(e)-19}\right\rceil,
 \qquad
 y\ge2\cdot3^{\left\lceil(e-b)/(a-\tau(e)-19)\right\rceil}-1.
 }                                                        \tag{28}
\]

The separation from `T` used in (25) is special to the admissible vector
(15) and hypothesis (2); it should not be inferred for arbitrary children
of arbitrary primitive-layer rows.

## Limit

Higher binary valuations at `19` or `37`, or a factor of `m` lying in `Q`,
alter the base vector and are not covered by the exact trichotomy.  More
importantly, (13a) and (18) force returns from outside the fixed set but do
not force a new physical row beyond all rows already known from `T`.
Closing that remaining possibility requires combining the return-edge
requirements with the primitive-layer rows or a global component cut.
