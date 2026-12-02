# Dyadic strata of primitive successor primes

In the raw successor graph of a unitary perfect number, the row \(p^e\)
sends \(v_q(p^e+1)\) copies to an odd prime \(q\). Include the binary origin
\(2^a\) as a source. Write \(e=2^t m\) with \(m\) odd. For each divisor
\(c\mid m\), the cyclotomic layer of order \(k=2^{t+1}c\) is
\(\Phi_k(p)\). A primitive recipient in this layer is a prime \(q\) of
order \(\operatorname{ord}_q(p)=k\). The order gives the lower bound
\(v_2(q-1)\ge t+1\). The following valuations also give upper bounds for
at least one such recipient at each applicable layer.

## Odd source with even exponent

Let \(p>1\) be odd, \(t\ge1\), and \(c\) odd. Let \(L_c\) denote
the odd part of \(\Phi_{2^{t+1}c}(p)\). Then
\[
  v_2(L_c-1)= t+v_2(p^2-1)-2+v_2(\varphi(c)).
  \tag{1}
\]
In particular, \(c=1\) gives the exact valuation of
\((p^{2^t}+1)/2-1\). For general \(c\), set \(x=p^{2^t}\).
Möbius inversion of the plus-sequence factorisation gives
\[
 L_c=\prod_{d\mid c}
         \left(\frac{x^d+1}{2}\right)^{\mu(c/d)}.
\]
For \(c=1\), this is exactly the odd part. For \(c>1\), the factors
of two cancel because the sum of the Möbius coefficients is zero.
Every factor in the displayed product is \(1\bmod4\).

In \(\mathbb Q_2\) take \(z=\log x\) and \(h=v_2(z)-1\).
Here \(h=t+v_2(p^2-1)-2\ge2\) by LTE and the valuation isometry
of the logarithm on \(1+4\mathbb Z_2\). For odd \(d\),
\[
 \log\left(\frac{x^d+1}{2}\right)
   =\frac{dz}{2}+\log\cosh\left(\frac{dz}{2}\right).
\]
This follows by factoring \((1+\exp(dz))/2\), with all series
convergent at the arguments used. In degree \(2j\), a term of
\(\log\cosh u=\log(1+(\cosh u-1))\) comes from an outer logarithm
term of degree \(b\le j\) and inner terms of degrees
\(2j_1,\ldots,2j_b\), with \(\sum_i j_i=j\). Its denominator has
valuation at most
\[
 v_2(b)+\sum_i v_2((2j_i)!)\le (b-1)+(2j-b)=2j-1.
\]
The entire coefficient satisfies the same bound. The Möbius sum
of the degree \(2j\) terms contains a factor
\[
 J_{2j}(c)=\sum_{d\mid c}\mu(c/d)d^{2j}
     =\prod_{\ell^\alpha\parallel c}
               \ell^{2j(\alpha-1)}(\ell^{2j}-1).
\]
Each factor is divisible by \(\ell^{\alpha-1}(\ell-1)\),
so \(\varphi(c)\mid J_{2j}(c)\).
The degree-one term of \(\log L_c\) has valuation
\(h+v_2(\varphi(c))\). Each higher term has valuation at least
\(v_2(\varphi(c))+2jh-(2j-1)\ge v_2(\varphi(c))+2h-1\).
This strict separation proves (1).

## Removing a possible imprimitive factor

For any source base \(p\), if an odd prime \(r\) divides
\(\Phi_k(p)\) with order \(j<k\), then \(k=j r^\alpha\) for
\(\alpha\ge1\), and the layer contains exactly one copy of \(r\).
Indeed LTE gives \(v_r(p^u-1)=v_r(p^j-1)+v_r(u/j)\) for \(j\mid u\)
and zero otherwise. In the cyclotomic product for \(p^u-1\), this
valuation sequence has the contribution \(v_r(p^j-1)\) at \(j\)
and one at each \(j r^b\) for \(b\ge1\). These contributions
are unique by Möbius inversion. Since \(j\mid r-1\), all the
other primes dividing \(k\) are less than \(r\). Here \(k=2^{t+1}c\)
and \(r\) must be the unique largest prime divisor of \(c\).

