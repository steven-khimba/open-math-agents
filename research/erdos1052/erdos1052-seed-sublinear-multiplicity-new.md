# Seed multiplicity is sublinear, and linear branching concentrates

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be a unitary perfect number with \(a\ge1\), put \(S=2^a+1\), and let \(D\) be the
odd transfer from the binary group to repeated odd bases.  Write
\(J=\Omega(D)\).  Let \(F\) be the actual simple binary forest,
stopped at repeated bases, and use the notation

\[
 B_F=\sum_{x\in F:\,\Omega_o(x+1)>0}
          \bigl(\Omega_o(x+1)-1\bigr)
\]

for its branching excess.  The exact Pratt identity is

\[
 J=\Omega_o(S)-M_F+B_F,                              \tag{1}
\]

where \(M_F\) is the number of Mersenne-prime terminal rows in
\(F\).  This note gives uniform sublinear bounds for both error terms
in (1).  Consequently \(B_F\) and \(J\) are asymptotically equivalent
at linear scale, without assuming bounded transfer support, bounded
forest width, or bounded exterior width.

## An explicit bound for the multiplicity of the seed

For every odd prime \(q\mid S\), put

\[
 d_q=\frac{\operatorname{ord}_q(2)}2,
 \qquad
 \lambda_2(q)=v_q(2^{d_q}+1).
\]

Then \(d_q\mid a\), \(a/d_q\) is odd, \(q\nmid d_q\), and LTE gives

\[
 v_q(S)=\lambda_2(q)+v_q(a).                         \tag{2}
\]

Also \(d_q\le(q-1)/2\), so

\[
 q^{\lambda_2(q)}\le2^{d_q}+1
 \le2^{d_q+1}\le2^{(q+1)/2}.
\]

In particular \(\lambda_2(q)\le q\) for every odd \(q\).

Assume \(a\ge27\) and split the prime divisors of \(S\) at
\(Q=a^{1/3}\).  For the small primes, (2) gives

\[
 \sum_{\substack{q\mid S\\q\le Q}}v_q(S)
 \le \sum_{3\le n\le Q}n+\Omega(a)
 \le Q^2+\log_2 a.                                  \tag{3}
\]

For the large primes, their weighted product divides \(S\), whence

\[
 \sum_{\substack{q\mid S\\q>Q}}v_q(S)
 \le\frac{\log S}{\log Q}
 <\frac{3(a+1)\log2}{\log a}.                        \tag{4}
\]

Combining (3)--(4) gives the explicit elementary estimate

\[
 \boxed{
 \Omega_o(2^a+1)
 \le a^{2/3}+\log_2a+\frac{3(a+1)\log2}{\log a}
 =O\!\left(\frac a{\log a}\right).
 }                                                     \tag{5}
\]

The finitely many \(a<27\) can be absorbed into the implied constant.
No information about the factorisation of a particular seed is used.

For a sharper asymptotic constant, use the same split with
\(Q=\sqrt a/\log a\) for sufficiently large \(a\). The small-prime
term is at most \(Q^2=a/(\log a)^2\), while
\(\log Q=\tfrac12\log a-\log\log a\). Thus

\[
 \Omega_o(2^a+1)\le(2+o(1))\frac{a}{\log_2 a}.     \tag{5a}
\]

This improves the constant in the elementary split but does not give a
bound independent of \(a\).

Let \(R_0\) be the repeated bases dividing \(S\), and define the
base-two Wieferich excess

\[
 W_2=\sum_{q\in R_0}(\lambda_2(q)-1).
\]

The direct seed transfer \(D_0\) satisfies

\[
 \Omega(D_0)=|R_0|+W_2+\sum_{q\in R_0}v_q(a).
\]

Since \(D_0\mid S\), (5) gives, in particular,

\[
 \boxed{
 \Omega(D_0)=O(a/\log a),\qquad W_2=O(a/\log a).
 }                                                     \tag{6}
\]

This is a sublinear growth bound, not a constant bound on Wieferich
excess.

## Mersenne terminals are also sublinear

If \(x=2^r-1\) is a Mersenne-prime terminal, its dyadic row cost is
\(r\).  The indices \(r\) belonging to distinct Mersenne-prime rows
are distinct primes.  Ordering them increasingly as
\(r_1<\cdots<r_{M_F}\), the elementary bound \(r_j\ge j+1\) and the
total odd-row dyadic budget give

