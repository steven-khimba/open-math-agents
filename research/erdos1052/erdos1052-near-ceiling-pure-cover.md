# A finite pure-forest cover at the residual dyadic ceiling

A pure simple forest is a finite set \(F\) of distinct odd primes
such that every odd prime factor of a successor \(p+1\) also
lies in \(F\), and each prime is supplied at most once counting
multiplicity. A terminal is therefore a Mersenne prime.
Write
\[
 \Lambda_F=\log\mathcal A(F),\qquad
 \mathcal A(F)=\prod_{p\in F}(1+1/p).
\]
Assume the least terminal is \(2^k-1\) with \(k\ge17\).
There is no bound on the number of terminals or forks.

The replay gives a union \(\mathcal U\) of 64 rational intervals
with all endpoints of denominator \(2^{30}\), such that
\[
 2^k\Lambda_F\in\mathcal U+[0,5\cdot2^{-k}],\qquad
 1<2^k\Lambda_F<2.30 .
\]
In particular \(k\) is the unique odd integer with
\(2^k\Lambda_F\in[1,4)\), and \(k\) is prime.

## Removing forks costs \(O(2^{-2k})\)

For each fork choose two distinct simple children \(x,y\).
Then \(p+1\ge2xy\) at that fork. Its own contribution and all
ancestors' contributions total at most \(2/(p-1)\) on that
path, since upward steps at least double \(p-1\). This is at
most \(2/(xy)\le x^{-2}+y^{-2}\).
No child is selected twice, by uniqueness of simple incoming
units. Erasing every fork and its ancestors therefore costs
at most \(\sum_{p\in F}1/p^2\).

Every vertex has a terminal descendant. Along the upward path
from terminal \(q\), the sum of squared reciprocals is at most
\((4/3)/(q-1)^2\), again by dyadic growth. All terminal exponents
are odd and distinct, so
\[
 \sum_{p\in F}p^{-2}
 \le \frac43\sum_{\substack{j\ge k\\j\ {\rm odd}}}(2^j-2)^{-2}
 <2\cdot2^{-2k}.
\]
After the erasure each terminal still anchors one unary chain.

## Anchored digit words

Write each unary upward step \(p\mapsto2^c p-1\) as \(c-1\)
zeros followed by one. A word acts by \(x\mapsto2x-d\) at digit
\(d\). At every one digit the state is an actual prime. Encode a
finite chain with trailing zeros and let its binary real be \(u\).
Telescoping the chain abundance, including its terminal
\(q=2^j-1\), gives its exact log contribution
\[
 \log\frac{q+1}{q-u}
 =-\log\bigl(1-(1+u)2^{-j}\bigr).
\]
The Taylor error beyond \((1+u)2^{-j}\) is nonnegative, and its
sum over all terminal exponents is less than \(3\cdot2^{-2k}\):
use \(1+u\le2\), the bound
\(-\log(1-y)-y\le y^2/[2(1-y)]\), and spacing two of the
indices. Consequently
\[
 0\le 2^k\Lambda_F-
       \sum_j 2^{-(j-k)}(1+u_j)
 \le5\cdot2^{-k}. \tag{1}
\]

The modulus \(15015=3\cdot5\cdot7\cdot11\cdot13\) has
\(2^{60}\equiv1\). For each residue \(j\bmod60\) prime to 60
the automaton starts at \(2^j-1\bmod15015\). A zero is always
permitted, and a one is permitted only at a state coprime to
15015. This is necessary because all marked values exceed
13. A word of 14 digits covers \(u\) by its complete binary
interval of length \(2^{-14}\).

For each allowed residue \(k\bmod60\), retain every subset of
admissible even terminal offsets at most 12, always including
offset zero. An offset \(d\) is admissible only if
\(\gcd(k+d,60)=1\). Sum the corresponding scaled unary covers.
All further offsets contribute at most
\[
 2\sum_{d\ge14,\ d\ {\rm even}}2^{-d}
   =\frac{8}{3\cdot2^{14}}.
\]
The replay rounds this amount upwards to the same grid and
merges the resulting finite cover. Its maximum upper endpoint
is \(2466748091/2^{30}\). Including (1) at \(k\ge17\) gives the
stated upper bound. The terminal alone gives the strict lower
bound from \(-\log(1-2^{-k})>2^{-k}\).

