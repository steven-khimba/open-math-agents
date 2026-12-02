# A power saving for the least simple non-Mersenne prime

Let \(n\) be unitary perfect, \(a=v_2(n)\), and let \(q\) be its least
simple non-Mersenne odd prime. There is such a prime except at \(n=6\),
by the [abundance bound for the other components](erdos1052-simple-non-mersenne-anchor.md).
Then, uniformly as \(a\) grows,

\[
q\ll (a\log a)^{\theta_*},\qquad
\theta_*=0.5595922893\ldots<\frac{14}{25}.
\]

In particular, \(q<a^{14/25}\) for all sufficiently large \(a\). This
uses the abundance of small primes and their receiving capacity together.
It also gives a dichotomy. For any fixed \(\eta>0\) and \(0<\beta<\eta\),
if \(q\ge a^\eta\), then for some fixed \(\kappa>0\)

\[
\sum_{\substack{3\le r\le a^\kappa\;\mathrm{prime}\\
                 v_r(n)\le a^\beta}}\frac1r=O_{\eta,\beta}(1).
\tag{1}
\]

In this branch the primes with \(v_r(n)>a^\beta\) already have reciprocal
mass \(\log\log a-O_{\eta,\beta}(1)\) through \(a^\kappa\).

## The restriction from fixed receiving capacities

For a fixed finite set \(F\) of odd primes, suppose \(e_r=v_r(n)\le E\)
for every \(r\in F\). Each simple row \(p\equiv-1\pmod r\) contributes
at least one to the incoming valuation at \(r\). The exact odd balance
therefore allows at most \(E|F|\) simple rows in the union of these
residue classes. All remaining simple primes greater than \(\max F\)
lie in a fraction
\[
\rho(F)=\prod_{r\in F}\frac{r-2}{r-1}
\]
of the reduced classes modulo \(\prod_{r\in F}r\), by the Chinese
remainder theorem. Take \(\rho(\varnothing)=1\).

Write \(U_F<2\) for an upper bound on the abundance of all odd rows
other than simple non-Mersenne rows. The abundance equation gives a
lower bound \(\log(2/U_F)-\log(1+2^{-a})\) for the reciprocal sum of the
simple non-Mersenne primes. Set \(L=a\log a\). Above \(L\) the reciprocal
sum is at most \((a+1)/L\), since the dyadic cost identity counts at most
\(a+1\) odd rows. In particular \(q\le L\) for sufficiently large \(a\).