Write \(B\) for the value in (1). If there is no imprimitive
factor, some primitive \(q\) satisfies \(v_2(q-1)\le B\):
otherwise every prime factor of \(L_c\), and hence \(L_c\)
itself, would be \(1\bmod 2^{B+1}\). If there is an imprimitive
factor \(r\), then \(v_2(r-1)\le v_2(\varphi(c))<B\).
Consequently
\[
 v_2(L_c/r-1)=v_2(L_c-r)=v_2(r-1).
\]
The primitive part \(L_c/r\) therefore contains a prime
with \(v_2(q-1)\le v_2(r-1)\). Together these rules give
\[
 t+1\le v_2(q-1)\le B
 \quad\text{for at least one primitive }q,
 \tag{2}
\]
with a smaller upper endpoint when the imprimitive factor occurs.
For example \(p=3,t=1,c=3\) has primitive prime 73 with
\(v_2(73-1)=3=B\). At \(p=3,t=1,c=5\), the layer is \(5\cdot1181\).
The full valuation is four, whereas after removing 5 the primitive
prime 1181 has \(v_2(1181-1)=2\).

For \(p\equiv3,5\bmod8\) and \(c=1\), (2) forces a primitive
prime with \(v_2(q-1)=t+1\). Such a \(q\) has
\((p/q)=(q/p)=-1\) when \(p\) is prime, by its exact order and
\(q\equiv1\bmod4\). Any direct return \(q^{e_q}\to p\) must then
have \(v_2(e_q)=v_2(p-1)-1\). In contrast, a recipient with
\(v_2(q-1)>t+1\) has \((p/q)=(q/p)=1\) and cannot return directly
when \(p\equiv3\bmod4\).

## The binary origin

At base 2 the layer \(L_c=\Phi_{2^{t+1}c}(2)\) is odd. Its
valuation instead satisfies
\[
 v_2(L_c-1)=2^t\,\frac{c}{\operatorname{rad}(c)}.
 \tag{3}
\]
In the Möbius product \(\prod_{d\mid c}(1+X^d)^{\mu(c/d)}\),
where \(X=2^{2^t}\), the smallest divisor with nonzero Möbius
coefficient is \(D=c/\operatorname{rad}(c)\). The first term
after the constant is \(\mu(c/D)X^D\), with coefficient \(\pm1\),
and all remaining terms have higher degree. Substitution gives (3).
If an imprimitive factor \(r\) occurs with \(v_2(r-1)\) different
from the value in (3), take the smaller of the two values for the
primitive part. Equality can raise the valuation, as in
\(\Phi_{20}(2)=5\cdot41\).

For a primitive binary recipient \(q\), the lower endpoint
\(t+1\) improves to \(t+2\) if \(t\ge2\). The order forces
\(q\equiv1\bmod8\), so 2 is a quadratic residue modulo \(q\)
and the order divides \((q-1)/2\).

If \(a\) is odd, the layer \(c=1\) gives \(q=3\). Each
prime \(\ell\ne3\) dividing \(a\) has a layer \(c=\ell\)
of valuation one in (3). Its only possible imprimitive factor
would be \(\ell\) of order two, which is impossible since
\(\ell\nmid 2+1\). Likewise each \(c=3^j\) with
\(2\le j\le v_3(a)\) has valuation one after removing the
imprimitive factor 3, since (3) gives \(3^{j-1}>1\) before
removal. Each listed layer therefore has a primitive prime \(q\)
with \(v_2(q-1)=1\). Its order is even, so 2 is a quadratic
nonresidue modulo \(q\). This forces \(q\equiv3\bmod8\).
These primes are distinct by their orders. This proves that an
odd binary exponent requires at least
\[
  1+\#\{\ell:\ell\mid a,\ \ell\text{ prime},\ \ell\ne3\}
       +\max(v_3(a)-1,0)
 \tag{4}
\]
distinct seed primes congruent to \(3\bmod8\). A simple row
at any of these primes costs exactly two dyadic units.

