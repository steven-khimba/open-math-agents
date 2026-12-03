# Near-target cuts in the Aurifeuillean packets

Fix an R1 core \(q^e\). Take an allowed prime \(\ell\mid m=a/2\)
and one of its two inherited [Aurifeuillean packets](r1-aurifeuillean-charge.md).
Write \(Y=2^{(\ell-1)/2}\) and put

\[
 F=2Y^2+2\sigma Y+1,\qquad
 S=F/c,\qquad
 G=R\,2Y^2/F,\qquad
 \delta=|G-R|.
\]

Here \(\sigma\in\{1,-1\}\), \(c=5\) for the divided packet and
\(c=1\) for the untouched packet, \(S\) is the seed, \(G\) is
the packet's full gain, and \(R\) is its dyadic gain lane. For
fixed \(q^e\) only finitely many lanes are possible, and \(R>1\).
In particular, at zero charge the untouched plus factor would
require near-2 gain, and the untouched minus factor is covered
by the [neutral ladder obstruction](t1-aurifeuillean-limits.md).

Let \(A\) be the gain of a prefix retaining all ordinary vertices
through some prime cutoff. Let \(T\) be the omitted forest. The
condition \(|A-R|\le\eta\delta\), for a constant \(\eta\ge1\),
compares the prefix's gain with the full packet's distance from
the limiting lane. As \(\ell\to\infty\), \(A/R\to1\) and
\(Y\delta/A\to1\), uniformly over these prefixes and the fixed
core's finitely many lanes.

## Width and depth at a cut

Set \(\varepsilon=G/A-1\). If \(\sigma=+1\), then \(A\le G<R\)
and \(\varepsilon\le(\eta-1)\delta/A\). If \(\sigma=-1\), the
bound is \(\varepsilon\le(\eta+1)\delta/A\). In the latter case,
if \(A\ge R\), it improves to \(\varepsilon\le\delta/A\).

The omitted forest has roots among the original seed roots.
For each omitted vertex \(r\), let \(d_r\) be the product of its
omitted ordinary children. Unique supply gives

\[
 \prod_{r\text{ omitted root}} r
   =\prod_{r\in T}\frac{r}{d_r}
   \le S.
\]

Every factor \(r/d_r\) is at least 1, since \(r+1\ge2d_r\).
So the product of the omitted leaves is at most \(S\). Every
omitted vertex \(p\) obeys \(p^{-1}\le\varepsilon=O_\eta(1/Y)\),
and three omitted leaves would have product \(\gg_\eta Y^3\)
against \(S=O(Y^2)\). Thus there are at most two omitted leaves
for every fixed \(\eta\) and all sufficiently large \(\ell\).

If there are two leaves \(p,p'\), then

\[
 4\le S\varepsilon^2,
\]

by \(pp'\le S\) and \(1/p+1/p'\le\varepsilon\).
The inequality is checked in [Lean](AurifeuilleanCut.lean).
Since \(S/Y^2\to2/c\), two leaves require the relevant leading
coefficient of \(Y\varepsilon\) to be at least \(\sqrt{2c}\).
At \(\eta=2\) this rules out two leaves in the divided packet,
in the untouched plus packet, and in the untouched minus
packet whenever \(A\ge R\). In each of these cases the omitted
forest is empty or a single chain.

In the two-leaf case with two fixed bounds \(p,p'\gg_\eta Y\), the
product of all omitted roots is already \(\gg_\eta Y^2\).
There can be no retained seed root, since each original seed
prime is at least \(4\ell+1\). The formula above gives

\[
 \prod_{r\text{ omitted nonleaf}}\frac{r}{d_r}
   \le \frac{S}{pp'}
   \le \frac{S\varepsilon^2}{4}.
\]

Each \(r/d_r\ge2-1/d_r=2-o(1)\), since \(d_r\) contains a
factor \(\gg_\eta Y\). This bounds the number of omitted
nonleaves by a constant depending only on the window, and
bounds every nonleaf multiplier \((r+1)/d_r\). In particular
at \(\eta=3/2\) the only possible two-leaf case is the untouched
minus packet with \(A<R\); then the right side is at most
\(25/8+o(1)<4\). There is at most one omitted nonleaf.
If there is one, its multiplier is even and at most
\(25/8+o(1)\), hence it is 2. That nonleaf is either the
prime seed with two omitted children, or one of two seed roots
with one omitted child.

## The natural window excludes both three-vertex cases

At \(\eta=1\), in the untouched minus packet with \(A<R\),
the right side in the previous inequality is \(2+o(1)\).
There is still at most one omitted nonleaf of multiplier 2.
Write \(S=2Y^2-2Y+1\) in this packet.

If there is one seed root \(S\) with both \(p,p'\) omitted,
the factorization \(S+1=2pp'\) gives \(pp'=Y^2-Y+1\).
The omitted gain is \(2(pp'+p+p'+1)/S\), so

\[
 \frac{A}{R}=\frac{Y^2}{Y^2-Y+2+p+p'}.
\]

The arithmetic mean bound gives \(p+p'>2Y-1\), and hence
\(p+p'\ge2Y\). The [checked rational inequality](AurifeuilleanCut.lean)
then gives \(1-A/R>(2Y-1)/S=\delta/R\) for \(Y\ge6\),
contradicting the cut condition.

If there are two seed roots, the omitted vertices are \(2p-1,p\)
and \(p'\) with \((2p-1)p'=S\). The omitted gain is
\(2(p+1)(p'+1)/S\), so

\[
 \frac{A}{R}
   =\frac{Y^2}{Y^2-Y+3/2+p+(3/2)p'}.
\]

Indeed \(2pp'=S+p'\), and \(p+(3/2)p'\ge\sqrt{6pp'}>\sqrt{3S}\).
For sufficiently large \(Y\), this is greater than \(2Y+1/2\).
The same rational inequality excludes this case too.

Consequently, at a cut within the full packet's distance
\(\delta\) from \(R\), the omitted forest is empty or a single
chain, except when the untouched minus packet has exactly two
prime seed roots and the omitted forest consists of just those
two roots. These cuts need not contain the whole packet.

## Dyadic budget above the cut

Let \(W=\sum_{r\in T}v_2(r+1)\), let \(J\) be the full charge
and \(v\) the charge of the prefix. Let \(B\) be the product of
the ordinary primes still awaiting an ordinary supplier in the
prefix. Cancellation of supply inside the prefix gives

\[
 U=cq^{J-v}B,\qquad A/R=2^{\ell-W}/U,\qquad G/A=2^WU/F .
\]

The prefix is nonempty for sufficiently large \(\ell\) since
\(A/R\to1\) and \(R>1\). Thus \(U\) is an odd integer at least
3. This implies \(\ell-W>0\), and
\(|2^{\ell-W}-U|\ge1\). The cut condition therefore gives

\[
 2^W\le\eta\,|2\sigma Y+1|\,(G/A),\qquad
 W\le(\ell-1)/2+1+\log_2\eta+o(1).
\]

The restrictions concern the upper part of the tree once the
gain enters the specified window. The lower parts of the
ordinary forests, and hence the general R1 family, remain open.