\[
 \frac{M_F(M_F+3)}2
 \le\sum_{j=1}^{M_F}r_j\le a+1.
\]

Thus

\[
 \boxed{M_F\le\sqrt{2a+2}=O(\sqrt a).}                \tag{7}
\]

Substitution of (5) and (7) into (1) yields the unconditional relation

\[
 \boxed{
 |B_F-J|
 \le \Omega_o(S)+M_F
 =O\!\left(\frac a{\log a}\right).
 }                                                     \tag{8}
\]

More precisely, (5a) and (7) give
\(|B_F-J|\le(2+o(1))a/\log_2 a\).

In particular, linear branching excess is equivalent to linear binary
transfer multiplicity.  A proof that \(B_F=o(a)\) would imply
\(J=o(a)\), while any sequence with \(J\ge\delta a\) has
\(B_F\ge\delta a-o(a)\).  This does not by itself control
\(\log D\): a sublinear number of large transfer primes can still
carry logarithmic mass comparable with \(a\).

## Linear branching forces a fixed small receiver

Write \(D=D_0D_1\), where \(D_0\) is the direct seed transfer and
\(D_1\) is supplied by simple rows of \(F\).  If, for some fixed
\(\delta>0\),

\[
 B_F\ge\delta a                                      \tag{9}
\]

along an unbounded sequence, then (6) and (8) give

\[
 \Omega(D_1)\ge\frac{\delta a}{2}                   \tag{10}
\]

for all sufficiently large members of the sequence.

Choose a fixed \(Q=Q(\delta)\) so large that

\[
 \frac{\log2}{\log Q}<\frac\delta8.
\]

Since \(D_1\mid D<2^{a+1}\) by the exact binary balance, the number
of prime-factor copies of \(D_1\)
at primes above \(Q\) is at most

\[
 \Omega((D_1)_{>Q})
 \le\frac{\log D_1}{\log Q}
 <\frac{(a+1)\log2}{\log Q}
 <\frac{\delta a}{4}                                 \tag{11}
\]

for large \(a\).  Therefore the finitely many odd primes \(q\le Q\)
receive at least \(\delta a/4\) indirect copies in total.  Passing to
a subsequence, one fixed odd prime \(q\le Q\) receives

\[
 \boxed{
 v_q(D_1)\ge c_\delta a
 }                                                     \tag{12}
\]

for a constant \(c_\delta>0\).  Its exponent in \(N\) is at least
this large.  No hypothesis on exterior width is used in obtaining the
fixed receiver.

There is a further concentration when the exterior width is sublinear.
Let \(t_{\rm ext}\) count odd bases of \(N\) which do not divide
\(S\).  Every non-seed simple row of \(F\) is such an exterior base,
whereas the number of simple seed roots is at most \(\omega(S)\).
The distinct-prime version of the argument proving (5), or simply
\(\omega(S)\le\Omega_o(S)\), gives

\[
 |F|\le\omega(S)+t_{\rm ext}
 =O(a/\log a)+t_{\rm ext}.                            \tag{13}
\]

All indirect suppliers of the fixed prime in (12) are rows of \(F\).
Consequently, if \(t_{\rm ext}=o(a)\), linearly many valuation units
at that fixed receiver are supplied through only \(o(a)\) physical
sites.  The average positive valuation per supplier therefore tends
to infinity.

## What remains open

Standard maximal-order or average estimates for \(\omega(x+1)\) do
not control the concentration in (12): a single prime row satisfying
\(x+1=2^c q^h m\) can contribute \(h\) copies at a fixed \(q\).
Likewise, primitive-divisor counts for the repeated row \(q^{e_q}\)
need not grow with \(e_q\) when \(e_q\) is a power of two.

The moving-gcd results for a fixed receiving support exclude
macroscopic fixed-prime transfer concentrated at a bounded number of
marked sites, unless omitted branches or moving support carry
macroscopic mass.  Relation (13) leaves a genuinely different regime:
an unbounded but sublinear number of sites, each carrying a growing
valuation.  A version of the gcd/resultant argument uniform for such
sublinear-degree forests would turn (12)--(13) into a possible route
to a contradiction.  Current seed-collision constructions also show
that arbitrarily many collision pairs can occur at fixed binary phase
before residual closure is imposed, so no bound depending only on the
binary-side exterior width can follow from seed and Pratt identities
alone.
