# Binary transfer in the sole-257 branch

Let $n$ be unitary perfect, let $a=v_2(n)\ge14$, and
suppose $257$ is the only repeated odd prime, with
even exponent $e\ge1024$. Use the
[groups obtained by following simple suppliers to their first origin](erdos1052-compressed-suppliers.md).
Write $D=257^u$ for the part of the odd transfer
from the binary group that is supported on the repeated
prime. Then
$$
u\ge186,\qquad
\sum_{p\in F_{2^a}}v_{257}(p+1)\ge185.
$$
The upper bound on $a$ in this branch remains open.

## Splitting each visible simple tree between the two origins

Set $b=1+\lfloor\log_2 D\rfloor$. The repeated-origin group
has abundance $T_R=2^b/D$ and 2-adic cost $b$. The
binary-origin group has abundance $T_B=D/2^{b-1}$.
A simple supplier and its simple child must belong to
the same group. Thus a connected component of the visible
forest can be assigned as a whole to one of the two
groups.

Suppose an exact simple support through $X$ is given.
For each assignment, let $A_R,A_B$ be the visible
abundances on the repeated and binary side, and let
$c_R$ be the visible 2-adic cost on the repeated side,
counting one unit for the repeated component.
We must have $A_R<T_R$, $A_B<T_B$ and $c_R\le b$.
Any remaining residual component is simple, exceeds $X$
and costs at least one unit. Its contribution is bounded
by $1+1/X$. The repeated component contributes at most
$1+257^{-2}$. If a visible child on the repeated side
must have a supplier $p\ge L>X$, reserve one further cost
unit and account for that supplier by a factor $1+1/L$.
These give rational upper bounds on the total residual
abundance for each assignment.

## Matching the hypotheses of the merged support theorem

