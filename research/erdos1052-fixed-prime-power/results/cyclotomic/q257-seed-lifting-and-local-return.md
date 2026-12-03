# The 257 seed valuation cannot lift, but local returns can grow

Suppose the repeated odd core of a unitary perfect integer
is \(257^e\), and its binary exponent is \(a=8m\) with \(m\)
odd. The binary seed contains 257 to valuation
\(\nu=1+v_{257}(m)\). In fact
\[
                              \nu=1.
\]

The [exact prime certificate](q257-seed-lifting-certificate.py)
verifies \(P=346637541139803649\) prime and
\(2^{2056}\equiv-1\pmod P\). If \(257\mid m\), then
\(2^{2056}+1\mid 2^{8m}+1\), so \(P\) is a simple ordinary
root of the actual binary seed. But \(v_5(P+1)=2\), in direct
conflict with the sole repeated base being 257. The prime
was identified from [the factorization entry](https://factordb.com/index.php?id=1000000000012152080).
The verifier requires no factorization service or external
primality test.

## An independent general lifting bound

For each \(j\ge1\) with \(257^j\mid m\), the quotient
\[
  D_j=\frac{2^{8\cdot257^j}+1}
              {257(2^{8\cdot257^{j-1}}+1)}
\]
is an integer coprime to 257 by LTE. The alternating
geometric quotient before dividing by 257 is 1 modulo 3,
since \(2^{8\cdot257^{j-1}}\equiv1\pmod3\). Hence
\(D_j\equiv-1\pmod3\). Each layer forces an ordinary root
\(2\bmod3\) and therefore a supply of ordinary 3. Roots from
different layers are distinct since any shared ordinary
factor would be repeated in the binary seed itself. At most
one layer can occur, proving \(\nu\le2\) independently of the
certified inherited root. The same proof applies to a sole
Fermat repeat \(q=2^A+1\) with even \(A\) at binary exponent
\(Am\), \(m\) odd. For \(q=17\) the inherited factor
\(354689\mid2^{68}+1\) supplies two 3-copies, again excluding
all lifting of the seed valuation.

## Direct return parities in the surviving lane

In the \(\nu=1\) lane the [binary and core restrictions](q257-binary-seed-height.md)
force all ordinary labels except 3 and 5 to be positive
modulo 3, with \(5\to3\). Any ordinary binary seed root
\(p\) has \(\operatorname{ord}_p(2)\) with 2-part 16, so
\(p\equiv1\pmod{16}\) and \(v_2(p+1)=1\). If
\(j=v_{257}(p+1)\) is odd, the remaining odd part of
\((p+1)/(2\cdot257^j)\) is negative modulo 3. It must supply
ordinary 5, since no other negative ordinary label exists.
Thus at most one directly returning binary root has odd
257 valuation. The direct parities do not bound even
valuations, as the following local construction illustrates.

## Actual prime roots with arbitrary even local return

Fix any finite set of excluded odd primes, and fix even
\(j\ge2\). There are infinitely many primes \(p>257\) such
that
\[
\begin{split}
 v_{257}(p+1)&=j,\\
 \operatorname{ord}_p(2)&=16d,\qquad d\text{ odd and coprime to the excluded primes and 257},\\
 p&\equiv4\pmod9,\qquad p\equiv2\pmod5.
\end{split}
\]
They are actual ordinary primes of a seed \(2^{8d}+1\) with
seed valuation exactly one at 257. Their shifted local
product can also be taken squarefree outside the allowed
power \(257^j\).

For the order condition, take \(K=\mathbb Q(\zeta_{64},2^{1/4})\).
The real fourth root does not lie in the abelian cyclotomic
part, since its own quartic field is not Galois. Its square
lies there, and the cyclotomic map \(\zeta_{64}\mapsto\zeta_{64}^{33}\)
fixes this square. Choose its extension taking
\(2^{1/4}\mapsto-2^{1/4}\). Its conjugacy class retains the
sign, since the map fixes fourth roots of unity. At such
primes \(p\equiv33\pmod{64}\) and
\(2^{(p-1)/4}\equiv-1\pmod p\), which gives exact order
depth 4.

Impose the odd congruences in the cyclotomic field of
conductor divisible by 9, \(257^{j+1}\) and the other
excluded primes. Choose \(p\equiv-1+257^j\pmod{257^{j+1}}\)
and \(p\equiv2\pmod\ell\) for excluded \(\ell\ge5\) other
than 257. Then these primes do not divide \(p-1\). To keep
3 out of the order while making \(p\equiv1\pmod3\), impose
\(p\equiv4\pmod9\) and require complete splitting in the
splitting field \(H=\mathbb Q(\zeta_3,2^{1/3})\). This makes
2 a cube modulo \(p\), while \(p-1\) has 3-adic valuation one.
The two specifications agree on \(H\)'s intersection
\(\mathbb Q(\zeta_3)\) with the odd cyclotomic field. Their
compositum has no 2-power Galois quotient outside that of
the cyclotomic field, since its kernel over the cyclotomic
field is the group of order 3. It is disjoint from the
2-extension \(K\), whose only finite ramification is at 2,
whereas the odd cyclotomic field is unramified at 2.
Chebotarev therefore realizes the joint specifications.

To ensure squarefreeness outside 257, first forbid
\(p\equiv-1\pmod{\ell^2}\) for all additional odd primes
\(\ell\) below a fixed cutoff. Their independent cyclotomic
conditions retain at least a fixed positive fraction of
this prime density because \(\prod_{\ell}(1-1/\varphi(\ell^2))>0\).
The tail for \(\ell^2\le X^{1/2}\) costs at most
\(O((X/\log X)\sum_{\ell>\text{cutoff}}\ell^{-2})\) by
Brun–Titchmarsh, and larger squares cost \(O(X^{3/4})\)
by counting integer multiples. Increase the fixed cutoff to
preserve positive density. The residue choices already rule
out surplus copies of 2 or 3 and any copy of 5.

This produces real large returns with the correct local
height and parity. It leaves the residues of all ordinary
children, the other seed roots, and their global ownership
and abundance conditions open. In particular it supplies
no escaping family of unitary perfect numbers.
