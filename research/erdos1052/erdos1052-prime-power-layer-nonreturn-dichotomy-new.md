# Prime-power primitive layers cannot return to their source

This note gives an unconditional physical-row constraint for one repeated
odd source. It applies when the source exponent contains a power of the
source base itself. The conclusion is a quantified four-way burden, not a
uniform bound for the binary exponent.

Let `p^e` be a repeated odd row in a unitary perfect number and suppose

\[
 e=2^t m,\qquad t\ge1,\qquad m\text{ odd},\qquad
 k=v_p(e)=v_p(m)\ge1.                                  \tag{1}
\]

Let `G` be the complete compressed group of this source. Write

\[
 H=e-V_{p,p}>0                                         \tag{2}
\]

for the valuation entering the source column from outside `G`, and let
`O_G` be the odd product, with valuation multiplicity, which `G` sends to
repeated bases different from `p`. The established compressed-group size
estimate from
[`erdos1052-compressed-suppliers.md`](erdos1052-compressed-suppliers.md) is

\[
 e<3H\frac{p^H}{O_G}.                                  \tag{3}
\]

## The non-returning primitive roots

For `1<=j<=k` put

\[
 d_j=2^t p^j.                                         \tag{4}
\]

Since `e/d_j` is odd, `p^{d_j}+1` divides `p^e+1`. Bang--Zsigmondy,
applied to `p^{2d_j}-1`, gives a prime `r_j` with

\[
 \operatorname{ord}_{r_j}(p)=2d_j,
 \qquad r_j\mid p^{d_j}+1\mid p^e+1.                 \tag{5}
\]

There is no exception: the possible index-two exception is excluded by
`2d_j>=12`, and the exceptional index-six case has base two rather than the
odd base `p`. The `r_j` are distinct because their orders are distinct. Also

\[
 r_j\equiv1\pmod {2d_j},
 \qquad r_j>2^{t+1}p^j.                               \tag{6}
\]

In particular `r_j=1 mod p` and hence, for every positive integer `f`,

\[
 r_j^f+1\equiv2\pmod p.                               \tag{7}
\]

Thus the physical row at `r_j`, whether simple or repeated, can never
supply even one copy back to the source column `p`. No choice of its final
exponent changes the conclusion.

Because `t>=1`, (6) also gives `r_j=1 mod 4`. Therefore the physical row at
`r_j` has exact dyadic cost one for every possible final exponent. If it is
simple, then

\[
 \frac{r_j+1}{2}>1,\qquad \frac{r_j+1}{2}\equiv1\pmod p. \tag{8}
\]

So it is not terminal, and none of its immediate odd successors is `p`.

## A physical four-way count

Among the `k` primitive roots, let `R` be the number whose physical rows
are repeated, let `S=k-R` be the number whose physical rows are simple, and
let `Y` be the number of those `S` simple roots which have at least one
immediate repeated odd successor.

For every one of the remaining `S-Y` simple roots, choose one immediate
simple child. These children are distinct: a simple physical column has a
unique supplier, whereas roots belonging to different `j` are distinct.
They are also distinct from all the `r_j`, because a primitive root already
receives from `p^e` and could not remain simple if it received again.

The source row has cost one, every `r_j` row has cost one, and every chosen
child costs at least one. If `a=v_2(N)`, the global odd-row dyadic budget
therefore gives

\[
 \boxed{\quad a\ge k+S-Y=2k-R-Y.\quad}                 \tag{9}
\]

On the output side, every repeated `r_j` contributes its selected direct
occurrence to `O_G`. For each of the `Y` remaining roots choose one
immediate repeated-successor occurrence. All these occurrences are
distinct; if several hit the same repeated base, `O_G` retains their
multiplicity. This also covers a chosen child which coincides with a
repeated primitive root: the direct occurrence from `p^e` and the child
occurrence are two separate factors in that repeated column. Likewise,
other branches supplying the same column can only increase `O_G`. Hence

\[
 O_G\ge 3^Y\prod_{j:\ r_j\ {\rm repeated}}r_j
 >3^Y2^{(t+1)R}p^{R(R+1)/2}.                          \tag{10}
\]

The last inequality uses the smallest possible `R` indices to minimise the
product. Combining (1), (3), and (10) gives the strict constraint

\[
 \boxed{
 k+\frac{R(R+1)}2+Y\log_p3
 <H+\log_p(3H)-\bigl(t+(t+1)R\bigr)\log_p2.
 }                                                     \tag{11}
\]

In particular the weaker but simpler form

\[
 k+\frac{R(R+1)}2+Y\log_p3<H+\log_p(3H)              \tag{12}
\]

always holds.

Equations (9) and (11) are a four-way burden. A large `p`-power in the
source exponent forces some combination of large exterior input `H`, many
repeated primitive roots, many immediate repeated cross-outputs, or many
distinct two-level simple rows in the physical dyadic budget. No simplicity
assumption is made in deciding the alternatives.

## Why this does not give the uniform exponent bound

The surviving escape is precise. All `k` primitive roots may be simple,
and each may have a distinct simple child. Then `R=Y=0`, (9) says only
`a>=2k`, while (11) says only

\[
 k<H+\log_p(3H)-t\log_p2.
\]

Both are compatible with `k`, `H`, and `a` growing together. The child
forests may later return to `p`, export to moving repeated bases, or continue
through giant simple rows. Multiplicative order proves the first-generation
non-return (7), but does not stop these deeper paths.

Accordingly this result sharpens the high-seed obstruction in the even,
`p|e` phase but does not close it. A uniform finish would still need a bound
on the exterior input, a lower bound for export deeper in these disjoint
forests, or a uniform obstruction to the simple two-level escape.
