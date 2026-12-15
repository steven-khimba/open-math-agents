# Growing transfer carried by a vanishing-abundance tail

This note gives a width-free consequence for growing binary transfer.  It
does not assume bounded receiving support, bounded transfer multiplicities,
or bounded depth.  In the regime where the transfer-to-gap ratio dominates
the binary simple cost, almost all of that logarithmic ratio is forced into
large charged rows whose own abundance tends to one.

Let `n` be unitary perfect, let `a=v_2(n)`, and let `F` be the binary simple
forest.  Write

\[
 C=\sum_{p\in F}v_2(p+1),\qquad
 b=a+1-C=1+\lfloor\log_2D\rfloor,
 \qquad G=2^b-D>0,                                      \tag{1}
\]

where `D>1` is the total binary transfer to repeated odd bases.  Thus `C`
is the dyadic cost of the simple forest and `G` is the positive residual
integer gap.  We assume `C>=1`. The asymptotic carrier regime below
eventually forces nonempty indirect transfer; `C>=1` alone does not. Split

\[
 D=D_0D_1,                                               \tag{2}
\]

where `D_0` is paid directly by the binary row and `D_1` is the product,
with multiplicity, of the repeated-prime outputs of rows in `F`.

For a charged row `p in F`, write its successor as

\[
 p+1=2^{c_p}U_pW_p,                                     \tag{3}
\]

where `U_p>1` is its repeated output and `W_p` is its product of simple
children.  Exact valuation accounting gives

\[
 D_1=\prod_{p\text{ charged}}U_p.                        \tag{4}
\]

## An exact multiplicative tail bound

For every real `P>=2`, let

\[
 H_P=\{p\in F:p\text{ is charged and }p>P\},
 \qquad U(H_P)=\prod_{p\in H_P}U_p.                     \tag{5}
\]

Then

\[
 \boxed{
 \log U(H_P)\ge
 \log\frac DG-C\log(2P).
 }                                                       \tag{6}
\]

Indeed, `D_0` divides both `D` and `2^a+1`.  Since `a=b+C-1`, exact
subtraction gives

\[
 D_0\mid2^{C-1}G+1,
 \qquad D_0\le2^{C-1}G+1\le2^CG.                        \tag{7}
\]

There are at most `C` charged rows because every simple row costs at least
one dyadic unit.  Equation (3) gives `U_p<=(p+1)/2<=P` when `p<=P`.
Consequently the product of the low charged outputs is at most `P^C`.
Combining this with (2), (4), and (7) proves (6).

The same high rows have very small abundance:

\[
 \boxed{
 0\le\log\prod_{p\in H_P}\left(1+\frac1p\right)
 \le\frac C P.
 }                                                       \tag{8}
\]

No tree argument is needed for (8); it is just
`log(1+1/p)<=1/p`, `p>P`, and `|H_P|<=C`.

There is also a pointwise height consequence.  If the right side of (6)
is positive, `H_P` is nonempty and some `p in H_P` satisfies

\[
 \boxed{
 p\ge
 2\exp\left(\frac{\log(D/G)-C\log(2P)}{C}\right)-1.
 }                                                       \tag{9}
\]

To see this, one of at most `C` factors in (6) is at least the displayed
exponential, and (3) gives `p+1>=2U_p`.

## The vanishing-abundance carrier theorem

Consider any sequence for which

\[
 L:=\log(D/G)\longrightarrow\infty,
 \qquad C\log(C+2)=o(L).                                \tag{10}
\]

Put `x=L/C` and choose

\[
 P=C^2e^{\sqrt{x}}.                                     \tag{11}
\]

Condition (10) implies `x -> infinity` and `log C=o(x)`.  Equations
(6) and (8) now give

\[
 \boxed{
 \log U(H_P)\ge(1-o(1))L,
 \qquad
 \prod_{p\in H_P}\left(1+\frac1p\right)=1+o(1).
 }                                                       \tag{12}
\]

Explicitly,

\[
 \frac{C\log(2P)}L
 =\frac{\log2+2\log C+\sqrt{x}}x=o(1),
 \qquad
 \frac CP=\frac{e^{-\sqrt{x}}}{C}=o(1).                 \tag{13}
\]

Thus a product carrying all but `o(L)` of the transfer beyond the gap
scale is supported on physical rows with vanishing total log abundance.
Equation (6) also shows that `H_P` is eventually nonempty. Equation (9)
then yields

\[
 \boxed{
 \log\max_{p\in H_P}p\ge(1-o(1))\frac LC.
 }                                                       \tag{14}
\]

The carrier estimate itself also applies to a hypothetical sequence with
bounded `C`. The independent prime-product gap in
`erdos1052-prime-product-gap-carrier-new.md` excludes that special case:
as `L` grows, `C` must grow as well. The remaining carrier regime permits
unbounded width and support whenever `C log C=o(log(D/G))`.

## Abundance-balance interpretation

The full binary-simple abundance is

\[
 A_F=\prod_{p\in F}\left(1+\frac1p\right)
     =\frac{2^CD}{2^a+1}.                               \tag{15}
\]

Removing `H_P` changes this abundance by only a factor `1+o(1)` in the
regime (10), while removing its repeated outputs loses a product whose
logarithm is at least `(1-o(1))log(D/G)`.  Hence abundance balance alone
cannot detect most of the growing transfer in this regime.  Any closure
argument must instead use the orders, successor factors, or downstream
valuation balance of the carrier rows.

This result does not contradict the reciprocal-support tail theorem.  The
set `H_P` may pay a very broad receiving support, or it may place enormous
multiplicity at a few receivers.  Nor does (12) control the abundance of
the ancestors or descendants of `H_P`.  The theorem isolates a genuinely
broad remaining obstruction: subcritical binary-simple cost forces a
large, arithmetically charged, but abundance-invisible carrier tail.