More generally, all \(2^{\omega(a)}\) squarefree divisor layers at
odd \(a\) have valuation one in (3). The only reason this argument
can fail to give a primitive prime \(3\bmod8\) in such a layer is an
imprimitive factor \(r\equiv3\bmod8\). For any fixed \(r\mid a\),
there is at most one such squarefree layer, since its index must be
\(2c=r\operatorname{ord}_r(2)\). Distinct layers give distinct
primitive primes. Thus a second lower bound on the number of seed
primes congruent to \(3\bmod8\) is
\[
  2^{\omega(a)}-
  \#\{r:r\mid a,\ r\text{ prime},\ r\equiv3\bmod8\}
  +\max(v_3(a)-1,0).
\]
The nonsquarefree layers \(c=3^j\) just proved supply the last term.

### A transfer budget for all odd binary exponents

Let \(a>1\) be odd and write \(D=D_0D_1\), where \(D_0\) is the part of \(2^a+1\) supported on repeated primes and \(D_1\) comes from simple rows in the binary forest. Use \(\Omega_{-}\) and \(\omega_{-}\) to count prime factors congruent to 2 modulo 3 with and without multiplicity. For a residue \(j\) modulo 24, use \(\Omega_j\) and \(\omega_j\) for the corresponding counts. Then

\[
 2^{\omega(a)}-1-\mathbf1_{3\mid a}+\Omega_-(a)
 \;\le\; \Omega_-(D)+v_3(D_1)+\Omega_{19}(D_0)
 +\min\{\omega_-(a),\,\omega_{11}(D_0)+v_3(D_1)\}.
\]

**One unit per squarefree layer.** For every squarefree \(d\mid a\) other than 1 and 3, the layer \(F_d=\Phi_{2d}(2)=\Phi_d(-2)\) is 3 modulo 8, by the Möbius product. Its factors are 1 or 3 modulo 8, since a seed prime has order for 2 with dyadic valuation one. The layer has no 3, since \(\Phi_d(-2)\equiv\Phi_d(1)\pmod3\) and \(\Phi_d(1)\) is 1 unless \(d\) is a prime power, when it is the underlying prime. Choose a factor \(p\equiv3\pmod8\). If repeated, it gives a direct unit at a prime congruent to 11 or 19 modulo 24. If simple and \(p\equiv2\pmod3\), it supplies 3. This 3 must be repeated, since the initial seed already supplies it. If simple and \(p\equiv1\pmod3\), then \((p+1)/4\equiv2\pmod3\). Some prime child is 2 modulo 3. A repeated child gives an indirect unit at that child. A simple child supplies repeated 3. Each unit belongs to the layer, which includes the descendants of its simple seed primes.

**One unit per negative prime-power layer.** If \(\ell\equiv2\pmod3\) is prime and \(\ell^j\mid a\), then \(F_{\ell^j}\equiv\ell\pmod3\) by the same evaluation. Choose a factor \(q\equiv2\pmod3\). If repeated, count its direct unit. If simple, count its supply to repeated 3. These layers have no imprimitive factor, since that could only be \(\ell\) with order two, which is impossible for \(\ell\ne3\). Their chosen seed primes are distinct. When \(3\nmid D\), this also gives \(\omega_-(D_0)\ge\Omega_-(a)\).

**Overlap.** Distinct layers partition the direct factor multiplicities of the seed, and their simple descendants are disjoint by capacity one at simple primes. A unit counted by both arguments comes from a prime index \(d=\ell\equiv2\pmod3\). It is either a direct unit at an 11-modulo-24 prime or an indirect unit at 3. The former primes are distinct across these indices. The number of shared units is at most the minimum in the displayed bound. Counting the union of the units proves the inequality.

