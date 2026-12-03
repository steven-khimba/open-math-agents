# A product-sized gain gap from two Mersenne terminals

Take a downward cut \(F\) of an ordinary supplier
forest. A terminal is a vertex of \(F\) whose supplier
is absent from \(F\). Suppose the cut is obtained by
retaining all labels at most \(Y\), and two of its
terminals are Mersenne primes \(p=2^k-1\) and
\(r=2^\ell-1\), with \(k<\ell\). Set \(h=\ell-k\).

For a finite packet with seed product \((2^E+1)/M\),
ordinary gain less than 2, and a fixed bound on \(M\)
and on the core charge, the following holds for all
sufficiently large \(k\):
\[
            \ell\le 2k-2
       \quad\Longrightarrow\quad
            B_F>2\ell-O_{M,q,e}(1).
\tag{1}
\]
Here \(B_F\) is the sum of shift 2-valuations in the
cut, including the two terminals. In particular
the other retained vertices must already account
for at least \(\ell-k-O_{M,q,e}(1)\) dyadic bits.
There is no bound on the number of roots, leaves,
or vertices above or below the cut. The same
conclusion holds in an infinite forest of fixed
rational total gain and bounded charge, with the
constant also depending on that gain.

## A common multiplier for the two terminal congruences

Let \(D,C>0\), \(B\ge0\), and suppose
\(p r\mid D+C2^B\). Choose \(s=(-B)\bmod\ell\)
in \([0,\ell-1]\) and put \(u=(B+s)/\ell\).
Then \(m=(2^sD+C)/r\) is a positive integer
and satisfies
\[
 \boxed{\quad
       m\equiv -C\sum_{j=0}^{u-1}2^{jh}\pmod p.
       \quad}
\tag{2}
\]
Indeed modulo \(p\),
\(2^sD+C\equiv C(1-2^{u\ell})
=C(1-2^{uh})\), while \(r\equiv2^h-1\).
The latter is invertible modulo \(p\), since a
Mersenne prime of exponent \(k\) has order \(k\)
for 2 and does not divide the distinct prime
exponent \(\ell\). The formula also allows \(u=0\),
when the sum is empty.

If \(C\sum_{j<u}2^{jh}\le p/2\), (2) forces
\(m\ge p/2\). Hence for \(p r\ge4\),
\[
                D\ge 2^{-s}(p r/2-C).
\tag{3}
\]
In particular \(D\ge2^{-s}p r/4\) if also
\(C\le p r/4\). This product-sized lower bound
uses the congruence at the second terminal to
control the multiplier at the first one.

## Exact finite packet deficit

Write \(P\) for the product of all cut terminals,
\(b\) for the omitted shift span and \(j\) for the
omitted core charge. Exact cancellation gives
\[
 \frac{\rho(\mathrm{packet})}{\rho(F)}
  =\frac{2^b q^j M P}{2^E+1}.
\]
The cut is proper, since neither odd-exponent
Mersenne terminal can divide \(2^E+1\) and hence
neither is a seed root. Thus \(b\ge1\). Also
\(b\le E\), because the full gain is less than 2,
the seed product is at most \(2^E+1\), and the
cut already spends at least \(k+\ell\) dyadic bits.
Set
\[
       B=E-b,\qquad D=q^jMP-2^B>0 .
\]
The normalized gap \(D\) satisfies \(p r\mid D+2^B\).
The exact numerator of the relative gain excess
is \(2^bD-1\), so positivity and the bound on
the total gain give
\[
       \log\frac{\rho(\mathrm{packet})}{\rho(F)}
                 \ge D/2^{B+3}.
\]
If \(B\le2\ell\), then \(u\le2\) in (2).
The condition \(h\le k-2\) ensures \(1+2^h\le p/2\).
Consequently (3) gives
\[
       \log\frac{\rho(\mathrm{packet})}{\rho(F)}
         \ge \frac{p r}{2^{u\ell+5}}\ge 2^{-h-7}.
\]
On the other hand, \(Y\ge r\), and the
[uniform reciprocal tail](limit-abundance.txt)
gives an upper bound \(O_e(\ell 2^{-\ell})\).
The lower bound exceeds it for large \(k\),
since \(2^k/\ell\to\infty\) in the stated range.
This proves \(B>2\ell\). Finally
\(B=B_F+E-B_{\rm packet}\), where
\(E-B_{\rm packet}=O_{M,q,e}(1)\) by full
packet cancellation.

## Fixed rational limit gain

Write the total gain as \(a2^\kappa/c_0\) with
\(a,c_0\) positive odd and \(\kappa\) integral.
Put \(B=B_F-\kappa\) and \(C=c_0q^{J_F}\), where
\(J_F\) is the charge in the cut. For large \(k\),
\(B\ge0\), and
\(D=aP-C2^B>0\) is its exact deficit. Now
\(p r\mid D+C2^B\), and \(C\) is bounded.
For \(u\le2\), shrink \(h\le k-2\) to
\(h\le k-c_1\) for a constant \(c_1\) depending
on the bound on \(C\). Then (3) gives the same
product-sized gap. Since the relative gain is
bounded by the fixed total gain, the log of the
remaining gain is bounded below by
\(D/(C2^B)\) times a positive constant.
Comparison to the same reciprocal tail gives
\(B>2\ell\). Thus (1) holds in this case
whenever \(\ell\le2k-c_1\).

