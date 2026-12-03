# Clustered terminals force extra dyadic span below a cut

Fix an odd core \(q^e\). Take a
numerical cut \(F\), retaining every ordinary label
at most \(Y\), in one of the following forests.

- A finite packet with seed product \((2^E+1)/M\),
  gain less than 2, and \(M\) bounded.
- An infinite forest with a fixed rational total gain.

Assume the cut has \(r\ge2\) distinct terminal primes
of the form \(p_i=Q_i2^{k_i}-1\), where the \(Q_i\)
are positive odd integers. Write
\(J=\log_2\operatorname{lcm}_i(Q_i)\).
A terminal is a cut vertex whose supplier is absent
from the cut. Let \(K=\min k_i\) and
\(\ell=\max k_i\). If \(K\to\infty\),
\(r^2(1+J)=o(K)\), and
\[
                \ell-K\le K/(4r^2),
\]
then the sum of dyadic shift valuations below the cut
satisfies
\[
                 B_F>r\ell-O(1).
\tag{1}
\]
The constant may depend on the fixed parameters
and on the rational gain in the infinite case.
This only marks \(r\) terminals. There is no bound
on the number of unmarked terminals, vertices,
or leaves. In particular it applies to any fixed
cluster of Mersenne or charged leaves still open
at the cut. For a fixed number of marked terminals,
the odd factors of their shifts may grow as
\(2^{o(K)}\).

## Clustered shifts without an odd-part hypothesis

The same conclusion holds for arbitrary ordinary
terminals of the cut if
\[
              r^3(\ell-K+1)=o(K).
\]
In particular, for a fixed number of terminals,
their dyadic valuations can differ by \(o(K)\).
There is no separate condition on the odd parts
of their shifts.

To see this, argue under the opposite assumption
\(B\le r\ell\), where \(B=B_F+O(1)\) is the
normalized cut exponent used below. Each terminal's
odd part \(Q_i\) is its local core charge times
the product of its ordinary children. Exact
subtree cancellation bounds each child label by
its subtree's dyadic factor times its subtree
core factor. The child subtrees are disjoint
across the marked terminals, so
\[
 \sum_i\log_2 Q_i
       \le B_F-\sum_i k_i+e\log_2 q
       \le r(\ell-K)+O(1).
\]
In particular \(J\le r(\ell-K)+O(1)\). The stated
width condition now gives \(r^2(1+J)=o(K)\) and
\(\ell-K\le K/(4r^2)\) for sufficiently large
\(K\). The contradiction below therefore applies.

## Normalizing against one terminal

The [exact cut deficits](two-mersenne-terminal-cut.md)
give positive integers \(D,C\) and an integer
\(B=B_F+O(1)>0\) such that every marked terminal
divides \(D+C2^B\), where \(C\) is bounded.
In the finite case \(B=E-b\), with \(b\) the omitted
dyadic span, and \(C=1\). In the rational case
\(B=B_F-\kappa\) for the dyadic exponent \(\kappa\)
of the rational target. In both cases the remaining
log gain is bounded below by \(cD2^{-B}\) for some
fixed \(c>0\), except at a whole finite cut.
At a whole finite cut the same normalization
gives \(D=1\); the argument below instead
contradicts that directly.

