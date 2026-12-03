# A global dyadic budget for many Fermat root components

Fix a core \(3^e\), a pure Fermat exponent \(a=2^t\) with \(t\ge2\), and a fixed cutoff \(Y\ge5\). Put \(E=2^t\). Count the ordinary seed roots by \(N\) and count the roots whose ordinary component has a vertex with at least two ordinary children above \(Y\) by \(H\). The root components are disjoint by uniqueness of suppliers.

Let \(P_c(n)\) be the sum of the first \(n\) primes congruent to \(c\bmod4\), for \(c=1,3\), and \(P_c(0)=0\). Put \(A=\max(0,N-H-e-\pi(Y))\). There is an exact finite inequality
\[
 E+1\ \ge\
 (t+1)A+H+
 \min_{\substack{n_1,n_3\ge0\\ n_1\ge A\\ n_1+n_3\ge N+H-e}}
       \bigl(P_1(n_1)+P_3(n_3)\bigr). \tag{1}
\]
The minimum is over integers. Replacing the two prime sequences by the corresponding sequences of actual Mersenne prime exponents gives a possibly stronger valid inequality.

## Counting leaf exponents and the terminal pure steps

The binary packet has gain \(\rho<2\), and ordinary cancellation gives \(F_t\rho=2^B3^w\), where \(B\) is the sum of shift 2-valuations and \(w\ge0\). Hence \(B\le E+1\). Every ordinary leaf has shift \(2^b3^j\), with at most \(e\) leaves spending any 3-charge. Every other leaf is a Mersenne prime \(2^b-1\) with \(b\) prime. Since 3 is repeated in the core, its exponent cannot be \(b=2\). The sum of the distinct neutral leaf exponents is therefore at least \(P_1(n_1)+P_3(n_3)\), where \(n_1,n_3\) are their actual counts in the two residue classes.

Every component has a leaf, and every component counted by \(H\) has at least two. This gives \(n_1+n_3\ge N+H-e\). Discard components containing an ordinary vertex at most \(Y\) or any charged vertex. There are at most \(\pi(Y)+e\) such components. Each of the remaining components without a high fork is a pure uncharged rooted chain, so there are at least \(A\) such chains. The [modulo 5 argument](fermat-root-mass-leaves.md) shows that its Mersenne leaf exponent is \(1\bmod4\). Thus \(n_1\ge A\).

There is also a separate dyadic cost for each of these \(A\) chains. At its Mersenne leaf \(p\) we have \(v_2(p-1)=1\). Along the upward pure step \(p'=2^g p-1\), a unit gap increases this valuation by 1, and a larger gap resets it to 1. The Fermat root is \(1\bmod2^{t+2}\), so the final \(t+1\) steps must be unit gaps, whether or not a reset occurred. These are non-leaf vertices and contribute at least \((t+1)A\) in all. Finally each component counted by \(H\) contains a non-leaf vertex, disjoint from all these chains, contributing at least one more unit. This proves (1).

## An upper bound on the number of components

Along any escaping sequence put \(D_E=\sqrt{E/\log E}\), and pass to a subsequence for which \(N/D_E\) and \(H/D_E\) converge to \(x,y\). These ratios are bounded since the sum of \(m\) distinct prime exponents is \(\gg m^2\log(m+1)\). The same holds for the actual neutral leaf counts. For each of the two residue classes the prime number theorem in arithmetic progressions gives \(P_c(n)\sim n^2\log n\). Consequently if \(n/D_E\to u\), then \(P_c(n)/E\to u^2/2\), also for \(u=0\).

Taking limits in (1), the sum of the two squared normalized leaf counts is at least the minimum with first-class count at least \(x-y\) and total at least \(x+y\). If \(y\le x/3\), the minimum is attained at first-class count \(x-y\) and second-class count \(2y\). If \(y\ge x/3\), it is attained at equal counts. Thus
\[
 \begin{cases}
 (x-y)^2+4y^2\le2, & 0\le y\le x/3,\\
 (x+y)^2\le4, & y\ge x/3.
 \end{cases}
\]
In the first case, \((x-y)^2+4y^2=4x^2/5+5(y-x/5)^2\). In the second, \(x+y\ge4x/3\). It follows that
\[
 N\le\bigl(\sqrt{5/2}+o(1)\bigr)D_E.
\]
If \(H=o(D_E)\), then \(N\le(\sqrt2+o(1))D_E\). More generally, if \(N/D_E\to x>\sqrt2\), every limiting value of \(H/D_E\) is at least
\[
 \frac{x-\sqrt{10-4x^2}}5>0.
\]
At the largest admissible value \(x=\sqrt{5/2}\), necessarily \(H/N\to1/5\). This forces many disjoint high fork components from a high root count alone, without any upper bound on the size of the largest root.
