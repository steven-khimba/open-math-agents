# Separate infinite forests from the Aurifeuillean factors

Let the odd core be \(q^e\), where \(q\ge7\), and suppose
\(a=2m\) with (m) odd. The ordinary prime 5 has a unique
supplier in the binary seed and supplies 3. Its packet is
exactly \(\{3,5\}\), with gain \(8/5\). In particular \(5\nmid m\)
by lifting at 5. All other ordinary primes are 1 modulo 3,
since one congruent to 2 would supply 3 again.

Let
\[
  L_\sigma(n)=2^n+1+\sigma 2^{(n+1)/2},
  \qquad \sigma\in\{-1,1\}
\]
for odd (n). Their product is \(4^n+1\), and the factors are
coprime because their difference is a power of 2. For every odd
prime \(\ell\ne5\) dividing (m), take the two factors at
\(n=\ell\) and remove the 5 from the factor divisible by 5.
For \(j\ge2\), with \(n=\ell^{j-1}\), take the two quotients
\[
  \frac{L_{\sigma s_\ell}(n\ell)}{L_\sigma(n)},\qquad
  s_\ell=\begin{cases}+1&\ell\equiv1,7\bmod8,\\-1&\ell\equiv3,5\bmod8.\end{cases}
\]
The integrality follows by reducing modulo \(L_\sigma(n)\):
for \(z=2^n\), one has \(z^2=-1\) and
\[
 z^\ell+1=s_\ell(z+1)z^{(\ell-1)/2}.
\]
The two quotients split \((4^{n\ell}+1)/(4^n+1)\).
None contains 5 by lifting. The proof of the algebraic
identities is also in [AurifeuilleanIdentity.lean](AurifeuilleanIdentity.lean).
Across distinct primes \(\ell\) the total factors share only the
initial 5, since \(\gcd(4^{\ell^u}+1,4^{r^v}+1)=5\) for
distinct \(\ell,r\). At successive levels, ordinary supplier
uniqueness rules out any shared ordinary prime. Thus the
ordinary prime supports attached to all these factors are disjoint.

## A charge bound for large prime divisors

Write \(Y=2^{(\ell-1)/2}\) and \(c_\sigma(Y)=1+\sigma/Y+1/(2Y^2)\).
The first factors, before dividing one by 5, are
\(2^\ell c_\sigma(Y)\). Each of their packet gains is at most
\[
  G=\frac{5}{4(1+q^{-e})},
\]
by removing the packet \(\{3,5\}\) and the repeated core from
the total abundance. Every other gain is at least 1.

Let \(\ell\ge19\) be large enough that
\(Y^{-1}+1/(2Y^2)<q^{-e}\). If the divided factor had no
\(q\)-charge, its gain would be \((5/4)/c_\sigma(Y)\):
the adjacent dyadic multiples would lie below 1 or above 2.
This gain exceeds \(G\). A neutral untouched plus factor
would have gain \(2/c_+(Y)>G\) in the same range.

It remains to exclude neutrality of an untouched minus factor,
which occurs only when \(\ell\equiv1,7\bmod8\). For class 7
the seed is 2 modulo 3. A neutral packet cannot contain \(q\),
and all its ordinary primes are 1 modulo 3, so that residue
is impossible. For class 1, use the pure ladder argument in
[the \(3^e\) factor bounds](q3-t1-aurifeuille.md). It requires
only a neutral packet with no ordinary prime 3, so it
applies here. The gain \(2Y^2/L_-(\ell)\) forces every
ordinary prime above (Y-1). Every leaf is Mersenne and has
value at least (2Y-1), because \(A=(\ell-1)/2\) is even.
Since \(L_-(\ell)<(2Y-1)^2\), the seed is prime and has
a single nonbranching chain. Its forced predecessors are
\(1+2^i(Y-1)\) for \(1\le i\le A+1\), and the ladder
contains a composite vertex. Both first packets therefore charge.

For each higher level \(j\ge2\), the quotient with
\(\sigma=-1\) is normalized strictly above 1 relative to
the dyadic leading term. In fact its correction factor is
\(c_{-s_\ell}(Y')/c_-(Y)\), where now \(Y=2^{(n-1)/2}\) and
\(Y'=2^{(n\ell-1)/2}\). Even if the numerator has sign minus,
\(c_-(Y')>c_-(Y)\). The correction tends to 1 from above
as \(\ell\to\infty\), uniformly in (j) in any bounded
multiplicity range. A neutral packet would have gain
\(2c_-(Y)/c_{-s_\ell}(Y')\), bigger than \(G\) for all
sufficiently large \(\ell\). Thus every sufficiently large
prime \(\ell\mid m\) uses at least \(v_\ell(m)+1\) units of
charge across these separate factors.

## Consequence for unbounded sequences

In a hypothetical unbounded sequence with fixed \(q^e\) and
\(v_2(a)=1\), pass to the diagonal limit with all the above
factor labels kept separate. The supports have uniformly
convergent gains by the same tail bound as in
[the packetwise argument](packetwise-limit.md).

For an escaping prime label with fixed multiplicity (h),
the two first factors and the positive quotient at each
higher level have fixed positive charge on a subsequence.
The normalized corrections tend to 1. Each limiting gain
therefore has the form \(2^kq^J\) or \(5\cdot2^kq^J\),
where (k) is an integer and (J>0). Each limit is greater
than 1 because the finite gains are at least 1 and neither
rational can equal 1. Each limit has a power of 2 in the
denominator. Hence every one of these (h+1) packets is
infinite, by [the denominator lemma](PacketDenominator.lean).

Consequently if Mersenne leaves are finite in the limiting
support, the escaping prime label alone forces at least
(2(h+1)) distinct pure infinite tails. Contributions from
different escaping labels add because the supports are disjoint.
For \(q=3\) the same limit conclusion follows from its
stronger finite charge bounds in the factor note.
