# An uncharged top layer forces a cost--transfer product

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be unitary perfect. Let \(F\) be its canonical simple binary forest,
stopped at repeated odd bases, and let \(D\) be its complete odd transfer.
Put

\[
 C=\sum_{x\in F}v_2(x+1),\qquad J=\Omega(D).
\]

Write

\[
 a=2^u m,\qquad m\text{ odd},
\]

and decompose the binary seed into its cyclotomic layers

\[
 2^a+1=\prod_{d\mid m}F_d,
 \qquad F_d=\Phi_{2^{u+1}d}(2).
\]

Call a layer charged when it contains a direct repeated seed factor or
when one of its simple-root components emits repeated odd transfer. This
note proves that if the top layer \(d=m\) is uncharged, then the binary
cost and transfer multiplicity satisfy explicit joint lower bounds.

The result sharpens the low-cost concentration in
[`erdos1052-low-cost-seed-mass-new.md`](erdos1052-low-cost-seed-mass-new.md).
It does not exclude the alternative in which the moving top layer itself
is charged, and therefore does not prove a uniform bound for \(a\).

## The exact tradeoff

Let \(\mathcal H\) be the set of charged layer indices. As in the
low-cost seed-mass argument, there is one absolute constant \(A>0\) such
that, uniformly in \(u\) and \(d\),

\[
 \left|\log_2F_d-2^u\varphi(d)\right|\le A.        \tag{1}
\]

The number of charged layers is at most the number of transfer copies:

\[
 |\mathcal H|\le J.                                 \tag{2}
\]

Let \(U\) be the product of the uncharged simple seed roots. Cancellation
inside each uncharged component gives

\[
 U\le2^C.                                           \tag{3}
\]

Every uncharged cyclotomic value divides \(U\). The point remains valid
when different cyclotomic values are not coprime: a prime occurring twice
in the full seed would be a direct repeated factor and would charge each
layer in which it occurs. Consequently (1)--(3) give

\[
 2^u\sum_{d\notin\mathcal H}\varphi(d)
 \le C+A\tau(m).                                    \tag{4}
\]

Now suppose the top layer is uncharged:

\[
 m\notin\mathcal H.                                 \tag{5}
\]

Then \(F_m\mid U\), so (1) and (3) give the sharper one-layer bound

\[
 \boxed{2^u\varphi(m)\le C+A.}                     \tag{6}
\]

For every divisor \(d\mid m\), one has
\(\varphi(d)\le\varphi(m)\). Hence (2) and (6) imply

\[
 2^u\sum_{d\in\mathcal H}\varphi(d)
 \le J\,2^u\varphi(m)
 \le J(C+A).                                        \tag{7}
\]

Adding (4) and (7), and using
\(\sum_{d\mid m}\varphi(d)=m\), proves the exact inequality

\[
 \boxed{
  a\le J(C+A)+C+A\tau(m).
 }                                                   \tag{8}
\]

Thus an uncharged top layer cannot coexist with both a small transfer
multiplicity and a small binary cost.

There is also a self-contained cost floor which does not use any transfer
multiplicity theorem. If \(r=\omega(m)\), the argument with the ordered
odd prime divisors used below gives

\[
 \frac{m}{\varphi(m)}\le\sqrt{2r+1}.
\]

Since \(m\ge3^r\), one has
\(r\le\log_3m\le\log_3a\). Equation (6)
therefore implies

\[
 \boxed{
 C+A\ge\frac{a}{\sqrt{1+2\log_3a}}.
 }
\]

In particular, any sequence with
\(C=o(a/\sqrt{\log a})\) must have a charged top layer eventually.

A standard external estimate strengthens this elementary floor. The
classical bound
\(\varphi(m)\gg m/\log\log(m+3)\) is recorded, with its primary
reference, in
[`erdos1052-stewart-layer-mass.md`](erdos1052-stewart-layer-mass.md).
Combining it with (6), and using \(m\le a\), gives

\[
 C+A\gg\frac{a}{\log\log(a+3)}.
\]

Thus \(C=o(a/\log\log(a+3))\) also forces the top layer to be charged.
This sharper asymptotic statement uses the cited classical totient theorem;
the preceding square-root-logarithm floor is self-contained.

