# Continued-fraction thresholds for the \(3,2\) one-square conic

The [one-square conic](dec16-one-square-conic-progress.md) has a finite congruence reduction for the square-spacing condition. Every sufficiently large primitive parameter pair with no additional square between the endpoints comes from a convergent of one of 120 specified quartic irrationals, with next partial quotient at least 28. Conversely, for a specified transform of any one of the four diagonal roots, infinitely many next partial quotients at least 30 would give infinitely many powerful progressions with no additional square in their intervals. Neither statement rules out intervening nonsquare powerful numbers.

## The congruence reduction

Write \(X,A,C\) for the integral forms in the [conic construction](dec16-one-square-conic-progress.md#what-fixed-rational-intruder-formulas-can-do-on-this-conic), \(g=\gcd(X(m,n),A(m,n),C(m,n))\), and assume \(\gcd(m,n)=1\). The binary resultant of \(X,A\) has no prime divisor outside \(2,3,7\). Their forms have no common zero at infinity modulo any other prime either, since the leading coefficient of \(X\) is \(336\). Thus only \(2,3,7\) can divide \(g\). The exact local tests are:

| Divisibility required | Condition on primitive \(m,n\) |
|---|---|
| \(2\mid g\) or \(4\mid g\) | \(n\equiv0\bmod2\) |
| \(8\mid g\) | \(n\equiv0\bmod4\) |
| \(16\mid g\) | impossible |
| \(3\mid g\) or \(9\mid g\) | \(m\equiv0\bmod3\) |
| \(27\mid g\) | \(m\equiv0\) or \(6n\bmod9\) |
| \(81\mid g\) | \(m\equiv18n\bmod27\) |
| \(243\mid g\) | impossible |
| \(7\mid g\) or \(49\mid g\) | \(m\equiv n\bmod7\) |
| \(343\mid g\) | impossible |

These are obtained by evaluating all three forms on each primitive projective pair modulo the indicated prime power. The two charts are \((r,1)\) for any residue \(r\), and \((1,r)\) for \(r\) a multiple of the prime. In particular \(g\mid 31752\). Each actual \(g\), along with the required residue choice modulo 9 when applicable, puts \((m,n)\) in a lattice of the form
\[
n=Nq,\qquad m=Mp+rNq.
\]
Here \(N\in\{1,2,4\}\); \(M\) and \(r\) combine one of the five moduli and residues \((1,0),(3,0),(9,0),(9,6),(27,18)\) with one of \((1,0),(7,1)\) by the Chinese remainder theorem. The lattice index is \(MN\). The table gives \(g/(MN)\le2\cdot3\cdot7=42\). For example when \(g=4\cdot9\cdot49\), take \(N=2,\ M=21,\ r=9\).

## The exact leading constant and the convergent criterion

Let \(f(t)=64t^4+23040t^3-1296t^2-77760t+729\), so that \(X^2-27A^2=36n^4f(m/n)\). Let \(\theta\) be any one of its four real roots. All four are simple and satisfy
\[
\frac{|36f'(\theta)|}{X(\theta,1)}=1008\sqrt6.
\]
For instance, squaring and subtracting gives a polynomial divisible by \(f\), and \(X(\theta,1)>0\).

Write \(x=X(m,n)/g\) for the middle square root and \(d=|X(m,n)^2-27A(m,n)^2|/g^2\) for the gap. If no other square is present then \(d\le2x-2\). For unbounded candidates this forces the projective parameter ratios towards the roots of \(f\). The point at infinity is not a root. On a given lattice, with \(\alpha=N(\theta-r)/M\), the exact relation is
\[
n^2\left|\frac mn-\theta\right|=MN\,q^2\left|\frac pq-\alpha\right|.
\]
Consequently, as \(m/n\to\theta\),
\[
\frac{d}{x}=(1008\sqrt6+o(1))\frac{MN}{g}\,q^2\left|\frac pq-\alpha\right|.
\]
The error term is uniform over the finitely many roots and lattice choices. Since \(g/(MN)\le42\), sufficiently large candidates require \(q^2|p/q-\alpha|<1/29\), using \(2/(24\sqrt6)<1/29\). The transformed pair \(p,q\) is primitive because any common divisor would divide \(m,n\). [Legendre's criterion and the convergent error formula](https://arxiv.org/pdf/2302.03113#page=23) give that \(p/q\) is a convergent and the next partial quotient is at least 28. In the error formula its sum with two terms in \([0,1)\) exceeds 29.

For the converse example use \(m=21p+9q,\ n=2q\), and divide the three conic coefficients by \(g_0=1764\), which divides all three throughout this lattice, including nonprimitive parameter pairs. This gives \(g_0/(MN)=42\), so the constant becomes \(24\sqrt6\). If the next partial quotient of \(\alpha=(2\theta-18)/21\) is at least 30 for infinitely many convergents, their reduced error is at most \(1/30\), giving \(d/x\le 24\sqrt6/30+o(1)<2\). Thus the endpoints eventually lie strictly between the neighboring squares. This supplies infinite square-compatible candidates under that specific continued-fraction hypothesis.

## Computation

The [exact rational-isolation scan](dec16-conic-convergents.py) tests the convergents of these transforms. With \(x\le10^{40}\) it finds eleven distinct square-compatible triples from those convergents. Six pass the small-core screen up to \(10^4\), including the four already verified examples on this conic. The further candidates need an exact interval check. This computation searches convergents, without specifying an effective threshold for the asymptotic necessity theorem. [Scan output](dec16-conic-convergents.log)
