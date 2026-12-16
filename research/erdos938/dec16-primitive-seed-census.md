# Primitive Pell seeds and a full finite interval for the two-square branch

The published counterexample to Mordell's Pell equation conjecture gives a primitive #938 candidate with squarefree endpoint core \(p=39028039587479\). Its Pell coordinate has 940,015 decimal digits. The candidate fails the consecutiveness test: squarefree core \(557\) contributes an additional powerful number. [Fundamental-unit check](dec16-mordell-candidate.log) · [Independent continued-fraction check](dec16-mordell-candidate-cf.log) · [Reinhart's proof of the counterexample](https://imsc.uni-graz.at/reinhart/mordellver.pdf)

Using the reported coverage of Reinhart's wider unit-divisibility census as an external computational input, the only consecutive two-square progression with \(x\le3\cdot10^{21}\) is the already verified \(D=23\) example. This bound is on the Pell coordinate \(x\), so the last terms covered are up to \(9\cdot10^{42}-2\). The checks below explain how the published census is used and which parts were independently recomputed.

## Primitive seeds are exactly a unit-divisibility test

Fix a squarefree \(D\equiv7\bmod8\) for which \(x^2-Dy^2=2\) has a positive solution. Let \((t,s)\) be the least such solution, and put \(\beta=(t+s\sqrt D)/\sqrt2>1\). If \(\epsilon=u+v\sqrt D\) is the fundamental unit, then \(\beta^2=t^2-1+ts\sqrt D=\epsilon^k\) for a positive integer \(k\). The unit has norm one because \(D\) has a prime divisor congruent to \(3\bmod4\). Even \(k\) would yield \(\beta\in\mathbb Q(\sqrt D)\), impossible because \(\sqrt2\notin\mathbb Q(\sqrt D)\). If \(k\) is odd and greater than one, multiplying \(t+s\sqrt D\) by \(\epsilon^{-(k-1)/2}\) produces an integral norm-two solution corresponding to \(\epsilon^{1/2}\in(1,\beta)\). Its first coordinate is smaller than \(t\), a contradiction. Thus \(k=1\) and \(v=ts\).

Since \(\gcd(t,D)=1\), the primitive seed \(t\) has \(t^2-2\) powerful exactly when \(D\mid s\), equivalently \(D\mid v\). The converse test, starting from the fundamental unit, is to check whether \(u+1=t^2\) and \(u-1=Ds^2\) for positive integers \(t,s\), and then check \(D\mid s\).

For the prime \(p\) above, [the GP check](dec16-mordell-candidate.gp) computes its fundamental unit, certifies its prime core and recovers \(t,s\). It verifies \(p\mid s\), so \(t^2-2=p^3(s/p)^2\). It then finds \(a=\lfloor\sqrt{\lfloor(t^2-3)/557^3\rfloor}\rfloor\) and checks \((t-2)^2<a^2\,557^3<t^2-2\). [The separate C++ check](dec16-mordell-candidate-cf.cpp) computes the least norm-two solution directly from the first convergent of \(\sqrt p\) with norm \(+2\), using the signed complete denominator to locate that convergent. It reproduces both exact residues in the GP check and separately verifies the same intruder inequality.

## Exhaustion through \(x=3\cdot10^{21}\)

For a candidate at this scale, \(D^3\le x^2-2\), so \(D<2.3\cdot10^{14}\). [Reinhart's AAC paper](https://arxiv.org/pdf/2410.21864#page=5) reports a search for all squarefree \(D\) through \(2.3\cdot10^{14}\) with \(D\mid v\). Its list uses the values in the [Mordell paper](https://arxiv.org/pdf/2402.09827#page=6) plus the AAC counterexample, which is \(5\bmod8\). The four reported values congruent to \(7\bmod8\) are
\[
209991,\qquad 4099215,\qquad 117477414815,\qquad 39028039587479.
\]
The first two are divisible by 3 and the third by 5. Neither prime can divide \(t^2-2\), so these three cores do not yield norm-two solutions. The fourth core produces the much larger primitive candidate checked above. Thus none of the primitive seeds at the specified scale can produce a candidate, using the reported completeness of that search. The wider unit-divisibility census was not independently replayed.

The [index scan](dec16-composite-index-scan.cpp) exhausts all remaining candidates unconditionally. Any odd index \(m\ge3\) has \(x=P_m(t)\ge P_3(t)=2t^3-3t\), so \(t\le 11{,}447{,}141\). It is sufficient to check all odd \(t\) in this range, including nonminimal seeds. For each odd prime \(p\le t\), the sieve enumerates \(t^2\equiv2\bmod p^2\) from its two Hensel lifts, when they exist. All prime factors of exponent at least two are removed, leaving precisely the product \(T(t)\) of the primes occurring to exponent one in \(t^2-2\). No \(p>t\) can have \(p^2\mid t^2-2\). The [exact Pell index condition](odd-pell.md#exact-index-condition) now tests every \(m\ge3\) before \(P_m(t)\) exceeds the bound.

The [scan output](dec16-composite-index-scan.log) yields exactly four distinct coordinates:
\[
11427,\quad 2984191388685,\quad
15191131279719638885,\quad 779329507167416085933.
\]
This agrees with the independent [continued-fraction census for small cores](dec16-squarefree-core-scan.log) in this range. Three coordinates have \(D=7\) and explicit intruders. The fourth comes from \(D=23\) and is [verified consecutive](exact23.md).

The exhaustion concerns only the two-square branch within this coordinate limit. An infinitude proof would still have to exhibit unboundedly many candidates that evade the interval obstruction, or use another branch.