The existing
[low-prefix certificate](erdos1052-terminal-prime-bounds.md#the-binary-seed-for-the-sole-repeated-base-257)
has 13 simple supports through 2,000 in this class.
All have $5$ present and binary exponent
$a\equiv8\pmod{16}$. Reconstructing the supports and
applying the two-origin partition above for $1\le u\le12$
leaves only $u=9$, with visible binary primes $31,991$.
An adaptive upper bound for the remainder of the binary
forest excludes that allocation in one state. Thus
$u\ge13$, which also implies $a\ge32$ from $D\le2^a+1$.

The [parent of PR 97724](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H2.R1.H4.R3.H2.R1.lean)
has additional congruence hypotheses. For $257$ the
inherited exclusions either hold from $a\equiv8\pmod{16}$
or are conditional on a different repeated prime. The
remaining exclusions say that $a$ is not an odd multiple
of 56, 296 or 536. Respectively, 5153, 80513 and 4289
are prime divisors of their binary seeds, each $2\bmod3$.
An odd multiple would transfer the corresponding factor
to $2^a+1$, making a second simple supplier of 3 alongside
5. These checks are included in the certificate.

Thus the three sole-257 configurations established by
[meteorite6 in PR 97724](https://github.com/lefttosolve2/open-math-agents/pull/97724)
apply. The successive cutoffs are 5,056, 4,840 and 3,528.
The first two configurations have a supplier of 223
at least 1,127,710 and 1,079,542, respectively. The third
has a supplier of 1783 at least 228,223. Each lower bound
follows from the upstream certificate. The visible
components used here are obtained by grouping its exact
prime supports along the simple-supplier edges.

## The remaining partition for small transfer

The [exact rational check](erdos1052-r257-binary-transfer.py)
applies the partition and width tests for $1\le u\le185$.
Only $u=44$ remains, in the third configuration. Its
visible repeated-side primes are $3,5,19$, leaving the
visible binary-side primes $7,31,223,991,1783$. The same
upstream configuration requires simple 4111. It cannot
belong to the binary side, since its abundance factor
times the visible binary abundance would exceed $T_B$.

The binary-side forest has at most 43 unspent units of
257-adic valuation, since $257$ divides the binary seed.
A binary simple parent of the visible root 1783 must be
at least 228,223 by the upstream restriction and unique
supply. Above the cutoff all simple primes must be
$1\bmod3$, since 5 already supplies the unique simple
3. The adaptive binary search accounts for these
requirements and excludes $u=44$ in 2,821 states with
greatest horizon 16,208,387.

For reference, the static partition test through 1,024
leaves these possible exponents of the transfer, after
the exclusion of 44:

| Cutoff | Surviving $u\le1024$ |
| --- | --- |
| 5,056 | 391, 577, 889 |
| 4,840 | 186, 312, 391, 577, 703, 889 |
| 3,528 | 320, 364, 569, 845, 889, 933 |

These are necessary conditions, with no existence claim.
Finally, write $a=8m$ with $m$ odd. The only prime
congruent to 2 modulo 3 allowed in the binary seed is
257: simple 5 cannot divide that seed because $4\mid a$,
and any other such simple prime would supply 3 again.
If $257\mid m$, then $2^{8\cdot257}+1$ divides the seed.
It is 2 modulo 3 and has 257-adic valuation exactly 2 by
lifting the exponent. After dividing by $257^2$, it
therefore has another prime factor that is 2 modulo 3,
which is impossible. Hence $257\nmid m$ and
$v_{257}(2^a+1)=1$. This agrees with the direct seed
balance in [e-zl's PR 68855](https://github.com/lefttosolve2/open-math-agents/pull/68855).
Subtracting that single direct valuation from $u\ge186$
forces at least 185 units of valuation through simple
successors in the binary group.

## The primitive seed factor modulo 257

In the subcase of [PR 97040](https://github.com/lefttosolve2/open-math-agents/pull/97040)
write \(a=8m\), with \(m>1\) odd. Its least primitive seed prime
is the least prime divisor \(q\) of \(\Phi_{2a}(2)\). If this
cyclotomic value is prime, the required bound on \(v_{257}(q+1)\)
is zero whenever \(m\) has at least two distinct prime divisors.

Indeed, the cyclotomic identities give
\(\Phi_{2a}(2)=\Phi_{16m}(2)=\Phi_{2m}(256)=\Phi_m(-256)\).
Since \(-256\equiv1\pmod{257}\),

\[
\Phi_{2a}(2)\equiv\Phi_m(1)
=\begin{cases}
 \ell& m=\ell^j\text{ for a prime }\ell,\\
 1& m\text{ has at least two distinct prime divisors}.
\end{cases}
\pmod{257}.
\]

The value at one follows by taking the limit in the cyclotomic
factorisation of \((x^m-1)/(x-1)\), or by induction over divisors of
\(m\). In the prime-value case, a positive return at \(q\) therefore
requires \(m=\ell^j\) and \(\ell\equiv-1\pmod{257}\). The reduction
in PR 97040 forces this return to be even. Expanding the prime-power
cyclotomic sum one order further gives

\[
 q
 =\sum_{i=0}^{\ell-1}(1-257)^{i\ell^{j-1}}
 \equiv\ell-257\ell^{j-1}\frac{\ell(\ell-1)}{2}\pmod{257^2}.
\]

With \(\ell\equiv-1\pmod{257}\), the coefficient of \(257\) in
the subtracted term is \((-1)^{j-1}\) modulo \(257\).
Thus a positive return requires the finer condition
\(\ell\equiv-1+257(-1)^{j-1}\pmod{257^2}\).

For each fixed \(j\), requiring \(v_{257}(q+1)\ge k\) picks
out exactly one residue class of \(\ell\) modulo \(257^k\)
among positive integer inputs to the same sum. To see this,
put \(g=1-257\) and \(G(L)=\sum_{i=0}^{L-1}g^{iL^{j-1}}\).
For \(L'>L>0\), let \(b=v_{257}(L'-L)\). The integer powers
\(L'^{j-1}\) and \(L^{j-1}\) agree modulo \(257^b\), so
\(x'=g^{L'^{j-1}}\) and \(x=g^{L^{j-1}}\) agree modulo
\(257^{b+1}\) by lifting the exponent. Thus, modulo
\(257^{b+1}\), the difference \(G(L')-G(L)\) equals
\(x^L(1+x+\cdots+x^{L'-L-1})\). Lifting the exponent again
shows that this difference has valuation \(b\).
Hence \(G\) induces a permutation of the residues modulo every
\(257^k\), and the unique class mapping to \(-1\) lifts
uniquely at each step.

For composite cyclotomic values the residue controls the product
of the prime factors and does not by itself control the least one.

The prime-valued case also forces \(c>1\) in the decomposition
\(q+1=2\cdot257^v c\) from PR 97040. Suppose \(c=1\). Since
\(q>1\), \(v>0\), so \(m=\ell^j\) as above. Set
\(t=\ell^{j-1}\). The first nonconstant term in
\(q=\sum_{i=0}^{\ell-1}(-256)^{it}\) gives
\(v_2(q-1)=8t\). But \(q-1=2(257^v-1)\) gives
\(v_2(q-1)=9+v_2(v)\), by lifting the exponent. When \(t=1\)
these valuations already disagree. For \(t\ge3\), the
alternating sum gives \(q<256^{(\ell-1)t}\). Hence
\(257^v=(q+1)/2<257^{(\ell-1)t}\). Together the two
inequalities would give

\[
  t^2 < 2^{8t-9}\le v<(\ell-1)t<t^2,
\]

since \(t\ge\ell\) and \(2^{8t-9}>t^2\) for \(t\ge3\).
Thus \(q\) has an ordinary simple child whenever the
cyclotomic value is prime.

More precisely, when \(m=\ell^j\) and \(v>0\), for \(j=1\)
the identity \(v_2(257^v c-1)=7\) gives
\(c\equiv129\pmod{256}\). For \(j\ge2\), the same size
bound \(v<(\ell-1)t\) holds because \(c\ge1\). Hence
\(v_2(257^v-1)=8+v_2(v)<8t-1=v_2(257^v c-1)\).
Subtracting proves \(v_2(c-1)=8+v_2(v)\).

## The binary forest must grow with the exponent

For a fixed bound \(N\) on the number of simple primes descended from
the binary seed, the binary exponent \(a\) takes only finitely many
values in the sole-\(257\) branch. The argument uses the
[Evertse–Schlickewei–Schmidt theorem](https://annals.math.princeton.edu/2002/155-3/p04).

The seed product is \(2^a+1=257\prod_i p_i\), where \(p_i\) are
the simple roots. At each vertex replace \(p\) by one less than
the product of its simple children, a power of 2 and a power of
257. Because each simple prime has exactly one supplier, the
trees use each vertex at most once. The fully expanded seed product,
before collecting any like terms, has at most \(2^N\) signed
\(\{2,257\}\)-units, each divisible by \(257\).

Subtract \(2^a\) and 1 from this product. Choose an inclusion-minimal
vanishing subsum containing \(-2^a\). Reducing modulo \(257\) forces
the term \(-1\) to be present. Moving it to the right gives a sum
equal to 1 with no nonempty vanishing subsum, since any proper
vanishing subsum of the original minimal subsum could either be
kept or removed to give a smaller one containing \(-2^a\).
The multiplicative group of signed \(\{2,257\}\)-units has rank
two. For each number of summands at most \(2^N+1\), its corresponding
direct power has finite rank, so the theorem gives finitely many
nondegenerate solutions. This bounds the possible values of \(2^a\).

The exact binary forest product gives its 2-adic cost as
\(a-\lfloor u\log_2 257\rfloor\), where \(u\) is the total binary
transfer. Every simple vertex costs at least one. Consequently in
any sequence from this branch with \(a\) tending to infinity, both
the number of simple binary descendants and
\(a-\lfloor u\log_2 257\rfloor\) tend to infinity.

## Three additional exclusions on the repeated exponent

The [merged exponent reduction](https://github.com/lefttosolve2/open-math-agents/pull/49724)
leaves the even phases $v_2(e)=10$ or $v_2(e)\ge19$,
with several higher values excluded. Independent
prime certificates give three more exclusions:

| $v_2(e)$ | Prime divisor of $257^{2^{v_2(e)}}+1$ | Forbidden simple prime forced |
| ---: | ---: | ---: |
| 43 | 474,989,023,199,233 | 101 divides its successor |
| 45 | 342,625,415,401,046,017 | 235,541 divides its successor |
| 48 | 31,525,197,391,593,473 | the divisor itself |

In each row the forbidden prime is $2\bmod3$, is distinct
from 5 and 257, and so would supply a second factor of
the simple prime 3. The Python verifier checks the
divisibilities, residues and Lucas certificates.
