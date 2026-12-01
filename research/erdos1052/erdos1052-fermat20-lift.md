# Extending the reverse Mersenne lift through F19

In the repeated-third-row branch of [the Mersenne-supplier reduction](erdos1052-k3-mersenne-supplier.md), let
\[
 p=2^d-1,\quad q=2^c-1,\quad r=2^z-1,\qquad
 H_e(p)=q,\quad H_f(r)=p^v,
\]
where \(H_n(x)=(x^n+1)/(x+1)\). The earlier [Fermat-factor lift](erdos1052-reverse-mersenne-lift.md) establishes
\[
 d,c,z\equiv1\pmod {2^{14}},\qquad d\ge1{,}879{,}064{,}577,\quad z\ge114{,}689.
\]
In addition, \(e\equiv-1\pmod{2^d}\), \(f\equiv-1\pmod{2^z}\), and the odd part of \(d-1\) is at least \(z\). The following exact finite verification extends the congruence to
\[
                 d,c,z\equiv1\pmod{2^{20}}.             \tag{1}
\]
It uses six further Fermat-number factors, not an induction through all Fermat numbers, and does not exclude this branch.

## A two-primary test without discrete logarithms

Suppose \(d,c,z\equiv1\pmod{2^k}\), with \(14\le k\le19\), and let \(L\) be one of the checked prime divisors of \(2^{2^k}+1\). Then \(2\) has exact order \(2^{k+1}\) modulo \(L\), and each of \(p,q,r\) is congruent to either 1 or -3 modulo \(L\). Both \(e\) and \(f\) are -1 modulo \(2^{k+1}\), by the already established lower bounds on \(d,z\). Write
\[
 L-1=2^s m,\qquad m\text{ odd}.
\]
The checked factors have \(s\le23<z<d\), so \(2^s\) divides both \(e+1\) and \(f+1\).

If \(p\equiv-3\), the supplier equation permits \(q\equiv1\) only if \((-3)^{e-1}\equiv1\). Since \(v_2(e-1)=1\), its order would divide \(2m\), contrary to the checked condition \((-3)^{2m}\not\equiv1\). The alternative \(q\equiv-3\) implies \((-3)^e\equiv5\), hence \((-3)^{e+1}\equiv-15\). Raising to \(m\) forces \((-15)^m\equiv1\), again contrary to the checked condition. Thus \(p\equiv1\), and the supplier equation forces \(q\equiv1\).

In the reverse equation the right side is now \(p^v\equiv1\). If \(r\equiv-3\), then \((-3)^{f-1}\equiv1\), which the same first condition rules out. Hence \(r\equiv1\) too. Since the only two lifts of 1 modulo \(2^k\) are 1 and \(1+2^k\), this proves the lift to \(2^{k+1}\).

The companion [PARI/GP replay](erdos1052-fermat20-lift.gp) checks all 13 listed factors, verifies each divisor relation and ECPP primality certificate, tests both modular obstructions, and checks that every stage from \(k=14\) through 19 is present. One factor per stage would suffice. The factor candidates are from the [Mlucas Fermat-factor table](https://github.com/primesearch/Mlucas/blob/main/docs/Fermat-testing.md#the-testable-fermat-numbers-f_m--22m--1); the replay verifies the facts it uses independently of that table.

## Consequence for index separation

From (1), a prime \(z>1\) has the form \(1+j2^{20}\). The first six such integers are composite, with proper factors 17, 3, 727, 5, 3 and 347 respectively. Thus \(z\ge7{,}340{,}033\). The earlier odd-order argument gives
\[
                 d\ge 2^{20}z+1
                  \ge 7{,}696{,}582{,}443{,}009.       \tag{2}
\]
These are necessary conditions only. They neither prove that a suitable \(z\) or \(d\) exists nor resolve Erdős 1052. The next single-stage step would require an appropriate factor of \(F_{20}\), which the cited table does not list. A later [jump-chain certificate](erdos1052-fermat-jump-chain.md) bypasses that stage and extends the necessary congruences further.
