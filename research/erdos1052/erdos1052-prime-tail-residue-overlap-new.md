# Prime residues shorten the rational-product near-equality blocks

The general rational-product overlap theorem in
`erdos1052-many-path-overlap.md` applies to odd integer paths. On the pure
prime tails arising in the bounded-boundary alternative, the eventual
residues modulo 3 and 5 rule out some of its residual-equality blocks
earlier. This gives a stricter event-density bound in all but one explicit
residue class of the difficult even-path, dyadic-denominator case. It does
not make the density incompatible with infinitely many prime tails.

## Set-up

Let `h >= 2` pure prime paths have updates

\[
 q_{i,n+1}=2^{u_{i,n}}q_{i,n}-1,\qquad u_{i,n}\ge1,
\]

and positive normalised limits `x_i`. Suppose

\[
 \prod_{i=1}^h x_i=J/E,\qquad (J,E)=1.                 \tag{1}
\]

At a merged truncation write `s_i` for the current cumulative position,
`q_i` for the current node, and `T=sum_i s_i`. The positive integer residual
is

\[
 D=E\prod_iq_i-J2^T.                                  \tag{2}
\]

The notation `a_k`, `d_k` and "near equality" is exactly that of the
many-path overlap theorem. Put

\[
 \varepsilon={1\over8h^{h+1}},\qquad
 d_k=\sum_{j=0}^{h-1}a_{k-j}-a_{k+1},
\]

and call step `k` near equality when `d_k < epsilon a_k`.

The already proved overlap argument gives the following fact. If the `h+1`
steps `k-h,...,k` are all near equality and `k` is sufficiently large, the
latest costs on all paths exceed both `log_2 D` and the fixed denominator
scale. Congruence of (2) modulo the smallest latest power of two then forces

\[
 D_k=(-1)^hE.                                         \tag{3}
\]

For odd `h` this is impossible by positivity. The only case considered below
is therefore even `h`, when (3) says `D_k=E`.

After discarding finite prefixes, every pure prime tail has

\[
 q_i\equiv1\pmod3,qquad u_{i,n}\text{ odd}.           \tag{4}
\]

Modulo 5, each tail is permanently in one of two classes:

\[
 \begin{array}{c|c}
 q_i\pmod5&u_{i,n}\pmod4\\ \hline
 1&1\\
 3&3.
 \end{array}                                          \tag{5}

Let `r` be the number of tails in the second class. It is fixed on this
suffix, and at every merged state

\[
 \prod_iq_i\equiv3^r\pmod5.                           \tag{6}

## The modulo-3 exclusion

Assume `h` is even and a late near-equality block gives `D_k=E`. Equation
(2) becomes

\[
 J2^T=E\left(\prod_iq_i-1\right).                     \tag{7}
\]

By (4), the factor in parentheses is divisible by 3. If `3` divided `E`,
coprimality in (1) would give `3 not_dvd J`, contradicting (7). Hence
`3 not_dvd E`, and (7) forces

\[
 \boxed{3\mid J}.                                     \tag{8}

Consequently, when `3 not_dvd J`, no sufficiently late run of `h+1`
near-equality steps exists.

## Two consecutive equal residuals modulo 5

Suppose instead that `D_k=D_{k+1}=E`. The update between these two states
changes one tail by a cost `u`. Its residue class modulo 5 is unchanged by
(5), so (6) is the same at both states, whereas `2^T` is multiplied by
`2^u`, which is `2` or `3` modulo 5. Reducing (7) before and after the
update shows that this is impossible unless both sides vanish modulo 5.
Since `(J,E)=1`, that simultaneous vanishing is equivalent to

\[
 \boxed{5\mid J\quad\text{and}\quad3^r\equiv1\pmod5}, \tag{9}
\]

or, equivalently, `5 | J` and `r = 0 mod 4`. Indeed the left side of (7)
vanishes exactly when `5 | J`; if `5 | E`, coprimality prevents this, while
otherwise the right side vanishes exactly when the current prime product is
one modulo 5.

An `h+2`-step near-equality run `k-h,...,k+1` contains the two overlapping
`h+1`-step blocks ending at `k` and `k+1`, and hence forces
`D_k=D_{k+1}=E`. Thus such a run is excluded unless (9) holds.

## Improved strict rates

Let `lambda_h > 1` be the positive root of the `h`-step Fibonacci
characteristic equation. The Lyapunov quantity from the many-path theorem
satisfies

\[
 W_{k+1}=\lambda_hW_k-d_k,
\]

with a near-equality step growing by at most `lambda_h` and any other step
by at most `lambda_h-epsilon/h`. Therefore one deficient step in every block
of length `B` gives

\[
 z_k=O(\rho_{h,B}^k),\qquad
 \rho_{h,B}=\lambda_h
 \left(1-\frac{\varepsilon}{h\lambda_h}\right)^{1/B}
 <\lambda_h.                                          \tag{10}

For even `h` and a dyadic reduced denominator `E`, the prime residues give
the following sharper choices than the generic integer-path proof:

\[
 B=\begin{cases}
 h+1,&3\nmid J,\\
 h+2,&3\mid J\text{ and }(5\nmid J\text{ or }r\not\equiv0\pmod4),\\
 h+3,&15\mid J\text{ and }r\equiv0\pmod4,
 \end{cases}                                          \tag{11}

for even `h >= 4`. In the last line this merely recovers the generic bound.
For `h=2`, the special integer-path argument already gives `B=4`; the first
line improves it to `B=3` when `3 not_dvd J`.

When `h` is odd, or the reduced denominator `E` has an odd prime factor, the
stronger explicit recurrence already proved in the many-path theorem
continues to apply. Formula (11) addresses its residual hard case rather than
replacing it.

## Exact surviving residue cases and scope

For even `h >= 4`, the only dyadic-denominator residue class not shortened
by this argument is

\[
 15\mid J,\qquad r\equiv0\pmod4.                       \tag{12}

For `h=2`, the generic integer-path block length is already four. The
modulo-3 argument shortens it to three when `3 not_dvd J`, but every case with
`3 | J` retains the generic four-step rate. Condition (9) remains a necessary
condition for two consecutive equality residuals in that two-tail case, but
it does not shorten the already available four-step block.

The residue conditions are necessary only for equality residuals; they do not
construct them. Conversely, all of these strict block bounds still permit
exponentially growing merged positions and hence infinitely many prime nodes.
They are quantitative obstructions, not contradictions.

Applied to the several-pure-tail alternative in
`erdos1052-bounded-boundary-tail-or-exponent-dichotomy-new.md`, this shows
that the genuinely difficult dyadic rational-product subcase has additional
fixed numerator and tail-class constraints. For `h >= 4`, a complete proof
would still have to exclude (12); for `h=2`, every `3 | J` case retains the
generic rate, although (9) restricts any consecutive equality residuals.
Alternatively one must turn a strict density estimate into a global
dyadic-budget contradiction, or use arithmetic information beyond residues
modulo 3 and 5.
