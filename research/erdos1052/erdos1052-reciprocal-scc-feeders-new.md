# A reciprocal sink can close to a prime-power terminal component

The capacity-valid reciprocal pair in
[`erdos1052-reciprocal-sink-capacity-new.md`](erdos1052-reciprocal-sink-capacity-new.md)
does not merely survive one more successor layer.  At its smallest displayed
example, `p=3`, `K=1`, and `r=29`, the pair extends to a strongly connected
set of nine genuine odd prime-power rows.  Every odd column except the
columns at 3 and 29 is filled exactly inside the set, the set has no odd
outflow, and its remaining external input is only

\[
 3^5\cdot29.
\]

Thus the original two-row deficit `3^12 29^2` is not an irreversible
resource demand.  Successor feedback recycles most of it.  Two further pure
feeder rows fill the remaining columns, but create two new simple columns
which cannot be supplied by the binary row.  This gives a concrete global
obstruction to a naive deficit descent, not a unitary perfect number.

The later layer section records a separate general constraint: the return row in
the Dirichlet construction necessarily emits at least `t` pairwise disjoint
cyclotomic factors.  Every prime in those factors is `1 mod p`, so none of
their rows can return a factor `p` directly.

## The initial reciprocal pair

Take

\[
 p=3,\qquad K=1,\qquad r=29,\qquad d=14,\qquad c=1,
 \qquad t=1,\qquad E=3.
\]

Then `ord_29(3)=28`, and the two rows have the exact factorisations

\[
\begin{aligned}
 3^{14}+1&=2\cdot5\cdot29\cdot16493,\\
 29^3+1&=2\cdot3^2\cdot5\cdot271.
\end{aligned}                                                    \tag{1}
\]

In the notation of the capacity note,

\[
 F=82465=5\cdot16493,
 \qquad G=1355=5\cdot271.
\]

The pair supplies `29` and `3^2` internally.  Its missing input is therefore

\[
 I=3^{14-2}29^{3-1}=3^{12}29^2,                         \tag{2}
\]

while its odd output to new columns is

\[
 O=5^2\cdot271\cdot16493.                               \tag{3}
\]

## Exact closure to a nine-row terminal SCC

The output in (3) forces the columns at 5, 271, and 16493.  Closing their
successors changes the exponent at 5: the row at 2749 supplies three more
copies, so the correct row is `5^5`, not the provisional row `5^2`.  The
resulting set of rows is

\[
 \mathcal B=
 \{3^{14},29^3,5^5,271,16493,17,2749,11,521\}.           \tag{4}
\]

All displayed bases are prime.  Their complete successor factorisations are

\[
\begin{array}{rcl}
3^{14}+1&=&2\cdot5\cdot29\cdot16493,\\
29^3+1&=&2\cdot3^2\cdot5\cdot271,\\
5^5+1&=&2\cdot3\cdot521,\\
271+1&=&2^4\cdot17,\\
16493+1&=&2\cdot3\cdot2749,\\
17+1&=&2\cdot3^2,\\
2749+1&=&2\cdot5^3\cdot11,\\
11+1&=&2^2\cdot3,\\
521+1&=&2\cdot3^2\cdot29.
\end{array}                                                    \tag{5}
\]

Consequently the total dyadic cost is

\[
 1+1+1+4+1+1+1+2+1=13.                                \tag{6}
\]

The odd outputs in (5) fill the columns at `5^5`, 11, 17, 271, 521,
2749, and 16493 exactly.  At the remaining two columns they provide

\[
 3^9\quad\hbox{and}\quad29^2
\]

against the row capacities `3^14` and `29^3`.  Hence the exact external
input is

\[
 I_{\mathcal B}=3^5\cdot29=7047,                         \tag{7}
\]

and there is no odd external output.  Multiplication of (5) gives the
physical-cut identity

\[
 \prod_{x\in\mathcal B}\left(1+\frac1x\right)
 =\frac{2^{13}}{3^5\cdot29}
 =\frac{8192}{7047},                                    \tag{8}
\]

which lies strictly between one and two.

The directed odd-payment graph on (4) is strongly connected.  Every row has
a path to the row at 3.  Conversely, the row at 3 pays 5, 29, and 16493;
these reach 521, 271, 2749, and 11, while 271 reaches 17.  Thus (4) is a
genuine prime-power terminal component with external input, rather than an
abstract composite-row ledger.

This calculation also identifies where the two-row deficit went.  For
example, the general forced layer `271` cannot pay 3 directly, but it pays

