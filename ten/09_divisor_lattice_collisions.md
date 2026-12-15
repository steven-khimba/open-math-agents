# Experiment 9 — the entire cyclotomic divisor lattice

Write \(a=2^s m\), with \(m\) odd.  The complete factor lattice is

\[
 2^a+1=\prod_{d\mid m}\Phi_{2^{s+1}d}(2).            \tag{1}
\]

The experiment factors every component in (1) for twelve controls.  Every
observed overlap obeys the standard cyclotomic rule: if a prime \(q\) occurs
at two ranks \(d<d'\), then

\[
 d'/d=q^k\quad(k\ge1).                               \tag{2}
\]

In particular every overlap prime divides \(m\), and all overlaps are
vertical chains in the divisor lattice labelled by their own prime.  This
explains the familiar chains at 3 for odd \(a\), at 5 when \(s=1\), and at
17 when \(s=2\).  There are no cross-prime overlap cycles.

## New mass bound for all collisions

Let \(C(a)\) be the complete part of \(2^a+1\) supported on primes dividing
\(a\):

\[
 C(a)=\prod_{\substack{q\mid a\\q\mid2^a+1}}
       q^{v_q(2^a+1)}.
\]

This contains every possible divisor-lattice overlap, including all
multiplicity amplification outside a primitive cyclotomic component.  It
has sublinear logarithmic mass:

\[
 \boxed{\log_2 C(a)=O(\sqrt a).}                    \tag{3}
\]

Here is an elementary explicit proof.  Put \(Q=\lfloor a^{1/3}\rfloor\).
For \(q^h\Vert a\) contributing to \(C(a)\), let
\(d=\operatorname{ord}_q(2)/2\).  Then \(q\nmid d\), \(d\mid a/q^h\), and
LTE gives

\[
 v_q(2^a+1)=\lambda_q+h,
 \qquad \lambda_q=v_q(2^d+1).                        \tag{4}
\]

For \(q\le Q\), the order also gives \(d\le(q-1)/2\), hence

\[
 \lambda_q\log_2q\le\log_2(2^d+1)\le(q+1)/2.
\]

There are at most \(\log_2a\) small collision primes, so their total is
\(O(a^{1/3}\log a)\).  There are at most two primes above \(Q\), since the
product of three distinct such prime divisors would exceed \(a\).  For each
large prime use both bounds

\[
 \lambda_q\log_2q\le
 \min\left(\frac{q+1}{2},\frac aq+1\right)
 \le\sqrt{a/2}+1.
\]

Finally \(\sum h\log_2q\le\log_2a\).  These estimates prove (3).  The replay
uses the explicit upper bound

\[
 \frac{(Q+1)\log_2a}{2}+2(\sqrt{a/2}+1)+\log_2a.
\]

Consequently

\[
 \log_2\frac{2^a+1}{C(a)}=a-O(\sqrt a).             \tag{5}
\]

Almost all logarithmic mass of the binary seed is therefore outside every
multiplier collision in the entire divisor lattice.  This is stronger than
counting one witness per selected layer and is unconditional.

The replay scans every \(3\le a\le200000\), computes the collision part
without factoring \(2^a+1\), checks the explicit bound used in the proof,
and then factors the full lattice for the controls:

```sh
python3 ten/09_divisor_lattice_collisions.py
```

The remaining gap is now isolated.  The clean cofactor in (5) may consist
of a small number of enormous primes of high valuation.  The OpenAI result
provides low-multiplicity primes in selected prime-power layers, but does
not say that those witnesses carry a positive proportion of the clean
logarithmic mass.  A mass version of that theorem, or a radical lower bound
for the clean cofactor strong enough to force many physical rows, would
convert (5) into a route toward the missing uniform bound.
