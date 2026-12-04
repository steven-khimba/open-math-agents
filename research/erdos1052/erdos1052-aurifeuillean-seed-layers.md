# Two primitive seed factors at binary exponent twice an odd index

Let \(a=2m\), \(m\) odd. The binary successor splits as
\[
2^a+1=(2^m+1-2^{(m+1)/2})(2^m+1+2^{(m+1)/2}).
\]
The two factors are coprime. Each contains a prime of
base-two order \(4m\) for every \(m\ge7\), and each
carries at least \(\varphi(m)-6-\log_2 P(m)\) bits
of full-order seed mass, with \(P(m)\) the largest
prime factor of \(m\). Full order here means order
exactly \(4m\). The prime-power pair in the
[upstream Lean reduction](https://github.com/lefttosolve2/open-math-agents/pull/88071)
is a special case. For historical context, see
[Schinzel on primitive prime factors](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/on-primitive-prime-factors-of-anbn/FF4F8CB4D5BEDD2854151670559F36C6).

## Exact primitive mass in each half

Put \(z=1+i\). The two factors are the norms of \(z^m-1\)
and \(z^m+1\), in an order depending on \(m\bmod8\).
For \(n=m,2m\), a Gaussian prime \(\pi\) dividing
\(\Phi_n(z)\) lies over an odd rational prime \(q\)
dividing \(4^m+1\). Such \(q\) is split because its
base-two order is divisible by 4. For \(d=\operatorname{ord}_\pi(z)\),
Gaussian LTE at the split prime and Möbius inversion
show that an imprimitive contribution to \(\Phi_n(z)\)
can occur only if \(n/d=q^j\), \(j\ge1\), and then has
valuation one. Indeed \(v_\pi(z^c-1)\) vanishes unless
\(d\mid c\), and then equals \(v_\pi(z^d-1)+v_q(c/d)\).
Because \(d\mid q-1\), such \(q\) must be \(P(m)\).
The two conjugate ideals over \(q\) cannot both divide
\(z^n-1\), as this would imply \(i^n=1\) modulo \(\pi\),
whereas \(4\nmid n\). Thus the imprimitive rational
norm factor has size at most \(P(m)\), and is one if
\(P(m)\equiv3\bmod4\).

For a primitive ideal at \(n=m\) or \(n=2m\), \(z^2\)
has odd order \(m\) modulo \(\pi\). Since \(2=z^2/i\),
the rational prime \(q=N\pi\) has order \(4m\) for 2.
Conversely a full-order prime in a half gives order
\(m\) or \(2m\) for \(z\) in its corresponding ideal,
as the order of \(z^2\) must be \(m\).
Its valuation in the full half equals its valuation
in the cyclotomic norm, since no lower layer can
contribute there. Thus the product of full-order
primes, with multiplicity, in either half is
\(N\Phi_n(z)\) divided by its possible single
imprimitive factor.

For the norm estimate use \(\Phi_{2m}(z)=\pm\Phi_m(-z)\)
and the Möbius product for \(\Phi_m(\pm z)\).
The contribution at divisor 1 to the absolute log
of the modulus correction is below \(1/2\).
With \(r=2^{-1/2}\), the other odd divisors contribute
at most \(r^3/((1-r^2)(1-r^3))<3/2\).
Thus the norm exceeds \(2^{\varphi(m)}e^{-4}\), which
is above \(2^{\varphi(m)-6}\).
For odd \(m\), \(\varphi(m)\ge\sqrt m\) follows
prime power by prime power. For \(m\ge256\) this
norm bound exceeds \(m\), hence beats the whole
imprimitive contribution. The
[exact norm replay](erdos1052-aurifeuillean-seed-layers.py)
checks both halves for the 125 odd indices from 7 to
255 by dividing the norms at proper divisors. The
indices 1, 3 and 5 fail to have the pair, as their
smaller cyclotomic norms are 1, 1 and 5 respectively.
At 5 the factor 5 is imprimitive.

## Consequences for seed transfer

The different divisor layers have disjoint primitive
prime supports, since a prime has just one order.
The exceptional layers 1, 3 and 5 still provide one
prime each, respectively 5, 13 and 41. This gives
\(\omega(2^{2m}+1)\ge2\tau(m)-1-\mathbf1_{3\mid m}-\mathbf1_{5\mid m}\).
The prime supports of the two full signed factors
are disjoint. Each cuts off a binary input product
of size \(2^{m+O(1)}\), with dyadic cost one per row.
Thus each separately has net outward log mass
\(m-r_\pm+O(1)=m-o(m)\), where \(r_\pm\) counts its
prime bases and the cut permits payments in either
direction between the two supports.

For an odd divisor \(g\ge7\) of \(m\), let \(H\) be
the rows with bases 1 modulo \(4g\). Each \(d\mid m\)
with \(g\mid d\) supplies two distinct seed bases of
order \(4d\), hence at least \(2\tau(m/g)\) distinct
seed bases in \(H\) altogether. Let \(D\) be the odd
product sent from \(H\) to its complement and \(I\)
the return product. Each high row's odd successor
is 1 modulo \(2g\). Its high recipients have the
same property, so each nontrivial source contribution
to \(D\) is at least \(2g+1\). If \(B\) high rows send
to the complement then \(B\le\log D/\log(2g+1)\).
Every other high row pays at least one internal
unit. Counting incoming units gives the necessary bound
\[
\sum_{p\in H}(e_p-1)+\frac{\log D}{\log(2g+1)}
\ \ge\ 2\tau(m/g)+\Omega(I).
\]
In particular with no repeated high rows,
\(D\ge(2g+1)^{2\tau(m/g)+\Omega(I)}\). This allows
arbitrary branching and does not require the binary
seed to be confined to \(H\).

## Many full-order primes or a large one in each half

Write \(d_0=m/\operatorname{rad}(m)\). Every divisor
with nonzero coefficient in the Möbius product is
at least \(d_0\). Summing the corrections from that
point gives
\[
0<\left|\frac{N\Phi_n(z)}{2^{\varphi(m)}}-1\right|
\ll 2^{-d_0/2}.
\]
The strict inequality follows from the numerator
being odd for \(m>1\).
Apply [Matveev's real multiplicative estimate](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)
to this nonzero form using 2, the distinct full-order
primes of that half, and its possible imprimitive prime.
All coefficients are \(O(m)\). If the \(s\) full-order
primes are all at most \(m^C\), for fixed \(C\), the
estimate gives
\[
d_0\ll \exp(O(s+1))(1+\log m)^2(C\log m)^s.
\]
At \(m=\ell^j\), \(j\ge2\), we have \(d_0\ge\sqrt m\).
Taking logarithms therefore gives
\(s\ge(1/2-o(1))\log m/\log\log m\) in each half,
unless that half has a full-order prime larger than
\(m^C\). For fixed \(\ell\) and growing \(j\) the
coefficient \(1/2\) improves to 1.
