# A growing immediate child below the charged seed roots

Fix an odd binary transfer $D>1$. Let $B=B(D)$ be the direct-layer
constant and put $J=\Omega(D)$. There are an absolute constant $c>0$
and an effective threshold $a_0(D)$ with the following property.
Every unitary perfect number with binary exponent $a\ge a_0(D)$ and
binary transfer $D$ has a charged simple seed root with an immediate
simple child $q$ satisfying

\[
 \boxed{\quad
 \log_2 q>
 c\sqrt{\log_2 a\,\log\log(a+3)}.
 \quad}                                                  \tag{1}
\]

Thus a fixed-transfer family in which every immediate child of every
charged seed root is at most

\[
 2^{o(\sqrt{\log a\,\log\log a})}
\]

has bounded binary exponent. This is a conditional closure of that
escape class. It does not bound children of uncharged seed roots.

## Aggregate mass at the charged roots

Use the prime-power allocation in
erdos1052-primitive-charged-root-frontier-new.md. It selects at most
$J$ charged roots and writes $Q_z$ for the product of the immediate
simple children of root $z$. Its aggregate bound is

\[
 \prod_zQ_z\ge\frac{a}{B2^JD}.                          \tag{2}
\]

The factors occurring in the different $Q_z$ are distinct. Indeed a
simple prime has a unique supplier, and the selected roots are
different physical rows.

## Distinct terminal witnesses for small children

Fix $X=2^L$. Assign to every immediate child in (2) which is at most
$X$ one terminal descendant in its simple subtree. These assignments
are distinct. Indeed, simple children have unique suppliers, so the
subtrees rooted at different immediate children are disjoint. Values
strictly decrease down a child edge, so every assigned terminal is
also at most $X$.

An uncharged terminal at most $X$ is a Mersenne prime. There are at
most $M(X)$ of them. Every charged terminal spends at least one of the
$J=\Omega(D)$ physical valuation units in the fixed transfer, and
distinct charged terminals spend distinct units. Consequently the
number $N_{\le X}$ of selected immediate children at most $X$ satisfies

\[
 N_{\le X}\le M(X)+J.                                  \tag{3}
\]

This is the same terminal allocation used in
erdos1052-fixed-transfer-upper-seed.md, now restricted to the children
of the charged roots selected by (2). The elementary prime-counting
estimate from erdos1052-unrestricted-width-cut.md gives an absolute
constant $K$ such that

\[
 M(2^L)\le K\frac{L}{\log(L+2)}.
\]

Therefore the product $P_{\le2^L}$ of all the selected immediate
children at most $2^L$ satisfies

\[
\log_2P_{\le2^L}
\le L\left(K\frac{L}{\log(L+2)}+J\right).              \tag{4}
\]

## Choosing the cutoff

Put $x=\log_2a$ and take

\[
 L=c\sqrt{x\log(x+3)}.                                 \tag{5}
\]

Choose the absolute $c>0$ sufficiently small in terms of the absolute
constant $K$. For all sufficiently large $x$, independently of $D$,

\[
 K\frac{L^2}{\log(L+2)}\le\frac{x}{4}.
\]

For fixed $D$, the remaining term $JL$ is $o(x)$. Increasing the
effective threshold $a_0(D)$ gives

\[
 P_{\le2^L}\le a^{1/2}.                                \tag{6}
\]

Increase the threshold once more so that

\[
 \frac{a}{B2^JD}>a^{1/2}.                              \tag{7}
\]

If every immediate child in the selected charged roots were at most
$2^L$, equations (2) and (6)--(7) would contradict one another.
Hence one is greater than $2^L$, proving (1).

## Exact limitation

The unrestricted first-generation estimate already forces a much
larger exterior child, of size
$2^{\Omega_D(\sqrt{a\log a})}$, somewhere below the binary seed.
It does not place that child below a charged root. The point of (1) is
precisely this charged-component localisation.

The exponent in (1) comes from balancing the logarithm $L$ of the
cutoff against the $O(L/\log L)$ possible uncharged terminal witnesses.
The proof gives no information after the forced child. It may start a
long uncharged pure tail, and its contribution $\log(1+1/q)$ to
abundance tends to zero. Thus (1) is compatible with
both branches of the fixed-transfer escape dichotomy: infinitely many
limiting Mersenne terminals, or two or more disjoint infinite pure
tails. A global bound still requires arithmetic control of the forced
child's Pratt tree or of the strict descendant which returns transfer
to the repeated core.
