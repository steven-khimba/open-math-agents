# Direct charge from prime powers in odd binary exponents

Fix a repeated odd prime power \(q^e\) and a finite balance at an odd
binary exponent \(a\ge5\). An ordinary binary root is an ordinary prime
supplied by \(2^a+1\). Let \(\Omega_2(a)\) count prime factors of \(a\)
congruent to 2 modulo 3, with multiplicity. Then:

- If \(q=3\), at least \(\Omega_2(a)\) distinct binary roots directly
  supply 3 through their shifts. In particular
  \(\Omega_2(a)+1+v_3(a)+j_C\le e\), where \(j_C\) is the charge from
  the fixed core forest.
- If \(q\ne3\), then \(3\nmid a\) and \(\Omega_2(a)\le1\). Equality
  requires the sole prime factor \(\ell\equiv2\pmod3\) to satisfy
  \(\operatorname{ord}_q(2)=2\ell\) and \(v_q(2^\ell+1)\) odd.
  In particular \(q\equiv2\pmod3\).

For every prime power \(\ell^j\mid a\) with \(\ell\equiv2\pmod3\),
put \(x=2^{\ell^{j-1}}\). The divisor
\[
D_{\ell,j}=\frac{x^\ell+1}{x+1}
\]
of the binary seed is \(\ell\equiv-1\pmod3\), by evaluating the
alternating quotient at \(x\equiv-1\pmod3\). The listed divisors are
pairwise coprime. For different prime bases the numerator seeds have
gcd 3, which divides none of the quotients. For exponents on the same
base, an odd common prime would divide both the smaller seed and the
later quotient, and lifting the exponent forces that prime to be
\(\ell\). But \(\ell\nmid 2^{\ell^j}+1\): its multiplicative order
would have to divide both \(2\ell^j\) and \(\ell-1\), hence be 2, which
would imply \(\ell=3\).

When \(q=3\), each quotient therefore contains a distinct ordinary root
\(p\equiv2\pmod3\), whose shift supplies at least one 3. No such \(p\)
divides the denominator \(2^{\ell^{j-1}}+1\), since otherwise the seed
would have repeated ordinary demand. Consequently
\(\operatorname{ord}_p(2)=2\ell^j\) and \(p\ge2\ell^j+1\). The binary
seed itself supplies \(1+v_3(a)\) copies of 3, which proves the budget
bound.

When \(q\ne3\), odd \(a\) already demands ordinary 3 from the binary
seed. Hence \(3\nmid a\) and no ordinary vertex can be 2 modulo 3,
since that would give 3 a second supplier. Every selected quotient
must then have residue \(-1\) from the power of \(q\) alone. This is
possible only for \(q\equiv2\pmod3\), with odd valuation in each
quotient. Pairwise coprimality permits at most one such quotient, so
its index is \(\ell^1\). The identity \(\operatorname{ord}_q(2)=2\ell\)
follows because \(q\) divides \(2^\ell+1\) and cannot divide 3.

## Escaping roots at fixed greatest common divisor

For \(q=3\), consider an infinite odd-exponent witness family with
pairwise gcd equal to a fixed \(d\). Write \(a_i=d m_i\), so the
\(m_i\) are pairwise coprime. Remove the at most one \(m_i\) divisible
by 3, so that the binary seed charge is constant at \(1+v_3(d)\).
If each \(m_i\) has at least \(r\) prime factors congruent to 2 modulo
3 counted with multiplicity, at least \(r\) directly charged roots
escape from every numerical cutoff. Indeed the smallest private
prime tends to infinity, and the roots from its prime powers and
the other private prime powers have the exact orders proved above.
If \(T\) is a stabilized ordinary limit, every finite subset of it
therefore has charge at most \(e-1-v_3(d)-r\), as does \(T\) itself.
Moreover a legal forest with ordinary shift charge at most \(e\) can
contain complete supports of at most \(\lfloor e/r\rfloor\) such
witnesses when \(r>0\). The selected private roots of distinct
witnesses cannot coincide, since their orders have pairwise disjoint
nonempty private prime support.

## Removing a prime quotient of the binary seed

Suppose \(a\ge7\) is odd and \(p=(2^a+1)/3\) is prime and ordinary
in a witness. Then removing \(p\) gives a balance at \(a-2\) with the
same repeated core. Indeed \(p\) is one of the binary roots, and
the exact identity is
\[
 (2^a+1)\frac{p+1}{p}=3(p+1)=4(2^{a-2}+1).
\]
The new exponent is at least five. The smaller support meets the
size requirement for H2 whenever at least four ordinary vertices
remain. The identity itself holds for any finite balance.
[Lean check of the cancellation](OddSeedPeeling.lean)

When \(q\ne3\), the original seed already supplies ordinary 3. Thus
\(3\nmid a\), and \(p\equiv1\pmod3\) is required because a root in
residue 2 would supply ordinary 3 again. Evaluating the alternating
quotient modulo 3 gives \(p\equiv a\pmod3\). Hence \(a\equiv1\pmod3\)
and the smaller exponent is 2 modulo 3. The direct-charge result
therefore forces \(q\equiv2\pmod3\), with
\(\operatorname{ord}_q(2)=2\ell\) for a prime \(\ell\equiv2\pmod3\)
dividing \(a-2\). In particular no such prime quotient can occur
when \(q\equiv1\pmod3\). If the order has the required form, then
\(q\mid 2^\ell+1\) and the quadratic character of \(-2\) gives
\(q\equiv1,3\pmod8\), hence \(q\equiv11,17\pmod{24}\).

For core \(3^{11}\), the [large odd-exponent certificates](desk-limit-e11.txt)
force every admissible large odd exponent to be prime and all its
ordinary binary roots to have zero direct charge. By the first part
of this note, such an exponent must be 1 modulo 3. A prime quotient
would give the exponent \(a-2\), which is 2 modulo 3. Thus if both
exponents exceed the certified charge threshold, the binary seed
has at least two ordinary roots. The fixed core closure already
contains six ordinary vertices, so deleting the root preserves the
H2 minimum support size in this application.
