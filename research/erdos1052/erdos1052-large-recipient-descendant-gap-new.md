# A giant simple recipient can reach repeated boundary columns

This note records an exact finite obstruction to a tempting use of the
almost-quadratic simple recipients in
[`erdos1052-funded-quadratic-recipient-new.md`](erdos1052-funded-quadratic-recipient-new.md).
In the example, the abundance of a giant simple recipient is very close to
one, while its simple descendant component has much larger abundance. The
component also transfers substantial
logarithmic mass into repeated columns while respecting every
simple receiving capacity visible in the component.

The example below is **not** a unitary-perfect number, a complete residual
ledger, or an asymptotic family.  It is an exact selected-closure counterexample
to a local inference.  The missing binary funding, repeated-row successors,
global column balance, dyadic budget, and abundance identity are listed
explicitly at the end.

## The giant primitive root

Put

\[
 q=3,
 \qquad e=16,
 \qquad r=21\,523\,361.
\]

Direct calculation gives

\[
 3^{16}+1=43\,046\,722=2r,                         \tag{1}
\]

and `r` is prime.  Since $3^{16}\equiv-1\pmod r$, the order of 3
modulo `r` divides 32 but does not divide 16.  As 32 is a power of two,

\[
 \operatorname{ord}_r(3)=32.                        \tag{2}
\]

Thus `r` is a primitive recipient in the plus layer $3^{16}+1$, and
(1) shows that its incoming valuation is exactly one.  It can therefore
be a simple receiving row without oversupply.  The donor row also has
dyadic cost one because

\[
 v_2(3^{16}+1)=1.                                   \tag{3}
\]

The root is already much larger than a quadratic local scale:

\[
 r>16^6.
\]

This numerical comparison is not an assertion about the binary exponent of
a unitary-perfect number; no binary exponent is specified in this fragment.

## Its exact selected descendant closure

The root successor factors as

\[
 r+1
 =21\,523\,362
 =2\cdot3\cdot7\cdot31\cdot61\cdot271.             \tag{4}
\]

Retain the five simple rows

\[
 \mathcal F=\{r,7,61,271,17\}
\]

and stop at the repeated boundary primes 3 and 31.  The complete successor
factorisations used inside this selected forest are

\[
\begin{aligned}
 r+1   &=2\cdot3\cdot7\cdot31\cdot61\cdot271,\\
 7+1   &=2^3,\\
 61+1  &=2\cdot31,\\
 271+1 &=2^4\cdot17,\\
 17+1  &=2\cdot3^2.                                  \tag{5}
\end{aligned}
\]

Every displayed simple column has exactly one incoming copy:

* `r` receives its one copy from $3^{16}+1$;
* 7, 61, and 271 receive one copy each from `r+1`;
* 17 receives one copy from `271+1`.

At the repeated boundary, 31 receives exactly two copies, one from `r+1`
and one from `61+1`.  It is therefore consistent within the selected
closure to give 31 exponent two, with its receiving column exactly filled.
The base 3 receives three copies, one from `r+1` and two from `17+1`.
These do not oversupply the proposed exponent 16; they leave thirteen
copies to be supplied from outside the selected closure.

The individual dyadic costs in the simple forest are

\[
 1,3,1,4,1,
\]

so its total cost is

\[
 C=10.                                                \tag{6}
\]

Its repeated output, with valuation multiplicity, is

\[
 O=3^3 31^2.                                         \tag{7}
\]

All internal simple columns cancel exactly, giving

\[
\begin{aligned}
 A_{\mathcal F}
 &=\left(1+\frac1r\right)
   \frac87\frac{62}{61}\frac{272}{271}\frac{18}{17}\\
 &=\frac{2^{10}3^3 31^2}{r}\\
 &=\frac{26\,569\,728}{21\,523\,361}\\
 &\approx1.2344599898.                                \tag{8}
\end{aligned}
\]

The contrast relevant to the proposed argument is sharp.  The giant root
by itself has abundance

\[
 1+\frac1r
 =1+4.646\ldots\times10^{-8},                       \tag{9}
\]

whereas its actual selected descendant closure has the fixed, non-negligible
abundance in (8). This single example illustrates why the root contribution
alone does not provide an immediately useful bound on descendant abundance.
It is not an asymptotic family and does not disprove an asymptotic implication;
such an implication would need an additional argument.

If the repeated donor row $3^{16}$ is adjoined to this group, then the
three returned copies leave non-self demand

\[
 b=16-3=13.                                          \tag{10}
\]

