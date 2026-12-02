# A fixed-transfer escape dichotomy

Fix an odd binary transfer \(D>1\), and put
\[
       W=\frac{D}{2^{\lfloor\log _2D\rfloor}}>1.
\]
Consider a sequence of putative unitary perfect numbers with this
binary transfer and dyadic exponent \(a\to\infty\).  The binary simple
forest has abundance
\[
       \frac{W}{1+2^{-a}}\longrightarrow W.          \tag{1}
\]
The following gives a precise obstruction to proving fixed-transfer
finiteness by abundance and compactness alone.

## Uniform terminal-path tail

Let \(R\) be the repeated odd primes in one member of the family.  For
the seed and for every simple binary-forest vertex \(p\), write
\(m_0\) and \(m_p\), respectively, for the part of \(2^a+1\) and of
\(p+1\) supported on \(R\).  The compressed binary-group identity is
the stronger all-row statement
\[
               m_0\prod_{p\in F_{2^a}}m_p=D.       \tag{2}
\]
Thus there are at most \(\Omega(D)\) **charged simple rows**
\(p\) with \(m_p>1\), not merely at most \(\Omega(D)\) charged
terminals.  This controls repeated-prime output at interior forks and
interior unary rows.  It follows by taking the \(R\)-supported part in
the defining binary-group product
\((2^a+1)\prod_{p\in F_{2^a}}(p+1)\).

Write a terminal successor as
\[
                 t+1=2^b m,\qquad b\ge1,
\]
where \(m=m_t\) is its odd repeated-prime output.  A terminal has no
simple odd divisor in its successor, so this is its full odd part.
Consequently terminal factors form a subproduct of (2).  In particular
there are at most \(\Omega(D)\) charged terminals (those with \(m>1\));
this is a consequence of, rather than a replacement for, the
all-simple-row bound.  An uncharged terminal is \(t=2^b-1\); when it
is prime, \(b\) is prime.

Assign every simple vertex to one of its terminal descendants.  The
vertices assigned to one terminal lie on its unique ancestry chain,
because a simple prime has at most one supplier.  If the terminal is
\(t\), the assigned primes at successive heights are at least
\(2^j(t-1)+1\).  Hence their total log abundance is at most
\[
              \sum_{j\ge0}\frac1{2^j(t-1)+1}
              <\frac2{t-1}\le\frac4{t+1}.           \tag{3}
\]

For \(X\ge3\), charged terminals above \(X\) therefore contribute at
most \(4\Omega(D)/(X+1)\).  For the uncharged terminals, even summing
over every integer exponent \(b\), rather than only prime exponents
that give Mersenne primes,
\[
 \sum_{2^b-1>X}\frac4{2^b}<\frac8{X+1}.             \tag{4}
\]
Thus the log abundance of all vertices assigned to terminals above
\(X\) is strictly less than
\[
                 \boxed{\frac{4\Omega(D)+8}{X+1}}.  \tag{5}
\]
This estimate permits arbitrary forks and overlaps; assigning a vertex
once can only decrease the path overcount.  Interior charged rows have
already been included in (3); their finite global number from (2) is
not being silently treated as terminal charge.

Equivalently, for every \(\varepsilon>0\), all but \(\varepsilon\) of
the log abundance lies on the union of at most
\[
 H(D,\varepsilon)
 =\Omega(D)+\left\lfloor\log _2\!\left(
       1+\frac{4\Omega(D)+8}{\varepsilon}\right)\right\rfloor
                                                               \tag{6}
\]
terminal ancestry chains: take the terminal cutoff
\(X=(4\Omega(D)+8)/\varepsilon\) in (5).  This is a finite
**heavy-path cover**, not a bound on the number of vertices, the total
number of terminals, the dyadic cost, or the number of forks in an
individual forest.  The omitted paths are abundance dust, but can
still carry unbounded exact-arithmetic information.

For context, this should not be confused with the existing
[bounded-terminal exact-gap theorem](erdos1052-one-terminal-chain.md#an-exact-gap-for-forests-with-forks): when an actual terminal cap is supplied, its verifier gives fixed-transfer finiteness in the
stated transfer ranges.  The cover (6) is only \(\varepsilon\)-dependent,
so it supplies no such terminal cap and does not invoke that theorem.
Separately, the [terminal classification](erdos1052-terminal-prime-bounds.md#classification-with-at-most-one-terminal) proves that every actual solution with \(a\ge4\) has at
least two terminal simple primes; the present argument is compatible
with, and does not replace, that finite-terminal result.

## The escape dichotomy

Take a diagonal subsequence on which membership and exponent of every
fixed odd prime stabilise.  Estimate (5) gives the needed uniform
abundance tail after one further split.  First choose \(X\) so that
the paths assigned to terminals above \(X\) have log abundance below
\(\varepsilon/2\).  There are at most
\(\Omega(D)+\lfloor\log _2(X+1)\rfloor\) remaining terminal paths.
On each such path, the log abundance of vertices above a prime cutoff
\(Y\) is at most \(2/(Y-1)\).  Taking \(Y\) large makes their combined
tail smaller than \(\varepsilon/2\), uniformly across the sequence.
Thus the simple abundance passes to the limit, and the limiting simple
forest has abundance exactly the rational number \(W\).  It is
infinite: a finite product of simple
abundance factors has positive 2-adic valuation, whereas
\(v_2(W)=-\lfloor\log _2D\rfloor<0\).

If the limiting forest has infinitely many terminal primes, at most
\(\Omega(D)\) of them are charged by (2).  All the rest are distinct
primes of the form \(2^b-1\).  Hence:
\[
 \textit{the sequence forces infinitely many Mersenne primes as
 limiting terminal rows.}                                  \tag{7}
\]

Suppose instead that the limiting forest has finitely many terminals.
Every fixed vertex has a terminal descendant, by strict decrease along
children.  Each terminal has a unique upward ancestry chain; two such
chains, once merged, have the same later ancestors.  After finitely many
merges and the finitely many rows charged by (2), the infinite part is a
finite disjoint union of pure unary prime tails
\[
                  q_{n+1}=2^{u_n}q_n-1.             \tag{8}
\]
There cannot be exactly one infinite tail.  Removing the finite factors
would make its abundance rational, contrary to the established
irrationality of an infinite pure unary prime path.  Therefore:
\[
 \textit{at least two infinite pure prime tails survive, and the
 product of their individually irrational abundances is rational.} \tag{9}
\]

Consequently every unbounded fixed-transfer family must realise one of
the two hard escape mechanisms (7) or (9).  This is not a finiteness
proof: infinitude of Mersenne primes is open, and current one-path
irrationality does not rule out a rational product of two or more path
abundances.  It does show that arbitrary branching is not diffuse in
the abundance metric: outside a uniformly finite collection of terminal
chains it carries arbitrarily little log abundance, even though it may
still carry unbounded dyadic cost and control the exact seed equation.
