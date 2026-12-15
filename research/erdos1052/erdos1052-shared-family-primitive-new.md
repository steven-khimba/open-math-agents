# Primitive-layer cost in the `3^e -> 61` shared family

This note sharpens the global closure bounds in
`erdos1052-shared-family-global-new.md`.  The result is a necessary
dyadic-cost and supplier-capacity bound, not a contradiction for every
exponent.

Assume

\[
 e=45m,\qquad m=122t+1\quad(t\ge0),
 \qquad T=\frac{3^e+1}{4\cdot61}.                         \tag{1}
\]

The exponent is odd, `m≡1 mod 61`, and `61` is the simple row selected
in the local family.

## One distinct output prime for every divisor layer

For every divisor `d|e` with `d>1`, Bang--Zsigmondy applied to
`3^{2d}-1` gives an odd prime `p_d` whose order for the base `3` is
exactly `2d`.  There is no exceptional case: `d` is odd, so `2d≥6`,
and the exceptional triple at index six has base `2`, not `3`.
Consequently

\[
 p_d\mid3^d+1\mid3^e+1,
 \qquad p_d\equiv1\pmod {2d}.                             \tag{2}
\]

Primes belonging to different `d` are distinct because their orders
are distinct.  The layer `d=1` has no odd primitive prime, and the
layer `d=5` is exactly the removed prime `61`, since
`ord_{61}(3)=10`.  All the other layer primes divide `T`.  A generic
one-prime-per-layer count would therefore give `tau(e)-2` primes.

The fixed factorisation at layer `45` improves four of those layers.
The exact order assignments are

\[
 \begin{array}{c|c}
 d&\text{primes of order }2d\\ \hline
 3&7\\
 9&19,37\\
 15&31,271\\
 45&387631,755551.
 \end{array}                                               \tag{3}
\]

Thus four generic layer primes are replaced by seven distinct fixed
primes, adding three to the count.  Consequently

\[
 \boxed{\quad \omega(T)\ge\tau(e)+1.\quad}                \tag{4}
\]

There is also a strengthened size form.  Primitive primes at every
other layer order are distinct from the seven displayed primes, so

\[
 \begin{split}
 &(7\cdot19\cdot31\cdot37\cdot271\cdot387631\cdot755551)
 \prod_{\substack{d\mid e\\
 d\notin\{1,3,5,9,15,45\}}}(2d+1)\\
 &\hspace{35mm}\le\operatorname{rad}(T)\le T.
 \end{split}                                               \tag{5}
\]

## Global dyadic cost

In any unitary-perfect-number embedding, every prime in `T` has its
own physical prime-power row and costs at least one dyadic unit.  The
origin row `3^e` costs two units and the simple row `61` costs one.
Thus

\[
 a+1\ge3+\omega(T)\ge\tau(e)+4,
\]

or equivalently

\[
 \boxed{\quad a\ge\tau(e)+3.\quad}                       \tag{6}
\]

This conclusion does not require the layer primes to be repeated.  A
simple layer prime still contributes one physical row and at least one
dyadic unit.

Every odd prime divisor of `3^e+1` is `1 mod 3`, as proved in the
global-closure note.  Hence none of the primitive-layer rows directly
supplies `3`, regardless of its final exponent.  If the binary row
does not supply all `e` copies of `3`, at least one further physical
supplier is distinct from the origin, `61`, and every prime counted in
`T`.  In that case

\[
 \boxed{\quad a\ge\tau(e)+4.\quad}                       \tag{7}
\]

## Sharpening the supplier-capacity denominator

Let `f_q` be the final exponent at the seven fixed bases and retain the
parity excess from the global-closure note,

\[
 E_Q=
 2[2\nmid f_7]+[2\nmid f_{19}]+4[2\nmid f_{31}]
 +3[2\nmid f_{271}]+3[2\nmid f_{387631}]
 +4[2\nmid f_{755551}].                                    \tag{8}
\]

The seven fixed primes account for seven members of
`supp(T)`.  Equation (4) therefore forces at least

\[
 K_e:=\tau(e)-6                                           \tag{9}
\]

additional prime rows outside that fixed list.  Before counting any
row which supplies `3`, the forced dyadic cost is at least

\[
 C_{\rm forced}\ge10+E_Q+K_e.                            \tag{10}
\]

Let

\[
 b=v_3(2^a+1)=
 \begin{cases}
 0,&a\text{ even},\\
 1+v_3(a),&a\text{ odd}.
 \end{cases}
\]

If `e>b`, the number of remaining physical rows which can supply the
missing copies of `3` is at most their remaining dyadic budget

\[
 R_e=a+1-(10+E_Q+K_e)
    =a-\tau(e)-3-E_Q.                                     \tag{11}
\]

Thus `R_e≥1`, so

\[
 a\ge\tau(e)+4+E_Q.                                      \tag{11a}
\]

By pigeonhole, some additional odd row `y` satisfies

\[
 \boxed{\quad
 v_3(y+1)\ge
 \left\lceil\frac{e-b}{a-\tau(e)-3-E_Q}\right\rceil,
 \qquad
 y\ge
 2\cdot3^{\left\lceil(e-b)/(a-\tau(e)-3-E_Q)\right\rceil}-1.
 \quad}                                                   \tag{12}
\]

This improves the previous denominator whenever `tau(e)>6`; at the
base exponent `e=45`, both have `K_e=0`.  It remains valid for
arbitrary final exponents at every forced output prime.

## Restriction on the odd part of the exponent

Write

\[
 m=3^\alpha5^\beta n,
 \qquad\gcd(n,15)=1.
\]

Then

\[
 \tau(e)=(\alpha+3)(\beta+2)\tau(n).                     \tag{13}
\]

Equation (6) therefore gives

\[
 (\alpha+3)(\beta+2)\tau(n)+3\le a.                      \tag{14}
\]

If `n` is squarefree with `s` prime factors, this becomes

\[
 2^s\le\frac{a-3}{(\alpha+3)(\beta+2)}.                  \tag{15}
\]

In particular, when `gcd(m,15)=1`, one has

\[
 6\tau(m)+3\le a,
\]

and a squarefree `m` satisfies `6·2^{omega(m)}+3≤a`.  Thus the local
family cannot have an exponent with many independent divisor layers
unless the binary exponent has already paid exponentially many dyadic
units in their number.

## Limit of the primitive-divisor method

The estimate is strongest for highly composite `e`.  It does not
close exponents with few divisors; for example `e=45\ell` with a prime
`ell` not equal to `3` or `5` has only twelve divisors.  Primitive
divisors also do not guarantee that a layer prime occurs to the first
power, so they cannot by themselves force an additional supplier for
every layer.  The new information is the unavoidable distinct-row
cost and the reduced capacity in (12), not a full global
contradiction.
