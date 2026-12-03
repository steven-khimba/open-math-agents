# Forced ordinary children of prime Aurifeuillean seeds

Let \(\ell>13\) be a prime divisor of the binary odd part in Hargrave's R1 family, so \(\ell\equiv1,3\pmod8\), and put \(A=(\ell-1)/2\), \(Y=2^A\). The two Aurifeuillean factors of \(4^\ell+1\) are \(L_\sigma=2Y^2+2\sigma Y+1\), with \(\sigma\) equal to 1 or \(-1\). One is divisible by 5. The divided packet uses that factor after removing 5, while the untouched packet uses the other factor.

## Charge at a prime seed root

If the untouched seed \(P=L_\sigma\) is itself prime, then

\[
 P+1=2(Y^2+\sigma Y+1).
\]

For every odd repeated base \(q\equiv2\pmod3\), this root is uncharged. Neither quadratic has a root modulo \(q\), since a root would have multiplicative order 3 or 6 except in characteristic 3. Here \(\sigma=1\) when \(\ell\equiv3\pmod8\), and \(\sigma=-1\) when \(\ell\equiv1\pmod8\).

If the divided seed \(P=L_\sigma/5\) is itself prime, then

\[
 P+1=\frac25(Y^2+\sigma Y+3).
\]

For \(q=17\), the discriminant \(-11\) is a quadratic nonresidue. For \(q=53\), \(\operatorname{ord}_{53}(2)=52\). When \(\sigma=1\), the allowed phase \(A\equiv0\pmod4\) never gives a zero of \(Y^2+Y+3\) modulo 53. When \(\sigma=-1\), the phase \(A\equiv1\pmod4\) gives a zero only at \(A\equiv45\pmod{52}\). This would give \(13\mid\ell\), impossible. Thus neither prime seed root can supply any charge for bases 17 or 53. For other repeated bases the two quadratics give a direct residue test on \(A\) modulo the order of 2 or its lifts modulo \(q^j\).

## Lower bounds on the degree of the untouched prime root

Put \(A=2^t3^h d\) with \(\gcd(d,6)=1\). In the plus case \(t=0\), and the root's odd shift factors as

\[
 Y^2+Y+1=\prod_{v\mid d}\Phi_{3^{h+1}v}(2).
\]

In the minus case \(t\ge2\), and

\[
 Y^2-Y+1=\prod_{v\mid d}\Phi_{2^{t+1}3^{h+1}v}(2).
\]

Both identities follow by listing the roots of the composed cyclotomic polynomial. Each factor exceeds 1. If the root contributes charge \(j\), at most \(j\) of these factors can consist entirely of copies of \(q\). All the other factors give distinct ordinary prime children, since two factors sharing an ordinary prime would duplicate its valuation in the same shift. Thus the root has at least \(\tau(d)-j\) children. For \(q\equiv2\pmod3\) this is \(\tau(d)\). In particular, a prime untouched seed giving an uncharged unary root requires

\[
 \ell=2^{t+1}3^h+1.
\]

This implication concerns any size of \(\ell\) and does not require the entire binary odd part to be prime. A large bounded-star theorem gives a further restriction on the children when this seed is prime. [Exponentially large binary roots](r1-uncharged-root-stars.md)

## Explicit cyclotomic markers for 17 and 53

The factor at \(v=1\) produces a forced ordinary child and a chain below it for each of the entries below. For a terminal 3 or 5 the chain duplicates the fixed cluster \(\{3,5\}\). Otherwise, the ordinary terminal supplies a lower bound on packet gain equal to \(1+1/p\), where \(p\) is the displayed terminal. The [exact replay](r1-prime-seed-markers-check.py) checks primality, the initial factor divisibility, and each ordinary shift divisibility.

| Plus phase \(h\) | Forced chain |
| ---: | --- |
| 0 | \(7\) |
| 1 | \(73\to37\to19\to5\) |
| 2 | \(262657\to11\to3\) |
| 3 | \(2593\to1297\to11\to3\) |
| 4 | \(487\to61\to31\) |
| 5 | \(80191\to179\to3\) |
| 6 | \(39367\to19\to5\) |

Thus whenever the untouched packet gain is below \(32/31\), the plus phase of a prime untouched seed requires \(3^7\mid A\). This removes seven entire valuation classes without a cutoff on \(\ell\).

| Minus phase \((t,h)\) | Forced chain |
| ---: | --- |
| \((2,0)\) | \(241\to11\to3\) |
| \((2,1)\) | \(433\to7\) |
| \((2,2)\) | \(33975937\to31\) |
| \((3,0)\) | \(97\) |
| \((3,1)\) | \(487824887233\to19181\to3\) |
| \((3,2)\) | \(209924353\to829\to5\) |
| \((4,0)\) | \(193\to97\) |
| \((4,1)\) | \(6337\to3169\to5\) |
| \((5,0)\) | \(18446744069414584321\to7\) |
| \((6,0)\) | \(769\to5\) |

All ten minus phases are impossible when the untouched gain is below \(98/97\). The entries ending in 3 or 5 need no gain cap. These checks complement the [exact charge bounds](r1-extended-core-charge.md), which separately exclude the previously identified low-charge prime-odd-part lanes.