\[
 271\longrightarrow17\longrightarrow3^2.                \tag{9}
\]

Other returns come through 16493, `5^5`, 11, and 521.  A local argument
which charges all of (2) permanently to the exterior therefore cannot be
valid.

## Pure feeders and a saturated binary-seed obstruction

The two remaining inputs in (7) themselves have pure prime suppliers:

\[
 971+1=2^2\cdot3^5,
 \qquad
 463+1=2^4\cdot29.                                    \tag{10}
\]

Adjoining the rows 971 and 463 to `\mathcal B` produces a forward-closed
eleven-row set.  It has no odd outflow, total dyadic cost 19, and exact
external input

\[
 463\cdot971=449573.                                    \tag{11}
\]

Its abundance is correspondingly

\[
 \frac{2^{19}}{463\cdot971}=\frac{524288}{449573}.       \tag{12}
\]

Neither boundary column in (11) can be supplied by the binary row in a
unitary perfect completion of this exact fragment.

First,

\[
 \operatorname{ord}_{463}(2)=231
\]

is odd, so `463` never divides `2^a+1`.  Second,

\[
 \operatorname{ord}_{971}(2)=194=2\cdot97.              \tag{13}
\]

Thus `971 | 2^a+1` forces `a=97 mod 194`, in particular `a` is odd.
But odd `a` also gives `3 | 2^a+1`.  The 3-column is already filled exactly:
the component `\mathcal B` supplies `3^9`, and the row 971 supplies the
missing `3^5`.  A further binary copy of 3 would exceed the fixed capacity
14.  Hence 971 cannot be a binary seed root in any completion containing
these exact rows.

There is a further pure feeder

\[
 59263+1=2^7\cdot463.                                  \tag{14}
\]

After adjoining it, the external input is `59263*971=57544373`, the cost is
26, and

\[
 \operatorname{ord}_{59263}(2)=29631
\]

is odd.  The two remaining boundary columns 59263 and 971 therefore both
require odd external suppliers: 59263 is never a binary factor, and 971 is
excluded by the already saturated 3-column.

The simplest immediate pure parents do not remove this obstruction.  Exact
factorisation gives

\[
\begin{array}{rclcrcl}
2\cdot971-1&=&3\cdot647,
&\qquad&4\cdot971-1&=&11\cdot353,\\
2\cdot59263-1&=&5^2\cdot11\cdot431,
&&4\cdot59263-1&=&3^2\cdot26339.
\end{array}                                                   \tag{15}
\]

None is a prime power.  If `c>=3` and `2^c q-1` is an odd prime power,
then it is `7 mod 8`.  Its prime base is therefore `7 mod 8` and occurs to
an odd exponent.  For a prime `z=7 mod 8`, quadratic reciprocity gives
`(2/z)=1`, so `ord_z(2)` divides the odd integer `(z-1)/2`.  Such an
immediate pure parent is again not a binary seed base.  This does not rule
out a longer, branching, or mixed-cost completion; it only shows that the
first pure feeder step cannot terminate at the binary row.

The upward recurrences here are instances of the variable-cost unary chains
studied in
[`erdos1052-variable-unary-endpoint-new.md`](erdos1052-variable-unary-endpoint-new.md)
and
[`erdos1052-one-terminal-chain.md`](erdos1052-one-terminal-chain.md).
Their residue automata permit finite prefixes and do not supply a uniform
termination theorem.

## The return row always creates disjoint external layers

Return to the general construction.  Thus

\[
 v_p(r+1)=K,
 \qquad E=p^t,
 \qquad
 G=\frac{r^{p^t}+1}{2p^{K+t}}.                       \tag{16}
\]

Define

\[
 C_0=\frac{r+1}{2p^K}
\]

and, for `1<=j<=t`,

\[
 H_j=\frac{r^{p^j}+1}{r^{p^{j-1}}+1}
     =\Phi_{2p^j}(r),
 \qquad
 L_j=\frac{H_j}{p}.                                  \tag{17}
\]

Odd-prime lifting gives

\[
 v_p(r^{p^j}+1)=K+j,
\]

so `v_p(H_j)=1`.  Consequently every `L_j` is an odd integer coprime
to `p`, and telescoping (17) proves the exact factorisation

\[
 \boxed{G=C_0\prod_{j=1}^t L_j.}                     \tag{18}
\]

Each `L_j` is greater than one.  The `t+1` integers

\[
 C_0,L_1,\ldots,L_t
\]

