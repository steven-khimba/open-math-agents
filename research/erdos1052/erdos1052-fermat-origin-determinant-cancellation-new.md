# Global abundance restores a singleton Fermat determinant charge

The Fermat-phase ladder can force a new repeated binary-funded row and, when
the relevant Fermat number is prime, an exponent divisible by a large power
of two.  It is tempting to feed that exponent directly into the terminal-SCC
determinant bound.  This inference is invalid without control of returns
through the row's simple descendants.

Locally, the exact determinant uses the residual column scale

\[
 d_s=e_s-V_{ss},                                    \tag{1}
\]

not the physical exponent `e_s`.  Here `V_{ss}` is the total return to the
`s`-column from the compressed group rooted at `s`. Seed phases constrain
`e_s`; they do not constrain `V_{ss}`. However, the global abundance left by
the reciprocal SCC sharply limits this cancellation when the forced Fermat
row is a terminal singleton component.

## An exact compressed cancellation family

Let `s` be an odd prime, let `e\ge2`, and assign one exterior copy of `s`
to a one-vertex repeated component.  Assign an internal return of `s^{e-1}`.
For any positive integer `C`, the exact grouped cut identity is

\[
 s^e A=2^C s^{e-1},
 \qquad
 A=\frac{2^C}{s}.                                   \tag{2}
\]

Taking

\[
 C=\lceil\log_2s\rceil
\]

gives `1<A<2`.  The valuation matrix is

\[
 M=[e-(e-1)]=[1],
 \qquad
 \det M=1,                                          \tag{3}
\]

independently of `e`.  Thus the grouped column balance, positive abundance,
one unit of exterior seed funding, and an arbitrarily divisible exponent are
all compatible with determinant one.

This is an abstract compressed ledger.  It does not assert that a simple
descendant system realises the assigned return `s^{e-1}` or the abundance in
(2).

## The reciprocal Fermat phase inside the countermodel

For the first surviving reciprocal-SCC phase take

\[
 s=257,
 \qquad e=8,
 \qquad C=9.
\]

Then

\[
 257^8\frac{512}{257}=2^9 257^7,
 \qquad
 M=[1].                                              \tag{4}
\]

At the concrete phase `a=6120`, the binary seed supplies exactly one copy of
`257`.  The exponent `8` is the least value avoiding outputs to the saturated
columns `3,5,17`.  Nevertheless the abstract determinant remains one.  The
same construction works with `e` any multiple of eight.

More generally, if the phase ladder with `m` saturated Fermat columns forces
a prime `F_t` row exponent divisible by `2^m`, setting `e=2^m` in (2)--(3)
still leaves determinant one.  The phase divisibility alone therefore gives
no determinant lower bound.

## The cancellation mechanism is physically possible locally

The determinant cancellation is not merely a matrix artefact.  The physical
two-row group

\[
 3^2+1=2\cdot5,
 \qquad
 5+1=2\cdot3                                      \tag{5}
\]

has one exterior copy of `3`, one internal return, cost `2`, abundance
`4/3`, and

\[
 M=[2-1]=[1].                                       \tag{6}
\]

This is the repeated-origin group in `90`.  It does not realise the
`257^8` countermodel, but it proves that simple-mediated return can exactly
cancel physical exponent from the determinant.

## The reciprocal complement rules out small singleton determinants

Let `\mathcal H` be the ten-row reciprocal block with

\[
 A_{\mathcal H}=\frac{2^{18}}{225503}.
\]

In any hypothetical unitary-perfect embedding, the abundance of all rows
outside `\mathcal H` is strictly less than

\[
 B=\frac{2}{A_{\mathcal H}}
  =\frac{225503}{2^{17}}.                            \tag{7}
\]

Every nonempty subcollection of those exterior rows has abundance below the
same `B`, because every omitted row factor is greater than one.

Suppose a forced Fermat prime base `s=2^r+1` has a complete compressed group
disjoint from `\mathcal H` and forms a terminal singleton repeated component.
Thus the group includes all of its simple descendants and has no repeated
output except its return to `s`. Put

\[
 d=e_s-V_{ss}=\det M.
\]

Column balance identifies `d` with the total exterior input valuation to the
singleton group. Its full physical-row abundance is

\[
 A_s=\frac{2^c}{s^d}.                                \tag{8}
\]

Positivity `A_s>1` and integrality of `c` give `c\ge rd+1`, hence

\[
 A_s\ge 2\left(\frac{s-1}{s}\right)^d.              \tag{9}
\]

Combining (7)--(9) gives exact finite thresholds:

\[
 d>
 \frac{\log(2/B)}{\log(s/(s-1))}.                   \tag{10}
\]

In particular,

\[
 \begin{array}{c|c|c}
 s&r&\text{forced singleton determinant}\\ \hline
 257&8&d\ge39,\\
 65537&16&d\ge9868.
 \end{array}                                        \tag{11}
\]

Indeed the lower bound in (9) is at least `B` at `d=38` for `257` and
at `d=9867` for `65537`; both inequalities reverse at the next integer.

At `a=6120`, the seed supplies exactly one copy of `257`. Thus a terminal
singleton `257` component needs at least `d-1\ge38` further exterior input
valuations. Since the saturated phases also force `8\mid e_{257}` and
`e_{257}\ge d`, its physical exponent is at least `40`.

For `65537`, under the analogous seed-valuation-one condition, a terminal
singleton needs at least `9867` further exterior input valuations and its
multiple-of-eight exponent is at least `9872`.

## Consequence for condensation arguments

On a condensation path, determinant denominators are products of component
determinants after internal returns have already been cancelled. Equations
(2)--(3) show that phase and local positivity alone allow total cancellation.
Equations (7)--(11) show that the reciprocal block's global abundance forbids
that cancellation for a terminal singleton. This is a genuine determinant
charge, but it does not extend automatically to a multi-vertex SCC: cross
transfers couple the individual group abundances, and only the component
product is globally bounded.

The complementary stopped-SCC countermodel shows the opposite failure:
determinants can be unbounded while exterior input, cost, and abundance
targets stay fixed. Thus aggregate data still give no general upper
determinant control, while the new lower control is presently confined to
singleton Fermat components.

A successful unrestricted argument must either extend the abundance charge
to multi-vertex SCCs or use actual successor arithmetic to control their
cross-transfers and simple-mediated returns.

## Scope

Only (5)--(6) is a physical row system. The general family and the `257^8`
instance are exact compressed ledgers, not unitary perfect numbers and not
claimed physical successor systems. The singleton thresholds (11) are
rigorous necessary conditions for a hypothetical embedding of the reciprocal
block, conditional on the forced Fermat base forming a terminal singleton
component. They make no claim for a larger SCC or a nonterminal component.

[`erdos1052-fermat-origin-determinant-cancellation-replay.py`](erdos1052-fermat-origin-determinant-cancellation-replay.py)
checks every displayed algebraic and physical identity.
