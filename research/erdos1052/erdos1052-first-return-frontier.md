# First-return branches and exact dyadic tails

Fix an odd prime \(p\). Consider its simple successor forest
under an origin \(p^E\). Write \(C\) for the total dyadic cost,
\(H\) for the exponent returned to \(p\), and \(d=E-H\).
If \(E,b,d\) are powers of two, consider the return profile
\[
  \text{arbitrary exponents at least }b\text{ of total }E-b,
  \qquad b/2,\ b/4,\ \ldots,\ d.                     \tag{1}
\]
The exponents in the displayed tail each occur once.
For every fixed \(\eta>0\), this profile is impossible for all
sufficiently large \(E\) under \(b\ge E^\eta\) and
\(d=O(\log E)\). The threshold can depend on \(p,\eta\) and
the implicit constant in the deficit bound. There are no
hypotheses on tree depth, off-target transfers, or the number
or relative sizes of the exponents in the head.

In particular this excludes
\[
  E/4,\ E/4,\ E/4,\ E/8,\ E/16,\ldots,d
\]
with logarithmic \(d\), even though this profile passes
the individual [rational-scale tests](erdos1052-rational-scale-returns.md#a-profile-that-passes-the-scale-tests)
and contains no exact half-return. The premise concerns
the actual returned valuations, rather than only their
limiting relative sizes.

## Zero evaluation forces a cost at the first return in each branch

Select any nonempty collection of return sites and keep
their markers variable. Freeze unselected transfers at
their actual values. Fold every subtree with no selected
sites into its actual root value. Any entire simple tree
with no selected sites is folded into the outside cofactor.
Write \(W\) for that cofactor, including the source's even
factor and its direct repeated outputs. Let \(F(X)\) be the
product of the remaining root polynomials. Thus
\[
  W F(p)=p^E+1,\qquad
  F_v(X)=a_vX^{h_v}\prod_w F_w(X)-1 .
\]
Here \(a_v\ge2\) is even, \(h_v\) is the selected exponent
at \(v\), or zero if none was selected there. All
unselected return factors and other transfers are included
in the fixed coefficients. Let \(A_v\) denote the positive
leading coefficient of \(F_v\), and \(A=\prod_{\rm roots} A_v\).
Each retained subtree contains a selected site, so at every
retained vertex the leading coefficient is
\(a_v\prod_w A_w\).

Let \(H'\) and \(d'=E-H'\) use only the selected exponents,
and let \(u\) be their minimum. Multiplying the exact
successor identities of the retained vertices cancels their
simple interior factors. It gives \(A p^{H'}/F(p)\) equal
to their abundance product, which lies below two.
Consequently \(WA<2(p^{d'}+p^{-H'})\). On the other hand
\(W F(0)\equiv1\bmod p^u\), since every nonconstant term
contains a selected marker, and \(W F(0)\) is even.
Every nonzero even integer in that residue class has
absolute value at least \(p^u-1\). Hence
\[
  \frac{|F(0)|}{A}>
       \frac{p^u-1}{2(p^{d'}+p^{-H'})}.                 \tag{2}
\]

In each remaining tree, stop a branch at its first
selected return. These stopping vertices form the
first-return frontier. Let \(r\) be their total number.
For each one, choose the subtree below the child of
its nearest branching ancestor in this stopped tree.
That subtree has exactly one stopping vertex. If the
tree has only one stopping vertex, choose the whole
tree. Take \(A_i\) to be the leading coefficient of
the corresponding full subtree, before stopping.
The chosen subtrees are disjoint, and their coefficients
satisfy \(\prod_i A_i\le A\). We claim
\[
  \frac{|F(0)|}{A}\le
     \exp\left(-\tfrac12\sum_{i=1}^{r}\frac1{A_i}\right).
                                                               \tag{3}
\]

To prove (3), write \(B_v=F_v(0)\) and
\(\sigma_v=(|B_v|+1)/A_v\). By induction \(\sigma_v\le1\).
At a selected return the value is \(-1\), so this
holds even when it has descendants. At an unselected
vertex in the retained tree, with child indices \(i\),
\[
 \sigma_v \le
 \frac{\prod_i |B_i|+1}{\prod_i A_i}.
\]
This follows from \(a_v\ge2\). Put \(x_i=1/(|B_i|+1)\),
which lies in \((0,1/2]\) because \(B_i\) is odd.
The right side equals
\[
   \left(\prod_i \sigma_i\right)
      \left(\prod_i(1-x_i)+\prod_i x_i\right).
\]
For a unary vertex the second factor is one. At a
branching vertex, omit an index attaining the
smallest \(x_i\). The second factor is a weighted
average of the complementary products, and is at most
\(\prod_{j\ne i}(1-x_j)\). This product is at most
\(1-x_i\), since there is another index with \(x_j\ge x_i\).
Its square is therefore at most
\(\prod_j(1-x_j)\le\prod_j(1-1/A_j)\).
The squared branch inequalities multiply down to the
frontier, where the factors \(\sigma_v\) are at most one.
Each chosen private subtree contributes its factor
\(1-1/A_i\). A whole tree with no branching before
its single stopping vertex gives at least the same
saving by \(|B_{\rm root}|/A_{\rm root}\le1-1/A_{\rm root}\).
Thus \((|F(0)|/A)^2\le\prod_i(1-1/A_i)\), which implies (3).

When \(d'=u\), (2) is strictly greater than \(1/4\)
for \(p\ge3\), \(u\ge1\). Since \(W\ge2\) and \(H'>0\),
also \(A<p^u+1\). Applying arithmetic–geometric
mean to the reciprocals in (3) gives
\[
       \left(\frac{r}{2\log4}\right)^r
            < \prod_i A_i \le A < p^u+1.               \tag{4}
\]
Thus a wide first-return frontier costs more than a
fixed multiple of its width. This applies with arbitrary
branching before and after the frontier.

## A gap at every low-deficit selection

The same argument also charges returning vertices
below the frontier. Let \(M\) be the number of selected
sites. At a first-return vertex the factor in the
recursion is \(\sigma_v=2/A_v\), since \(F_v(0)=-1\).
The full subtrees rooted at the first returns are
disjoint and together contain all \(M\) selected sites.
Every such site contributes a factor at least two
to its full subtree's leading coefficient, so the
product of the \(\sigma_v\) over first returns is at
most \(2^{r-M}\). Keep these factors when multiplying
the branch inequalities in the proof of (3).
For a tree with one first-return site, the private
root still contributes its extra factor because
\[
 |B_{\rm root}|/A_{\rm root}
 =\sigma_{\rm root}-1/A_{\rm root}
 \le \sigma_{\rm root}(1-1/A_{\rm root}).
\]
Thus (3) strengthens to
\[
  \frac{|F(0)|}{A}\le 2^{r-M}
        \exp\left(-\tfrac12\sum_{i=1}^{r}1/A_i\right)
  \le 2^{r-M}\exp\left(-\frac{r}{2(p^{d'}-1)^{1/r}}\right).
                                                              \tag{5}
\]
The last step uses \(\prod_i A_i\le A\), arithmetic–geometric
mean, and \(A\le p^{d'}-1\). This last inequality follows
from the even leading coefficient and
\(A<p^{d'}+p^{-H'}<p^{d'}+1\).

Consequently every selection satisfies
\[
 (M-r)\log2+\frac{r}{2(p^{d'}-1)^{1/r}}
 <
 \log\frac{2(p^{d'}+p^{-H'})}{p^u-1}
 \le (d'-u)\log p+\log4.                                \tag{6}
\]
The first term charges nested sites, while the second
charges the surviving frontier.

In particular, fix \(p\) and a positive constant \(K\).
Let \(t=\log_2 E\). For all sufficiently large \(E\),
**any** nonempty selection with \(d'\le Kt\) satisfies
\(d'-u\gg_{p,K}t\).
To see this, use the same coefficient-norm gap argument
on \(WF(p)-1=p^E\) after freezing the other returns.
The interval from the highest degree \(H'\) to \(E\)
also satisfies the gap bound, by evaluating the entire
polynomial. With at most \(2^M\) nonzero degrees before
\(E\), this gives
\[
 E<2^M\bigl(d'+C\log_p(3/2)+\log_p2\bigr),
\]
using the retained dyadic cost at most \(C\).
The full forest satisfies \(C<d\log_2 p\le d'\log_2 p\),
so \(M\ge t/2\) for sufficiently large \(E\).
If \(r\le M/2\), the left side in (6) is at least
\(t\log2/4\). If \(r>M/2\), it exceeds
\(t p^{-4K}/8\) because \(r>t/4\) and \(d'\le Kt\).
Either lower bound, together with (6), proves the claim.

Thus a selected minimum at distance \(o(\log E)\)
from a logarithmic selected deficit is impossible
regardless of the return profile or where the sites
lie. The cut may select an arbitrary collection of
sites. In particular it may discard all those below
a given exponent. This replaces the need to identify
first-return sites from positional information in the
dyadic-tail argument below. For an exact dyadic tail,
selecting the full forest already gives \(u=d\).
For a perturbed tail in the stated regime it gives
\(u=d'+o(\log E)\).

A formal profile can retain linear slack on the logarithmic
scale. For instance, splitting each dyadic weight into
two equal copies gives a duplicated tail. With \(d\) a
power of two, cutting at a tail weight \(u\) gives
\(d'=2u\) throughout the tail. Thus the new gap condition
does not by itself exclude that profile at logarithmic
deficit. It still needs realization by prime successor
rows and the exact source identity.

## The dyadic tail creates many first returns

In (1), choose \(u\) to be the least power-of-two
multiple of \(d\) above \(C\log_p(3/2)+\log_p2\).
Then \(u=O(\log E)\), since \(C<d\log_2p\).
For sufficiently large \(E\) we have \(4u\le b\).
Select all sites with \(h\ge u\). The sum of the
weights below \(u\) is \(u-d\), so \(H'=E-u\)
and \(d'=u\).

Consider a selected tail value \(h\) between \(u\)
and \(b/2\). A monomial in the full return
polynomial with exponent in \([h,h+u)\) must use
the site of weight \(h\) and no other selected sites.
Indeed it cannot include a head site of weight at
least \(b\). The selected tail weights are distinct
powers of two, each a multiple of \(u\).
Their only subset of total \(h\) is the singleton
of weight \(h\). The total unselected weight is
\(u-d<u\), so a smaller selected subtotal yields
at most \(h-d\) and a larger one is at least \(h+u\).
Finally, a monomial that uses a site must also
use every selected ancestor, by the recursive
row equation. Thus if the site of weight \(h\)
had a selected ancestor, the interval
\((h-d,h+u)\) would be empty of polynomial degrees.

That is impossible by the exact degree-gap bound.
For completeness, write the full polynomial equation
as \(W_{\rm full}F_{\rm full}(p)-1=p^E\). The polynomial
on the left has odd constant coefficient, degree
\(H<E\), and coefficient norm at most
\(W_{\rm full}3^C D+1<2p^d(3/2)^C\), where \(D\)
is the off-target output of the full forest.
The last inequality follows from the exact abundance
bound \(W_{\rm full}2^C D\le2(p^d-1)\).
Between consecutive nonzero degrees \(j<k\), the
terms through degree \(j\) evaluate to a nonzero
multiple of \(p^k\). They are nonzero by oddness
and have magnitude at most the coefficient norm
times \(p^j\). Hence
\(k-j<d+C\log_p(3/2)+\log_p2<d+u\).
The proposed empty interval would give a gap of at
least \(d+u\), with nonzero degrees on both sides
because the polynomial has degree zero and degree \(H\).
This contradiction shows that every selected tail
site belongs to the first-return frontier.

There are \(\log_2(b/u)\) such sites, so \(r\gg\log E\)
while \(u=O(\log E)\). Equation (4) then requires
\(r\log(r/(2\log4))<\log(p^u+1)\), which fails for
large \(E\) at fixed \(p\). This proves the asserted
exclusion.

The proof uses the individual dyadic weights to force
a monomial in each required coarse block. Profiles
without that block structure, or with a substantially
larger deficit, still need a separate argument.


The argument tolerates a small total absolute perturbation.
Keep the same nominal powers \(E,b,d\). Let the sum of
the absolute changes in the named tail exponents be
\(B=o(\log E)\), let all head exponents remain at least
\(b\), and let the actual full deficit \(\widetilde d\)
satisfy \(\lvert\widetilde d-d\rvert=o(\log E)\).
Choose \(u\) on the nominal scale above
\(C\log_p(3/2)+\log_p2+2B+|\widetilde d-d|\).
The empty intervals around selected tail values shrink
by at most \(2B\), so the gap proof of the frontier
count is unchanged. The actual minimum selected
exponent is at least \(u-B\) and actual selected
deficit is at most \(u+B+|\widetilde d-d|\).
Using these in (2) and (3) bounds the sum of
reciprocals by \(O_p(B+|\widetilde d-d|+1)=o(\log E)\).
With \(r\gg\log E\) and \(\log A=O(\log E)\), the
same arithmetic–geometric mean contradiction follows.

The [replay](erdos1052-first-return-frontier.py) checks
the squared zero-evaluation inequality with exact
rationals and evaluates the width certificate on several
formal split-quarter profiles.