Choose a terminal \(p_0=Q_0 2^\ell-1\) at the
largest exponent, and put \(n=r-1\). Let
\(s=(-B)\bmod\ell\), \(u=(B+s)/\ell\).
To prove (1) assume \(B\le r\ell\), so \(1\le u\le r\).
Define the positive integer
\[
                 m=\frac{2^s Q_0^u D+C}{p_0}.
\]
For each other terminal \(p_i=Q_i2^{k_i}-1\), the
geometric sum in the [two-terminal calculation](two-mersenne-terminal-cut.md#terminals-with-a-fixed-odd-part-in-their-shifts)
gives
\[
 m\equiv -C\sum_{j=0}^{u-1}
       (Q_0Q_i^{-1}2^{\ell-k_i})^j \pmod{p_i}.
\]
Each \(Q_i\) is invertible at its own prime
\(p_i\). Set \(A=\prod_i Q_i^{u-1}\).
The congruence becomes
\[
 A m+e_i\equiv0\pmod{p_i},\qquad
 e_i=AC\sum_{j=0}^{u-1}
        \left(\frac{Q_0 2^\ell}{Q_i 2^{k_i}}\right)^j,
\]
with each \(e_i\) a positive integer.

## Positive divided differences

Write \(x_i=Q_i2^{k_i}\), let
\(X=2^\ell\operatorname{lcm}_i(Q_i)\), and let
\(z_i=X/x_i\), distinct positive integers.
The values
\[
       b_i=x_i\frac{A m+e_i}{x_i-1}
\]
are positive integral multiples of \(2^K\).
They are samples at the nodes \(z_i\) of
\[
 f(z)=f_0(z)+f_1(z),\qquad
 f_0(z)=\frac{A m}{1-z/X},\qquad
 f_1(z)=\frac{AC\sum_{j=0}^{u-1}
                       (Q_0 2^\ell z/X)^j}{1-z/X}.
\]
The divided difference of order \(n-1\) through
these nodes is strictly positive, because the
derivatives of that order are positive on the
interval of the nodes. If
\(\mathcal V=\prod_{i<j}|z_i-z_j|\), the
Lagrange formula shows that its product with
\(\mathcal V\) is an integer multiple of \(2^K\).
It is therefore at least \(2^K/\mathcal V\).

Put \(h=\ell-K\). Each \(z_i\) is at most
\(2^{h+J}\), so
\(\mathcal V\le2^{h n(n-1)/2+O(r^2J)}\).
By the divided-difference mean value formula,
the contribution from \(f_0\) is at most
\(2^{O(r^2(1+J))}m/X^{n-1}\), since
\(A\le2^{O(r^2J)}\).
The contribution from \(f_1\) is at most
\(2^{(u-1)h+O(r^2(1+J))}\). On the interval, \(z\ge1\)
and \(z/X\le2^{-K}\). A normalized derivative
of a monomial of degree at most \(u-1\) costs
at most \(2^u\) times the original monomial.
The normalized derivatives of the reciprocal
factor are at most \(2^r\) through order \(n-1\)
and the product rule sums at most \(r\) such terms.
These estimates also hold for \(n=1\), when a
divided difference is just a sample. Since
\[
(u-1)h+h n(n-1)/2\le r(r-1)h/2\le K/8 ,
\]
and \(r^2(1+J)=o(K)\), the \(f_1\) contribution is negligible relative
to \(2^K/\mathcal V\). We obtain
\[
              m\ge 2^{K+(n-1)\ell-h n(n-1)/2-O(r^2(1+J))}.
\]

## Comparison with all omitted vertices

The definition of \(m\) gives
\(D\ge m\,2^{\ell-s-O(r(1+J))}\). This already
excludes a whole finite cut with \(D=1\).
Otherwise, combining with
the exact gain lower bound and \(B+s=u\ell\)
shows that the remaining log gain is at least
\[
       2^{K+(n-u)\ell-h n(n-1)/2-O(r^2(1+J))}
       \ \ge\ 2^{-h(1+n(n-1)/2)-O(r^2(1+J))} .
\]
The final inequality uses \(u\le n+1\).
The magnitude of its negative exponent is at
most \(K/4\) for sufficiently large \(K\).
Yet \(Y\ge p_0\ge2^\ell-1\), so the
[uniform reciprocal tail](limit-abundance.txt)
is \(O_e(\ell2^{-\ell})\), much smaller for
large \(K\). This contradiction gives \(B>r\ell\)
and proves (1).

## Cost when the terminals stay open much longer

The same calculation also compares the marked
terminals with the actual cutoff, which can be
well above their labels. Write \(x=\log_2Y\) and
keep \(u=\lceil B/\ell\rceil\) without the
restriction \(u\le r\). For fixed \(r\) and
uniformly bounded \(Q_i\), if
\[
                  u(h+1)=o(K),
\]
then along any such family
\[
            B_F\ \ge\ x+(r-1)K-o(K)
                                  -O_e(\log(x+1)).
\tag{2}
\]
Indeed, repeating the divided-difference argument
with degree \(u-1\) changes the factor \(2^{O(r^2)}\)
in the derivative estimates to \(2^{O_r(u+1)}\).
In particular \(A\le2^{O_r(u)}\), and the binomial
coefficients arising in the normalized derivatives
are at most \(2^u\). The error from \(f_1\) remains
negligible since \((u-1)h+O_r(u+h)=o(K)\).
The lower bound on the remaining log gain becomes
\[
  2^{K+(n-u)\ell-h n(n-1)/2-O_r(u+1)}.
\]
Comparison with \(O_e((x+1)2^{-x})\) gives
\[
 u\ell\ge x+n\ell+K-h n(n-1)/2
                    -O_{r,e}(u+1+\log(x+1)).
\]
Use \(u\ell<B+\ell\), \(B=B_F+O(1)\),
and \(u(h+1)=o(K)\) to obtain (2).
If the cut is the whole finite packet, the
large lower bound for \(D\) already excludes it.

The [exact replay](check_clustered_terminal_cut_span.py)
checks 1,080 instances of the divided-difference
identity and its integral-grid lower bound. It
also checks 308 denominators in the
arithmetic-progression refinement below.

## A smaller grid denominator for arithmetic progressions

Suppose the marked terminals are Mersenne primes
with exponents \(K,K+d,\ldots,K+(r-1)d\), \(d>0\).
In this case (1) holds under the weaker width
condition
\[
                 \ell-K\le K/(8r),\qquad r=o(K).
\]
Keep \(n=r-1\), \(X=2^\ell\), and write
\(z_i=2^{d_i}\) for \(d_i=(n+1-i)d\),
\(1\le i\le n\). In the \(i\)-th summand
of the Lagrange formula, the valuation of the
denominator is \((i-1)d_i+\sum_{j>i}d_j\).
Its numerator \(b_i\) is divisible by
\(2^{\ell-d_i}\). Thus every summand has
2-valuation at least \(\ell-\sum_i d_i\):
the expression \(id_i+\sum_{j>i}d_j\)
is largest at \(i=1\).

Put \(Q=2^d\), and \(F_j=\prod_{a=1}^j(Q^a-1)\)
with \(F_0=1\). The odd part of each
Lagrange denominator is \(F_{i-1}F_{n-i}\).
It divides \(F_{n-1}\), since
\(F_{n-1}/(F_{i-1}F_{n-i})\) is the
Gaussian binomial coefficient at \(Q\).
Its integrality also follows by the recurrence
for Gaussian binomial coefficients with integer
\(Q\). Consequently the positive divided
difference is at least
\[
 \frac{2^{\ell-\sum_i d_i}}{F_{n-1}}
      \ \ge\ 2^{\ell-d n^2}
      \ =\ 2^{K-(r-2)(\ell-K)}.
\]
For these neutral shifts \(A=1\); the normalized
derivatives in the earlier upper bound cost
\(2^{O(r)}\). If \(B\le r\ell\), then
\(u\le r\), and the \(f_1\) contribution is
at most \(2^{(u-1)(\ell-K)+O(r)}\).
This is negligible under the new width condition.
The same comparison then gives
\(m\ge2^{K+(n-1)\ell-(r-2)(\ell-K)-O(r)}\).
Thus the log gain above the cut is at least
\(2^{-(r-1)(\ell-K)-O(r)}\), contradicting
the reciprocal tail bound as before. If the
cut is the whole finite packet, the resulting
large \(D\) again contradicts \(D=1\).
