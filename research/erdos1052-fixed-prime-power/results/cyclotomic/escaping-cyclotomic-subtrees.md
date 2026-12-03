# Large roots in fixed-height cyclotomic packets

Fix an odd core \(q^e\), a nonnegative integer \(t\ne1\),
an odd positive integer \(b\), and \(j\ge1\). Suppose
\(a=2^t m\) in a sequence of putative witnesses with an odd
prime \(\ell\to\infty\), \(\ell\nmid b\), and \(b\ell^j\mid m\).
Let \(p\) be an ordinary root of the packet with seed
\(\Phi_{2b\ell^j}(2^{2^t})\). If its ordinary descendant
subtree has bounded size, then

\[
 \log p=o(\ell^j).
\]

There is no positive-charge hypothesis on this packet. The
case of escaping \(t\) with fixed packet label instead uses
the [Fermat irreducibility argument](fermat-subtree-irreducibility.md).

## Irreducibility on a torus

Put \(x=2^{2^t}\), \(X=x^{\ell^j}\), and \(H(Z)=\Phi_{2b}(Z)\).
The packet seed is \(H(X)/H(x^{\ell^{j-1}})\). Use \(X\)
and the multipliers of the fixed tree as the S-unit
coordinates in the [bounded-shape gcd argument](r1-primitive-subtree-irreducibility.md).
Their heights are \(O(\ell^j)\) for each fixed shape.

On an exceptional torus through an actual point \(\ell_0\),
take integral monomial coordinates with seed coordinate
\(X=2^{E_0}T^u,\ E_0=2^t\ell_0^j,\ u\ge1\).
Evaluation forces \(u\mid2^t(\ell^j-\ell_0^j)\). Thus no odd
prime dividing \(u\) can divide \(\ell_0\): it would also
divide every \(\ell\) on this escaping subsequence.

