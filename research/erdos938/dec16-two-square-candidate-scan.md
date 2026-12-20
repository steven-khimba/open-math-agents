# Exact finite searches for more two-square candidates

The [continued-fraction scan](dec16-scan-squarefree-cores.py) exhausts squarefree endpoint cores \(D\le10^8\) and Pell coordinates \(x\le10^{80}\). Of 3,214,918 cores surviving the necessary modular conditions, the same 14 solutions as at \(D\le10^7\) occur, and the only four cores occurring are \(7,23,31,47\). The interval screen produces an explicit intruder for 13 candidates. The remaining candidate is the [already verified first \(D=23\) progression](exact23.md). See the [complete scan output through \(10^8\)](dec16-squarefree-core-scan-1e8.log) and the [earlier output through \(10^7\)](dec16-squarefree-core-scan.log). The [parallel driver](dec16-scan-squarefree-cores-parallel.py) reproduces the smaller scan exactly.

## Exact fractional criterion

The following is [van Doorn's Lemma 2](https://arxiv.org/abs/2605.06697), specialised to the \(D=23\) family. For \(x\ge3\), the number of powerful integers in \(\big((x-2)^2,x^2\big)\) equals the number of squarefree \(m\) with
\[
\left\{\frac{x}{m^{3/2}}\right\}<\frac{2}{m^{3/2}}.
\]
Indeed every powerful integer is uniquely \(l^2m^3\) with \(m\) squarefree, and \((x-2)^2<l^2m^3<x^2\) is equivalent to an integer \(l\) lying in \(\big((x-2)/m^{3/2},\,x/m^{3/2}\big)\). That interval has length \(2/m^{3/2}\), and equality at its endpoint would force \(m\) to be a square, hence \(m=1\).

For the \(D=23\) solution \(x^2-2=23^3y^2\), the progression \((x-2)^2,(x-1)^2,x^2-2\) is consecutive precisely when
\[
\left\{\frac{x}{m^{3/2}}\right\}>\frac{2}{m^{3/2}}
\]
for every squarefree \(m\notin\{1,23\}\). Van Doorn's Theorem 4 proves that for each fixed squarefree \(m\ge648560\) this holds for infinitely many \(k\) along the recurrence, but it does not exchange the quantifiers: simultaneous avoidance over all \(m\) remains open.

## Why the first search is exhaustive

Powerfulness forces \(x\) odd. The squarefree core \(D\) of \(x^2-2\) must then be \(7\bmod 8\). Every divisor of \(D\) is odd, and \(2\) has Jacobi symbol \(+1\) at each such divisor because \(2\) is a square modulo it and is coprime to it. In particular no divisor congruent to \(3\) or \(5\bmod8\) can occur. The sieve drops only cores forbidden by these facts or by squarefreeness.

For \(N=D^3\), a solution gives \(\gcd(x,a)=1\) and
\[
0<\frac xa-\sqrt N=\frac{2}{a^2(x/a+\sqrt N)}<\frac1{2a^2}.
\]
By Legendre's continued-fraction criterion, \(x/a\) must be a convergent. The scan computes the convergents using integer arithmetic, stops when the increasing numerators exceed the cutoff, and checks the norm identity exactly. Independent direct searches over both factors verified this method in three smaller rectangles, up to \(x=250000\) and \(D=5000\).

The small-core screen tests each squarefree \(2\le b\le5000\). For each \(b\) it finds the largest \(c\) with \(c^2b^3<x^2-2\) by integer square root and compares the resulting value to \((x-2)^2\). A witness is sufficient to disqualify a candidate. The screen does not certify any survivor, so the exact check for the first \(D=23\) progression remains essential.

## An independent search from the other factor

The [PARI/GP search](dec16-small-square-coefficients.gp) instead fixes \(a\), imposes no cutoff on \(x\) or \(D\), and reduces the problem to cubic Thue equations. This is complementary to fixing \(D\).

The completed search through \(a=25999\) found only \((x,D,a)=(11427,7,617)\), already excluded by an intruder with core 2. See the [fully certified run through 617](dec16-small-square-coefficients-617.log), the [run from 619 through 999](dec16-small-square-coefficients-619-to-999.log), the [checkpoints through 3999](dec16-small-square-coefficients-fast.log), the [resumed run from 4001 through 6000](dec16-small-square-coefficients-4001-to-6000.log), the [checkpoint at 6999](dec16-small-square-coefficients-6001-to-6999.log) where a 256 MB PARI stack overflowed, the [1 GB rerun from 7001 through 10000](dec16-small-square-coefficients-7001-to-10000.log), the [run from 10001 through 16999](dec16-small-square-coefficients-10001-to-16999.log) where a 1 GB stack overflowed, the [4 GB run from 17001 through 19999](dec16-small-square-coefficients-17001-to-19999.log) stopped by a server restart, and the [4 GB run from 20001 through 25999](dec16-small-square-coefficients-20001-to-25999.log). Beyond 25999 the range is split into shards. Only the shard 26001–28799 completed at a 2 GB stack; the other four overflowed it. The checkpoints reached before the overflows were 28999, 31999 and 34999, so 28801–28999, 31601–31999 and 34401–34999 are also covered. The range 29001–31599 completed at 4 GB, so the search is contiguous through 31599. The ranges 32001–34399, 35001–37199 and 37201–39999 are being rerun at 4 GB, much more slowly. Only odd \(a\) can occur.

The ring \(\mathbb Z[\sqrt2]\) is norm-Euclidean by rounding the two coefficients: the absolute norm of the resulting error is at most \(1/2\). For odd \(x\), the two factors \(x+\sqrt2\) and \(x-\sqrt2\) are coprime. A common prime would divide \(2\sqrt2\), but the prime over 2 does not divide \(x+\sqrt2\). Thus each rational prime dividing \(a^2D^3\) must split and have its full exponent on one side at one of the conjugate primes. Unique factorisation then gives
\[
x+\sqrt2=\epsilon\gamma^2\delta^3,\qquad |N(\gamma)|=a.
\]
The norm of \(\gamma\) can be made positive by multiplication by \(1+\sqrt2\), changing only the unit \(\epsilon\). Choose \(\gamma\) from a complete system of representatives for norm \(a\) modulo norm-one units, then absorb the modification in \(\epsilon\). The unit group is generated by \(-1\) and \(1+\sqrt2\), so modulo cubes take \(\epsilon=(1+\sqrt2)^j\) for \(j=0,1,2\).

For \(P+Q\sqrt2=\epsilon\gamma^2\), \(\delta=u+v\sqrt2\), equate the coefficient of \(\sqrt2\):
\[
Q u^3+3P u^2v+6Q uv^2+2Pv^3=1.
\]
If \(Q=0\) the left side is \(Pv(3u^2+2v^2)\), which cannot equal 1. Otherwise it is the homogeneous form of the GP polynomial used in the search. With right-hand side 1, the [PARI/GP documentation](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#thue) gives an unconditional solution set even at flag 0. The auxiliary norm enumeration uses a certified quadratic field. For each returned solution we recover \(x\) and \(D\), check squarefreeness and verify the norm identity with exact integers.

## An unconditional size bound for the square coefficient

The Thue reduction also proves, uniformly over all squarefree cores \(D\), that
\[
\log x\ll a^2\log^5(2a).
\]
In particular \(a\gg_\varepsilon(\log x)^{1/2-\varepsilon}\) for each fixed \(\varepsilon>0\). All constants are effective.

Multiply \(\gamma\) by a power of the positive norm-one unit \((1+\sqrt2)^2\) to put its first absolute value between \(\sqrt a\) and \((1+\sqrt2)^2\sqrt a\). Its second absolute value is then at most \(\sqrt a\). Absorb the change in \(\epsilon\), again taking \(j\in\{0,1,2\}\) modulo cubes. This gives \(|P|,|Q|\ll a\). The binary cubic has discriminant \(-216(P^2-2Q^2)^2=-216a^4\).

If the cubic is irreducible, its root field has discriminant dividing the binary cubic discriminant. For this nonmonic form, if \(\alpha\) is a root and \(\theta=Q\alpha,\ \xi=Q\alpha^2+3P\alpha\), the basis \(1,\theta,\xi\) is closed under multiplication by the cubic relation and defines an order of discriminant \(-216a^4\). Indeed, for coefficients \((q,b,c,d)\) these products are \(\theta^2=q\xi-b\theta\), \(\theta\xi=-c\theta-qd\), and \(\xi^2=-c\xi-d\theta-bd\).

At any prime \(p\ge5\), ramification in a cubic field is tame and the exponent of the field discriminant is at most two, by the formula \(\sum_{\mathfrak p\mid p} f_{\mathfrak p}(e_{\mathfrak p}-1)\). Also \(a\) is odd and \(3\nmid a\), by the norm equation modulo \(4\) and \(3\). Consequently the absolute field discriminant is at most \(216\operatorname{rad}(a)^2\). The [class number–regulator upper bound for negative-discriminant cubic fields](https://msp.org/pjm/1987/128-2/pjm-v128-n2-p01-s.pdf#page=2) gives \(R\ll a\log^2(2a)\). Apply the [Bugeaud–Győry bound](https://link.springer.com/article/10.1007/s10998-025-00625-5) for Thue equations with height \(O(a)\) and right-hand side 1:
\[
\log\max(2,|u|,|v|)\ll R\max(1,\log R)\bigl(R+\log(2a)\bigr)+1
\ll a^2\log^5(2a).
\]

In the reducible case the negative discriminant gives a rational linear factor and an irreducible quadratic factor. Factor the primitive integral form as \(L H\) with both factors integral. Their heights are polynomially bounded in \(a\), for example by multiplicativity of Mahler measure and the coefficient bound in fixed degree. Solving \(L=\pm1\) gives an integer affine line with a particular solution and a primitive direction of polynomial size in \(a\). On that line \(H=\pm1\) is a quadratic with nonzero integral leading coefficient, since the two factors have no common root. The elementary polynomial root bound therefore gives \(|u|,|v|\ll a^C\) for an absolute \(C\).

Finally \(x\ll a\max(1,|u|,|v|)^3\) follows from \(x+\sqrt2=(P+Q\sqrt2)(u+v\sqrt2)^3\) in the real embedding. This yields the stated bound in both cases.

Neither finite search bounds candidates with both \(D\) and \(a\) above their search cutoffs.
