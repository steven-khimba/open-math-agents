# Separating the primitive factors of the ternary repunit

Write \(B=3^a b\) for the original root, \(Y\) for the shifted
root and \(N=L+2a\) for the total width. The two factors
\(d=Y-B\) and \(e=Y+B\) satisfy
\[
 de=R_N:=\frac{3^N-1}{2},\qquad 4d<e<6d .
\]
The inequality follows by comparing
\(B^2/R_N=(e/d-1)^2/(4e/d)\) with
\(2/3<B^2/R_N\le1\), using the ternary width and the
absence of the digit 2.

## Computing residue restrictions from shorter repunits

Fix a divisor \(M>1\) of \(N\). Let \(I_M\) be the product of
the full prime-power factors of \(R_N\) at primes \(p\) for
which \(M\) does not divide the order of 3 modulo \(p\).
In particular 2 belongs to this part if \(N\) is even.
For each prime \(q\mid M\), put
\[
 \kappa_q=v_q(N)-v_q(M)+1,\qquad N_q=N/q^{\kappa_q},
 \qquad A_M=\operatorname{lcm}_{q\mid M}R_{N_q}.
\]
The integer \(I_M\) is \(A_M\) with its power of 2 replaced
by the full power of 2 in \(R_N\), and with at most one
additional odd prime-power correction. If that correction is
present, its prime \(p\) is the largest prime of \(M\), lies
away from 3, and satisfies
\[
 M/p^{v_p(M)}\mid\operatorname{ord}_p(3)\mid N.
\]
Then the extra factor is \(p^{\kappa_p}\).
The power of 2 in \(R_N\) is zero for odd \(N\) and
\(1+v_2(N)\) for even \(N\).

To prove the odd-prime assertion, set \(o=\operatorname{ord}_p(3)\)
for an odd \(p\mid R_N\). Since \(o\mid N\), the condition
\(M\nmid o\) is equivalent to \(o\mid N_q\) for at least one
\(q\mid M\). For such a \(q\), the lifting-the-exponent identity
gives
\[
 v_p(R_N)-v_p(R_{N_q})=v_p(N/N_q).
\]
Thus the full exponent is recovered by the least common
multiple whenever one qualifying \(q\) is different from \(p\).
The only loss is when \(p\) is the sole qualifying prime.
Since \(p\nmid o\), that is exactly the condition displayed
above with \(p\mid M\). Every other prime of \(M\) then
divides \(o\mid p-1\), so there can be at most one correction.

Every prime in \(R_N/I_M\) is 1 modulo \(M\), by Fermat's
theorem. Consequently a factor pair \(d,e\) of \(R_N\)
reduces modulo \(M\) to a factor pair \(d_0,e_0\) of \(I_M\).
In particular
\[
 2B\equiv e_0-d_0\pmod M,\qquad
 2Y\equiv e_0+d_0\pmod M .
\]
This computes all residues contributed by the prime
allocation from shorter repunits, without factoring
the remaining primitive part. For odd \(M\) one may
divide both congruences by two.

## A sharper primitive residue sieve from quadratic reciprocity

Let \(p\) be odd with \(\operatorname{ord}_p(3)=N\ge3\), and
write \(p=1+Nk\). Euler's criterion gives \((3/p)=1\) when
\(N\) is odd, and \((3/p)=(-1)^k\) when \(N\) is even.
Quadratic reciprocity gives \((3/p)=1\) exactly when
\(p\equiv1\) or \(11\pmod{12}\). Comparing these two conditions
gives the following complete restrictions from the Legendre
symbol and \(p\equiv1\pmod N\):

- If \(N\) is odd and divisible by 3, then \(p\equiv1\pmod{4N}\).
- If \(N\) is odd and not divisible by 3, then modulo \(12N\)
  the residue is 1 or \(1+Nk_0\), where \(k_0=10\) when
  \(N\equiv1\pmod3\) and \(k_0=2\) when \(N\equiv2\pmod3\).
  These are the two Chinese-remainder classes that are 1 modulo
  \(N\) and equal to \(1\) or \(-1\) modulo 12, respectively.
