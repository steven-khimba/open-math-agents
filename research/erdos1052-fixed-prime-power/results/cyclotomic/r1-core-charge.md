# Lower bounds on the binary charge in the residual even-core family

Consider Hargrave's residual case R1, with binary exponent \(a=2m\) for odd \(m\) and even core exponent \(e\). Let \(w\) be the number of copies of \(q\) supplied by the closure of \(2^a+1\). Then the following bounds hold. For \(q=11\), the core \(11^2\) is the original isolated exception already excluded in the residual family. [Hargrave, Theorem H and Section 7.6](https://doi.org/10.5281/zenodo.24709184)

| \(q\) | Lower bound on \(w\) | Prefixes in the basic replay |
| ---: | ---: | ---: |
| 11 | 30 | 344904 |
| 17 | 20 | 3256 |
| 19 | 19 | 118228 |
| 23 | 32 | 157457 |
| 41 | 30 | 10141 |
| 53 | 23 | 6089 |

An additional binary-side [packet collision](r1-aurifeuillean-charge.md) improves the last bound to \(w\ge26\) and, together with the integer replay below, improves the \(q=17\) bound to \(w\ge22\).

The general finite enumeration is Hargrave's Section 7.6, Theorem 2. Here the seed 5 belongs on the binary side and supplies 3. Thus every prime on the core side is 1 modulo 3 and is not 4 modulo 5. The ordinary gain from the fixed pair \(\{3,5\}\) is \(8/5\), so the core-side normalized gain is less than \(5/4\). Put \(B=\lfloor\log_2(q^w)\rfloor\), computed as a bit length, and let \(P=2^{B+1}/q^w\). Hargrave's matching imposes the exact normalized core gain \(P\). Because \(e\) is even, \(v_2(q^e+1)=1\), so the sum of the two-adic valuations of all core-side ordinary shifts is exactly \(B\).

Enumerate the ordinary vertices in increasing order. For the next vertex \(x\), write \(x+1=2^b q^j D\), where \(D\) is any squarefree product of currently unsupplied vertices, \(b\ge1\), and \(j\ge0\). All candidate vertices therefore follow a finite recipe once there is a bound on \(x\). If the gain of the current prefix is \(g\) and the remaining budget is \(r\), then at most \(r\) ordinary vertices can follow. Also \(q^e\ge x\), since the largest ordinary vertex divides the even core seed. Consequently, any continuation requires

\[
 P\le g(1+1/x)^{r+1},\qquad
 x\le (r+1)\frac{P}{P-g}.
\]

The second inequality follows from \(\log(1+y)\le y\) and \(\log z\ge (z-1)/z\) for \(z\ge1\). When \(g\ge P\), no continuation can work because the core seed normalization is already above 1. The computation uses the rational bound directly, with no approximated logarithm.

At budget zero let \(J\) be the copies of \(q\) supplied by enumerated shifts. The core exponent is forced to be \(e=w+J\), since \(q\nmid q^e+1\). Hence it suffices to check that this exponent is even and that twice the product of the vertices still without suppliers equals \(q^e+1\). The [replay](r1-core-charge-check.py) reports only the case \((q,w,e)=(11,2,2)\) in the tabled ranges. Its primality filter only removes trial-divided composites and numbers for which a strong pseudoprime test supplies a compositeness witness. Any remaining composite can only enlarge the search, and the sole reported configuration consists of \(\{31,61\}\), both prime.

## Additional closure for \(q=17\)

The integer variant of the replay closes \(w=20\) in 1289142 prefixes, improving the bound to \(w\ge21\) for \(q=17\). If the open-vertex product at a given moment is \(U\), the remaining shift valuation budget is \(r\), and the already enumerated shifts have charge \(J\), cancellation of the consumed child primes in the prefix gives

\[
 P/g=2^{r+1}U/q^{w+J}.
\]

This evaluates the same next-prime bound through integers. For a final vertex using a product \(D\) of open children and the full remaining dyadic budget, the new prime is \(2^r q^jD-1\). Its terminal seed equation becomes

\[
 \bigl(2^{r+1}U-q^{w+J}\bigr)q^j=1+2U/D.
\]

For each candidate child subset, this gives at most one possible \(q^j\), tested by exact division. All earlier final-budget steps are represented by this check, and all steps that leave positive budget still use the same increasing-order enumeration.