## A stronger elementary consequence

Assume in this section that the repeated odd core is nonempty, equivalently
that \(D>1\). The established written charged-layer multiplicity budget
then gives

\[
 \Omega(m)\le\Omega(D)=J.                           \tag{9}
\]

Equation (9) is an established written argument in
[`erdos1052-charged-layer-determination.md`](erdos1052-charged-layer-determination.md);
it has not been formalised in Lean.

There is a useful elementary lower bound for \(\varphi(m)/m\) in terms
of \(J\). Let the distinct odd prime divisors of \(m\) be
\(p_1<\cdots<p_r\). Then \(r\le\Omega(m)\le J\), and
\(p_i\ge2i+1\). Moreover,

\[
 \left(\frac{2i+1}{2i}\right)^2
 \le\frac{2i+1}{2i-1}.
\]

Consequently

\[
 \left(\frac m{\varphi(m)}\right)^2
 =\prod_{i=1}^r\left(\frac{p_i}{p_i-1}\right)^2
 \le\prod_{i=1}^r\frac{2i+1}{2i-1}
 =2r+1
 \le2J+1.                                          \tag{10}
\]

Since

\[
 2^u\varphi(m)=a\frac{\varphi(m)}m,
\]

equations (6) and (10) yield the second exact tradeoff

\[
 \boxed{(2J+1)(C+A)^2\ge a^2.}                    \tag{11}
\]

This estimate is independent of the number of divisors of \(m\). It is
often stronger than (8), while (8) records the full charged/uncharged
layer decomposition and does not use (9). The coarser estimate
\(p_i\ge i+2\) also gives \((J+2)(C+A)\ge2a\), but (11) is the
useful form when \(J\) grows.

## Consequences in the low-cost escape

Consider a sequence with

\[
 a\longrightarrow\infty,\qquad C=o(a),\qquad J=o(a).
\]

Here \(D>1\) eventually. Indeed, \(D=1\) would make its transfer bit
length zero, while exact binary balance would give \(C=a+1\), contrary
to \(C=o(a)\). Thus (9)--(11) apply on the tail of the sequence.

If the top layer is uncharged along this sequence, expanding (11) gives

\[
 2JC^2+4AJC+2A^2J+C^2+2AC+A^2\ge a^2.
\]

Bounded \(J\) would contradict \(C=o(a)\), while bounded \(C\) would
contradict \(J=o(a)\). Thus \(J,C\to\infty\), and every term above
other than \(2JC^2\) is \(o(a^2)\). Hence

\[
 \boxed{JC^2\ge\left(\frac12-o(1)\right)a^2.}      \tag{12}
\]

In particular, the top layer must be charged whenever
\(JC^2=o(a^2)\). It must also be charged eventually whenever \(J\) is
bounded and \(C=o(a)\).

There is a separate support consequence. Equation (6) gives

\[
 \frac{\varphi(m)}m\le\frac{C+A}{a}=o(1).          \tag{13}
\]

If \(\omega(m)\) were bounded, the product
\(\prod_{p\mid m}(1-1/p)\) would have a fixed positive lower bound,
because it is minimised by choosing the smallest available odd primes.
Thus (13) forces

\[
 \boxed{\omega(m)\longrightarrow\infty.}           \tag{14}
\]

The multiplicity budget (9) then also forces \(J\to\infty\). Therefore
the uncharged-top escape is confined to a genuinely many-layer regime:
both the odd prime support of the binary exponent and the transfer
multiplicity must grow, and their product with the binary cost obeys
(12).

## What remains open

The bounds leave two live possibilities.

* The top layer may itself be charged. This is compatible with a moving
  top-layer root or direct repeated seed factor carrying almost all of the
  seed mass.
* With an uncharged top layer, the parameters may satisfy
  \(J,C\to\infty\), \(C=o(a)\), and
  \(JC^2\ge(1/2-o(1))a^2\).

Neither possibility is ruled out by the cyclotomic mass ledger. Closing
the low-cost branch still requires an obstruction to a moving charged top
layer, or an additional restriction coupling the growing prime support of
\(m\) to the repeated-core closure.