- If \(N\equiv2\pmod4\), then \(p\equiv1\pmod{\operatorname{lcm}(3,N)}\).
  An even \(k\) gives \(p\equiv1\pmod4\) and Legendre symbol 1,
  and an odd \(k\) gives \(p\equiv3\pmod4\) and symbol \(-1\).
  Both require \(p\equiv1\pmod3\).
- If \(12\mid N\), then \(p\equiv1\pmod{2N}\), since
  \(p\equiv1\pmod{12}\) forces \(k\) even.
- If \(4\mid N\) and \(3\nmid N\), then modulo \(6N\) the
  residue is 1 or \(1+Nk_0\), where \(k_0=1\) when
  \(N\equiv1\pmod3\) and \(k_0=5\) when \(N\equiv2\pmod3\).
  In the second class, \(k\) is odd, so \(p\equiv-1\pmod3\).

In both two-class cases the second class is an involution,
as follows from its Chinese-remainder residues. Thus modulo
the corresponding modulus every repunit factor pair is of the
form
\[
 d\equiv t d_0,\qquad e\equiv tP_Ne_0,
 \qquad d_0e_0=I_N,
\]
where \(t\) belongs to the one- or two-element subgroup in the
list. Indeed the primitive contribution to \(d\) is \(t\), and
its counterpart in \(e\) is \(t^{-1}P_N=tP_N\). The stricter
moduli can constrain the individual pair even when elementary
constraints on \(e-d\) already give the same difference
congruence. For instance, at \(N=3\) the original sieve and
product allow \((d,e)\equiv(7,7)\pmod{12}\), but the refined
sieve requires \((1,1)\).

At even \(N\) the factors of a candidate have even parity, so
one can divide both by 2 before imposing the refined modulus.
Writing \(d=2D\), \(e=2E\), \(D_0=d_0/2\), and \(E_0=e_0/2\)
gives \(D_0E_0=I_N/4\) and the direct root condition
\(B=E-D\equiv t(P_NE_0-D_0)\) modulo the full new modulus.
For example, at \(N=12\), \(P_N=73\) and \(I_N/4=910\).
For the allocation \((D_0,E_0)=(1,910)\), the old mod-12 test
and the product modulo 24 would allow \((13,22)\) modulo 24.
The refined sieve fixes \((1,22)\), giving \(B\equiv21\) modulo
24 for this allocation. Other allocations can overlap.

The same argument applies to the complement of \(I_M\), for
arbitrary \(M>1\) dividing \(N\), in the following cases.
If \(N\) is odd, use the two odd-width rules with \(M\) in
place of \(N\), because every order dividing \(N\) is odd.
If \(N\equiv2\pmod4\) and \(M\) is even, use the corresponding
even-width rule with \(M\). If \(12\mid M\), the complement
is always 1 modulo \(2M\). If \(4\mid M\), \(3\nmid M\), and
\(v_2(M)=v_2(N)\), the last two-class rule applies with \(M\).
In the last case the quotient of each complementary order
by \(M\) is odd, so the relevant parity is that of
\((p-1)/M\). Use \(R_N/I_M\) for \(P_N\) in the pair formula.
Direct PARI factorisation and multiplicative-order computations
agree with all 684 prime congruence checks through \(N=100\),
including 203 exact-order checks.

## Exclusions using the primitive part

