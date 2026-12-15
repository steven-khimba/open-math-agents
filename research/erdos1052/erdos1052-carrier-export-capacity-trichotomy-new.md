# Capacity trichotomy for the exported carrier weight

This note continues `erdos1052-carrier-nearly-linear-export-new.md` and
retains the high-recipient re-export mechanism from
`erdos1052-carrier-small-receiver-export-new.md`.
It uses global odd valuation conservation without assuming bounded residual
width or receiving support. After accounting for the finite dyadic budget
of terminal Mersenne recipients, any remaining first-generation export
must enter nonterminal simple rows, force a quantitatively large
low-exponent repeated base, or be re-exported by high-exponent absorbers.

Fix `0<epsilon<1`.  In the carrier regime put

\[
 E=\frac{L}{\log L},
 \qquad U=E^{1-\varepsilon},                            \tag{1}
\]

and let `S` be all repeated bases at most `U`.  The
[rank-free nearly-linear export theorem](erdos1052-carrier-nearly-linear-export-new.md)
gives a nonempty `S` and an error
`delta=delta_epsilon(L)->0`, uniform over its donors, which may be chosen
with `0<=delta<1` for sufficiently large `L`. The actual direct log weight
paid to odd recipient bases strictly larger than `U` satisfies

\[
 O_S\ge W:=(1-\delta)\sum_{q\in S}e_q\log q
          \ge(1-\delta)L|S|.                            \tag{2}
\]

For the later re-export alternative, independently fix real numbers
`B>lambda>1`, and let `C_0=C_0(B,lambda)` be the included-small-bases
constant from `erdos1052-large-order-rank-escape.md`.  These constants are
not used in the first-generation bound (2).

## Partitioning the receiving capacity

Partition **all actual payments contributing to** `O_S`, whose total is at
least the lower bound `W`, according to their recipient:

1. `W_M` goes to terminal simple Mersenne rows;
2. `W_N` goes to nonterminal simple rows;
3. `W_low` goes to repeated bases `r` with `e_r<C_0r^B`;
4. `W_high` goes to repeated bases `r` with `e_r>=C_0r^B`.

Thus

\[
 W_M+W_N+W_{\rm low}+W_{\rm high}=O_S\ge W.             \tag{3}
\]

Every simple recipient has total odd capacity one.  Thus it occurs in the
direct ledger exactly once, with weight `log r`, and distinct payments use
distinct simple bases.  A repeated recipient has total incoming capacity
`e_r log r`, shared by every donor.  These are the only conservation facts
used below.

## The terminal-Mersenne budget

Let `N_rep` be the number of repeated odd physical rows and put

\[
 B_M=a+1-C-N_{\rm rep}.                                  \tag{3a}
\]

The global odd dyadic ledger has total cost `a+1`.  The binary simple
forest costs `C`, and every repeated row costs at least one, so the total
dyadic cost available to the terminal simple recipients is at most `B_M`.
For a Mersenne prime `r=2^k-1`,

\[
 \log r<k\log2=v_2(r+1)\log2.
\]

Consequently, if `T_M` is the set of terminal simple recipients,

\[
 \boxed{
 W_M=\sum_{r\in T_M}\log r\le B_M\log2.
 }                                                       \tag{3b}
\]

Every such row is residual and hence `r>=e^L`.  Therefore

\[
 \boxed{
 |T_M|\le\frac{B_M\log2}{L}.
 }                                                       \tag{3c}
\]

There is a parity refinement which bypasses this terminal budget.  Let

\[
 S_{\rm even}=\{q\in S:2\mid e_q\},
 \qquad
 W_{\rm even}:=(1-\delta)
       \sum_{q\in S_{\rm even}}e_q\log q.               \tag{3d}
\]

The pointwise rank-free estimate used in (2) shows that the even-exponent
sources export at least `W_even` above `U`.  If an odd prime `r` divides
`q^{e_q}+1` with `e_q` even, then the order of `q mod r` is divisible by
four, so `r=1 mod 4`.  Every odd Mersenne prime is `3 mod 4`.  Hence none
of this even-source export can enter a terminal Mersenne row, and

\[
 W_N+W_{\rm low}+W_{\rm high}\ge W_{\rm even}.           \tag{3e}
\]

Define the export which cannot be absorbed by this entire terminal budget:

\[
 W_*:=\max\{0,W-B_M\log2,W_{\rm even}\}.                \tag{3f}
\]

Equations (3), (3b), and (3e) give

\[
 W_N+W_{\rm low}+W_{\rm high}\ge W_*.
\]

Two useful sufficient conditions make `W_*>0` explicit.  First, if
`S_even` is nonempty, then

\[
 W_*\ge W_{\rm even}\ge(1-\delta)L|S_{\rm even}|>0.       \tag{3g}
\]

Second, suppose `L>=gamma*a` for a fixed `gamma>0`, and put