are pairwise coprime after omitting a possible unit `C_0`.  Indeed a prime
divisor of `C_0` has order two at `r`.  If a prime `q` divides `L_j`, then
`q` divides `Phi_{2p^j}(r)` but not `2p^j`; the standard cyclotomic order
criterion therefore gives

\[
 \operatorname{ord}_q(r)=2p^j.                       \tag{19}
\]

The orders in (19) distinguish different indices and also distinguish them
from `C_0`.

In particular every prime `q | L_j` satisfies

\[
 q\equiv1\pmod {2p^j},
 \qquad q\equiv1\pmod p.                             \tag{20}
\]

These are genuinely external bases: they are neither `p` nor `r`.
Equation (18) therefore forces at least `t` distinct external columns in
the odd output of the return row.  Moreover, for every positive exponent
`e`,

\[
 q^e+1\equiv2\pmod p.                                \tag{21}
\]

Thus no row based at any prime emitted by the factors `L_j` can pay even
one copy of `p` directly.  Any contribution from these layers to the
missing `p`-column must use at least one further odd row.  At `p=3`,
`K=t=1`, and `r=29`, equations (17)--(18) give

\[
 C_0=5,
 \qquad L_1=271,
 \qquad G=5\cdot271,
\]

and the two-step return in (9) realises the permitted alternative.

This layer decomposition overlaps the cyclotomic coprimality method used in
[`erdos1052-width4-even-fixed-exponent.md`](erdos1052-width4-even-fixed-exponent.md),
but here it is applied to the moving return exponent in the reciprocal sink.

## Exact replay

The following short SymPy replay checks every primality, factorisation,
column valuation, dyadic cost, and order used above.

```python
from collections import Counter
from fractions import Fraction
from math import prod
from sympy import factorint, isprime, n_order

rows = {
    3: 14, 29: 3, 5: 5, 271: 1, 16493: 1,
    17: 1, 2749: 1, 11: 1, 521: 1,
}

expected = {
    3: {2: 1, 5: 1, 29: 1, 16493: 1},
    29: {2: 1, 3: 2, 5: 1, 271: 1},
    5: {2: 1, 3: 1, 521: 1},
    271: {2: 4, 17: 1},
    16493: {2: 1, 3: 1, 2749: 1},
    17: {2: 1, 3: 2},
    2749: {2: 1, 5: 3, 11: 1},
    11: {2: 2, 3: 1},
    521: {2: 1, 3: 2, 29: 1},
}

assert all(isprime(q) for q in rows)
assert all(factorint(q ** rows[q] + 1) == expected[q] for q in rows)

incoming = Counter(rows)
outgoing = Counter()
cost = 0
for q, e in rows.items():
    fac = factorint(q ** e + 1)
    cost += fac.pop(2)
    outgoing.update(fac)

assert cost == 13
assert incoming - outgoing == Counter({3: 5, 29: 1})
assert not (outgoing - incoming)

values = [q ** e for q, e in rows.items()]
assert Fraction(prod(x + 1 for x in values), prod(values)) == Fraction(2**13, 3**5 * 29)

assert factorint(971 + 1) == {2: 2, 3: 5}
assert factorint(463 + 1) == {2: 4, 29: 1}
assert factorint(59263 + 1) == {2: 7, 463: 1}
assert all(isprime(q) for q in (463, 971, 59263))

assert n_order(2, 463) == 231
assert n_order(2, 971) == 194
assert n_order(2, 59263) == 29631

assert factorint(2 * 971 - 1) == {3: 1, 647: 1}
assert factorint(4 * 971 - 1) == {11: 1, 353: 1}
assert factorint(2 * 59263 - 1) == {5: 2, 11: 1, 431: 1}
assert factorint(4 * 59263 - 1) == {3: 2, 26339: 1}
```

## Scope

The nine-row set is an exact terminal prime-power component, and the feeder
extensions are exact forward-closed prime-power fragments.  None includes a
binary row or balances every column of a unitary perfect number.  In
particular, the existence of the fragments does not prove that they embed in
any unitary perfect number, and the Dirichlet family is not promoted to a
family of such numbers.

What the example proves is narrower and negative: exact local capacities,
the physical-cut identity, strong connectivity, prime-power rows, and full
closure of all outgoing columns still do not force the original reciprocal
deficit to persist.  After the recycling, the unresolved problem is to
exclude all odd ancestor networks capable of funding the non-seedable
boundary while also meeting the global dyadic cost and binary-seed balance.