The group has total dyadic cost 11 and exports $31^2$.  Its exact group
identity is

\[
 \left(1+\frac1{3^{16}}\right)A_{\mathcal F}
 =\frac{2^{11}31^2}{3^{13}}.                         \tag{11}
\]

Thus an exterior or binary source supplying thirteen copies of 3 would
exactly fill the visible 3-column demand.  Equation (11) also shows why the
large root causes no local abundance contradiction: its mass is spent on
ten simple dyadic bits and the repeated output $3^3 31^2$, with the
positive component abundance accounting for the exact residual factor.

## The general cut and why it stops at repeated export

The selected-forest calculation is an instance of the standard component
cut, not a new global inequality.  Let $P$ be any set of simple primitive
recipients from $q^e+1$, retain their complete simple descendants until
the first repeated rows, and write

\[
 R=\prod_{r\in P}r,
 \qquad
 O=q^H O_{\rm ext},
\]

for the root product and repeated output, with $q\nmid O_{\rm ext}$.  If the retained forest has cost
`C` and abundance `A`, cancellation gives

\[
 A=\frac{2^Cq^H O_{\rm ext}}R.                       \tag{12}
\]

Suppose the binary group supplies $T$ copies of `q`.  Exact receiving
balance leaves at most $e-T$ copies of `q` for this selected forest, so

\[
 H\le e-T.
\]

Consequently

\[
\begin{aligned}
 \log O_{\rm ext}
 &=\log R-C\log2+\log A-H\log q\\
 &\ge\log R-C\log2-(e-T)\log q.                     \tag{13}
\end{aligned}
\]

Hence linear giant-root mass, sublinear descendant cost, and sublinear
unused capacity at `q` force linear logarithmic export to other repeated
columns.  They do not give a contradiction.  Formula (13) uses the same
cancellation-and-capacity mechanism as the full-forest cut in
[`erdos1052-carrier-component-circulation-new.md`](erdos1052-carrier-component-circulation-new.md);
it also combines the same cancellation mechanism as
[`erdos1052-funded-receiver-two-step-new.md`](erdos1052-funded-receiver-two-step-new.md)
with the primitive roots from
[`erdos1052-funded-layer-export-new.md`](erdos1052-funded-layer-export-new.md).

The explicit closure (4)--(8) shows the endpoint is genuine locally:
a tiny root-abundance contribution can coexist with exact simple capacities and
substantial repeated export.

## Exact limitations of the example

No unitary-perfect number is claimed.  The fragment leaves all of the
following unresolved.

1. **Binary funding.**  No exponent `a`, factorisation of $2^a+1$, or
   binary simple forest supplying the thirteen missing copies of 3 is
   constructed.  The phrase "binary source" after (11) is a conditional
   input, not an existence assertion.
2. **The repeated 31 row.**  The two shown inputs exactly fill a proposed
   exponent two at 31, but its successor is
   
   \[
   31^2+1=962=2\cdot13\cdot37.
   \]
   
   The rows and receiving columns forced by 13 and 37 are absent.  Expanding
   them can also create new collisions with rows already declared simple.
3. **The full 3 column.**  Only three of the sixteen required inputs are
   present.  Thirteen external inputs are missing; more than thirteen would
   instead oversupply the column.
4. **Other exterior inputs.**  A complete ledger must ensure that no omitted
   row supplies a second copy to any of the five rows declared simple.
5. **Dyadic budget.**  The selected simple closure already costs 10, the
   repeated $3^{16}$ row costs one, and the repeated $31^2$ row costs
   one.  No binary exponent or complete odd-row cost budget is supplied.
6. **Global abundance and all remaining rows.**  There is no global odd-row
   product identity, no closure of every repeated successor, and no proof
   that the complete odd abundance is the value required by a
   unitary-perfect number.

The example therefore does not weaken the almost-quadratic-recipient
dichotomy.  It identifies the missing next theorem precisely: one must
control the global supply and successor closure of the exterior repeated
boundary rows. Root size, root abundance, primitive status, and the actual simple
descendant closure do not provide that control by themselves.

## Independent arithmetic replay

The primality, order, and factorisation claims were checked independently
with PARI/GP using

```gp
r = 21523361;
isprime(r)
3^16 + 1 == 2*r
znorder(Mod(3,r))
factor(r+1)
factor(31^2+1)
```

which return `1`, `1`, `32`, the factorisation in (4), and
$2\cdot13\cdot37$, respectively.  The displayed cancellation identity
in (8) was also checked by exact integer reconstruction.
