# Exact control of a complementary seed cofactor

Fix an odd binary transfer \(D\), and put \(J=\Omega(D)\). Select any
nonempty collection of complete simple seed-root trees in the binary
forest. Write

\[
 C=\prod_{\text{selected roots}}r,\qquad
 K=\sum_{\text{selected rows}}v_2(p+1),
\]

let \(D_C\) be the product, with multiplicity, of all repeated odd
outputs in the selected trees, and let

\[
 A_C=\prod_{\text{selected rows}}\left(1+\frac1p\right).
\]

Cancellation of all nonroot simple children gives

\[
 \boxed{\qquad C A_C=2^K D_C,\qquad D_C\mid D. \qquad}       \tag{1}
\]

Thus fixed transfer controls the odd multiplier in the complementary
cofactor, but not its dyadic cost. When the selected components are
abundance dust, equation (1) makes \(C\) an odd near-dyadic integer; it
does not make \(C\) bounded.

## The integer defect and escaping terminals

Since every abundance factor is greater than one,

\[
 \Delta_C=2^K D_C-C=C(A_C-1)                         \tag{2}
\]

is a positive integer. The collection is nonempty, so \(K\ge1\) and
\(\Delta_C\) is odd.

Suppose every selected terminal exceeds \(X\ge3\). Assign each selected
row to one terminal descendant in its own tree. The terminal-path
estimate from the fixed-transfer dichotomy applies to this subforest:
at most \(J\) assigned terminals are charged, while the uncharged ones
are distinct Mersenne primes. Consequently

\[
 0<\log A_C<
 \eta_X:=\frac{4J+8}{X+1}.                            \tag{3}
\]

Equations (2)--(3) give

\[
 0<\frac{\Delta_C}{C}=A_C-1<e^{\eta_X}-1.             \tag{4}
\]

Hence, whenever all terminals in these components tend to infinity,

\[
 \frac{C}{2^K D_C}=\frac1{A_C}\longrightarrow1.       \tag{5}
\]

After passing to a subsequence \(D_C\) is fixed because it divides
\(D\). The exponent \(K\), however, is unrestricted by (1)--(5).

## The seed phase forces a lower bound, not an upper bound

Let \(a\) be the binary exponent and \(t=v_2(a)\). Every selected root
\(r\mid2^a+1\) satisfies

\[
              r\equiv1\pmod {2^{t+1}}.               \tag{6}
\]

Indeed, if \(\operatorname{ord}_r(2)=2d\), then \(d\mid a\) and
\(a/d\) is odd. Hence \(v_2(d)=t\), and
\(\operatorname{ord}_r(2)\mid r-1\) proves (6). Therefore

\[
              C\equiv1\pmod {2^{t+1}}.               \tag{7}
\]

If \(K\ge t+1\), equations (2) and (7) imply

\[
 \Delta_C\equiv-1\pmod {2^{t+1}},
 \qquad
 \Delta_C\ge2^{t+1}-1.                               \tag{8}
\]

Combining (4) and (8) yields

\[
 \boxed{\qquad
 C>\frac{2^{t+1}-1}{e^{\eta_X}-1}.
 \qquad}                                              \tag{9}
\]

For \(X+1\ge4J+8\), one has \(\eta_X\le1\) and
\(e^{\eta_X}-1\le2\eta_X\), so

\[
 C>
 \frac{(2^{t+1}-1)(X+1)}{8J+16}.                     \tag{10}
\]

When \(t\ge2\), quadratic reciprocity strengthens (6) to
\(r\equiv1\pmod {2^{t+2}}\): the order makes \(r\equiv1\bmod8\), so
\(2\) is a quadratic residue and the order divides \((r-1)/2\).
Accordingly, if \(K\ge t+2\), the powers \(2^{t+1}-1\) in
(8)--(10) may be replaced by \(2^{t+2}-1\).

The direction matters. A high seed phase and a vanishing-abundance
complement force its root product to be large. They do not bound it.

## Application to the two-tail escape

In the finite-terminal alternative, remove the fixed finite core and
select any union of whole seed components disjoint from the two
retained tail components. If all vertices of this moving complement
escape, then so do its terminals, and (5) applies. Thus its
complementary seed factor has the form

\[
             C=2^K D_C(1-o(1)),                      \tag{11}
\]

with fixed \(D_C\mid D\) on a subsequence. This is arithmetic
localisation of the cofactor, but it does not turn the fork identity
into a fixed-multiplier two-root equation: \(K\) may tend to infinity,
and \(\Delta_C\) may also tend to infinity while remaining \(o(C)\).

Charged-layer recovery does not remove this freedom. It recovers
factors of \(a\) from roots whose trees spend repeated transfer. An
uncharged complementary seed tree contributes no charged root to that
least-common-multiple calculation, while its root product still
appears in \(C\). The only universal interaction supplied by the seed
phase is (7), which gives the lower bound (9).

If \(K<t+1\) indefinitely, the accumulated-cost cut and neutral
skeleton results become the relevant structural restriction; they do
not bound \(C\) either. If \(K\ge t+1\), (9) shows directly that the
cofactor grows with the escaping-terminal scale. Hence exact charged
recovery plus total abundance and fixed \(D\) do not by themselves
bound the complementary seed cofactor in either phase regime.

The missing global input is precise: one needs an upper bound for
\(K\) or \(C\), a nonvanishing abundance contribution from the
complement, or a collision/order theorem coupling uncharged
complementary seed layers back to the charged roots. None follows from
(1), charged-layer recovery, and fixed transfer alone.