### Exponent primes outside the transfer's seed orders

Form a set \(S\) from 3 and all prime divisors of \(p\operatorname{ord}_p(2)\) for primes \(p\mid D_0\) congruent to 3 modulo 8. If \(r=\omega(a)\) and \(u\) of those \(r\) primes lie outside \(S\), then

\[
 \Omega_-(D_1)+v_3(D_1)\;\ge\;2^r-2^{r-u}.
\]

An odd prime dividing \(\Phi_{2d}(2)\) either has order \(2d\) or is imprimitive, with \(2d=\operatorname{ord}_p(2)p^j\). A squarefree \(d\) containing a prime outside \(S\) can therefore have no directly repeated seed prime 3 modulo 8. It must pay the indirect unit from the preceding proof. There are \(2^r-2^{r-u}\) such squarefree divisors. For example, an exponent prime larger than 3 and every transfer prime requires at least \(2^{r-1}\) indirect units in the two specified classes.

If the transfer is coprime to 3 and has no prime divisor congruent to 2 modulo 3, every prime \(\ell\mid a\) must come from a direct repeated prime \(p\equiv19\pmod{24}\) with \(\operatorname{ord}_p(2)=2\ell\). Apply the squarefree argument at \(d=\ell\), where imprimitive factors are impossible. In particular, if the transfer is supported on \(\{7,13,43\}\), the only eligible direct prime is 43 of order 14. Any odd \(a>1\) in this family must be a power of 7. These restrictions are independent of the transfer exponents and the shapes of the forests.

In this example, \(49\mid a\) would force the simple seed prime \(4363953127297\), whose successor supplies \(19^2\). Since 19 is outside the allowed support, its simple capacity is one. Thus \(a=7\). Its seed is \(3\cdot43\), with 43 repeated and 3 an isolated simple root, so \(D=43\). The residual has cost six and abundance \(64/43\). It contains a power of 43 of exponent at least two, and every residual prime power is 1 modulo 3 because the binary seed has filled 3. The other at most five residual rows are distinct and are bounded below in increasing order by 7, 13, 19, 25 and 31. These values and \(43^2\) give an upper abundance bound below \(64/43\). Hence this mixed support has no odd binary exponent greater than one.

## A budget across all origins

Choose any collection of layers at binary or repeated odd
origins, each with a proved primitive witness and an allowed
set of strata \(v_2(q-1)\). Choose one witness per layer.
Write \(R\) for the repeated odd bases, \(c_q=v_2(q^{e_q}+1)\),
and give a layer weight two if its guaranteed witnesses are all
\(3\bmod8\), or weight one otherwise. Two layers of one origin
have different witnesses by exact order. Across origins a
simple witness can only occur once, since two incoming copies
would make it repeated. Thus the weights of layers witnessed by
simple primes are all paid by distinct simple rows.

One can bound the number witnessed by repeated primes by a
capacitated bipartite matching. Each layer has an edge to a
repeated base if its exact order and its stratum agree with the
layer. At each repeated base \(q\), at most \(e_q\) witnesses
can be counted, since each uses an incoming copy at \(q\).
If \(M\) is the maximum matchable layer weight under these
capacities, then
\[
  a+1\ \ge\ \sum_{q\in R}c_q+\sum_{\rm layers}w_{\rm layer}-M.
 \tag{5}
\]
Unknown exact orders can be relaxed to divisibility of \(q-1\)
by the layer order, preserving an upper bound on the matching.
For example, the square layer from 13 is \(5\cdot17\) in its
odd part. Both factors have order four, but only 5 has
\(v_2(q-1)=2\). If 17 is repeated and 5 simple, counting order alone
would allow a repeated witness for this layer. The band forces the
simple witness at 5.

