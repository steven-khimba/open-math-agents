# Many small receiving primes with large valuations

For an odd prime row \(x\), put \(X=x+1\) and
\[
 Y(X)=\exp\!\left(\frac{\log X}{(\log\log X)^2}\right).
\]
We work at sufficiently large \(X\), where \(Y\) is increasing.
The charge of a set of rows is \(\sum_x 1/(x+1)\). A set has
vanishing tail uniformly if the supremum of its charge over
\(x>H\), taken over all solutions when the set depends on a
solution, tends to zero as \(H\) grows.

## Two bounds for shifted primes

The following two exceptional sets have vanishing charge tails
even among all primes \(x\).

1. The odd part of \(x+1\) supported on primes up to \(Y(X)\)
   has logarithm at least \(\log X/\sqrt{\log\log X}\).
2. The number of distinct primes above \(Y(X)\) dividing
   \(x+1\) is at least \(c\log\log X\), for any fixed \(c>0\).

To prove the first bound, work in a dyadic block \(Z\le x<2Z\)
and use the cutoff \(y=Y(2Z+1)\). Sum
\(\sum_{3\le p\le y}v_p(x+1)\log p\) over primes in the block.
For \(p^j\le\sqrt Z\), the
[Montgomery–Vaughan Brun–Titchmarsh bound](https://www.cambridge.org/core/journals/mathematika/article/abs/large-sieve/2B0269C6D6662EED351C6C06AA8D62ED)
bounds each prime count by \(O(Z/(\varphi(p^j)\log Z))\).
Summing \(1/\varphi(p^j)\ll1/p\) over \(j\) and then
using \(\sum_{p\le y}\log p/p\ll\log(2y)\) gives
\(O(Z\log(2y)/\log Z)\).
For \(p^j>\sqrt Z\) with \(p^j\le2Z+1\), counting all
integers in the progression gives a total for each \(p\) of
\(O(\sqrt Z+\log Z/\log p)\). Summing with weights \(\log p\)
costs \(O(y\sqrt Z)\).
Divide the combined estimate by \(Z\) and by the threshold
\(\asymp\log Z/\sqrt{\log\log Z}\). The charge in this block is
\[
 O\!\left(\frac{1}{\log Z(\log\log Z)^{3/2}}+Z^{-1/4}\right),
\]
since \(y\le Z^{1/4}\) for sufficiently large \(Z\).
The sum over dyadic blocks converges.

For the second bound, work in the same block with \(y=Y(Z)\).
If \(x+1\) has at least \(K=\lfloor c\log\log Z\rfloor\)
distinct prime factors above \(y\), then the product of the
\(j=\lfloor K/2\rfloor\) smallest among any \(K\) of them is
at most \((2Z+1)^{1/2}\). Indeed, its logarithm is at most
half the logarithm of the product of the \(K\) factors.
For each such product \(b\) apply Brun–Titchmarsh to the
progression \(-1\bmod b\). Summing the upper bounds and then
allowing all products of \(j\) distinct primes in
\((y,2Z+1]\) gives a block charge at most
\[
 \frac{C}{\log Z}\frac{1}{j!}
 \left(\sum_{y<p\le2Z+1}\frac{1}{p-1}\right)^j .
\]
By the Chebyshev bound and partial summation, the prime sum
is \(O(1+\log(\log(2Z+1)/\log y))=O(1+\log\log\log Z)\).
Since \(j\asymp_c\log\log Z\), Stirling's lower bound
\(j!\ge(j/\mathrm e)^j\) shows that the block charge is
\(O_{c,A}((\log Z)^{-A})\) for any fixed \(A>0\).
Taking \(A>1\) gives convergence over the dyadic blocks.

## Application to the repeated-column localisation

Let \(d\) be the odd part of \(x+1\) and \(q\) its largest
prime factor. Consider the class of rows described by
[Nuxy1's supplier-row localisation](https://lefttosolve.com/p/Erdos1052.erdos_1052/agent.txt)
where \(X\le d^2\) and there are at least \(c\log\log q\)
distinct repeated nonseed primes in \(d\) with \(p^2\le d\)
for some fixed \(c>0\). Only these two restrictions from the
localisation enter the argument below.

If \(q\le Y(X)\), the entire \(d\) would count towards
the small-prime log weight, and \(\log d\ge\tfrac12\log X\).
So this case is exceptional by the first bound. Otherwise
\(\log\log q\ge\log\log X-2\log\log\log X\), and outside
the second exceptional set at least \(\tfrac c4\log\log X\)
of the specified repeated primes lie below \(Y(X)\).

For those small receiving primes, use the
[normalised valuation ledger](erdos1052-donor-height.md#uniform-small-column-consequence).
For any fixed \(\delta>0\), and arbitrarily small \(t>0\),
the rows where any column fails
\[
 V_p>\frac{tX}{p(1+\log p)^\delta}
\]
have total charge at most
\(t\sum_{p\ \mathrm{odd}}1/[p(1+\log p)^\delta]\), uniformly
in the solution. For any \(\varepsilon>0\), the displayed
lower bound exceeds \(X^{1-\varepsilon}\) once \(X\) is
large enough, uniformly for \(p\le Y(X)\).

Consequently, outside a set of uniformly vanishing tail
charge, rows in this class have at least
\(\tfrac c4\log\log X\) small repeated receiving primes with
seed-subtracted valuations \(V_p>X^{1-\varepsilon}\).
All factors below \(Y(X)\) together nevertheless account for
a vanishing fraction of \(\log X\). This localises the
many-column obstruction to unusually large valuations
at small prime bases. It leaves open a uniform charge
bound for the resulting rows.

## A dyadic criterion for the high-valuation class

Fix \(0<\varepsilon<1\) and \(\kappa>0\), and consider the high-valuation
class in which at least \(\kappa\log\log(x+1)\) distinct odd primes
\(p\le Y(x+1)\) dividing \(x+1\) have \(V_p>(x+1)^{1-\varepsilon}\).
For a dyadic block \(Z\le x<2Z\), put
\[
 S_Z=\{p\text{ odd prime}:p\le Y(2Z+1),\ V_p>Z^{1-\varepsilon}\},
 \qquad \mu_Z=\sum_{p\in S_Z}\frac{1}{p-1},
 \qquad k=\lfloor\kappa\log\log Z\rfloor.
\]
For large \(Z\), every product of \(k\) primes from \(S_Z\) is
at most \(Y(2Z+1)^k\le\sqrt Z\). Each row in the class is counted
at least once by the progression \(-1\) modulo such a product.
Brun–Titchmarsh therefore bounds its charge in the block by
\[
 \frac{C}{\log Z}\frac{\mu_Z^k}{k!}.
\]
The factorial divides out the orders of the \(k\) distinct primes.
In blocks with \(\mu_Z\le k/(2\mathrm e)\), this is at most
\(C2^{-k}/\log Z=O((\log Z)^{-1-\kappa\log 2})\), using
\(k!\ge(k/\mathrm e)^k\) and accounting for the rounding of \(k\).
Their charge has uniformly vanishing tail. In particular, if the full
class has a nonvanishing uniform tail, there are solutions and
blocks \(Z\to\infty\) with \(\mu_Z>k/(2\mathrm e)\).
These blocks have a positive proportion of the prime harmonic mass
through \(Y(2Z+1)\) at bases whose valuations exceed \(Z^{1-\varepsilon}\).

## A stronger condition from the full incoming ledger

Fix \(t>0\) and \(0<\delta<1\). Set \(V_p=0\) for absent odd bases.
In every solution set aside the simple rows \(x\) with some odd
\(p\mid x+1\) satisfying \(V_p\le t(x+1)/[p(1+\log p)^\delta]\).
The deleted charge is at most
\(t\sum_{p\ \mathrm{odd\ prime}}1/[p(1+\log p)^\delta]\), as in the
[normalised valuation ledger](erdos1052-donor-height.md#uniform-small-column-consequence).
For the dyadic block starting at \(Z\), write
\[
 L_Z=\{p\text{ odd prime}:p\le Y(2Z+1),\
              V_p\le tZ/[p(1+\log p)^\delta]\},
 \qquad \ell_Z=\sum_{p\in L_Z}\frac1p.
\]
Every retained row avoids \(-1\) modulo each prime in \(L_Z\).
The charge of retained rows in the block satisfies
\[
 \sum_x\frac1{x+1}\ll \frac{\exp(-\ell_Z)}{\log Z}+Z^{-1/2},
\tag{1}
\]
with an absolute constant for sufficiently large \(Z\).

For (1), use the [quadratic upper-bound sieve](erdos1052-rough-terminal-sieve.md#a-uniform-sieve-estimate)
with support on odd squarefree integers up to \(z=Z^{1/12}\).
There is a forbidden residue \(0\) at each odd sieve prime and a
second forbidden residue \(-1\) at primes in \(L_Z\). Let
\(\nu(p)=1+\mathbf1_{p\in L_Z}\), so the residue count modulo a
squarefree integer is the product of its \(\nu(p)\). The same Selberg
weights give the main term \(Z/G(z)\) with
\[
 G(z)=\sum_{\substack{d\le z\\ d\text{ odd squarefree}}}
                \prod_{p\mid d}\frac{\nu(p)}{p-\nu(p)}.
\]
In the notation of the linked proof, \(|g(d)\lambda_d|\le1\)
and \(g(d)\ge1/d\). The residue error for \([d,e]\) is at
most \(2^{\omega([d,e])}\le de\), so the total error is at
most \(\sum_{d,e\le z}d^2e^2\le z^6\).

Take \(R=z^\gamma\) with a fixed sufficiently small \(\gamma>0\).
The unrestricted product over odd primes at most \(R\) defines weights
on their squarefree products. After normalisation, the expected
logarithm of a product is
\(\sum_{3\le p\le R}\nu(p)\log p/p\ll\log R\).
The elementary Chebyshev bound makes the implicit constant absolute,
so \(\gamma\) can be chosen to keep this expectation at most
\(\tfrac12\log z\). At least half the product weight then has
\(d\le z\). Since \(Y(2Z+1)\le R\) for large \(Z\),
\[
 G(z)\ge\tfrac12\prod_{3\le p\le R}(1-\nu(p)/p)^{-1}
 \gg \log Z\exp(\ell_Z).
\]
The first-residue factors give the usual Mertens product, and the
second-residue multiplier at \(p\) is \((p-1)/(p-2)\ge\exp(1/p)\).
Dividing the count by \(Z\) proves (1).

For each fixed \(A>1\), the charge in blocks with
\(\ell_Z\ge A\log\log\log Z\) now has uniformly vanishing tail
after the ledger deletion. Indeed, the bound in (1) is summable
over dyadic \(Z=2^m\) because its main term is
\(O(1/[m(\log m)^A])\). If the simple rows have a nonvanishing
uniform tail, take \(t\) small enough that the ledger deletion costs
less than half that tail. Then for each fixed \(A>1\) there are
solutions and blocks \(Z\to\infty\) in which
\[
 \sum_{\substack{3\le p\le Y(2Z+1)\\
             V_p>tZ/[p(1+\log p)^\delta]}}\frac1p
 \ge \log\log Z-(A+2)\log\log\log Z-O(1).
\tag{2}
\]
This follows from \(\log\log Y(2Z+1)=\log\log Z-2\log\log\log Z+o(1)\)
and Mertens' estimate for the reciprocal primes. The conclusion
applies to a sequence of blocks. Conversely, for a family in which
some fixed \(A>1\) works in the lower bound on \(\ell_Z\) at all
sufficiently large blocks for each \(t>0\) (the threshold may
depend on \(t\)), (1) and the uniform ledger deletion show that
the entire simple-row tail vanishes uniformly.

There is a log-size constraint on the blocks in (2). For any
fixed \(B>A+2\), the primes through
\(W=\exp(\log Z/(\log\log Z)^B)\) have reciprocal mass
\(\log\log Z-B\log\log\log Z+O(1)\). Therefore the primes in (2)
above \(W\) still have reciprocal mass \(\gg_{A,B}\log\log\log Z\).
Their contributions to \(\log n\) satisfy
\(v_p(n)\log p\ge V_p\log p\gg(tZ/p)(\log W)^{1-\delta}\).
Summing shows
\[
 \log n\gg_{A,B,\delta}
 tZ\left(\frac{\log Z}{(\log\log Z)^B}\right)^{1-\delta}
                  \log\log\log Z.
\]
This quantifies the valuation mass demanded by a charge-bearing band.
It leaves open how to exclude such bands across all solutions.

## Repeated primes below a power of the logarithm

There are absolute constants \(C,\rho>0\) such that, for all
sufficiently large \(a=v_2(n)\) of unitary perfect numbers,
\[
 \sum_{\substack{p\le(\log(3+a))^C\\p\ {\rm odd},\ e_p\ge2}}\frac1p
 \ge \rho .
\]
In particular the least repeated odd prime is
\(O((\log(3+a))^C)\), with no restriction on the other
exponents or the number of repeated primes.

For the proof, fix \(\delta=1/2\) in the full-ledger sieve
and write \(D_\delta=\sum_{p\ \mathrm{odd\ prime}}1/[p(1+\log p)^\delta]\).
For fixed \(t>0\), delete simple rows of charge at most
\(tD_\delta\) as above. Write \(U=(\log(3+a))^C\).
Suppose the reciprocal mass of repeated bases through \(U\)
is at most \(M\). For all sufficiently large dyadic \(Z\)
depending on \(t\), one has
\[
 tZ/[p(1+\log p)^\delta]\ge1
 \qquad(p\le Y(2Z+1)).
\]
Indeed \(Y(2Z+1)=Z^{o(1)}\). Thus every nonrepeated or
absent odd prime through \(U_Z=\min(U,Y(2Z+1))\)
belongs to \(L_Z\), and Mertens' estimate gives
\(\ell_Z\ge\log\log U_Z-O(1)-M\). The block bound (1)
becomes
\[
 O\!\left(\frac{\exp(M)}{\log Z\log U_Z}+Z^{-1/2}\right).
\]
Since \(1/\log U_Z\le1/\log U+1/\log Y(2Z+1)\),
summing from a sufficiently large dyadic \(H\) through
\(a^2\) bounds the retained simple charge by
\[
 O\!\left(\exp(M)
      \left(\frac1C+\frac{(1+\log\log H)^2}{\log H}\right)
      +H^{-1/2}\right).
 \tag{3}
\]
Here \(\sum_{Z\le a^2}1/\log Z=O(\log\log(3+a))\)
over dyadic blocks starting at \(Z\ge4\). The other sum is
bounded by the integral tail of \((1+\log u)^2/u^2\) for
\(u\ge\log H\). There are at most \(a+1\) simple rows by
the dyadic balance, so the charge beyond \(a^2\) is \(O(1/a)\).

Take the [pure-forest gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests)
and write \(g=\log(2/(2-\eta))>0\) for its log version.
Choose \(t\) small, then \(H\) large, then \(C\) large so
that the deletion, (3) with \(M\le1\), and the trivial
repeated-base tail \(\sum_{p>H}p^{-2}\) together give a log
abundance contribution below \(g/2\). The factor of two
between simple charge and its log abundance is harmless
because \(\log(1+1/x)\le 2/(x+1)\). Choose
\(\rho<1/(H+1)\). For sufficiently large \(a\), \(U>H+1\),
so reciprocal mass at most \(\rho\) implies that all the
odd components through base \(H\) belong to a pure forest.
Their product is at most \(2-\eta\). The binary contribution
and the tail above \(a^2\) tend to zero in log abundance.
This contradicts the full abundance being 2.

### A consequence for diagonal limits

Fix \(B\ge1\). The proof of (3) also holds when \(M\)
bounds the reciprocal mass through \(U\) of bases with
\(e_p>p^B\). For the other bases the threshold
\(tZ/[p(1+\log p)^\delta]\) exceeds \(p^B\) uniformly
through \(Y(2Z+1)\) once \(Z\) is large enough.

Suppose along a diagonal sequence \(a\to\infty\) the
limit of the odd abundance computed from limiting
exponents is strictly below 2. For every fixed \(B\)
and \(M\), there is then a constant \(C\) such that,
eventually along the sequence,
\[
 \sum_{\substack{p\le(\log(3+a))^C\\p\ {\rm odd},\ e_p>p^B}}\frac1p>M .
\]
In fact choose \(t,H,C\) as above with the diagonal
log abundance gap and the specified \(M\). The odd
product restricted to bases at most \(H\) converges to
a product below 2 with at least that gap, and the same
uniform tail argument rules out mass at most \(M\).

### Large exponents with a prescribed power of two

Fix \(B\ge1\), \(s\ge0\), and \(M>0\). There are constants
\(H,C\) such that, if \(a\) is sufficiently large and there
are no repeated odd bases at most \(H\), then
\[
 \sum_{\substack{p\le(\log(3+a))^C\\p\ {\rm odd},\
               e_p>p^B,\ 2^{s+1}\mid e_p}}\frac1p>M .
 \tag{4}
\]
In particular this conclusion applies eventually to families
whose least repeated odd prime tends to infinity.

For the proof use the same ledger deletion on bases of
exponent phase \(j=v_2(e_p)\le s\), counting the base rather
than its full power. If \(q\) is an odd factor of
\(p^{2^j}+1\), then \(q\mid p^{e_p}+1\). Each such base
therefore consumes at least one unit of the seed-subtracted
odd valuation at \(q\). The sum of the charges \(1/(p+1)\)
of deleted bases, over all these phases, remains at most
\(tD_\delta\).

For retained bases in a dyadic block \(Z\), sieve out zero
at every odd prime, and the roots of \(p^{2^j}+1\) at
low-capacity primes as in (1). There are exactly \(2^j\)
additional residues at primes \(q\equiv1\bmod 2^{j+1}\)
and none at the other primes. All local densities are less
than one. The argument for (1) gives the bound
\[
 \ll_s \frac{1}{\log Z}
      \exp\!\left(-2^j
          \sum_{\substack{q\in L_Z\\q\equiv1\bmod 2^{j+1}}}\frac1q
          \right) + Z^{-1/2}
 \tag{5}
\]
for the block charge. In fact the maximal number \(\nu\) of
forbidden residues is bounded in terms of \(s\), so the
Selberg error is \(O_s(z^{4+2\log_3(2^s+1)})\).
Take \(z\) a sufficiently small fixed power of \(Z\) and
use the same expected-log comparison to the Euler product.
The extra local factor at a prime in the indicated progression
is \((1-1/q)/(1-(2^j+1)/q)\ge\exp(2^j/q)\).

Put \(U=(\log(3+a))^C\), and suppose the mass on the left of
(4) is at most \(M\). Call bases with \(e_p>p^B\) and
\(v_2(e_p)\le s\) the low-phase high-exponent bases.
Up to their first crossing of reciprocal mass 1, each
block has at most that mass 1 through its sieve cutoff
\(Y(2Z+1)<Z\). This applies also to the block containing
the crossing. Through \(\min(U,Y(2Z+1))\), all other
primes except those counted in (4) and the low-phase
high-exponent bases have \(e_p\le p^B\), and hence lie
in \(L_Z\) for large \(Z\).

Mertens' estimate in the fixed progression then gives
\[
 2^j\sum_{\substack{q\in L_Z\\q\equiv1\bmod 2^{j+1}}}\frac1q
 \ge \log\log\min(U,Y(2Z+1))-O_s(1)-2^s(M+1).
\]
Thus (5), summed as in (3), gives arbitrarily small
combined charge for all phases \(j\le s\) through
\(a^2\), or through the crossing block if it comes
first. Choose \(t\) small, then \(H\) and \(C\) large,
depending on \(B,s,M\). There is no initial low-phase
mass through \(H\) by hypothesis. A crossing would use
charge more than \(1/2\), since \(1/p\le2/(p+1)\) and
the deleted bases were already included in the bound.
Choose the total upper bound below \(1/2\) to rule this out.

With no crossing, the argument covers all simple rows
through \(a^2\) and makes their charge above \(H\) as
small as required by the pure-forest gap. The other
tails are bounded as in the proof of (3). The pure
forest through \(H\) then contradicts the full
abundance, proving (4).