\[
 n_\gamma=\left\lfloor\frac{\log2}{\gamma}\right\rfloor+1,
 \qquad \kappa_\gamma=\gamma n_\gamma-\log2>0.          \tag{3h}
\]

If `|S|>=n_gamma`, then `B_M<=a+1` and (2) give

\[
 W-B_M\log2
 \ge(1-\delta)\gamma a n_\gamma
    -(a+1-C-N_{\rm rep})\log2
 \ge(1-\delta)\gamma a n_\gamma-(a+1)\log2.
\]

For all sufficiently large members of the fixed-`epsilon`, fixed-`gamma`
sequence, the right side is at least `kappa_gamma*a/2`.  Therefore

\[
 \boxed{W_*\ge\kappa_\gamma a/2>0.}                     \tag{3i}
\]

The strict extra one in `n_gamma` supplies the needed margin; no conclusion
is claimed at the exact equality `gamma*|S|=log 2`.

## The three alternatives

Assume `W_*>0` throughout the following alternatives. At least one of
`W_N,W_low,W_high` is then at least `W_*/3`; whichever alternative is
used has a nonempty recipient set.

### A nonterminal giant-simple product

If `W_N>=W_*/3`, let `T_N` be the set of nonterminal simple recipients.
Then

\[
 \boxed{
  \prod_{r\in T_N}r\ge e^{W_*/3}.
 }                                                       \tag{4}
\]

Moreover every such `r` is a residual physical row: its unique supplier is
a repeated residual row, so it cannot also belong to the binary simple
forest.  The residual abundance comparison gives

\[
 r\ge D/G=e^L.                                          \tag{5}
\]

No lower bound on `|T_N|` follows.  A single prime can carry all of (4).

### A large low-exponent repeated absorber

Suppose `W_low>=W_*/3`.  The total number of odd physical rows is at most
`a+1` by the global dyadic balance.  Some low-exponent repeated recipient
therefore receives weight at least `W_*/[3(a+1)]`.  Its full capacity gives

\[
 C_0r^B\log r>
 e_r\log r\ge\frac{W_*}{3(a+1)}.                        \tag{6}
\]

In particular, using `log r<r` for `r>=3`,

\[
 \boxed{
 r>\max\left\{U,
 \left(\frac{W_*}{3C_0(a+1)}\right)^{1/(B+1)}
 \right\}.
 }                                                       \tag{7}
\]

The second term can be weak when `a` is much larger than `L`; the first
still records that absorption has escaped the small-base set.

### High-exponent absorbers re-export

Suppose `W_high>=W_*/3`, and let `H` be the nonempty set of high-exponent
repeated recipients used by those payments.  Put `V=max H` and

\[
 J_V=1+\left\lfloor
   \log_\lambda\left(\frac{\log V}{\log3}\right)
 \right\rfloor.                                         \tag{8}
\]

Their full log heights dominate the weight received from `S`:

\[
 \sum_{r\in H}e_r\log r\ge W_{\rm high}.                \tag{9}
\]

Apply the included-small-bases large-order rank escape to `H`.  Direct
successors of these rows send outward good weight

\[
 \boxed{
 O_H\ge\frac1{2J_V}\sum_{r\in H}e_r\log r
     \ge\frac{W_*}{6J_V}.
 }                                                       \tag{10}
\]

Every payment in `O_H` leaves `H` and has recipient larger than the
donor raised to `lambda`.  Since every donor in `H` is already greater
than `U`, the second-generation export remains strictly above `U` and
moves upward along every counted edge.

## Why the trichotomy does not close the carrier regime

Alternative (10) can be iterated only while a positive share continues to
land at high-exponent repeated bases.  Each iteration loses a rank factor
depending on the largest new base, so no uniform contradiction follows
when those bases grow arbitrarily fast.

Alternative (7) is likewise compatible with the budget: odd exponents can
be very large without increasing the row's dyadic cost beyond the parity
cost of its base.  The factor `a+1` is the only unconditional bound on the
number of possible absorbers.

The terminal-Mersenne case is only a logical local escape, not an asserted
existence result.  It cannot absorb arbitrary weight: (3b) charges its
entire log weight to the remaining global dyadic budget.  If `L>=gamma*a`
for fixed `gamma>0`, then

\[
 |T_M|\le\frac{(a+1)\log2}{L}=O_\gamma(1).              \tag{11}
\]

A bounded number of giant Mersenne rows may still absorb the lower bound
when `W<=B_M log2`; current order information does not show that such
Mersenne factors of the source successors exist or exclude them.  If the
terminal budget is insufficient, `W_*>0` and one of the three genuine
continuing alternatives above is forced.  A nonterminal simple recipient
can still begin an arbitrarily long pure tail before the next repeated
payment.

Thus global conservation does force a broad capacity trichotomy, but a
contradiction needs at least one additional uniform input: an arithmetic
exclusion when the budgeted terminal-Mersenne branch is large enough, a
relation between `a` and `L` strong enough to sharpen (7), or a
rank-independent loss bound for iterated high-base export.
