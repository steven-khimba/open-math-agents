# Seed factors when one witness support contains another

Fix a repeated core \(q^e\). Suppose witnesses at exponents \(a<b\)
have ordinary supports \(S_a\subset S_b\). This compares inclusions of
the ordinary supports even when the binary seeds do not divide one
another.

Write \(X=2^a\), and let \(H=\gcd(2^a+1,2^b+1)\). Every prime divisor
of \((2^b+1)/H\) is strictly greater than \(X\). Indeed, cancellation
in the two balances gives
\[
 \prod_{p\in S_b\setminus S_a}(1+1/p)
   =\frac{1+2^{-a}}{1+2^{-b}}<1+X^{-1},
\]
so every new label is larger than \(X\). The ordinary shifts in \(S_b\)
supply at least as many copies of \(q\) as those in \(S_a\), so the
binary seed valuation of \(q\) cannot increase. Thus a prime in the
seed quotient is ordinary. If it belonged to
\(S_a\), it could not be a binary seed root there, and an existing
ordinary or fixed-core supplier would persist at \(b\). This would
duplicate the new binary seed supply. Hence it is a new label.

## Equal binary heights

If \(v_2(a)=v_2(b)=t\), put \(d=\gcd(a,b)\) and \(H=2^d+1\). For
any \(u\mid b\) with \(b/u\) odd and \(u\nmid d\), the integer
\[
 D_u=\frac{2^u+1}{2^{\gcd(u,d)}+1}>1
\]
divides \((2^b+1)/H\). Indeed its denominator is precisely the gcd of
\(2^u+1\) and \(H\), since \(v_2(u)=v_2(d)=t\). All its prime
factors are therefore greater than \(X\), whereas
\(D_u<2^{u-\gcd(u,d)}\). Thus every such \(u\) satisfies
\[
 u-\gcd(u,d)>a.
\]
In particular, writing \(a=2^t m_a\) and \(b=2^t m_b\), if an odd
prime \(\ell\) occurs to a higher valuation in \(m_b\) than in \(m_a\),
take \(u=2^t\ell^{v_\ell(m_a)+1}\). The inequality gives
\(\ell^{v_\ell(m_a)}(\ell-1)>m_a\). For a prime \(\ell\) absent from
\(m_a\), this requires \(\ell>m_a+1\).

There is a complementary bound in terms of the number of new prime
factors with multiplicity in the exponent quotient. Take a divisor
chain from \(d\) to \(b\), adjoining one prime factor of \(b/d\) at
each step. The corresponding seed quotients are integers greater
than one whose product is \((2^b+1)/(2^d+1)\). Each is greater than
\(X\), so \(2^b+1>(2^d+1)X^{\Omega(b/d)}\). In particular
\(b\ge a\,\Omega(b/d)+d+1\).

## Different binary heights

If \(v_2(a)\ne v_2(b)\), the seeds are coprime. Set \(u=2^{v_2(b)}\),
so \(2^u+1\) divides the new seed, and its prime factors are all
larger than \(X\). Hence \(u\ge a\), and equality would give the same
binary height. Thus \(2^{v_2(b)}>a\).

## Consequence for embedded supports

In a stabilized forest \(T\) with the full limiting ordinary gain
\(R=2/(1+q^{-e})\), suppose a complete finite support \(S_a\) occurs.
Then the omitted gain is \(1+2^{-a}\). If at least two vertices
are omitted, each omitted label is greater than \(2^a\).
An infinite subsequence of complete embedded supports is therefore
nested by exponent after discarding finitely many small exponents.
Indeed every vertex of \(S_a\) is at most the larger of the largest
fixed core seed factor and \(2^a+1\), which is at most \(2^b\) for
sufficiently large \(a<b\). The omitted set at any embedded witness
is infinite if \(T\) is infinite. On a fixed-height family with pairwise
gcd \(d\), every private prime of a later
embedded exponent must consequently exceed the entire odd part of
the previous embedded exponent plus one. Among embedded exponents
whose private part has at least two prime factors counted with
multiplicity, successive odd parts grow at least quadratically.
Thus only \(O(\log\log Y)\) such embedded exponents can lie below \(Y\).
[Fixed shared seed in an infinite family](incomparable-private-seed-forests.md)

## Nearby exponents

If \(b<3a\), every proper divisor \(u\) of \(b\) with odd quotient
satisfies \(u\le b/3<a\). All the primes of \(2^u+1\) must already
divide the old seed. Ordinary primes have multiplicity one, and the
valuation of \(q\) cannot have increased. Hence \(2^u+1\) divides
\(2^a+1\), which implies that \(a/u\) is an odd integer. If \(b\)
had two different odd prime factors \(\ell_1,\ell_2\), then both
\(b/\ell_1\) and \(b/\ell_2\) would divide \(a\), and their least common
multiple is \(b\). Thus \(b\) is either a power of two or
\(2^t\ell^j\) for a single odd prime \(\ell\). In the latter case
\(a\) is an odd multiple of \(b/\ell\). Every genuinely new binary
root has order exactly \(2b\), since any smaller half-order divides
one of the proper seed blocks just considered.

If \(b<2a\), there is exactly one new binary root. The product of
two such roots would exceed \(2^{2a}\), while the entire binary seed
is at most \(2^{2a-1}+1\). Every new vertex has a path to this root
using only new vertices, since an old vertex cannot supply an odd
child absent from the old forest. A merge of two new children would
give a vertex greater than \(2^{2a}\), exceeding the new root.
Consequently the new vertices form a single path. When the seed
valuation of \(q\) is unchanged, the path is charge-free. Its
bottom vertex must attach to the old forest, since a neutral leaf
above \(2^a\) spends at least \(a+1\) binary bits and the entire
path spends only \(b-a<a\).

If \(b=a+1\), the added ordinary shifts spend exactly one binary bit,
by cancelling the binary valuations of the two balances. There is
therefore exactly one new vertex \(p\). Its gain identity reads
\(1+1/p=(1+2^{-a})/(1+2^{-b})\), giving \(p=2^b+1\). This incidentally
forces \(b\) itself to be a power of two. More generally, if exactly
one vertex is added and \(k=b-a\), the same identity gives
\(p=(2^b+1)/(2^k-1)\). For \(k\ge3\) no power of two is \(-1\)
modulo \(2^k-1\), as the possible residues are \(1,2,\ldots,2^{k-1}\)
with only powers of two in the list. Thus one added vertex requires
\(k=1\) or \(k=2\).