Take \(M=N\) and put \(P_N=R_N/I_N\).
For \(N\ge3\) the cyclotomic valuation formula gives
\[
 P_N=\Phi_N(3)/q^\delta,\qquad \delta\in\{0,1\},
\]
where \(q\) is the largest prime of \(N\). Any odd
nonprimitive prime dividing \(\Phi_N(3)\) occurs to the
first power and is \(q\). The factor 2 occurs to the
first power exactly when \(N\ge4\) is a power of 2.
For odd \(q\), the correction is present exactly when
\(q\ne3\) and \(\operatorname{ord}_q(3)=N/q^{v_q(N)}\).
[Motose, Theorem 1](https://www.math.okayama-u.ac.jp/mjou/mjou45/_08_Motose.pdf)

The cyclotomic product formula gives
\[
 \Phi_N(3)=3^{\varphi(N)}
       \prod_{j\mid N}(1-3^{-j})^{\mu(N/j)}
       >\tfrac12\,3^{\varphi(N)}.
\]
Indeed the factors with exponent minus one only increase
the product, and the product of the remaining factors is
at least one minus their finite sum.

If \(P_N\) is prime, it must divide one of \(d,e\), both
of which are less than \(\sqrt{6R_N}<3^{(N+1)/2}\).
Thus the condition
\[
 3^{2\varphi(N)-N}\ge12q^{2\delta}
\]
rules out the entire total width \(N\) when \(P_N\) is
prime. One can also test the exact integer inequality
\(P_N^2\ge6R_N\), which is slightly stronger.

### Exact factor intervals when the primitive part is prime

If \(P_N=p\) is prime, write \(I=R_N/p\) and \(r=p/I\). If
\(p\mid e\), put \(e=pk\) and \(d=I/k\). If \(p\mid d\), put
\(d=pk\) and \(e=I/k\). The two possible ratios \(e/d\) are
\(rk^2\) and \(1/(rk^2)\), respectively, with \(k\mid I\).
In particular \(3\nmid k\). The exact integer intervals are
\[
 \left[\left\lfloor\sqrt{4I/p}\right\rfloor+1,
       \left\lfloor\sqrt{(6I-1)/p}\right\rfloor\right]
 \quad\text{and}\quad
 \left[\left\lfloor\sqrt{I/(6p)}\right\rfloor+1,
       \left\lfloor\sqrt{(I-1)/(4p)}\right\rfloor\right].
\]

This gives a uniform exclusion at every total width \(N=2m\)
with \(m\ge3\) odd and \(p=(3^m+1)/4\) prime. Put \(T=3^m\).
Then \(I=2(T-1)\), and \(r=(T+1)/(8(T-1))\) lies in
\((1/8,7/52]\). The prime \(p\) cannot divide \(I\), since an odd
prime dividing \(T+1\) and \(T-1\) would divide 2. If \(p\mid d\),
then \(k=1\) gives a ratio at least \(52/7>6\), and \(k\ge2\)
gives a ratio less than 2. If \(p\mid e\), then \(k\le5\) gives a
ratio at most \(175/52<4\), and \(k\ge7\) gives a ratio greater
than \(49/8>6\). The only remaining integer \(k=6\) is impossible
since \(3\nmid I\). A composite odd \(m\) would also make
\((3^m+1)/4\) composite by the factorisation of \(A^s+1\) for odd
\(s>1\). Thus this covers every width twice an odd prime for
which \(\Phi_{2m}(3)=(3^m+1)/4\) is prime.

### Bounds on individual primitive factors

More generally let \(p\) be a primitive prime divisor and
let \(m_N\) be the least allowed primitive prime size from the
quadratic residue classes above, skipping the integer 1.
For example, \(m_N=10N+1\) when \(N\) is odd and
\(N\equiv1\pmod3\), and \(m_N=5N+1\) when \(N\equiv8\pmod{12}\).
If
\[
 m_Np\ge\sqrt{6R_N},
\]
the factor containing \(p\) is \(p\) times a divisor of
\(I_N\), since it is too small to contain a second
primitive prime factor, even another copy of \(p\).
Thus one can check the possible factor by factoring
\(I_N\) alone.

Finally suppose \(P_N=p^r\) and \(p>6I_N\).
Write \(d=u p^i\) and \(e=v p^j\), with \(uv=I_N\).
If \(j>i\), then \(e/d\ge p/I_N>6\).
If \(i>j\), then \(d/e\ge p/I_N>1\).
Thus \(i=j\) and \(r\) is even. The residual pair
\(u,v\) still has ratio in \((4,6)\), and
\(p^{r/2}\mid B\) because \(p\) is odd.
Also \(p^{r/2}\mid b\) since \(p\ne3\), whence
\(P_N\le b^2\le (3^L-1)/2\).
