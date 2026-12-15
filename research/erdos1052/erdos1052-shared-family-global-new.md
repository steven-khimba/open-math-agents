# Global closure forced by the `3^e -> 61` shared family

This note studies an embedding of the local family from
`erdos1052-two-receiver-shared-new.md` into a unitary perfect number.
It gives necessary conditions, not an embedding and not a
contradiction for arbitrary exponents.

Let the binary row be `2^a`.  Suppose the odd part contains

\[
 3^e,\qquad e=45m,\qquad m=122t+1\quad(t\ge0),             \tag{1}
\]

and suppose the single copy of `61` in `3^e+1` is the simple physical
row `61`.  Assume also that `7` and `19` are repeated receiving bases,
as in the shared-site family.  No assumption is made about the final
exponents at the other forced bases unless stated below.

## The unavoidable fixed rows

Since `m` is odd,

\[
 3^{45}+1\mid3^e+1.
\]

The exact factorisation is

\[
 3^{45}+1
 =4\cdot61\cdot7\cdot19\cdot31\cdot37\cdot271
       \cdot387631\cdot755551.                            \tag{2}
\]

All seven primes in

\[
 Q=\{7,19,31,37,271,387631,755551\}                       \tag{3}
\]

therefore occur as physical prime-power rows in the full number,
whether simple or repeated.  In fact odd-prime lifting gives

\[
 v_q(3^e+1)=1+v_q(m)\quad(q\in Q).                        \tag{4}
\]

The simple row `61` has `61+1=2·31`, so `31` receives one further
copy.  If `f_q=v_q(n)` is the final exponent, then

\[
 f_q\ge1+v_q(m)\quad(q\ne31),
 \qquad f_{31}\ge2+v_{31}(m).                             \tag{5}
\]

In particular `31` is repeated without an additional hypothesis.
The assumptions on the two receivers make `f_7,f_{19}\ge2` as well.

Together with `3^e` and the simple row `61`, (3) gives nine distinct
odd physical rows before any other supplier of `3` is counted.

The simple row `61` already has its unique supplier, namely `3^e`.
It therefore cannot also divide the binary seed `2^a+1`.  The order of
`2 mod 61` is exactly `60`: the residues at exponents `30,20,12` are
respectively `60,47,9 mod 61`, while `2^60=1 mod 61`.  Hence

\[
 \boxed{\ a\not\equiv30\pmod {60}.\ }                    \tag{5a}
\]

This seed restriction uses the simplicity of `61`; it would not hold
if another incoming copy made `61` repeated.

## None of the fixed rows can return `3` directly

Every odd prime `q` dividing `3^e+1`, for odd `e`, is `1 mod 3`.
Indeed `(-3)^e=1 mod q`, so `-3` has odd order modulo `q`.  Hence

\[
 \left(\frac{-3}{q}\right)=1.
\]

Quadratic reciprocity gives
`(-3/q)=(q/3)`, and therefore `q=1 mod 3`.  This also holds for `31`,
the output of the row `61`.  Consequently

\[
 q^{f_q}+1\equiv2\pmod3\quad(q\in Q),
 \qquad61+1\equiv2\pmod3.                                \tag{6}
\]

The origin successor `3^e+1` is also prime to `3`.  Thus none of the
nine fixed rows supplies even one copy of `3` directly.  Any odd
return to `3^e` must use at least one additional physical row, possibly
in a simple descendant tree of one of the fixed rows.

## Exact dyadic budget of the fixed closure

The origin row has dyadic cost two, because `e` is odd, and the row
`61` has cost one.  For an odd prime `q`,

\[
 v_2(q^f+1)=
 \begin{cases}
  1,&f\text{ even},\\
  v_2(q+1),&f\text{ odd}.
 \end{cases}                                               \tag{7}
\]

Define the parity excess

\[
 E_Q=
 2[2\nmid f_7]+[2\nmid f_{19}]+4[2\nmid f_{31}]
 +3[2\nmid f_{271}]+3[2\nmid f_{387631}]
 +4[2\nmid f_{755551}],                                    \tag{8}
\]