There is also a graph bound on the number of repeated-origin layers
witnessed inside \(R\). Put \(r=|R|\) and let \(h\) count repeated
rows of cost at least two. Such a row \(p^{e_p}\) has \(p\equiv3\bmod4\)
and \(e_p\) odd. If \(q\to p\), then \(q\) is a quadratic nonresidue
modulo \(p\). If also \(p\to q\), then the order of \(p\bmod q\)
has 2-adic valuation one. For \(q\equiv1\bmod4\) this makes \(p\)
a quadratic residue modulo \(q\), contradicting reciprocity. For
\(q\equiv3\bmod4\) it makes \(p\) a nonresidue modulo \(q\), again
contradicting reciprocity. Only pairs of cost-one rows can witness
two layers in opposite directions, and one directed edge can witness
only one layer. The number of internally witnessed repeated-origin
layers is therefore at most
\(\binom r2+\binom{r-h}2\). Besides the repeat cost, at least
\[
  \left[L_R-\binom r2-\binom{r-h}2\right]_+
       +[L_2-r]_+
\]
units are needed for simple witnesses, where \(L_R,L_2\) are the
numbers of layers selected at repeated and binary origins respectively.
Here \([u]_+=\max(u,0)\).

An exponent \(2^t\) contributes only one layer as \(t\) grows,
so these budgets leave the uniform bound on \(a\) open.

## Consequences for the exact source \(3^4,41\)

In this [source component](erdos1052-source-kernel-checks.md),
\(a=9m\) with \(m\) odd and \(3\nmid m\), and the 3-column
is saturated. For every prime \(\ell\mid m\), the two squarefree layers
\(c=\ell,3\ell\) both give primitive witnesses \(3\bmod8\).
The only possible imprimitive factor would be \(\ell\) of order
two or six, which would require \(\ell\mid2^3+1=9\) in either case.
Together with \(c=1,9\), these give \(2+2\omega(m)\) distinct
seed primes \(3\bmod8\). The bound summing all squarefree layers
gives \(2^{1+\omega(m)}-\#\{\ell:\ell\mid m,\ \ell\equiv3\bmod8\}\)
as another lower bound. The two witnesses at \(c=1,9\) are 3 and
19, and the exclusion at \(a=9\) forces further witnesses.

There is also a repeated-base bound. For each
\(\ell^j\mid m\) with \(\ell\equiv2\bmod3\) prime and \(j\ge1\),
the factor \(\Phi_{2\ell^j}(2)\) is \(\ell\bmod3\), since it
is \(\Phi_{\ell^j}(-2)\). It has a prime \(q\equiv2\bmod3\)
to odd multiplicity. There is no imprimitive factor in any of
these layers, since such a factor would be \(\ell\) of order two.
The chosen primes are distinct and their exponents in \(n\)
must be even to avoid saturated 3. None is 5, which cannot
divide the odd-index seed, or 19, of order 18. Since 3 is repeated
and either 19 is repeated or simple 19 supplies repeated 5, this
requires at least \(2+\Omega_-(m)\) repeated odd bases, where
\(\Omega_-(m)=\sum_{\ell\equiv2\bmod3} v_\ell(m)\).

If a chosen \(q\) does not divide \(m\), then its multiplicity
in that layer is its entire seed valuation. The imprimitive
criterion shows that a second layer containing \(q\) would
have index multiplied by a positive power of \(q\). The odd
seed valuation therefore requires another supplier into the
even exponent at \(q\). An exception with \(q\mid m\) gives an
edge \(\ell\to q\) on the prime divisors of \(m\) congruent to
\(2\bmod3\). The targets are distinct and \(q>\ell\) by the
order \(2\ell^j\). There are at most \(\omega_-(m)-1\) such
edges when \(\Omega_-(m)>0\), since the least vertex has no
incoming edge. Thus at least \(\Omega_-(m)-\omega_-(m)+1\)
distinct receiving columns require an extra odd supplier in
that case. The suppliers themselves need not be distinct.

The [modular replay](erdos1052-layer-strata.py) checks examples
and tests the valuation formulae over a finite grid. The
arguments above have no exponent or support cutoff.
