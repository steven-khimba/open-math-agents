# Prime-index exclusions for odd binary exponents at repeated prime 5

For an H2 witness with repeated part \(5^e\) and odd \(a\), every
prime divisor \(\ell\mid a\) satisfies \(\ell\equiv1\pmod6\).
For \(v_2(e)=2\), the exact replay strengthens this to
\(\ell\ge613\). It verifies all 52 relevant prime indices below 613
by modular divisibility and primality certificates. Only the
exclusion of index 463 uses \(v_2(e)=2\).
[Source](check_q5_odd_binary_prime_screen.py) · [Output](q5-odd-binary-prime-screen.out)

Indeed \(3\mid2^a+1\) and \(5\nmid2^a+1\). No ordinary prime
\(p\equiv2\pmod3\) can occur anywhere in the witness, because
its shift would supply a second copy of ordinary 3. If \(3\mid a\),
then \(2^3+1=9\) divides the seed. For a prime divisor
\(\ell\equiv5\pmod6\) of \(a\), the inherited quotient
\(P_\ell=(2^\ell+1)/3\) is \(2\bmod3\) and prime to 5, so it
has a prohibited ordinary divisor. The resulting prime-index
congruence already appears in Hargrave's Theorem R.
[Hargrave's theorem](https://doi.org/10.5281/zenodo.24713536)

There is an obstruction for an arbitrary prime index in the
remaining step. If \(\ell\equiv1\pmod6\) and \(P_\ell\) is prime,
then it is ordinary, and
\[
  P_\ell+1=4(2^{\ell-2}+1)/3.
\]
The odd quotient on the right is \(2\bmod3\) and prime to 5.
It therefore forces a prohibited ordinary child. A composite
inherited divisor also suffices whenever it is \(2\bmod3\) and
prime to 5. The same test applies to an ordinary shift reached by a
chain of certified primes.

The remaining cases in the replay end with a repeated ordinary
factor 7 at index 109 and a cross-seed collision at index 463.
In the latter case the binary seed supplies
\(2356759188941953\to1178379594470977\to157\). The core
supplies \(313\to157\) since \(313\mid5^4+1\) and \(e/4\) is
odd. Thus in both cases the ordinary factor cannot be squarefree.
Each large prime is verified by partial Pocklington, with the
listed factor product of \(p-1\) larger than \(\sqrt{p}\).
Small factors are verified by trial division. Cunningham
factorization data were used to discover some seed divisors.
The recorded certificates are sufficient to replay the checks.
[Cunningham tables](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt)

## All nontrivial packets charge for odd \(a\)

For every nontrivial squarefree \(d\mid a\), the packet
\(\Phi_{2d}(2)\) is \(3\bmod8\). In its Möbius product only the
\(2+1\) factor is nontrivial modulo 8, and it equals its own
inverse. Every prime \(p\) dividing the packet has
\(v_2(\operatorname{ord}_p(2))=1\) because it divides \(2^a+1\)
with \(a\) odd. The quadratic character of 2 rules out
\(p\equiv5,7\pmod8\): for 5 the order has 2-adic valuation 2,
and for 7 the order is odd. Every prime divisor is consequently
\(1\) or \(3\bmod8\). The packet is squarefree in a witness,
so an odd number of its ordinary terminal roots are
\(3\bmod8\).

At such a terminal, \(v_2(p+1)=2\). The terminal and all its
ordinary children are \(1\bmod3\), since 3 is isolated and no
negative-residue ordinary prime is allowed. Comparing the shift
modulo 3 shows that \(v_5(p+1)\) is odd. At terminals
\(1\bmod8\), the dyadic shift valuation is 1 and the 5-charge
is even. Thus every nontrivial squarefree packet has an odd
number of terminals with odd 5-charge and in particular charges.

For nonsquarefree \(d\), the cyclotomic base exponent
\(A=d/\operatorname{rad}(d)\) is odd and at least 3. The known
odd-support bound excludes a neutral packet at such \(A\).
An even-support neutral packet would have gain at least
\(2/(1+2^{-A})\ge16/9\); the disjoint ordinary 3 would
raise the full gain above 2. Thus every packet except
\(F_1=3\) charges and \(\tau(a)\le w+1\), where \(w\) is
the binary 5-charge.
[Odd-exponent neutral packet bounds](seed-packet-bounds.txt)