## An exact near-ceiling consequence

In the actual residual let
\[
 \Lambda=\log(2^b/D),\qquad \tau=\Lambda-\Lambda_F,
\]
where \(F\) is obtained by erasing the repeated full rows,
the simple rows that pay repeated bases, and the simple
ancestors of those charged rows. This remainder is pure.
The erased abundance obeys
\[
 \tau\le
 \sum_{x\ {\rm repeated\ full\ row}}x^{-1}
   +2\sum_{p\ {\rm charged\ simple\ row}}(p-1)^{-1}
\]
by the same upward path bound.

Assume \(0<\Lambda<2^{-16}\), and let \(j\) be the unique odd
integer with \(z=2^j\Lambda\in[1,4)\). A nonempty pure remainder
must have least exponent \(k\ge17\). If \(k<j\), then
\(k\le j-2\), giving \(\Lambda_F>4\cdot2^{-j}>\Lambda\),
impossible. If \(k>j\), then
\[
 \frac{\tau}{\Lambda}>1-\frac{23}{40z}\ge\frac{17}{40}.
\]
An empty remainder gives \(\tau=\Lambda\).
Thus a nonprime numerical normalizing index \(j\) forces
\(\tau/\Lambda>17/40\).

If \(j\) is prime and \((L,U)\) is a hole in the computed cover
containing \(z\), the remaining case \(k=j\) gives
\[
 \frac{\tau}{\Lambda}\ge
 \frac{z-L-5\cdot2^{-j}}z .
\]
Together with the larger-exponent alternative, this is a
pointwise lower bound on the non-pure part. In particular,
if \(\tau\le\Lambda/1000\), the same odd normalizing index
must be prime, \(z<2.30\), and the following closed intervals
are excluded:
\[
 [1.21,1.24],\quad [1.34,1.37],\quad [1.66,1.74],\quad
 [2.09,2.12],\quad [2.20,2.24].
\]

There is also a sharp-endpoint example. If \(D=2^b-1\)
with odd \(b\ge17\), the residual abundance equals exactly that
of a single terminal \(2^b-1\). Because \(D>1\), a repeated
row contributes positive erasure. Therefore a pure remainder
cannot contain a terminal with exponent \(b\), or any smaller
exponent. The same scale argument forces
\(\tau/\Lambda>17/40\).

The replay uses only integer interval operations and rational
assertions.

    python3 erdos1052-near-ceiling-pure-cover.py

## Refining the cover with period 120

The modulus can include the primes
\(3,5,7,11,13,17,31,41,61,151,241\), since the order of 2
at each divides 120. Every marked prime exceeds 241, so
the same coprimality rule is necessary with this modulus.
Both periods have exactly the prime divisors 2, 3 and 5,
so the admissible terminal offsets are still those for
which \(k+d\) is coprime to 60. The rule only changes
the allowed words.

For example, consider the prefix \(111001\) at
\(k\equiv41\pmod{60}\). The third and fourth marked states
would have to be the primes \(2^{k+3}-15\) and
\(2^{k+6}-121\). The two possible residues of \(k\)
modulo 24 are 5 and 17. In the first class,
\(2^{k+3}\equiv15\pmod{241}\). In the second,
\(2^{k+6}\equiv121\pmod{241}\). One of the marked
states must therefore be composite in either class.

Running the same interval cover with period 120 gives
152 intervals and a maximum upper endpoint of
\(2441924571/2^{30}\). Including the same analytic error
gives \(2^k\Lambda_F<2.275\). For the actual residual with
\(\tau\le\Lambda/1000\), the normalising index still equals
\(k\) by the earlier scale argument, and the refined
arithmetic excludes all \(z\ge2.277\). The earlier five
excluded intervals continue to apply. The larger-exponent alternative also
improves to
\[
  \frac{\tau}{\Lambda}>1-\frac{91}{160z}\ge\frac{69}{160}
  \qquad(k\ge j+2).
\]
In particular this stronger lower bound holds for every
composite normalising index and at the one-unit gap
\(D=2^b-1\) with odd \(b\ge17\).
