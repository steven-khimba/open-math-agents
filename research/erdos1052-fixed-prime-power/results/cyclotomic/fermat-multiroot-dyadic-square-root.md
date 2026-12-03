# An exponential carry bound for imbalanced Fermat root groups

Partition the prime factors of a pure Fermat seed
\(2^E+1\), \(E=2^t\) with \(t\ge2\), into two
nonempty groups. Use the [exact divisor carry](fermat-multiroot-divisor-carry.md)
\[
 C=2^A+u,\quad D=2^B-v,\quad A+B=E,\quad
 L=\max(A,B),\quad h=|A-B|.
\]
Here \(A=\lfloor\log_2 C\rfloor\), and \(u,v\) are
positive and odd. The positive integer carry \(m\)
and a signed integer \(Y\) satisfy
\[
 Y^2=m2^{L+2}+m^2-2^{h+2},
 \qquad Y\equiv m\pmod{2^{h+1}}.
\tag{1}
\]
For \(A\ge B\), use \(Y=m+2^{h+1}v\). For \(B>A\),
use \(Y=m-2^{h+1}u\).

Suppose \(0<h<L/2\), and let \(N\) be a nearest
integer to \(L/(2h)\). If \(N\le t+3\), then
\[
 \boxed{\quad
 \log_2 m\ \ge\
 \frac{h}{4N}-1-\frac{3}{2N}
 \ \ge\ \frac{h^2}{2(L+h)}-\frac52 .
 \quad}
\tag{2}
\]
In particular, for any fixed \(0<\eta<1/2\),
throughout the range \(\eta L\le h<L/2\) the
carry is at least \(2^{\eta^2 L/3-O(1)}\) once
\(t\) is sufficiently large. This bound needs
no smoothness or fixed-squareclass assumption
on the carry. The grouping can contain any number
of seed roots on either side.

The proof gives the sharper bound, for any
integer \(1\le N\le t+3\),
\[
 \log_2 m\ \ge\
 \frac{\min\{L,(N+1)h\}-\max\{L/2,Nh\}-2N-3}{2N}.
\tag{4}
\]
One can choose \(N\) to maximize the right side.
For example if \(B=(2/5+o(1))E\), choosing \(N=1\)
gives \(\log_2 m\ge E/20-o(E)\), forcing a neutral
subgroup of that span to have a leaf exponent at
most \(11E/40+o(E)\).

## Truncating the square root in the dyadic metric

Since \(h>0\), \(m\) is odd. Put \(x=2^h/m^2\)
in the rationals with odd denominator. The formal
square-root expansion is
\[
 \sqrt{1-4x}=1-2\sum_{\nu\ge1}{\cal C}_{\nu-1}x^\nu,
\]
where \({\cal C}_i\) is the \(i\)-th Catalan
number. Take
\[
 S_N=m\left(1-2\sum_{\nu=1}^N
                    {\cal C}_{\nu-1}x^\nu\right).
\]
The square of the truncated polynomial agrees
with \(1-4x\) through degree \(N\). Every
remaining coefficient is divisible by 4, since
it is a sum of products of two nonconstant even
coefficients. Therefore
\[
 S_N^2 \equiv m^2-2^{h+2}
                   \pmod{2^{(N+1)h+2}}.
\]
Both \(S_N\) and the signed \(Y\) in (1) are
congruent to \(m\) modulo 4. Thus their sum
has exact 2-valuation 1. Subtracting their
squares and dividing by the sum yields
\[
 m^{2N-1}Y\equiv
 m^{2N}-2\sum_{\nu=1}^N
      {\cal C}_{\nu-1}\,2^{\nu h}m^{2N-2\nu}
       \pmod{2^{\,G+1}},
 \quad G=\min\{L,(N+1)h\}.
\tag{3}
\]
Both sides of (3) are now ordinary integers.

## Comparing their real sizes

Suppose that \(w=\log_2m\) satisfies
\(2Nw+2N+3<G-\max\{L/2,Nh\}\).
In particular \(m<2^L\).
Equation (1) gives \(|Y|<3\sqrt m\,2^{L/2}\),
so the left side in (3) has magnitude less than
\(2^{L/2+2Nw+2}\). Using
\({\cal C}_i\le4^i\), the absolute value of the
right side is at most \(2^{Nh+2Nw+2N}\).
The difference has absolute value less than
\(2^{G+1}\). Thus (3) would be an equality.
Reducing this equality modulo \(m^2\) leaves only
its term of index \(N\). For \(N\ge2\) the left
side is divisible by \(m^2\), so the equality
would force \(m^2\mid{\cal C}_{N-1}\). For \(N=1\),
reduction modulo \(m\) gives \(m\mid{\cal C}_0=1\).

But the [least-carry obstruction](fermat-multiroot-divisor-carry.md#the-least-congruence-carry-is-absent-in-central-splits)
gives \(m\ge2^{t+2}+1\) in this range, while
\({\cal C}_{N-1}\le2^{2N-2}\le2^{2t+4}<m^2\).
This contradiction proves (4). The nearest-integer
choice gives \(|Nh-L/2|\le h/2\). Since \(h<L/2\),
this gives \(G-\max\{L/2,Nh\}\ge h/2\), and hence
the first inequality in (2). The bound
\(N\le L/(2h)+1/2\) proves the second.

## Consequence for neutral subgroups

If \(D\) is a product of neutral root components
of dyadic span \(B\), its exact gain minus one is
\(v/D\asymp\sqrt m\,2^{-L/2}\). Thus, under the
hypotheses of (2), its gain exceeds one by at least
\[
                 c\,2^{-L/2+h^2/[4(L+h)]}
\]
for an absolute \(c>0\). The leaf path cover
then forces a Mersenne leaf in that subgroup of
exponent at most
\(L/2-h^2/[4(L+h)]+O(1)\). Both conclusions apply
to every qualifying partition of the same packet.

The [exact replay](check_fermat_multiroot_dyadic_square_root.py)
checks 500 independently lifted dyadic square
roots and both orientations of an exact \(F_7\)
divisor split.