## Terminals with a fixed odd part in their shifts

The same method allows distinct prime terminals
\(p=Q_1 2^k-1\) and \(r=Q_2 2^\ell-1\) with
bounded positive odd \(Q_i\). These include charged
leaves and terminals with a bounded odd product
of children. With \(s,u,h\) defined as above, put
\[
 m=\frac{2^s Q_2^u D+C}{r}.
\]
This is a positive integer because
\((Q_2 2^\ell)^u\equiv1\bmod r\). For \(u\ge1\),
the congruence at \(p\) now gives
\[
 Q_1^{u-1}m\equiv
 -C\sum_{j=0}^{u-1}
    Q_1^{u-1-j}Q_2^j 2^{jh}\pmod p.
\]
Indeed \(r\equiv Q_2 Q_1^{-1}2^h-1\bmod p\)
is invertible by distinct primality, and the same
geometric sum applies. If the positive sum after
the minus sign is at most \(p/2\), this forces
\[
 2^s D\ge
 \frac{p r/2-CQ_1^{u-1}}{Q_1^{u-1}Q_2^u}.
\]
When \(u\le2\) and the coefficients are bounded,
the required size comparison holds for
\(h\le k-c_2\) with \(c_2\) fixed. The same
remaining-gain comparison then proves (1) with
that condition on \(h\) in both the finite and
rational settings.

## A digit test for one Mersenne terminal

For any positive integer \(N\) and any \(k\ge2\),
if \(2^k-1\mid N\), then the binary weight of
\(N\) is at least \(k\). Reduce each exponent
of a binary 1 modulo \(k\) and then make cyclic
carries, replacing two coinciding bits by one
bit at the next residue. Each carry reduces
the number of bits by one and leaves a positive
number of bits. The process ends with a distinct
subset of residues, and only the full nonempty
subset represents zero modulo \(2^k-1\).

Consequently, if \(D+N\) is positive and divisible
by the terminal \(2^k-1\), then
\(\operatorname{wt}_2(D)\ge k-\operatorname{wt}_2(N)\).
In particular \(D\ge2^{k-\operatorname{wt}_2(N)}-1\)
when the weight on the right is nonnegative.
This tests even a signed comparison whose
negative side is a bounded-weight positive integer,
including an exact binomial multiplied by fixed
odd coefficients. The two-terminal congruence
above is stronger when the exponents are close,
because it can use the scale of their product.

The [exact replay](check_two_mersenne_terminal_cut.py)
checks 50,120 two-terminal congruences, including
16,343 instances of the product lower bound, and
3,510 negative-residue weight inequalities.
The [Lean lemma](TerminalPairCongruence.lean) checks
the geometric congruence with odd shift coefficients.
The [clustered-terminal extension](clustered-terminal-cut-span.md)
handles more than two marked terminals by divided
differences.

## One large shift with arbitrary odd part

For either type of numerical cut above, any one
ordinary terminal \(p=Q2^k-1\), with arbitrary
positive odd \(Q\), requires
\[
                  B_F\ge 2k-O(\log(k+1)).
\tag{4}
\]
No bounded-coefficient assumption on the terminal
is needed here. There is also a label-sensitive
version. If the normalized span \(B<2k\), then
\(B\ge k+\log_2 Y-O(\log(\log_2 Y+1))\).

Indeed write \(B=uk+r\), \(0\le r<k\), so
\(u\in\{0,1\}\) when \(B<2k\). The exact cut
congruence \(p\mid D+C2^B\) gives
\(Q^uD\equiv-C2^r\pmod p\).
In a finite binomial packet \(C=1\), so
\(Q^uD\ge p-2^r\) and \(D\ge2^{k-1}-1\).
For a fixed rational target, \(C\) is bounded.
If \(Q\ge2C\), the same estimate gives
\(D\gg 2^k\). If \(Q<2C\) and \(r\) is at least
\(\lceil\log_2(4C)\rceil\) bits below \(k\),
then \(C2^r\le2^{k-2}<p/2\), again giving
\(D\gg_C2^k\). Otherwise multiply the
congruence by \(2^{k-r}Q\) to obtain
\[
        2^{k-r}Q^{u+1}D\equiv-C\pmod p.
\]
This multiplier is bounded in terms of \(C\),
so the lower bound for \(D\) holds in all cases.

At a whole finite cut \(D=1\), already impossible
for large \(k\) when \(B<2k\). Otherwise the exact
defect gives remaining log gain \(\gg 2^{k-B}\).
The uniform reciprocal tail bound at \(Y=2^x\)
therefore gives \(B\ge k+x-O(\log(x+1))\).
Since \(x\ge k-O(1)\), and \(B<2k\) implies
\(x\le k+O(\log(k+1))\), (4) follows.
