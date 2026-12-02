# Exact half returns and the depth of near-half returns

Let \(p^E\) be an odd repeated component of a unitary perfect
number. In its simple forest, let a row at \(x\) return exactly
\(h=v_p(x+1)>0\) copies to \(p\). Let \(z\) be the simple
root above \(x\), and let \(k\) be the number of simple edges
from \(z\) to \(x\). The path can pass through vertices with
arbitrary other odd output and branching. Then:

1. An exact half-return \(2h=E\) forces \(E=2\), and \(p\) must
   be a Mersenne prime. The odd part of \(p^E+1\) is then the
   single prime \(z\), and the path to the returning site has
   only unit-cost unary steps.
2. With \(s=E-2h\ge0\), the depth satisfies
   \[
     E<(2k+3)s+2k\log_p4+2\log_p30.                     \tag{1}
   \]
   In particular, if \(E\to\infty\) at fixed \(p\) and \(k\)
   stays bounded, the return stays a fixed fraction below
   half. No condition on the other returned exponents is used.

The prior [shifted-root bound](erdos1052-shifted-root-suppliers.md#isolating-the-returning-node)
gave \(2h\le E\) for arbitrary simple paths. Here the cofactor
determines what happens at equality and constrains the region
just below it.

## Path and cofactor identities

At each step towards \(x\), write the parent value plus one
as the child value times an even positive multiplier. This
multiplier includes every other factor of the parent's
successor. Number the multipliers \(m_1,\ldots,m_k\) starting
at the bottom, so \(m_1\) is immediately above \(x\). Their
composition gives
\[
  z=Mx-V,\qquad M=\prod_{j=1}^k m_j,\qquad
  r=\frac{M+V}{M}
    =1+\frac1{m_1}+\frac1{m_1m_2}+\cdots+\frac1M .
\]
An empty path has \(M=1,V=0,r=1\). In all cases \(1\le r<2\).
Write
\[
 Y=p^h,\qquad X=p^{E-h},\qquad x=UY-1,\qquad
 Q=\frac{p^E+1}{z}.
\]
Both \(U\) and \(Q\) are even. Then
\[
 B=\frac{1+Q(M+V)}{Y}
 \quad\text{is a positive integer},\qquad
 X+B=QMU,\qquad BY=1+\frac{r(X+B)}{U}.                 \tag{2}
\]
Indeed \(p^E+1=Q(MUY-(M+V))\) and \(h\le E\) by the
receiving column balance at \(p\). Dividing by \(Y\) proves
(2). Since \(r<2\le U\), (2) gives
\[
 B<\frac{X+1}{Y-1}.                                  \tag{3}
\]
If \(2h>E\), then \(Y\ge pX\) and \(h\ge2\) since
\(E\ge2\). Thus \(Y-1>X+1\), contradicting \(B\ge1\).

If \(2h=E\), then \(X=Y\), so (3) gives \(B=1\).
Equation (2) then gives \(U<2(Y+1)/(Y-1)\le4\), so \(U=2\).
Consequently
\[
 QM=(Y+1)/2,\qquad
 (2-r)M=\frac{4M}{Y+1}=\frac2Q.
\]
The left side is the positive integer \(M-V\), so \(Q=2\) and
\(V=M-1\). Equality in the bound on the sum of reverse products
requires every \(m_j=2\). Hence \(p^h+1=2^{k+2}\).
If \(h\) is even then \(p^h+1\equiv2\bmod8\), which is
impossible. If \(h>1\) is odd, \((p^h+1)/(p+1)\) is an odd
integer greater than one, again impossible. Thus \(h=1,E=2\),
\(p=2^{k+2}-1\), and \(z=(p^2+1)/2\).

In particular, for \(E=2^t\) with \(t\ge2\), the exact dyadic
return profile \(E/2,E/4,\ldots\) cannot occur in any simple
forest. This uses exact successor factorisation, which the
[rational-scale tests](erdos1052-rational-scale-returns.md#a-profile-that-passes-the-scale-tests)
by themselves do not require.

## Rational separation forces depth

Let \(s=E-2h\), set \(\theta=UB/p^s\), and let \(D_\theta\)
be its reduced denominator. By (2),
\[
 \varepsilon=\theta-r=\frac{U+\theta B}{X+B}>0,\qquad
 D_\theta\le p^s.                                     \tag{4}
\]
Equation (3), with \(X=Yp^s\) and \(Y\ge3\), gives
\(B<2p^s\). Also
\[
 \theta=r\,\frac{1+B/X}{1-1/(BY)}<5 ,
 \qquad U<5p^s,\qquad
 \varepsilon<15p^{-h}.                               \tag{5}
\]
For the bound on \(\theta\), use \(r<2\), \(B/X<2/Y\)
and \(1/(BY)\le1/Y\).

Truncate the reverse sum for \(r\) after a partial product \(P\),
starting with \(P=1\), and call the truncated value \(r_0\).
Its denominator divides \(P\). If the next multiplier is \(m\),
then \(0<r-r_0<2/(Pm)\). As \(\theta>r_0\) and their
denominators divide \(D_\theta\) and \(P\), respectively,
\[
 \frac1{D_\theta}\le P(\theta-r_0)
                         < P\varepsilon+\frac2m .
\]
Thus every next multiplier with \(P\le1/(2D_\theta\varepsilon)\)
is strictly less than \(4D_\theta\). The full value \(r\) has
denominator dividing \(M\), so \(M\ge1/(D_\theta\varepsilon)\).
If \(1/(2D_\theta\varepsilon)\ge1\), the product must cross
that threshold, and the factors up to the crossing are each
less than \(4D_\theta\). If the threshold is below one, the
same upper bound by \((4D_\theta)^k\) holds trivially. Hence
\[
 \frac{p^{h-s}}{30}
      <\frac1{2D_\theta\varepsilon}<(4D_\theta)^k
      \le(4p^s)^k.
\]
Taking logarithms and using \(2h=E-s\) yields (1).

## Consequence for a nearly conserved source

Let \(C\) be the total dyadic cost of the simple forest,
\(H\) its total return, and \(d=E-H\). Exact cancellation
of its simple columns gives \(C<d\log_2 p\) when the forest
has a positive return. Indeed its total odd abundance
\(\mathcal A\) is below two. If \(D\) is its odd output to
other repeated bases and \(W\ge2\) is the factor of
\(p^E+1\) left after removing the simple roots, then
\[
 W\,2^C D=(p^d+p^{-H})\mathcal A<2(p^d+p^{-H}).
\]
Here \(H>0\). Since \(2^C\) is even and \(p^d\) odd,
\(2^C\le p^d-1\). In particular \(d\ge1\).

Using \(k\le C\) in (1), every returning site in this group
satisfies
\[
  E < (2d\log_2 p+3)(E-2h) + 4d + 2\log_p30.           \tag{6}
\]
Thus for fixed \(p\) and \(d=O(\log E)\), even the largest
return stays below half by \(\gg_p E/\log E\) if the constant
in the bound on \(d\) is fixed. This excludes small
perturbations of the exact dyadic profile in the regime of
logarithmic external deficit. It leaves profiles whose
largest return is further below half, including profiles
obtained by distributing that share among extra sites.

## Where the large returns can occur

For a site with \(s=E-2h\), use the [individual-tree scale bound](erdos1052-rational-scale-returns.md#proof-by-removing-the-p-part-of-a-resultant)
at \(A=2\), with \(k_j=1\) only at this site and zero on all
other self-return terms. If its root is \(z\) and its tree
cost \(C_z\), the rounding error at the site is \(s/2\),
with all other return weights charged in full. After cancelling
those other weights the result is
\[
   \log_p z\ge E-2s-2C_z\log_p3.                      \tag{7}
\]
Thus if \(d=o(E)\) and \(h/E\to1/2\) for fixed \(p\),
this one root accounts for \(E-o(E)\) of the source's
logarithmic weight in base \(p\). Returns of positive
limiting relative size cannot be placed in any other tree.

A second bound constrains ancestors. Choose any nonempty
collection of self-return sites, with \(m\) the least of
their returned exponents. Let \(J\) be the total return
at and below these sites, counting a vertex only once.
In the forest polynomial, set the chosen return factors
to zero. Every chosen vertex becomes \(-1\), and terms
from below it disappear. The resulting product \(F_0\)
in the variable for the source base has degree at most
\(H-J\) and coefficient norm at most \(3^C D\), by
the recursive coefficient bound. Restoring those factors
does not change the evaluated polynomial modulo \(p^m\),
so \(WF_0(p)-1\) is a multiple of \(p^m\). It is odd,
hence nonzero. Therefore
\[
 m+J\le H+\log_p(W3^C D+1)
             <E+C\log_p(3/2)+\log_p2 .              \tag{8}
\]
The last step uses \(W2^C D\le2(p^d-1)\) from the
exact abundance identity and the even integer \(W2^{C-1}D\).

For a near-total family at fixed \(p\) with dyadic-ladder
profile \(h_i/E\to2^{-i}\) for each fixed \(i\), select
the first \(j\) sites. Their returns already use
\((1-2^{-j})E+o(E)\) of the bound in (8), and their
minimum supplies the remaining \(2^{-j}E+o(E)\).
Hence their strict descendants outside the selected
sites carry only \(o(E)\) return. In particular a larger site cannot lie above a
smaller site of positive limiting size. This argument
does not exclude the reverse ancestor order. The
[ancestor-return inequality](erdos1052-ancestral-return-gap.md)
does exclude a macroscopic ancestor above the largest
site when it returns \(E/2-o(E)\). Together with (7),
all these macroscopic returns must be in the dominant
tree, and the half-sized site is incomparable with
the others.

The [exact replay](erdos1052-half-return-depth.py)
checks the path identities and depth bound on several
actual successor paths, including the equality case
\(3^2\to5\to3\).