For \(q>a^\delta\), with any fixed \(\delta>0\), the exceptional rows
cost \(O(E|F|/q)\) in the reciprocal sum. By the fixed-modulus
[Mertens formula in progressions](https://arxiv.org/pdf/0906.2132)
(equation (1)), the remaining sum between \(q\) and \(L\) is bounded by
\(\rho(F)\log(\log L/\log q)+O_F(1/\log q)\). The endpoint at \(q\)
changes the estimate by at most \(1/q\). Consequently
\[
\log(2/U_F)\le
\rho(F)\log\frac{\log L}{\log q}+O_{F,E,\delta}(1/\log a),
\]
which gives
\[
\log q\le (U_F/2)^{1/\rho(F)}\log L+O_{F,E,\delta}(1).
\tag{2}
\]
There are finitely many sets \(F\) below any fixed cutoff, so the error
is uniform when \(F\) changes with the solution within such a cutoff.

## Paying for the abundance supplied by small primes

Use \(F=\{r\le4095\text{ odd prime}:e_r\le16\}\). The only Mersenne
primes up to 4095 are \(3,7,31,127\). Their next possible index is 13,
since the index of a Mersenne prime is prime and \(2^{11}-1=23\cdot89\).
Set
\[
W=\frac{8192}{8189}\frac{10^8}{10^8-1},\qquad
f_r=\begin{cases}
\log(1+1/r),&r\in\{3,7,31,127\},\\
\log(1+1/r^2),&\text{otherwise}.
\end{cases}
\]
We may take \(U_F=W\exp(\sum_{r\in F}f_r)\). Indeed, outside \(F\)
the log abundance at bases up to 4095 is at most
\(\sum_{j\ge3} j^{-17}\le3^{-17}+3^{-16}/16<10^{-8}\).
Beyond 4095, the Mersenne contribution is bounded in log by
\(2/8191\) and the repeated non-Mersenne contribution by \(1/8192\).
The latter follows by bounding the sum over odd integers from 4097
by half the integral from 4096. Applying \(\exp(t)\le 1/(1-t)\)
to the three bounds yields \(W\).

Let \(g=\log(2/U_F)\). Uniformly over \(F\) we have
\(3/25<g<3/4\). For the lower bound use
\(W(4/3)(8/7)(32/31)(128/127)/(1-S)<7/4\), where \(S\) is
the rational bound on the reciprocal squares of non-Mersenne primes in
the [anchor note](erdos1052-simple-non-mersenne-anchor.md). Then
\(g>\log(8/7)\ge2/15\). The upper bound follows from \(g\le\log 2\).

We minimise \(g/\rho(F)\) to get the weakest bound in (2). Removing a
non-Mersenne prime \(r\in F\) decreases this ratio, because the new
ratio is \((g+f_r)(r-2)/((r-1)\rho(F))\) and
\((r-2)f_r\le(r-2)/r^2\le3/25<g\). Adding any of \(7,31,127\) not
in \(F\) also decreases the ratio, since \((r-1)f_r\ge(r-1)/(r+1)
\ge3/4>g\). Only two sets need checking.

| \(F\) after these replacements | \(\rho(F)\) | \((U_F/2)^{1/\rho(F)}\) |
| --- | ---: | ---: |
| \(\{7,31,127\}\) | \(3625/4536\) | 0.5219137363… |
| \(\{3,7,31,127\}\) | \(3625/9072\) | 0.5595922893… |

Define \(\theta_*\) to be the larger candidate exponent. Both strict
comparisons to \(14/25\) follow by raising the positive rational
arguments to the denominators of the two \(\rho\) values. For example,
\((W(4/3)(8/7)(32/31)(128/127)/2)^{9072}<(14/25)^{3625}\).
The second exponent is larger since its \(\rho\) is half the first and
the first value of \(U_F/2\) exceeds \(9/16\).
Using \(\delta=1/2\) in (2), and including the case \(q\le\sqrt a\),
proves the stated bound.

## If the least simple non-Mersenne prime grows as a power

Assume \(q\ge a^\eta\) with \(0<\eta<1\). Fix \(0<\beta<\eta\) and put
\(F=\{3\le r\le a^\kappa\text{ prime}:e_r\le a^\beta\}\), with
\(\kappa>0\) small in terms of \(\eta,\beta\). The capacity argument
deletes at most \(a^{\beta+\kappa}\) simple rows, whose reciprocal sum
is at most \(a^{\beta+\kappa-\eta}=o(1)\) for \(\kappa<\eta-\beta\).
The rows above \(a^2\) also contribute \(o(1)\). The remaining simple
non-Mersenne rows must still carry a reciprocal sum bounded below by a
positive constant, by the uniform abundance gap in the anchor note.

For any dyadic block \([Z,2Z)\) meeting \([a^\eta,a^2]\), apply the
[quadratic sieve calculation from the incoming ledger](erdos1052-receiving-columns.md#a-stronger-condition-from-the-full-incoming-ledger).
Replace its second-root set \(L_Z\) by \(F\). Thus there is a forbidden
root 0 at each odd sieve prime and a second root \(-1\) at each prime
in \(F\). The proof of (1) there applies to any second-root set inside
the product through \(Z^{\gamma/12}\), where \(\gamma>0\) is its
absolute small constant. Its product truncation and residue error are
uniform because there are at most two forbidden residues at each prime.
Here \(Z\ge a^\eta/2\), so \(F\) lies inside the product cutoff if
\(\kappa<\eta\gamma/24\) and \(a\) is sufficiently large. The reciprocal
sum in the block is at most
\[
O\!\left(\frac{\exp(-\sum_{r\in F}1/r)}{\log Z}+Z^{-1/2}\right).
\]
The sum of \(1/\log Z\) in these dyadic blocks is \(O_\eta(1)\), and
the sum of the errors is \(O(a^{-\eta/2})\). The positive lower bound
therefore gives (1). Mertens' estimate for all primes supplies the
assertion about the high-exponent reciprocal mass.

## What the local supply tests allow

The least simple non-Mersenne prime can be 5 at the known solution
\(60\). Its closed odd subtree \(5\to3\) has abundance \(8/5\).
The same fixed subtree is locally compatible with binary supply for
arbitrarily large \(a\equiv2\pmod4\) with \(5\nmid a\), since then
\(v_5(2^a+1)=1\). If the rest of the odd rows could complete this
subtree, their exact abundance would be
\(5\cdot2^{a-2}/(2^a+1)\). It tends to \(5/4\) in the reals while its
5-adic valuation stays zero. Taking the real abundance limit alone
would lose that exact valuation. The estimates above constrain the
branch with growing \(q\), and leave the bounded-\(q\) branch and the
uniform bound on \(a\) open.

A large-prime experiment also survives the local supply checks. Take
\(b=2^{205}\cdot31-1\), \(p=2b-1\), and \(A=(p-1)/2\). The rows
\(p\to b\to31\) have exact successors \(2b,2^{205}\cdot31,2^5\).
The binary seed at exponent \(A\) supplies exactly one copy of \(p\).
This PARI/GP check proves the two primality claims and the seed valuation.

```gp
b = 2^205 * 31 - 1; p = 2*b - 1; A = (p-1)/2;
if(!isprime(b) || !isprime(p), error("primality"));
if(Mod(2,p)^A != -1 || Mod(2,p^2)^A == -1, error("seed valuation"));
```

The displayed rows cost 211 dyadic units. Completion would require
accounting for the remaining factors of \(2^A+1\) and the full dyadic
budget \(A+1\). The large arm thus survives only a test of the displayed
incoming capacities, including the direct seed valuation.

A different test concerns collisions among seed factors. At \(a=6\)
the seed primes \(5,13\) are both simple in the known solution 87360 and
give all of its simple non-Mersenne abundance. At \(a=18\) the seed
contains 5 and 109. If 5 is simple, the forced base 109 must have even
exponent, since \(109\equiv-1\pmod5\) and the seed has already supplied
5. In this example the seed supplies 109 once, so the extra copy of 109
has to come from an odd row. The same constraint holds at any odd
multiple of 18 coprime to \(5\cdot109\), by the two valuations at
\(a=18\) and lifting the exponent. A collision counts as extra supply
demand in this case.