where a bracket is one when its condition holds.  The base `37`
contributes no excess because `v_2(37+1)=1`.  The coefficients in (8)
are exactly `v_2(q+1)-1`; explicitly they are

\[
 2,1,4,0,3,3,4
\]

in the order displayed in (3).  Therefore the nine fixed rows consume
exactly

\[
 C_{\rm fixed}=10+E_Q                                    \tag{9}
\]

units of the total odd dyadic cost `a+1`.  This uses arbitrary final
exponents `f_q`; no parity choice has been imposed.

## Binary supply versus an additional large supplier

The binary row supplies

\[
 b:=v_3(2^a+1)=
 \begin{cases}
  0,&a\text{ even},\\
  1+v_3(a),&a\text{ odd}.
 \end{cases}                                               \tag{10}
\]

copies of `3`.  If `e\le b`, then `a` is odd and

\[
 3^{e-1}\mid a,
 \qquad a\ge3^{e-1}.                                     \tag{11}
\]

This is already an exponential lower bound on the binary exponent.

Now suppose `e>b`.  The remaining `e-b` copies must come from odd
physical rows outside the nine fixed rows, by (6).  Their total
dyadic cost, and hence their number, is at most

\[
 R=a+1-C_{\rm fixed}=a-9-E_Q.                            \tag{12}
\]

In particular `R\ge1`, so

\[
 a\ge10+E_Q.                                             \tag{13}
\]

By pigeonhole, one additional supplier row `y=p^u` satisfies

\[
 h:=v_3(y+1)
 \ge\left\lceil\frac{e-b}{a-9-E_Q}\right\rceil.          \tag{14}
\]

It necessarily has `p=2 mod 3` and odd `u`.  Since it is an odd row,
`2·3^h` divides `y+1`, and hence

\[
 \boxed{\quad
 y\ge2\cdot3^{\left\lceil(e-b)/(a-9-E_Q)\right\rceil}-1.
 \quad}                                                   \tag{15}
\]

Equivalently, if every additional supplier of `3` is at most `Y`,
then

\[
 e\le b+(a-9-E_Q)
 \left\lfloor\log_3\frac{Y+1}{2}\right\rfloor.           \tag{16}
\]

Equations (11) and (15) are unconditional alternatives under the
embedding hypotheses (1)--(5); they allow arbitrary exponents at all
forced recipient bases.

## Placement of the `3` origin in the component graph

There is a separate dichotomy from the contracted repeated-origin
graph.  If the strongly connected component containing `3^e` has no
internal return to `3`, its exterior input contains the full factor
`3^e`.  The component input is at most the binary transfer
`D_{2^a}`, and `D_{2^a}\le2^a+1`.  Therefore

\[
 3^e\le D_{2^a}\le2^a+1,
 \qquad
 a\ge\left\lceil\log_2(3^e-1)\right\rceil
 >e\log_2 3-1.                                           \tag{17}
\]

For `e=45(122t+1)`, this gives

\[
 a>45(122t+1)\log_2 3-1.                                \tag{18}
\]

If (17) does not apply, the component has an internal return to `3`.
No fixed row in (3) can make that return directly by (6), so the return
path contains an additional supplier of the kind counted in
(12)--(15).  This remains true if the supplier is a simple descendant
inside one of the seven forced rows' groups.

## What this does and does not close

The local vanishing-abundance family cannot be embedded invisibly.  It
forces seven named recipient rows, at least ten units of fixed dyadic
cost, and either an exponentially large binary exponent or an
additional quantitatively large supplier of `3`.  Odd final exponents
at the named recipients increase the fixed cost by the exact amount
in (8).

These conclusions still do not exclude every embedding.  The bound in
(15) can be small when `a` is large compared with `e`, and a single
large odd row can supply all missing copies of `3`.  The argument does
not control the other factors of `(3^e+1)/(4·61)`, the successor
factors of the seven named rows, or the ancestry supplying `3^e`.
Closing the family requires an additional bound on such a supplier or
a downstream abundance/cost contradiction.  Treating the local ledger
as a unitary perfect number would be invalid.