For a root \(z\) of \(H(2^{E_0}T^u)\), put
\(\zeta=2^{E_0}z^u\), a primitive \(2b\)-th root of unity.
The field \(K=\mathbb Q(\zeta)=\mathbb Q(\zeta_b)\) is
unramified at 2, since \(b\) is odd. Over \(K\), apply
the [Vahlen–Capelli binomial criterion](https://arxiv.org/pdf/0904.3057#page=27)
to \(z^u=2^{-E_0}\zeta\).

- For an odd prime dividing \(u\), the valuation \(-E_0\)
  at a prime above 2 forbids that power in \(K\).
- If \(2\mid u\) and \(t=0\), the valuation is odd. If
  \(2\mid u\) and \(t\ge2\), the factor \(2^{-E_0}\) is a
  rational square, but \(\zeta\) has no square root in \(K\).
  Every square root of \(\zeta\) is primitive of order \(4b\)
  and has degree \(2\varphi(b)\).
- If \(4\mid u\), the valuation \(-E_0\) is either odd
  or divisible by 4, while \(-4\) times a fourth power
  has valuation \(2\) modulo 4.

This makes the binomial irreducible over \(K\), also for
\(u=1\) by its degree. Since \(K\subseteq\mathbb Q(z)\),
the degree over \(\mathbb Q\) is \(u\varphi(b)\), the full
degree of \(H(2^{E_0}T^u)\). Irreducibility persists in the
Laurent ring with further independent coordinates. The
valuation argument is exactly where \(t\ne1\) enters.

## When the whole polynomial divides the root expression

A common factor on the torus forces the entire substituted
\(H\) to divide the polynomial representing \(p\). After
clearing fixed coefficient denominators, the value \(H(X)\)
therefore divides \(Dp\) outside \(\{2,q\}\), for a fixed
integer \(D>0\).

For every fixed odd prime \(s\) and \(\ell>s\), each
\(v_s(x^{d\ell^i}+1)\) agrees with \(v_s(x^d+1)\), for all
\(d\mid b\) and \(i\ge0\). The order modulo \(s\) tests
divisibility identically because \(\ell\) is coprime to that
order. If the valuation is positive, lifting the exponent
leaves it unchanged because \(s\ne\ell\). By the cyclotomic
Möbius product, every fixed \(s\)-valuation in
\(H(x^{\ell^i})\) equals that in \(H(x)\). Hence no fixed
prime divides the packet quotient once \(\ell\) is large.

If \(j>1\), the denominator \(H(x^{\ell^{j-1}})\) tends to
infinity. Its valuations on the fixed set of primes
dividing \(2qD\) remain bounded, so it has a factor outside
that set. The packet quotient already contains \(p\).
The numerator \(H(X)\) then has at least two prime factors
counted with multiplicity outside the fixed set, contradicting
its divisibility into \(Dp\).

If \(j=1\), the denominator \(C=H(x)>1\) is a fixed odd
integer. The quotient has no fixed prime factor, so the
localized divisibility forces \(p=H(X)/C\). The whole packet
would then be the bounded subtree. Its gain is \(2^Bq^J/p\)
where \(B\) is the dyadic shift sum and \(J\le e\) is its
charge. Pass to fixed \(J\) and \(B-\varphi(b)2^t\ell=B_0\),
possible by the gain bound and the asymptotic size of \(p\).
The limiting gain \(C\,2^{B_0}q^J\) equals the gain of the
fixed ordinary vertices, since each of the finitely many
other vertices tends to infinity on a subsequence. A nonempty
fixed set would contribute its largest ordinary prime to the
reduced denominator. The displayed limit has dyadic
denominator, so the fixed set is empty. This would give
\(C\,2^{B_0}q^J=1\), impossible since \(C\) is odd and bigger
than 1.

Thus the polynomials remain coprime on every connected
translate containing an escaping subsequence. Clear Laurent
monomial units and apply [Levin's outside-\(S\) gcd estimate](https://arxiv.org/pdf/1903.03876#page=6)
recursively there, with the same height and dimension
argument as for the [Aurifeuillean packets](r1-primitive-subtree-irreducibility.md).
This contradicts \(\log p\ge\varepsilon_0\ell^j\) on any
subsequence for fixed \(\varepsilon_0>0\).

## Height \(t=1\) and the two signed factors

The same bounded-subtree conclusion at \(t=1\) holds for each
of two inherited factors of the packet. When \(j=1\) and the
fixed first denominator equals 1, the neutral case requires
the second-order calculation below.

Work in \(K=\mathbb Q(\tau)\), where \(\tau\) is a primitive
\(b\)-th root of unity. Define the integer polynomials

\[
 L_\sigma(Y)=\operatorname{Norm}_{K/\mathbb Q}
                  (2Y^2+2\sigma\tau Y+\tau^2).
\]

Their product is \(\Phi_{2b}(4Y^4)\). Indeed the two
quadratics multiply to \(4Y^4+\tau^4\), and \(-\tau^4\)
ranges over the primitive \(2b\)-th roots under conjugation.
For odd \(n\), put \(Y_n=2^{(n-1)/2}\).
The following divisibility is integral when \(\ell\nmid b\):

\[
 L_\sigma(Y_n)\mid L_{\sigma s_\ell}(Y_{n\ell}),
 \qquad s_\ell=(2/\ell).
\]

To see this before taking the norm, set \(Z=Y_n/\tau\) and
\(W=2Z^2\). Modulo \(2Z^2+2\sigma Z+1\), one has
\(W^2=-1\) and \(2\sigma Z=-(W+1)\).
With \(k=(\ell-1)/2\),
\(Y_{n\ell}/\tau^\ell=ZW^k\).
The identity \(W^\ell+1=s_\ell(W+1)W^k\) now shows
the desired divisibility in the ring of integers.
The map \(\tau\mapsto\tau^\ell\) permutes conjugates, so
taking the norm proves the asserted integer divisibility.
Thus each signed quotient divides the usual cyclotomic packet
seed; their product is that seed.

The appropriate seed coordinate for the gcd argument is now
\(Y=Y_{\ell^j}\). On an escaping torus write it as
\(2^{A_0}T^u\) through one of its actual points. The resulting
integer exponent congruence is
\(u\mid(\ell^j-\ell_0^j)/2\), so
\(\gcd(2A_0+1,u)=1\). To see that
\(L_\sigma(2^{A_0}T^u)\) is irreducible, take the reciprocal
of one of its roots, denoted \(V\). Then

\[
 V^u=2^{A_0}\tau^{-1}(-\sigma\pm i)
\]

for a primitive \(b\)-th root \(\tau\).
The fourth power of the right side is a nonzero rational
multiple of \(\tau^{-4}\), which recovers \(\tau\) since
\(\gcd(4,b)=1\). It then recovers \(i\), so
\(\mathbb Q(V^u)=\mathbb Q(\tau,i)\). In this cyclotomic
field the prime above 2 has ramification index 2, and the
normalized valuation of \(V^u\) is \(2A_0+1\). As this is
coprime to \(u\), the extension obtained by adjoining \(V\)
has degree at least \(u\) by ramification and at most \(u\)
by the binomial equation. The total degree over \(\mathbb Q\)
is therefore \(2u\varphi(b)\), the full polynomial degree.

Apply the gcd recursion with this signed polynomial. A common
factor forces its entire evaluated value into \(Dp\) outside
\(\{2,q\}\). The fixed-prime valuation argument for the
whole unsigned packet also applies to the signed quotient,
since the latter is an integer divisor of the former.
If \(j>1\), the signed denominator tends to infinity and its
valuations at fixed primes are bounded by those of
\(\Phi_{2b}(4^{\ell^{j-1}})\). Therefore it has an escaping
factor, which gives the same contradiction as before.
If \(j=1\), write \(C\) for the corresponding \(L_\sigma(1)\).
It is a fixed positive odd integer. The common factor
forces the signed quotient itself to be prime and equal
to \(p\). Its asymptotic size is
\(2^{\varphi(b)\ell}/C\), so the bounded-subtree gain argument
gives \(C\,2^{B_0}q^J=1\). It remains to exclude
\(C=1,\ B_0=0,\ J=0\).

The condition \(C=1\) occurs only for \(b=1,\sigma=-1\)
or \(b=3,\sigma=1\) at the first denominator. In fact
\(L_\sigma(1)=|\Phi_b(-\sigma+i)|^2\). For \(r=5/7\) and
\(|z|=\sqrt2\), the cyclotomic product gives

\[
 |\Phi_b(z)|\ \ge\
 2^{\varphi(b)/2}\prod_{\substack{d\ge1\\d\ {\rm odd}}}
                       \frac{1-r^d}{1+r^d}.
\]

For \(d=1,3,5\) use the displayed factors. For the remaining
terms use \(\prod(1-a_d)\ge1-\sum a_d\) with
\(a_d=2r^d/(1+r^d)\le2r^d\), giving the explicit lower bound

\[
 \prod_{d=1,3,5}\frac{1-r^d}{1+r^d}
       \left(1-\frac{2r^7}{1-r^2}\right)>\frac1{32}.
\]

Thus \(\varphi(b)\ge10\) makes \(L_\sigma(1)>1\).
The only odd \(b\) with smaller totient are
\(1,3,5,7,9,15\). The exact pairs
\((L_+(1),L_-(1))\) are
\((5,1),(1,13),(5,41),(29,113),(109,37),(1321,61)\),
respectively, by evaluating the cyclotomic polynomials at
\(\pm1+i\).

For these two labels \(b=1,3\), one of the final signs has
normalized seed greater than 1. It is incompatible with
exact gain \(2^{\varphi(b)\ell}/p\ge1\). For the other sign
the polynomials are, respectively,

\[
 2Y^2-2Y+1,\qquad 4Y^4-4Y^3+2Y^2-2Y+1 .
\]

In both cases the normalized polynomial is
\(1-1/Y+1/(2Y^2)+O(Y^{-3})\). Thus the proposed gain has
\(\log\rho=1/Y+O(Y^{-3})\), with no quadratic term.

Since \(1+1/v\le \rho\) at every ordinary vertex \(v\),
all vertices are \(\gg Y\). With finitely many vertex
positions, pass to a subsequence so that the ratio \(v/Y\)
at each position either stays bounded or tends to infinity.
A vertex with bounded ratio has at most one ordinary child,
since a product of two children is \(\gg Y^2\). Its child,
if any, also has bounded ratio. Hence the subtree at any
bounded-ratio position is a unary chain terminating at an
ordinary Mersenne prime. The leaf has the form \(2^kY-1\)
with fixed integer \(k\) on a further subsequence, since
both its size and its lower bound are proportional to \(Y\).
Every unary step between bounded-ratio positions has a
bounded multiplier that is a power of 2. Fix these
multipliers on a subsequence too. In particular every
bounded-ratio vertex has exact form \(v=2^{k_v}Y-C_v\)
with \(k_v\in\mathbb Z\) and \(C_v\ge1\) fixed.

Its logarithmic gain is

\[
 \log(1+1/v)
 =\frac{2^{-k_v}}Y
  +\frac{(C_v-1/2)2^{-2k_v}}{Y^2}
  +O(Y^{-3}).
\]

The other finitely many vertices contribute \(o(1/Y)\).
Comparing first-order terms, the \(2^{-k_v}\) over the
bounded-ratio vertices sum to 1, so at least one of these
vertices exists. All their quadratic terms are strictly
positive. For large \(Y\), their logarithmic gain alone
exceeds the full packet's logarithmic gain, a contradiction.
This excludes the last neutral case and
completes the fixed-height conclusion for the two signed
packets.

## Several simultaneously escaping prime factors

The same arguments apply with \(\ell^j\) replaced by odd
integers \(N\to\infty\) whose least prime divisor tends to
infinity. Keep \(b\) fixed, so eventually \(\gcd(b,N)=1\).
For fixed \(t\), a root of the packet with label \(bN\)
and a bounded ordinary subtree satisfies \(\log p=o(N)\).
There is a corresponding result
\(\log p=o(2^tN)\) when \(t\to\infty\).

In the fixed-height proofs, every odd prime dividing both
the torus period \(u\) and its base exponent \(N_0\) would
divide each \(N\) in the escaping subsequence, which is
impossible. At height 1 this gives
\(\gcd(2A_0+1,u)=1\) in the signed coordinate. Thus the
irreducibility arguments apply unchanged with \(N\).
If \(N\) is prime, the fixed denominators have already
been treated. Otherwise take a prime \(\ell\mid N\) with
\(N/\ell>1\). The lower term
\(\Phi_{2b}(x^{N/\ell})\) divides \(\Phi_{2b}(x^N)\), and
the two corresponding signed factors divide with the
prescribed sign permutation at height 1. Its value tends
to infinity, and all its valuations at fixed odd primes
remain bounded by the same lifting argument. The primitive
packet with label \(bN\) is a factor of the quotient after
the lower term is removed. In the signed setting, each
ordinary prime of that primitive packet divides one of the
two signed quotients, since their product is the unsigned
quotient. A common factor would therefore again require
both the root \(p\) and an escaping factor of the lower
term to divide \(Dp\) outside \(\{2,q\}\), counting
multiplicity. This is impossible.

For escaping height, use \(X=2^{2^tN}\) and
\(E_0=2^{t_0}N_0\) in the
[Fermat torus substitution](fermat-subtree-irreducibility.md).
The congruence \(u\mid2^tN-E_0\) still gives
\(v_2(u)\le t_0\) and
\(\gcd(u/2^{v_2(u)},E_0)=1\). The same ramification
proof makes the substituted \(\Phi_{2b}\) irreducible.
All fixed odd primes eventually fail to divide either the
upper or lower value because \(t\to\infty\). Even when
\(N\) is prime, the lower value \(\Phi_{2b}(2^{2^t})\)
tends to infinity and supplies the extra escaping factor.
This excludes a common factor, and the gcd recursion then
gives the claimed bound.
