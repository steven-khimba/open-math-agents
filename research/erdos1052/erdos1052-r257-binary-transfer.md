# Binary transfer in the sole-257 branch

Let $n$ be unitary perfect, let $a=v_2(n)\ge14$, and
suppose $257$ is the only repeated odd prime, with
even exponent $e\ge1024$. Use the
[groups obtained by following simple suppliers to their first origin](erdos1052-compressed-suppliers.md).
Write $D=257^u$ for the part of the odd transfer
from the binary group that is supported on the repeated
prime. Then
$$
u\ge40001,\qquad
\sum_{p\in F_{2^a}}v_{257}(p+1)\ge40000.
$$
The upper bound on $a$ in this branch remains open.
Since the incoming valuation at 257 cannot exceed \(e\),
this gives \(e\ge40001\). The binary width gives
\(a\ge\lfloor\log_2(257^{40001})\rfloor=320232\), already in the phase \(a\equiv8\pmod{16}\).
The [compulsory-cut certificate](#excluding-valuation-ten-by-a-compulsory-forest-cut)
also rules out \(v_2(e)=10\), leaving \(2^{19}\mid e\).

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

The three cutoffs 5,056, 4,840 and 3,528 correspond
to H2, H3 and H4 of that registered reduction,
respectively. The full-origin abundance split is in
[PR 95800](https://github.com/lefttosolve2/open-math-agents/pull/95800).
For the related 607 support, the research bundle linked
from [PR 72585](https://github.com/lefttosolve2/open-math-agents/pull/72585)
certifies the range through transfer 4,000 under its
two registered source equations. The layer bounds
here apply to the selected cyclotomic factor and its
complement using the widened windows below.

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

The static partition test through 2,168, together with
the exclusions of [44](#the-remaining-partition-for-small-transfer)
and [889](#exclusion-of-transfer-exponent-889), leaves the
following intermediate candidates:

| Cutoff | Surviving $u\le1024$ |
| --- | --- |
| 5,056 | 391, 577, 1075 |
| 4,840 | 186, 312, 391, 577, 703, 1075, 1201, 1778, 2098 |
| 3,528 | 320, 364, 569, 845, 933, 1209, 1253, 1458, 1600, 1778, 2125, 2142 |

The [completed forest search](#excluding-every-transfer-exponent-through-2168)
excludes every row.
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
Subtracting that single direct valuation from $u\ge40001$
forces at least 40000 units of valuation through simple
successors in the binary group.

## Excluding every transfer exponent through 2168

The [verifier](erdos1052-r257-binary-transfer.py) starts
each intermediate candidate at its exact prefix cutoff.
It visits remaining simple vertices in increasing order,
tracking their abundance and the vertices still available
as children. Any unseen simple vertex must have successor
\(2^k257^h\) times the product of a subset of these
available children. The enumeration permits arbitrary
\(h\), and uses only the necessary primality filters and
the condition \(p\equiv1\pmod3\), since the prefix
already contains the unique supplier of 3.

At a state of partial abundance \(A\) and required lower
target \(L>A\), take a horizon \(H\) for which the
unseen-path bound is less than \(1-A/L\). If there is
no new vertex at or below \(H\), each future vertex is
covered by a path above a current available child or
by a path from an unseen terminal. The path bound and
terminal tail therefore force total log abundance
below \(\log L\). Every completion must instead
include one of the next vertices enumerated up to \(H\).
Multiplications that would already reach the strict
upper target are discarded.

On the repeated side the lower target for the simple
vertices is \(T_R/(1+257^{-1024})\). On the binary side
it is \(T_B/(1+2^{-f})\), where \(f=\lfloor\log_2(257^u)\rfloor\).
Indeed the simple binary abundance is \(T_B/(1+2^{-a})\),
and its 2-adic cost \(a-f\) is nonnegative. The sharper
lower target is used in particular for \(u=186\), where
\(f=1489\) and the binary search at cutoff 4840 exhausts
in 439 states.

The binary side excludes \(186,364,391,1253,1600,1778,2098\) in their
applicable prefixes. The repeated side excludes
\(312,320,569,577,703,845,933,1075,1201,1209,1458,2125,2142\).
Together with the earlier exclusions this gives
\(u\ge2169\) throughout the three-prefix branch. The
next candidate \(u=2169\) occurs only in the 4,840 prefix.

### Excluding every transfer exponent through 3500

The same verifier excludes every transfer exponent in
\(2169\le u\le3500\). The static partition test leaves
the following allocations in that interval.

| Prefix cutoff | Excluded on the binary side | Excluded on the repeated side |
|---|---|---|
| 5,056 | | 3192, 3378 |
| 4,840 | 3192 | 2169, 2489, 2987, 3378 |
| 3,528 | 2667, 2809, 3334, 3422 | 2489, 3014, 3031, 3378 |

For \(u=2169\), the repeated-side prefix is
\(\{3,5,19,31,607\}\), with available children 31 and
607. The repeated-side verifier exhausts this allocation
in 4,642 states. Its largest horizon is
18,736,596,505,459,687,132. The previous \(2^{60}\)
guard stopped before reaching that horizon; the new
\(2^{66}\) guard allows the same exact search to finish.
This closes every \(u\le3500\).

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

## A finiteness criterion from the primitive successors

Suppose \(a=8m\) with \(m>1\) odd. Let \(Q=\Phi_{16m}(2)\).
The exponent \(a\) is bounded under the following three uniform
bounds: the number of distinct prime factors of \(m\), the number
of prime factors of \(Q\) counted with multiplicity, and the set of
odd prime divisors of \(q+1\) for every prime \(q\mid Q\). The
valuations at those odd primes can be arbitrary. The argument
assumes \(v_2(q+1)=1\) for each \(q\mid Q\).

To prove this, put

\[
 U=\prod_{\substack{d\mid m\\\mu(m/d)=1}}(2^{8d}+1),
 \qquad
 V=\prod_{\substack{d\mid m\\\mu(m/d)=-1}}(2^{8d}+1).
\]

The cyclotomic factorisation gives \(U=VQ\). Expand each
occurrence of \(q\mid Q\) in \(Q\) as \((q+1)-1\).
In the uncollected identity \(U-VQ=0\), all terms are
signed units supported on 2 and the bounded set of odd primes.
The first two bounds ensure a bounded number of terms.

The term from \(U\) choosing \(2^{8d}\) in every factor
is \(2^L\), where \(L=8\sum_{\mu(m/d)=1}d\).
Select a minimal vanishing subsum containing that term.
It contains a negative term \(T\), which necessarily came
from \(VQ\) since every term of \(U\) is positive.
Divide by \(2^L\) and move the selected \(U\) term to the right.
The resulting signed unit equation has a fixed right side
and no nonempty vanishing subsum among the terms on the left.
The [Evertse–Schlickewei–Schmidt theorem](https://annals.math.princeton.edu/2002/155-3/p04)
therefore gives only finitely many possible ratios \(T/2^L\).

Write \(L'=8\sum_{\mu(m/d)=-1}d\) and let \(M\) bound the
number of occurrences of prime factors of \(Q\).
Every term of \(VQ\) has 2-adic valuation at most \(L'+M\),
since each selected \(q+1\) costs one unit. In particular

\[
 -v_2(T/2^L)\ge L-L'-M=8\varphi(m)-M.
\]

Thus \(\varphi(m)\) is bounded. For odd \(m\) one has
\(\varphi(m)\ge\sqrt m\) by multiplying
\(p^{j-1}(p-1)\ge p^{j/2}\) over its prime powers.
This bounds \(m\) and hence \(a\).

**Application to PR 97040 when \(Q\) is prime.**
If \(v>0\) in \(Q+1=2\cdot257^v c\), the residue modulo
257 forces \(m\) to be a prime power. Therefore a uniform
cutoff on the ordinary primes in \(c\), valid simultaneously
for every \(v\), implies a bound on \(a\) in this case by the
criterion with \(M=1\). If \(v=0\), squarefreeness and the same
cutoff bound \(c\) and therefore \(Q\), which has order \(2a\)
for the base 2 in this branch. A single cutoff uniform in
\(v\) would therefore suffice on the whole prime-valued
subcase. The PR's remaining child-prime question asks for a
cutoff for each fixed \(v\), so the distinction matters.

## Ordinary children in the squarefree seed layers

Still in the sole-\(257\) branch, write \(a=8m\), with \(m\)
odd and \(257\nmid m\). Every squarefree divisor \(d>1\) of
\(m\) forces an ordinary child of a seed prime in its layer
\(Q_d=\Phi_{16d}(2)\). The child primes obtained from different
layers are distinct.

In fact \(Q_d=\Phi_d(-256)\), and for \(d>1\) the constant
and linear coefficients of \(\Phi_d(X)\) are 1 and
\(-\mu(d)\), by expanding the cyclotomic product at zero.
Therefore

\[
 Q_d\equiv1+256\mu(d)\equiv257\pmod{512}.
\]

The seed contains the product of the \(Q_d\) over all
divisors \(d\) of \(m\), with \(Q_1=257\). Because the
257-adic valuation of the seed is one and all other seed
primes are simple, the \(Q_d\) for \(d>1\) are squarefree,
pairwise coprime and coprime to 257. For any \(q\mid Q_d\),
the order of 2 modulo \(q\) is \(16d\). Indeed, a prime in a
cyclotomic value either has the stated order or divides its
index and already divides a lower layer. The latter is
excluded by the squarefree seed. Equivalently, take the least
odd \(d_0\) such that \(q\mid 2^{8d_0}+1\). Then
\(d_0\mid d\), and \(q\) divides \(Q_{d_0}\) by minimality.
Coprimality of the seed layers gives \(d_0=d\).
Since the seed exponent is \(8\) times an odd integer,
this means the exact order is \(16d\).

In particular \(v_2(q+1)=1\). If \(q\) has no ordinary
child, its successor has the form \(q+1=2\cdot257^v\),
which gives \(q\equiv1\pmod{512}\). If all the primes in
\(Q_d\) had this form, their product would also be 1 modulo
512, contradicting the layer residue. Thus each squarefree
layer \(d>1\) has a seed prime with an ordinary child.
Each such child has a unique supplier, and it is outside
the seed because it is already supplied by the corresponding
seed prime.

There is a stronger bound on the 2-adic cost. In the simple
forest of any layer, replace each vertex recursively with
the positive integer
\(w^*=2^{k_w}\prod_z z^*-1\), where \(k_w=v_2(w+1)\)
and the product runs over its simple children. This drops
the factor \(257^h\) from the true successor. Because
\(2^{k_w}257^h\equiv2^{k_w}\pmod{512}\), the replacement
preserves each vertex modulo 512. If the subtree has
total cost \(C_w\), induction gives \(1\le w^*<2^{C_w}\).
Multiplying the replacements of all its roots, a
nontrivial squarefree layer of cost \(C\) has a positive
root product congruent to 257 modulo 512 and less than
\(2^C\). It therefore costs at least nine.

The layer forests are disjoint because simple vertices
have unique suppliers. Every other divisor layer \(d>1\)
has a nonempty forest and costs at least one. Writing
\(\omega(m)\) for the number of distinct prime factors
and \(\tau(m)\) for the number of positive divisors yields

\[
 a-\lfloor u\log_2 257\rfloor
 \ge 8(2^{\omega(m)}-1)+\tau(m)-1.
\]

A uniform finite set of allowed children for the squarefree
layers alone would bound \(\omega(m)\). Combined with a
uniform bound on the number of prime factors of the top
layer and a uniform finite set of allowed odd factors of
the top-layer shifts, this gives finiteness by the preceding
criterion.

The same cost bound holds for a sole repeated Fermat
prime \(r=2^s+1\), with \(s\ge2\) a power of two, when
\(a=sm\) and \(m\) is odd and coprime to \(r\). In place
of 512 use \(2^{s+1}\), so the nontrivial squarefree
layers have root product congruent to \(1+2^s\) and cost
at least \(s+1\). If the total binary transfer is \(r^u\),
the resulting inequality is

\[
 a-\lfloor u\log_2r\rfloor
 \ge s(2^{\omega(m)}-1)+\tau(m)-1.
\]

## Exact rounding across the binary seed layers

In the sole Fermat case of the preceding section put
\(\lambda=\log_2(1+2^{-s})\). For a divisor \(d>1\) of \(m\),
write \(g_d=\log_2 Q_d-s\varphi(d)\), and let \(h_d\) be the
total valuation at \(r\) from successors of simple vertices
in the layer forest. Then \(\sum h_d=u-1\), since the seed
itself contributes one. The Möbius product gives

\[
 g_d=\sum_{b\mid d}\mu(d/b)\log_2(1+2^{-sb}).
\]

The sign of \(g_d\) is \((-1)^{\omega(d)}\), the coefficient
at the first nonzero term \(b=d/\operatorname{rad}(d)\).
The geometric tail after any one term of this series is
strictly smaller than that term in absolute value. Indeed
\(\log(1+x)\le x\) and \(\log(1+x)\ge x/(1+x)\), while
the terms in the tail have base powers bounded by the
geometric progression with ratio \(2^{-s}\).
The coefficient at the second nonzero term, obtained by
multiplying the first index by the least prime dividing \(d\),
has the opposite sign. Its geometric tail is smaller than
that term in absolute value, so \(|g_d|<\lambda\).
The correction to \(\mu(d)\lambda\) uses only indices at
least 3. Its absolute value is bounded by the geometric sum
\(2^{-3s}/((1-2^{-s})\ln 2)\). In the sole-257 branch \(3\nmid m\),
since an index divisible by 3 supplies the seed prime 97 and
hence \(7^2\). Here every index in the correction is at least 5.
Summing from 5 gives the sharper estimate used below:
\[
 |g_d|<\lambda,\qquad
 |g_d-\mu(d)\lambda|<\log_2(1+2^{-3s}).
 \tag{2}
\]

The layer forest abundance is \(2^{C_d}r^{h_d}/Q_d\),
where \(C_d\) is its 2-adic cost. This abundance lies
strictly between 1 and 2. Hence

\[
 C_d=s\varphi(d)-s h_d+\lceil g_d-\lambda h_d\rceil.
\]

Let \(P\) count the layers with \(g_d>0\), and let \(P_0\)
count those with \(g_d>0\) and \(h_d=0\). For \(h_d>0\)
put \(k_d=\lfloor\lambda h_d-g_d\rfloor\), a nonnegative
integer by (2), and put \(k_d=0\) if \(h_d=0\).
Summing the costs and using
\(\sum_{d\mid m,d>1}\varphi(d)=m-1\) gives the exact identity

\[
 \sum_{d>1} k_d=\lfloor u\lambda\rfloor+P_0.
 \tag{3}
\]

An uncharged positive layer has abundance \(2^{1-g_d}\),
which exceeds \(2^{1-\lambda}\). Two such layers would have
product exceeding 2, so \(P_0\le1\). Moreover the abundance
of the entire binary forest is \(2^{\{u\lambda\}}\). Thus
\(P_0=1\) requires \(\{u\lambda\}>1-\lambda\).

For \(r=257\), one has \(\lambda<1/177\). A layer with
\(k_d>0\) costs at least \(177 k_d\) units of \(h_d\),
since \(k_d\le\lambda h_d-g_d<\lambda(h_d+1)\).
If \(g_d>0\) and \(h_d>0\), there is an extra unit:
\(h_d\ge177 k_d+1\). Therefore

\[
 P+176P_0\le u-1-177\lfloor u\lambda\rfloor.
 \tag{4}
\]

In particular, \(u\ge186\) forces at least one individual
layer to supply 177 units. All the surviving values
\(u\le1024\) in the table above have right side less than
176, so every positive layer must contribute at least one
unit of indirect valuation in each of those cases.

### Negative layers that must be charged

Every squarefree layer with \(\mu(d)=-1\) must be charged.
If it were pure, its abundance would be \(2^{-g_d}<1+1/256\)
by (2), so all its vertices would exceed 256. Its natural
log abundance would also satisfy

\[
 -g_d\log 2>\log(1+1/256)-\log(1+1/256^3)
 \ge \frac1{257}-\frac1{256^3}.
\]

All terminals would be Mersenne primes with odd exponents.
The first exponent above 8 gives \(2^9-1=511\), which is
composite. The terminal-path bound, summed over all odd
exponents at least 11 as in the
[Mersenne terminal proof](erdos1052-seed-and-mersenne.md#an-odd-multiple-of-the-binary-exponent-forces-a-mersenne-terminal),
would give a log abundance at most
\(2/[3\cdot256(1-1/512)]\), strictly below the lower bound.
Thus among all nontrivial squarefree layers at most one
may be uncharged, and it must have positive Möbius sign.

Suppose \(d=\ell^j\) and set \(A=8\ell^{j-1}\). A pure layer,
meaning \(h_d=0\), would have cost \(8\varphi(d)=A(\ell-1)\)
and abundance

\[
 \frac{2^{A(\ell-1)}}{Q_d}=\frac{1+2^{-A}}{1+2^{-A\ell}}.
\]

Its terminal primes are all Mersenne primes, since the
forest has neither repeated-prime return nor any simple
children at a terminal. The terminal-path estimate in the
[Mersenne terminal proof](erdos1052-seed-and-mersenne.md#an-odd-multiple-of-the-binary-exponent-forces-a-mersenne-terminal)
uses only this abundance identity and the pure descending
forest. It therefore applies directly to the layer and
forces \(2^{A+1}-1\) to be a terminal prime.
In particular every prime-index layer must be charged,
since \(A=8\) there and \(2^9-1\) is composite.

An index prime \(\ell=3\) is impossible in the sole-257
branch. It would put the prime 97 from \(2^{24}+1\) in
the seed, and \(97+1\) would supply \(7^2\). For the remaining
\(\ell\ne3\), a prime-power layer must be charged whenever
\(\ell^{j-1}\equiv1\pmod3\), since \(A+1>3\) would be
divisible by 3. Let \(M\) count these mandatory prime-power
layers together with the squarefree layers of negative
Möbius sign, counting each layer once. They all have \(g_d<0\).
The bound \(h_d\ge177 k_d\) already counts their mandatory
unit if \(k_d>0\), and at most \(\sum k_d\) of them can
have \(k_d>0\). The remaining mandatory layers each cost
at least one, in addition to the positive layers counted
in (4). Consequently

\[
 P+M+175P_0\le u-1-176\lfloor u\lambda\rfloor.
\]

At \(u=186\) the right side is 9. Since
\(P+M\ge2^{\omega(m)}-1\), the
least surviving transfer allows at most three distinct
prime divisors of \(m\).

### Concentration at the candidate transfer \(u=889\)

Here \(\lfloor889\lambda\rfloor=5\), and (4) gives \(P_0=0\).
The lower thresholds for \(k_d=j\), \(1\le j\le5\), are

\[
 h_d\ge N_j+\mu(d),\qquad
 (N_1,N_2,N_3,N_4,N_5)=(178,356,534,712,889).
 \tag{5}
\]

For each \(j\) the two inequalities
\(2^{(N_j-1)\lambda}(1+2^{-24})<2^j
<2^{N_j\lambda}/(1+2^{-24})\) are exact rational
comparisons. In particular (2) gives (5).

Start by charging one unit to each of the \(P\) positive
layers. A layer with \(k_d=j>0\) then costs at least
\(178j\) additional units, with at most one saving if it is
a negative squarefree layer or a positive nonsquarefree
layer, and one more saving if \(j=5\). There are at most
\(P+1\) layers of the two types that can save a unit:
among the squarefree divisors other than 1 there is one
more negative layer than positive layer. Thus if the five
units of \(k_d\) are split among layers, the total charge is
at least \(P+890-(P+1)=889\). Only \(u-1=888\) units are
available.

A single layer must therefore have \(k_d=5\). It can save
at most two units, so the total charge is at least
\(P+888\). This forces \(P=0\), which means \(m=\ell^j\)
for an odd prime \(\ell\), and the unique squarefree
layer \(d=\ell\) supplies all 888 indirect units.
If \(j>1\) the top layer is consequently pure, so the
least primitive seed prime in PR 97040 has \(v_{257}(q+1)=0\)
in that slice.

In fact \(j\le2\). For \(1\le t<j\), remove the forests
for \(d=\ell^{t+1},\ldots,\ell^j\) and replace \(a\) by
\(a_t=8\ell^t\). Each removed layer has \(h_d=0\) and
\(g_d<0\), so its cost is \(8\varphi(d)\) and its root
product is exactly the seed factor removed. The removed
forests have no suppliers into the retained set and no
external suppliers other than their seed factors. The
sum of their costs is \(a-a_t\). The odd valuation
identities for the retained primes and the 2-adic
identity therefore still hold at \(a_t\). This produces
unitary perfect numbers with the same repeated core at
each binary exponent \(8\ell^t\), \(1\le t\le j\).

Since all layers after \(d=\ell\) are pure, the prime-power
test above rules out \(j\ge3\) by taking \(d=\ell^3\).
If \(j=2\), \(\ell\equiv2\pmod3\) is necessary, and
\(2^{8\ell+1}-1\) must itself be prime. The finite argument
below excludes the transfer without requiring these restrictions.

## Terminal collisions between pure layers

For a negative layer \(g_d<0\), put \(b=d/\operatorname{rad}(d)\)
and \(x=2^{8b}\). The leading term of \(g_d\) is
\(-\log_2(1+1/x)\). The next term has the opposite sign and
starts at an exponent at least three times as large.
The geometric-tail argument in (2) then gives, for a pure layer,

\[
 \log(1+1/x)-2/x^3<\log(2^{-g_d})<\log(1+1/x).
\]

Every vertex of this pure layer exceeds \(x\). Its log
abundance exceeds \(1/(x+1)-2/x^3>99/(100x)\).
All terminals are Mersenne primes. Apart from the candidate
terminal \(M=2x-1\), their exponents are odd and at least
\(8b+3\). Summing the terminal-path estimates bounds their
log contribution by \(1/[3x(1-1/(4x))]<334/(1000x)\).
It follows that \(M\) must be a terminal prime.

The contribution of \(M\) alone is less than
\(1/M<502/(1000x)\), so it must have a simple parent \(p\).
If \(p+1\ge8M\), the path above \(M\) adds at most
\(2/(8M-2)<126/(1000x)\). Even together the three upper
bounds would fall short of \(99/(100x)\). Therefore
\(p+1\) is \(2M\), \(4M\) or \(6M\). The middle value
makes \(p\) divisible by 3. The last makes \(p\equiv2\pmod3\),
giving a second simple supplier of 3 alongside 5.
Hence the parent is \(p=2M-1=4x-3\).

Two pure negative layers with the same \(b\) are impossible:
both require the same terminal, and the forests are disjoint.

Let \(B(m)\) count the divisors \(b\) of \(m/\operatorname{rad}(m)\)
with \(b\equiv2\pmod3\) that are not perfect cubes. Each
pure negative layer uses a distinct such divisor. Indeed
\(8b+1\) must be prime and \(3\nmid m\). If \(b=z^3\), then
\(8b+1=(2z)^3+1\) is composite. One can further screen
the parent \(2^{8b+2}-3\), which is divisible by 11 whenever
\(b\equiv2\pmod5\). The exponent \(8b+1\) is itself
divisible by 5 whenever \(b\equiv3\pmod5\).

The [exact arithmetic verifier](erdos1052-r257-binary-transfer.py)
excludes every \(b<1000\). For each eligible exponent it
finds a proper divisor of the terminal or parent, or a
base-3 Fermat witness for one of them. Thus if
\(m/\operatorname{rad}(m)<1000\) the bound below holds with
\(B(m)=0\), and the \(u=889\) possibility \(m=\ell^2\)
requires \(\ell\ge1000\) and \(\ell\equiv1\) or \(4\bmod5\).

At most \(B(m)\) negative layers can be pure. Each of the
\(P-P_0\) charged positive layers spends at least one unit
in addition to \(177k_d\), as in (4). Of the charged negative
layers, at most \(\sum k_d\) already have their mandatory
unit counted in \(177k_d\). Using (3) and \(\sum h_d=u-1\)
therefore gives

\[
 \tau(m)-B(m)+175P_0\le u-176\lfloor u\lambda\rfloor.
 \tag{6}
\]

The [negative-layer certificate](erdos1052-pure-prime-square.md)
gives the stronger bound with \(B(m)=0\) for every \(m\) in
the sole-257 branch. It requires \(315\mid b\) for any
pure negative layer, whereas \(3\nmid m\). In particular
\(\tau(m)+175P_0\le u-176\lfloor u\lambda\rfloor\) holds
without any squarefreeness or size condition on \(m\).

At most half the divisors of \(m/\operatorname{rad}(m)\)
are \(2\bmod3\). The signed sum of their residues modulo
3 factors into sums over prime exponents. For a prime
\(2\bmod3\) the sum is alternating from 1 and equals 0
or 1. All the other factors give positive sums.
Thus \(\tau(m)\le2(u-176\lfloor u\lambda\rfloor)\). If
\(m\) is squarefree, then \(B(m)=0\) and the bound holds
without the factor of two.

At \(u=186\), (6) gives \(\tau(m)-B(m)\le10\).
If \(m\) has three distinct prime divisors, it must be
squarefree: exponents \((1,1,2)\) already give
\(\tau(m)-\lfloor\prod_i e_i/2\rfloor=11\), where
\(e_i\) are the prime exponents of \(m\).
With two prime divisors the possible nondecreasing
exponent pairs are \((1,1),(1,2),(1,3),(1,4),(2,2),(2,3)\).
In particular \((1,5)\) has at most one admissible \(b\):
only the odd exponents 1 and 3 could give \(2\bmod3\),
and exponent 3 gives a cube. With one prime divisor,
the exponent is at most 14. At exponent 15 the only
candidates among \(b=\ell^f\) have \(f\in\{1,5,7,11,13\}\),
giving \(\tau(m)-B(m)\ge16-5=11\).
These counts also exclude larger exponent vectors since
any new admissible \(b\) is a distinct new divisor of \(m\).
If \(m=\ell^j\) and \(\ell\equiv2\) or \(3\bmod5\), each
eligible \(b=\ell^f\) would have odd \(f\) and would also
be \(2\) or \(3\bmod5\). Neither residue allows a pure
negative layer, so in this case \(j\le9\).

## Exclusion of transfer exponent 889

Write \(T=257^{889}/2^{\lfloor\log_2(257^{889})\rfloor}\) for
the abundance of the entire binary group. The simple
vertices alone have abundance \(T/(1+2^{-a})\).
The binary cost \(a-\lfloor\log_2(257^{889})\rfloor\)
is nonnegative, so \(a\ge32\). Use
\(L=T/(1+2^{-32})\) as a lower bound on the simple
abundance. The exact comparison
\(T<1+1/6433\) forces every binary simple prime to exceed
6433. By the three prefix restrictions, 5 supplies 3 and
19 supplies 5. Since both are simple, no binary prime can
supply either. In particular each binary prime \(p\)
satisfies \(p\equiv1\pmod3\) and \(5\nmid p+1\).

A terminal of this forest has \(p+1=2^k257^h\), with
\(k\ge1\) and \(h\ge0\). With a cutoff of 12,000,000,
trial division leaves exactly these possible terminals up
to the cutoff:

\[
 8191,\ 16447,\ 131071,\ 263167,\ 524287,\ 528391,\ 2113567.
\]

For each \(h=0,1,2\) let \(S_h\) be the first \(2^k257^h\)
with \(S_h-1\) above the cutoff. The log abundance of any
path starting at a terminal is at most \(2/(p-1)\).
Summing over all the potential terminals above the cutoff
bounds their path contributions by

\[
 E=\sum_{h=0}^{2}\frac{4}{S_h-2}
   +\frac{2\cdot257}{(257-1)(257^3-1)}.
\]

The first sum bounds the geometric tails for \(h\le2\).
For larger \(h\), summing over all \(k\ge1\) first gives
at most \(2/(257^h-1)\) at each \(h\), followed by another
geometric bound. Terminal paths cover the forest, with
overlaps only increasing the bound. Without 8191 their
total is less than \(1-1/L\le\log L\), by exact rational
comparison of \(E\) plus the six remaining path bounds.
Thus 8191 must occur. Its abundance together with that of
16447 already exceeds \(T\), so 16447 is absent.

For \(q=8191\) or \(131071\), any parent with \(p+1<32q\)
can have no other odd child or factor of 257. It therefore
has \(p+1=2^kq\). The only admissible multipliers below 32
are 2 and 8, since even \(k\) would give another supplier
of 3. For \(q=8191\), the multiplier 2 exceeds the remaining
abundance and \(8q-1\) is divisible by 7. For \(q=131071\),
\(2q-1\) and \(8q-1\) are divisible by 11 and 13,
respectively. Thus the path after 8191 adds at most
\(2/(32\cdot8191-2)\), and the whole path from 131071 adds
at most \(1/131071+2/(32\cdot131071-2)\).

After accounting exactly for the factor \(8192/8191\),
use these two bounds, the generic path bounds for the four
other small terminals, and \(E\). Their sum is less than
\(1-(8192/8191)/L\) by exact rational comparison, whereas
that expression is a lower bound on
\(\log(L/(8192/8191))\). This is the final contradiction.
The [verifier](erdos1052-r257-binary-transfer.py) checks
both rational comparisons and the terminal list.

## Bounding prime factors of the binary index

Write \(a=8m\) and let \(L\) count the prime factors
of \(m\) exceeding \(K\log(2u)\), where \(K\) is a
sufficiently large effective constant. In the sole-257
branch,

\[
 L=O(\log\log(3u)),\qquad
 \omega(m)=O\!\left(\frac{\log(2u)}{\log\log(3u)}\right),
 \qquad \Omega(m)=O((\log(2u))^2).
\]

Here \(\omega\) counts distinct primes and \(\Omega\)
counts them with multiplicity.

Take a squarefree divisor \(d\) that is a product of an odd
number of these primes. The log abundance of its simple
forest is

\[
 \log A_d=(C_d-8\varphi(d))\log 2+h_d\log r
            -\sum_{c\mid d}\mu(d/c)\log(1+256^{-c}),
 \qquad r=257.
\]

Here \(C_d\) is its dyadic cost and \(0\le h_d\le u-1\)
is its return at \(r\). The \(c=1\) term contributes
\(+\log(r/256)\) to \(\log A_d\), since \(\mu(d)=-1\).
Writing \(\ell_d\) for the least prime of \(d\), the other
terms have total absolute value at most
\((256/255)256^{-\ell_d}\). Therefore \(\log A_d\)
differs by at most this amount from

\[
 \Lambda_d=(C_d-8\varphi(d)-8)\log 2+(h_d+1)\log r.
\]

This form is nonzero by unique factorisation, since
\(h_d+1>0\). Both coefficients are \(O(u)\) by
\(0<\log A_d<\log 2\) and the bounded divisor sum above.
[Matveev's theorem, Corollary 2.3](https://www.mathnet.ru/eng/im314)
gives \(|\Lambda_d|\ge c_0(2u)^{-C_0}\) for fixed effective
positive constants. With \(K\) large enough, the error is
less than half this lower bound. Positivity of \(\log A_d\)
then gives \(\log A_d\ge (c_0/2)(2u)^{-C_0}\).

The [terminal tail estimate](#counting-small-layer-deficits-using-logarithms)
is \(O(\log(2X)/X)\). Taking \(X\) to be a sufficiently
large constant times \((2u)^{C_0+2}\) forces a terminal at
most \(X\) in each of these layers. The layers are
disjoint by the unique supplier property. Terminals
have the form \(2^b r^h-1\), with \(b\ge1\) and
\(h\ge0\), so at most \(O((\log(2u))^2)\) of them are
available below \(X\). For \(L\ge1\) there are
\(2^{L-1}\) odd subsets, proving the bound on \(L\).
The prime-counting bound \(\pi(x)=O(x/\log x)\) applied
to the primes below the threshold gives the bound on
\(\omega(m)\). Equivalently, for sufficiently large
\(\omega(m)\), the transfer exponent satisfies
\(u\ge\exp(c\,\omega(m)\log\omega(m))\) for an
effective constant \(c>0\).

To count multiplicities, consider any layer with
\(b=d/\operatorname{rad}(d)\ge K\log(2u)\).
Every nonzero term in the Möbius divisor sum has
\(c\ge b\), so the entire sum is \(O(256^{-b})\).
The main form is now
\((C_d-8\varphi(d))\log 2+h_d\log r\).
It is nonzero if \(h_d>0\). If \(h_d=0\) and the
divisor sum is positive, a zero main form would
give negative log abundance, which is impossible.
The same Matveev and terminal estimates therefore
give \(O((\log(2u))^2)\) such layers satisfying
either condition.

For each \(\ell\mid m\) and each odd \(j\le v_\ell(m)\),
the [prime-power layer](#negative-layers-that-must-be-charged)
\(d=\ell^j\) has \(h_d>0\), since \(3\nmid m\) and
\(\ell^{j-1}\equiv1\pmod3\). There are
\(O(1+\log\log(3u))\) odd \(j\) per prime with
\(\ell^{j-1}<K\log(2u)\). The bound on \(\omega(m)\)
gives \(O(\log(2u))\) such exceptions in total.
All the remaining odd indices are among the counted
layers. At least half the indices up to each
\(v_\ell(m)\) are odd, proving the bound on \(\Omega(m)\).

The same bounds also give
\[
 \tau(m)\le
 \exp\!\left(O\!\left(\frac{\log(2u)}{\log\log(3u)}\right)\right).
\]
For any fixed \(b=d/\operatorname{rad}(d)\), the divisors
\(d\) with this value contain each prime of \(b\) to
one more than its exponent in \(b\). Every other prime
of \(m\) can occur to exponent zero or one. If some prime
of \(m\) is absent from \(b\), exactly half the possible
\(d\) have positive Möbius sign. At large \(b\) all these
form positive divisor sums, so by the previous estimate
the total number of layers in these classes for large \(b\) is
\(O((\log(2u))^2)\). For small \(b\) there are
\(O(\log(2u))\) possible integers \(b\), each with at
most \(2^{\omega(m)}\) layers. Now fix one prime
\(\ell\mid m\) when \(m>1\). All
\(\tau(m)/(v_\ell(m)+1)\) divisors omitting \(\ell\)
are in the classes just counted. Since
\(v_\ell(m)\le\Omega(m)\), the displayed bound follows.

The terminal count also applies with a local charge cutoff
\(H\ge1\). Among layers with \(h_d\le H\), the coefficients
of each form above are \(O(H)\), so the corresponding
threshold can be reduced to \(K\log(2H)\) and the count to
\(O((\log(2H))^2)\). Layers with \(h_d>H\) number at most
\(\lfloor (u-1)/(H+1)\rfloor\), since their charges are
disjoint.

These estimates control the number of layers at fixed
transfer. Individual prime indices can still grow.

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

### A bound for a single binary path at fixed transfer

Fix \(u\) and suppose that the whole binary-origin
simple forest is one nonempty path. Then \(a\) is
effectively bounded. Write the path from terminal to
root as \(p_0,\ldots,p_n\), with
\(p_i+1=M_i p_{i-1}\) and \(M_i=2^{b_i}r^{h_i}\),
\(b_i\ge1\), for \(i\ge1\). Since the seed contributes
one unit at \(r\), \(\sum_i h_i\le u-1\).

For sufficiently large \(a\), the path abundance
\(T_B/(1+2^{-a})\) is at least
\(A_0=2T_B/(T_B+1)>1\).
The inequality \(p_i-1\ge2^i(p_0-1)\) and the
geometric telescoping product bound the abundance
by \((p_0+1)/(p_0-1)\). Thus the terminal satisfies
\(p_0\le(A_0+1)/(A_0-1)\).

Put \(D_j=\prod_{i=1}^{j}M_i\), \(D_0=1\), and
\(S_j=\sum_{i=1}^{j}1/D_i\). The recurrence gives
\(p_j=D_j(p_0-S_j)\), and the path abundance
telescopes to \((p_0+1)/(p_0-S_n)\). The binary
seed is \(r p_n=2^a+1\). Substituting it into the
abundance target gives
\[
 S_*:=p_0-\frac{p_0+1}{T_B}
   =S_n+\frac{1}{rD_n}.
\]
For any proper prefix of a solution,
\[
 \frac{1}{D_{j+1}}\le S_*-S_j
 \le \frac{2+1/r}{D_{j+1}}.
\]
The upper bound follows from \(M_i\ge2\) in the tail.
Each prefix has finitely many candidate next
multipliers and the interval is explicit.

An infinite tree of prefixes satisfying these bounds,
primality, and the total return bound would have an
infinite path by König's lemma. Its limit satisfies
\(S_* =\sum_{i\ge1}1/D_i\). Only finitely many
multipliers contain \(r\). After the last such
multiplier the remaining sum, rescaled by the
corresponding \(D_j\), is a binary expansion of a
rational number. Its ones occur at cumulative sums
of the remaining \(b_i\). Rational binary expansions
are eventually periodic, including the all-ones
alternative for dyadic rationals. Since there are
infinitely many ones, the gaps \(b_i\) are eventually
periodic too.

One period of the prime recurrence is an affine
map with a power of 2 as its multiplier. Modulo
the odd prime at the start of a period, the map
is a permutation. Some positive number of periods
returns to residue zero, giving a later prime
divisible by that smaller prime. This is impossible.
The tree is finite, so enumerating its bounded next
multipliers terminates and bounds the root and \(a\).

### Prime-index layers with bounded branching off a path

Fix \(u\) and a nonnegative integer \(K\). Suppose
that in every prime-index binary layer a path from
a terminal to its root contains all but at most
\(K\) simple vertices of that layer. Then \(a\) is
effectively bounded. The other binary layers can have arbitrary
branching. The argument applies the
[irrationality of infinite unary-chain abundance](erdos1052-one-terminal-chain.md#infinite-unary-prime-chains-have-irrational-abundance)
to a single cyclotomic layer.

Write \(a=8m\) and take a prime \(\ell\mid m\).
The layer from \(\Phi_{16\ell}(2)=(256^\ell+1)/r\)
has simple abundance
\[
 A_\ell=
 \frac{2^{C_\ell-8\ell}r^{h_\ell+1}}{1+256^{-\ell}},
\]
where \(C_\ell\) is its dyadic cost and \(h_\ell\) is
its charge at \(r\). Since \(h_\ell\le u-1\) and
\(1<A_\ell<2\), there are finitely many possible
numerators \(T=2^{C_\ell-8\ell}r^{h_\ell+1}\),
and each is a rational number greater than 1.

Fix one such \(T\). Enumerate the primes of the
layer in increasing order and mark which belong
to the path. For a finite prefix of abundance
\(A<T\), if the full abundance is at most
\((T+A)/2\), then \(T/(1+256^{-\ell})\le (T+A)/2\)
gives an explicit upper bound on \(\ell\).
Otherwise there is a next prime \(q\), and the
geometric path estimate and the \(K\) off-path
vertices give
\[
 \frac{T+A}{2A}<
 \left(1+\frac1q\right)^K\frac{q+1}{q-1}.
\]
This bounds \(q\) effectively, since the right side
decreases to 1. Every genuine solution is either
accounted for by one of the recorded bounds on
\(\ell\) or extends an enumerated prefix.

The tree keeps at most \(K\) primes marked off the
path. For the marked path, require consecutive
primes to satisfy the integer multiplier recurrence
above, and require at most \(K+u-1\) of those
multipliers to be other than powers of 2. Every
genuine solution satisfies the latter restriction.
At most \(u-1\) multipliers contain \(r\). An odd
factor distinct from \(r\) in any other multiplier
comes from an off-path child, and unique supply
permits at most \(K\) such edges.

An infinite branch would have next primes tending
to infinity, so the displayed bound forces its
total abundance to be \(T\). Its off-path abundance
is a finite rational product. Thus its infinite
path has rational abundance and its multipliers
are eventually powers of 2. The periodicity
argument above produces a composite prime term,
a contradiction. The tree is therefore finite and
its recorded bounds give an effective bound on
\(\ell\).

For each fixed \(\ell\), the prime-power layers at
\(d=\ell^j\) with odd \(j\) must be charged by the
[negative-layer obstruction](#negative-layers-that-must-be-charged).
Their disjoint charges sum to at most \(u-1\).
Thus the multiplicity of \(\ell\) in \(m\) is bounded
as well, completing the bound on \(a\).

The bound on an individual prime index only uses
the return budget of its own layer. Thus given a
bound \(H\) on \(h_\ell\) and a bound \(K\) on the
number of off-path vertices, the same finite tree
bounds \(\ell\) independently of the global transfer.

In particular, at fixed \(u\) a sequence of
prime-index layers with \(\ell\to\infty\) must have
an unbounded number of vertices outside even its
longest terminal-to-root path. With exactly two
terminals, both arms must grow without bound,
counting each arm up to their common vertex if
they meet.

### Both terminals are bounded at fixed layer return

Fix a bound \(H\) on the layer return and take one of
the finitely many rational targets
\(T=2^{C_\ell-8\ell}r^{h_\ell+1}>1\) of the prime-index
layer's abundance. Among finite unary prime paths
with at most \(H\) units of return and abundance
less than \(T\), there is an effective uniform gap
\(\delta>0\) below \(T\).

To find a gap, grow the tree of unary path prefixes,
starting with abundance \(A=1\). At a prefix of
abundance \(A<T\), retain a candidate next prime \(q\)
only if

\[
 \frac{q+1}{q-1}\ge\frac{T+A}{2A}.
\]

There are finitely many choices at each prefix.
If the test fails, the whole path starting at \(q\)
has abundance at most \((q+1)/(q-1)\), so any such
extension has abundance less than \((T+A)/2\).
Every infinite retained path would have its next
primes tend to infinity. The test then forces its
abundance to tend to \(T\). After finitely many
returns the path is pure, so its remaining abundance
is irrational by the periodicity argument above.
Since removing a finite prefix multiplies \(T\) by a
rational factor, this is impossible. The prefix tree
is finite, and the minimum of \((T-A)/2\) over its
prefixes gives \(\delta\).

In a two-terminal layer, take the arm from the smaller
terminal up to but excluding any merge. Its abundance
is at most \(T-\delta\). If the larger terminal is \(q\),
its arm contributes at most \((q+1)/(q-1)\). Any common
stem starts at the merge prime \(z\ge2q-1\), so it
contributes at most \((z+1)/(z-1)\le q/(q-1)\).
Even with the stem factor included, the total is at
most \(T-\delta/2\) for all sufficiently large \(q\),
with an explicit threshold. The actual abundance
\(T/(1+256^{-\ell})\) exceeds this bound once \(\ell\)
is large enough. This bounds both terminals effectively
for return at most \(H\) and sufficiently large \(\ell\).
For the remaining finitely many indices, every
terminal is below the corresponding seed product.
Together these give one effective bound for all
prime indices at a given layer return budget.

### A bound on the next gap of a limiting arm

Suppose a fixed-transfer sequence of two-terminal
prime-index layers with \(\ell\) tending to infinity
has two infinite limiting paths. Remove the finite
bottom prefixes up to the start of the eventual pure
paths, whose starting primes are \(p_0,q_0\). Put
\(X=\lim p_i/2^{S_i}\) and \(Y=\lim q_j/2^{T_j}\),
where \(S_i,T_j\) are the cumulative dyadic costs.
Then \(XY=R_0=2^J/r^m\) for integers \(J\) and \(m\ge1\).
Indeed, the two pure tail abundances are
\((p_0+1)/X\) and \((q_0+1)/Y\). Including the
finite prefixes, their combined numerator is
\(2^B r^H\) with \(H\le h_\ell\) along the sequence,
by telescoping the prime recurrences. The layer
target has odd part \(r^{h_\ell+1}\) after passing to
a subsequence with constant \(h_\ell\). A merge
and its upper stem, if present, tend to abundance
one, since the merge prime tends to infinity.

Let \(Z_i=R_0/(p_i/2^{S_i})\) and let
\(b_i=S_{i+1}-S_i\). For all sufficiently large
\(i\), the reduced fraction for \(Z_i\) has an even
numerator and denominator \(D_i=r^m p_i\), and
\(q_0-1<Z_i<q_0\). The geometric tail estimate gives
\(0<Y-Z_i\le C2^{-S_i-b_i}\) for a fixed \(C>0\).
Let \(N_i=\operatorname{ord}_{D_i q_0}(2)\).
The repeating binary block of \(q_0-Z_i\) of length
\(N_i\) ends in a one, since the block integer
\((q_0-Z_i)(2^{N_i}-1)\) is odd.
Its distance from any dyadic grid point at precision
\(N_i\) is at least \(1/(D_i2^{N_i})\).

If \(S_i+b_i>N_i+\log_2(CD_i)\), the first
\(N_i\) binary digits of \(q_0-Y\) therefore equal
that repeating block. The one in position \(N_i\)
requires a partner path prime
\(q_0+(2^{N_i}-1)Z_i\), by the pure path formula.
It is a multiple of \(q_0\) greater than \(q_0\),
which is impossible. Thus
\[
 S_i+b_i\le N_i+\log_2(CD_i).
\]
This rules out sufficiently large individual gaps,
regardless of the current gap on the other arm.
Both paths can still have infinitely many smaller
gaps.

### The last steps of two disjoint binary paths

Suppose the prime-index layer \(\ell\mid a/8\)
has exactly two disjoint paths. Their roots
\(P,Q\) satisfy
\(rPQ=2^{8\ell}+1\). Each is \(1\bmod16\),
because the order of 2 at each root has
2-adic valuation 4. The seed equation gives
\[
 PQ\equiv 257\pmod{512},
 \qquad v_2(PQ-1)=8.
\]

On either path, the upward recurrence is
\(p=2^b r^h q-1\), including the terminal step
with input \(q=1\). Since \(r\equiv1\pmod{256}\)
and \(b\ge1\), modulo 512 this is just
\(p\equiv2^b q-1\), regardless of the charge.
Let \(t_i\) count consecutive costs \(b=1\)
starting at root \(i\) and moving down the path.
If all costs on that path are 1, set \(t_i=\infty\).
After \(t_i\) unit costs,
\[
 P_i\equiv1+2^{t_i}(X_i-1)\pmod{512},
\]
where \(X_i\) is the vertex with the first
larger cost. If \(t_i<8\), its cost is at least 2,
so \(v_2(X_i-1)=1\) and
\(v_2(P_i-1)=t_i+1\). If \(t_i\ge8\), or
if there is no larger cost, \(P_i\equiv1\pmod{512}\).
In particular each \(t_i\ge3\).

If \(t_1\ne t_2\), their minimum must be 7,
by taking the valuation in
\[
 PQ-1=(P-1)+(Q-1)+(P-1)(Q-1).
\]
If \(t_1=t_2=t\), the same equation shows
\(t\le6\). At the two first larger costs,
\(X_i-1\equiv2\pmod8\) for cost 2 and
\(X_i-1\equiv6\pmod8\) for cost at least 3.
If the costs are both 2 or both at least 3,
the valuation is exactly \(t+2\), so \(t=6\).
If exactly one is 2, it is at least \(t+3\),
so \(t\le5\). In this last case, when both vertices
and their real children are above the small support,
the cost-2 vertex has odd positive return because
its charge plus its dyadic cost is odd by the
successor equation modulo 3.

If the two paths instead meet below a single seed
root, then \(P=(2^{8\ell}+1)/r\) has
\(v_2(P-1)=8\). The first seven unary vertices
down from this root have cost 1 if they exist.
If there is an eighth unary vertex, its cost
is at least 2. Indeed, the first larger cost
after \(t<8\) unit costs gives
\(v_2(P-1)=t+1\), and eight unit costs give
\(P\equiv1\pmod{512}\). If the merge is at depth
\(t\le6\) with children \(X,Y\), the merge
prime has cost 1 and \(v_2(XY-1)=7-t\).
This follows by writing the merge prime as
\(2r^hXY-1\) and using \(r^h\equiv1\pmod{256}\).
If the merge is at depth 7, its cost is at least 2.

### Combining the seed congruence with absent primes

Take a prime index \(\ell>5\). In the disjoint
two-path case, suppose both paths have at least
26 unary edges from the roots, with all vertices
on these edges above 223. At least one of those
edges returns valuation at 257. If instead both
paths have 28 such edges
with at most one unit of return in total across
them, then \(\ell\equiv11\pmod{15}\).

Each root has dyadic cost 1 because it is
\(1\bmod16\). The successor equation modulo 3
forces \(b+h\) odd on these paths. With at most
one unit of return, both root edges are therefore
uncharged. Since \(PQ\equiv1\pmod5\), both roots
are \(1\bmod5\). Indeed, an uncharged root edge
with cost 1 can reach only 1 or 3 modulo 5:
its child cannot be 0 or 4 because 19 supplies 5.
At every preceding step, \(r\equiv2\pmod5\)
and the only way to reach 1 with \(b+h\) odd
and an eligible child is from residue 1 with
\(b+h\equiv1\pmod4\).

Every examined prime avoids residues 0 and
\(-1\) modulo 7, 11 and 13. Only 223 supplies
7, while 11 and 13 are absent in the three
support configurations. The verifier combines
these restrictions with the low binary bits.
After a prefix the root is \(2^S r^H q-C\), where
\(S,H\) are the costs seen and \(q\) is the
current prime. A next edge updates \(C\) by
\(2^S r^H\). If it uses up the binary precision,
the root residue is fixed and the verifier keeps
all compatible residues modulo the auxiliary prime,
even if the unseen part could shrink that set.
All other edges are enumerated with their allowed
cost and return. Pairing root residues uses
\(rPQ\equiv1\pmod{2^N}\), the visible total
return budget, and the three values of \(rPQ\)
modulo 7, 11 and 13 determined by \(\ell\bmod15\).
At \(N=26\) the zero-return budget has no
compatible pair. At \(N=28\) the one-unit budget
leaves only index class 11 and the unordered pair
\((29476737,64944001)\) of root residues. To lift
one bit, try both lifts of one root and take the
other root to be its inverse times \(r^{-1}\).
The visible cost \(b=v_2(p+1)\) fixes \(h\) under
the one-unit budget because \(b+h\equiv1\pmod4\).
After division by \(2^b r^h\), continue with
\(b\) fewer bits. There is no surviving pair at
precision 33.

The verifier also checks the larger return budget
of ten without assuming that both roots are 1
modulo 5. Their product is still 1 modulo 5, so
their residues are \((1,1)\), \((2,3)\) or \((3,2)\).
Start with both possible root residues 1 and 17
modulo 32 and lift one bit at a time. At each
visible edge the decoder tries all returns \(h\) in
budget with \(b+h\) odd and calculates the child
residue modulo 5 from
\[
 q\equiv(p+1)2^{-(b+h)}\pmod5.
\]
It keeps residues 1, 2 and 3. It transports the
allowed residues modulo 7, 11, 13, 17 and 31 from the
deepest visible node up each path, applying the
seed product tests to a common class of \(\ell\)
modulo 15. Those moduli all divide \(2^{120}-1\).
A visible vertex cannot be zero modulo any of
them since it exceeds 223. A residue of minus
one would force another odd factor of the
successor, since the unary child also exceeds
223 and the repeated base is 257. Even the
deepest visible vertex has a unary step left,
as each decoded edge uses at least one bit
and the decoder stops with at least one bit.
When the remaining binary precision
hides the next cost, the decoder leaves that edge
unexamined. This only enlarges the candidate set.
The \((2,3)\) mode exhausts by precision 47 and
the \((1,1)\) mode by precision 85.
Thus, for \(\ell>10\), if the first 85 edges of both
arms are unary and their vertices exceed 223,
they must return at least eleven units altogether.
Such layers are disjoint, so there can be at most
\(\lfloor (u-1)/11\rfloor\) of them.

At fixed \(u\), both arms grow without bound as
\(\ell\) increases in the two-terminal case. Their
primes grow at least geometrically up each arm.
Thus, for all sufficiently large \(\ell\) at fixed
\(u\), disjoint arms satisfy the size and length
conditions of these residue tests.

There is a shorter restriction for one seed root
above a merge. Its unary stem cannot start with
eleven uncharged edges all of whose vertices
exceed 19. The binary digits of \(-1/r\) modulo
\(2^{20}\) are ones at positions 0 through 7
and 16 through 19. The unary recurrence makes
the gaps between consecutive positions precisely
the dyadic costs, so the first eleven costs
would be seven ones, a nine, and three ones.
Seven inverse steps of \(q\mapsto2q-1\)
that stay outside 0 and \(-1\) modulo 11
require the root to be 1 or 6. The block with
seven unit costs followed by cost 9 takes
these residues backwards to 4 or 7, since the
forward map of the block is \(q\mapsto2^{16}q-255\).
Within the next three inverse doubling steps,
both residues hit \(-1\) modulo 11.

### At least seven units near a merge

Suppose a prime-index layer with \(\ell\ge19\) has
one seed root and exactly two arms meeting at one
merge. Assume the stem, the merge prime and the
first 119 unary edges on both downward arms have
all their vertices above 223. This region must
return at least seven units at 257.

For the [exact check](erdos1052-r257-binary-transfer.py),
the root starts at \((2^{8\ell}+1)/r\).
At a node down the stem write its exact value as
\((2^{8\ell-S}+n)/D\), where \(D\) is a power of
\(r\) and \(S\) is the dyadic cost already spent.
The next cost is \(b=v_2(n+D)\), provided
\(8\ell-S>b\). For each candidate return \(h\) with
\(b+h\) odd, update to
\[
 S'=S+b,\qquad n'=(n+D)/2^b,\qquad D'=D r^h .
\]
At a unary step the updated value is the next
prime. At the merge it is the product of the
two arm roots. The verifier tries both options
at every step within a budget of six.

Moduli 5, 7, 11, 13 and 17 restrict the common
index class modulo 15. In the three known
support configurations, 19 already supplies 5
and 223 supplies 7, while 11, 13 and 17 are absent.
As a result a stem prime cannot be zero or minus
one modulo any of these moduli. For the merge
option, the two arm roots must multiply to
\(n'/D'\) modulo \(2^{119}\). The last assertion
uses \(S'+119\le 8\ell\), checked for every
candidate. Their residues at the odd moduli
must multiply to the updated exact residue for
the same index class. The unary pair decoder
lifts these conditions bit by bit, trying every
admissible return on the two arms. Ten stem
states pass the residue checks and the verifier
exhausts all 80 merge and root-residue cases.

At fixed \(u\) the size and length hypotheses
hold for all sufficiently large \(\ell\) with this
two-terminal shape, since both arms grow without
bound. The budget of six is a restriction on
the inspected region, independent of charges
elsewhere in the layer.

Consequently there is an absolute effective bound
on the prime index of any layer with at most two
terminals and at most six return units. A one-terminal
layer is a path. In a two-terminal layer with large
prime index, the disjoint and merged checks exclude
the case where both arms have sufficiently long
prefixes above 223. Otherwise one arm has at most
119 vertices above the cutoff and at most
\(\pi(223)=48\) at or below it. The other arm,
extended through a merge if present, then gives a
path with at most 167 vertices off it. The finite prefix
argument with layer return at most six bounds its
prime index independently of the global transfer.
If every prime-index layer has this property and
the global transfer is fixed, the prime-power
obstruction also bounds each multiplicity, giving
an effective bound on \(a\).

For fixed \(u\), if \(M\) of the sufficiently large
prime-index layers have two merging arms and \(D\)
have two disjoint arms, the disjoint charge accounting
gives \(7M+11D\le u-1\).

### A bound on the unary stem above a merge

Suppose a prime-index layer has a single seed root
\(P=(2^{8\ell}+1)/r\). At fixed \(u\), its initial
unary stem has bounded length for all sufficiently
large \(\ell\). Put

\[
 B=1+\lfloor\log_2(r^u)\rfloor,\qquad L=16u r^u+u.
\]

If \(8\ell>(L+1)B\), branching must occur before
depth \(L\).

Start with the rational reference \(x=1/r\), which
agrees with \(P\) modulo \(2^{8\ell}\). For a unary
edge \(p+1=2^br^h q\), update the reference by
\(x\mapsto(x+1)/(2^br^h)\). Before each update
write \(x=n/r^t\) with \(0<n<r^t\), \(n\) odd,
and \(r\nmid n\). The cost is \(b=v_2(n+r^t)\)
whenever the precision is greater than \(B\).
The updated numerator is odd, positive and smaller
than the updated denominator \(r^{t+h}\).
It is a unit modulo \(r\) since \(n+r^t\) is.
Throughout, \(t\le u\) by the total return bound,
and each step loses at most \(B\) bits of precision.

In a run with \(h=0\), the numerator update
\(n\mapsto(n+r^t)/2^b\) is the first return to an
odd representative under multiplication by
\(2^{-1}\) modulo \(r^t\), taking representatives
in \(1,\ldots,r^t-1\). From an odd representative
the first step adds \(r^t\) and divides by 2.
Each subsequent even representative just divides
by 2. The order of 2 modulo \(r^t\) is
\(D=16r^{t-1}\), by \(2^8\equiv-1\pmod r\)
and \(v_r(2^{16}-1)=1\). A full cycle thus uses
\(D\) binary steps and at most \(D\) unary edges.

Over one cycle the actual prime evolves by
\(p\mapsto(p+C)/2^D\) for an integer \(C\).
The reference returns to \(n/r^t\), so
\(C=n(2^D-1)/r^t\). This is a unit modulo \(r\)
by lifting the exponent. The cycle therefore
translates by a nonzero residue modulo \(r\).
Within \(r\) cycles an actual vertex is divisible
by \(r\), which is impossible for a simple prime.

There are at most \(u-1\) edges with positive \(h\)
and at most \(u\) pure runs. The cycle length can vary
between runs, but each run has fewer than
\(rD\le16r^u\) unary edges, proving the
claimed bound. An earlier terminal is excluded by
treating it as a step with \(q=1\). After \(d\le L\)
steps including that update, the remaining precision
is at least \(8\ell-dB>B\). The updated reference is
less than 1 and differs from it by a rational with
odd denominator and nonzero numerator less than
\(r^u\), so it cannot agree with 1 to this precision.

### Expanding two paths from their roots

At any paired prefix, write \(P=AX-C\) and
\(Q=BY-D\) with \(v_2(A)=S\) and \(v_2(B)=T\).
If the next dyadic costs are \(b,c\), then
\(X\equiv-1\pmod{2^b}\) and
\(Y\equiv-1\pmod{2^c}\), regardless of returns.
Consequently the exact seed equation gives
\[
 \min(8\ell,S+b,T+c)
 \le v_2\bigl(r(A+C)(B+D)-1\bigr).
\]
For \(8\ell\) above the right-hand side, at least
one arm therefore has a bounded next cost.
At fixed total return this gives a finite set
of expansions at each prefix, by expanding one
eligible arm at a time. This restriction leaves
open whether an infinite sequence of such
expansions can occur.

## Additional exclusions on the repeated exponent

The [merged exponent reduction](https://github.com/lefttosolve2/open-math-agents/pull/49724)
leaves the even phases $v_2(e)=10$ or $v_2(e)\ge19$,
with several higher values excluded. Independent
prime certificates give four more exclusions:

| $v_2(e)$ | Prime divisor of $257^{2^{v_2(e)}}+1$ | Forbidden simple prime forced |
| ---: | ---: | ---: |
| 42 | 79,164,837,199,873 | its successor supplies 39,582,418,599,937, then 163, then 41 |
| 43 | 474,989,023,199,233 | 101 divides its successor |
| 45 | 342,625,415,401,046,017 | 235,541 divides its successor |
| 48 | 31,525,197,391,593,473 | the divisor itself |

In each row the forbidden prime is $2\bmod3$, is distinct
from 5 and 257, and so would supply a second factor of
the simple prime 3. The Python verifier checks the
divisibilities, residues and Lucas certificates.

## Excluding valuation ten by a compulsory forest cut

This uses the compulsory divisor from
[kzkaktus's PR 112023](https://github.com/lefttosolve2/open-math-agents/pull/112023)
with an independent exact-rational replay using the three
prefixes above. This certificate excludes the phase within
those prefixes. The Lean PR has a separate bound of 88 for
its registered target. The exact PR head
`c5a7ed2031806ff40f25f79eb18d0bd0027d283f`
also replayed successfully with Lean 4.33.1 against its
own ancestor sources. The axiom audit of `OMA.solution`
reported only `propext`, `Classical.choice` and `Quot.sound`.

Write \(r=257\) and \(k=2^{v_2(e)}\), where \(k\ge1024\)
in the remaining phases. Then \(e/k\) is odd, so
\(B=(r^k+1)/2\) divides \(r^e+1\)
and is odd. Its prime factors are distinct and simple,
since \(r\) is the only repeated odd prime and it does
not divide \(r^e+1\). Take the union \(Y\) of the simple
trees from the roots dividing \(B\), and write \(X\) for
the other simple primes. The two sets are closed under
simple supplier edges, since every simple prime has
exactly one supplier. Let \(t\) be the total 2-adic cost
of \(Y\) and \(s\) its total outgoing valuation at \(r\).
Its roots are exactly the prime factors of \(B\), so

\[
 A_Y=\prod_{p\in Y}\frac{p+1}{p}
     =\frac{2^t r^s}{B}.
\]

The set \(Y\) is nonempty, so \(t\ge1\). Since \(1<A_Y<2\),
we have \(2^t r^s<r^k+1\), hence \(s<k\).
Put \(j=k-s\), so \(1\le j\le k\). The same strict
abundance inequalities give \(2^{t+1}>r^j\) and
\(2^t<r^j+r^{-s}\le r^j+1\). Thus
\(t=\lfloor\log_2(r^j)\rfloor\) exactly. With
\(T_B(j)=r^j/2^t\) and \(T_R(j)=2/T_B(j)\), the two
targets are

\[
 A_Y=\frac{T_R(j)}{1+r^{-k}},\qquad
 A_X=\frac{T_B(j)(1+r^{-k})}{(1+2^{-a})(1+r^{-e})}.
\]

Here \(e\ge k\) and the separate bound on the actual binary
transfer gives \(a\ge28040\). Put \(F=1+r^{-1024}\),
which bounds \(1+r^{-k}\) uniformly in these phases.
This gives strict upper targets \(T_R(j)\) and \(T_B(j)F\),
and respective lower targets \(T_R(j)/F\) and
\(T_B(j)/(1+2^{-28040})\). The prior static partition test
remains valid with these targets and cost \(t\) on the
selected side. The verifier uses the wider windows and
cost allowance in the next section, which also cover the
initial factor \(B\).

The [verifier](erdos1052-r257-binary-transfer.py) then
exhausts all remaining allocations for \(1\le j\le5341\).
In particular \(j=44\) is checked with the unrestricted
terminal bound on the complement, and \(j=889\) is checked
anew at all three cutoffs with the enlarged upper target.
These checks do not assume that the cut index \(j\) is the
actual binary transfer exponent \(u\). Since \(j\le k\),
this excludes \(k=1024\) and therefore \(v_2(e)=10\).
The remaining dyadic phases of \(e\) in this branch are
among \(v_2(e)\ge19\), subject to the known exclusions.

The cut also satisfies \(j\le u\). Indeed the full
repeated group has 2-adic cost
\(1+\lfloor\log_2(r^u)\rfloor\), and the repeated origin
itself contributes exactly one unit. Since \(Y\) is a
subset of its simple forest,
\(t\le\lfloor\log_2(r^u)\rfloor\). For \(e>k\) the odd
quotient \((r^e+1)/(r^k+1)>1\) supplies a simple root
outside \(Y\), giving a strict inequality. Thus the cut
index is strictly smaller than \(u\) unless \(e\) is a
power of two.

## A divisor bound for the repeated exponent

Write \(e=km\) with \(k=2^{v_2(e)}\) and \(m\) odd. The
valuation-ten exclusion gives \(k\ge2^{19}\). Factor
the odd part of \(r^e+1\) into the initial factor
\(B=(r^k+1)/2\) and the factors
\(Q_d=\Phi_d(-r^k)\) for \(d\mid m,\ d>1\).
These factors are pairwise coprime and squarefree, since
all their primes occur to exponent one in \(n\). They
give disjoint simple forests in the repeated group.

For \(d>1\) put \(D_d=k\varphi(d)\) and write
\(Q_d=r^{D_d}\omega_d\). The Möbius product and the
same geometric-tail estimate as in (2), now with base
\(r^k\), give

\[
 \frac{1}{1+r^{-k}}<\omega_d<1+r^{-k}.
\]

Let \(C_d\) be the 2-adic cost of the layer and \(h_d\)
its total return at \(r\). Set \(j_d=D_d-h_d\). The
layer's abundance is \(2^{C_d}/(r^{j_d}\omega_d)\),
strictly between 1 and 2. If \(j_d\le0\), then
\(r^{j_d}\omega_d<2\) forces \(C_d=1\). This would be
a single simple prime \(q\) with \(q+1=2r^{h_d}\).
It would give
\(q/r^{h_d}=2-r^{-h_d}>1+r^{-k}\) since
\(h_d\ge D_d\ge k\), contradicting the same bound on
\(r^{j_d}\omega_d=Q_d/r^{h_d}\). Thus \(j_d\ge1\).

If \(j_d\le40000\), then \(j_d<k\), so
\(r^{j_d}\omega_d\) is strictly within 1 of
the odd integer \(r^{j_d}\). It lies between the same
two consecutive powers of 2. Hence
\(C_d=1+\lfloor\log_2(r^{j_d})\rfloor\). For the selected
layer \(Y\) and its simple complement \(X\) the targets
now read

\[
 A_Y=\frac{T_R(j_d)}{\omega_d},\qquad
 A_X=\frac{T_B(j_d)\omega_d}{(1+2^{-a})(1+r^{-e})}.
\]

In fact this rounding remains exact whenever
\(j_d<k\,d/\operatorname{rad}(d)\), because the first
nonzero term of the normalised Möbius product has
exponent \(k\,d/\operatorname{rad}(d)\).

The verifier checks these wider windows with the same
prefixes. With \(F=1+r^{-1024}\), use upper targets
\(F T_R(j_d),F T_B(j_d)\) and lower targets
\(T_R(j_d)/F,\ T_B(j_d)/(F^2(1+2^{-28040}))\).
For this check the selected forest may spend one extra
2-adic unit in the static partition test. Its lower
target is still covered by the same conservative tail
factor. The widened check first exhausts the allocations
through \(j_d=5341\). The [remaining searches](#excluding-deficits-through-40000)
cover the indices through 40,000.

The initial factor \(B\) already satisfies the same
lower bound \(j_1\ge40001\), with degree \(k\).
The degrees of all layers sum to \(e\) and their
returns sum to \(e-u\), so \(\sum_{d\mid m} j_d=u\).
Consequently

\[
 u\ge40001\,\tau(m).
\]

The 2-adic costs give a second divisor bound:

\[
 \left\lfloor u\log_2(257/256)\right\rfloor
 \ge 225\tau(m)-1.
\]

Put \(G=257/256\). The exact inequality \(G^{40001}>2^{224}F\)
and \(\omega_d>1/F\) give
\(r^{j_d}\omega_d>2^{8j_d+224}\) for each \(d>1\).
Since its abundance exceeds one, the integer cost
\(C_d\) is at least \(8j_d+225\). This estimate also
holds when the exact rounding formula for \(C_d\) no
longer applies. The initial factor contributes
\(8j_1+\lfloor\log_2(G^{j_1})\rfloor\ge8j_1+224\).
Summing and using the full simple forest's cost
\(\lfloor\log_2(r^u)\rfloor\) gives the displayed
inequality. The divisor bound above gives \(u\ge80002\)
and \(a\ge640472\) when \(m>1\), and \(u\ge120003\)
when \(m\) is composite.

When \(u<k\), every layer permits exact rounding, since
\(j_d\le u\). Put \(\lambda=\log_2 G\). Adding the exact
costs shows that

\[
 \sum_{d\mid m}\lfloor\lambda j_d\rfloor+\tau(m)-1
 =\lfloor\lambda u\rfloor.
\]

Equivalently, the distances of the fractional parts
\(\{\lambda j_d\}\) to 1 sum to \(1-\{\lambda u\}<1\).
This restricts the simultaneous choices of the layer
indices even when each index meets the individual lower
bound.

### Counting small layer deficits using logarithms

There are effectively computable constants depending only
on \(r=257\) such that, for every integer \(1\le L<k\),

\[
 \#\{d\mid m:j_d\le L\}\ll_r (\log(2L))^2.
\]

For every layer counted here, put
\(b=1+\lfloor j_d\log_2 r\rfloor\). Exact rounding gives
its log abundance as
\[
 b\log 2-j_d\log r-\log\omega_d ,
\]
with \(\omega_1=1+r^{-k}\) after accounting for the
factor of 2 in the initial layer. The linear form is
positive and nonzero since \(2^b\ne r^{j_d}\).
The bases are fixed and \(b=O_r(j_d)\), so
[Matveev's lower bound for linear forms in logarithms](https://www.mathnet.ru/eng/im314)
gives \(b\log 2-j_d\log r\ge c_r j_d^{-C_r}\).
The error satisfies \(|\log\omega_d|\le r^{-k}\).
Hence each counted layer has log abundance at least
\((c_r/2)L^{-C_r}\) for all sufficiently large \(L\).
For the remaining finite range, \(2^b\ge r^{j_d}+1\)
and \(r^{j_d}\omega_d<r^{j_d}+1/r\) supply a positive
lower bound independent of \(k\). Shrinking the
constant gives a bound of the form \(c'_r L^{-C_r}\)
for all \(L\).

A terminal \(p\) in any such layer satisfies
\(p+1=2^b r^h\) for integers \(b\ge1\) and \(h\ge0\).
The sum of the terminal-path ceilings \(2/(p-1)\)
over all terminals above \(X\) is
\(O_r(\log(2X)/X)\). For \(r^h\le X+1\), the
sum over powers of 2 for each \(h\) is
\(O(1/X)\) by a geometric series. The remaining
\(h\) contribute \(O_r(1/X)\) by a second series.
Taking \(X\) to be a sufficiently large constant
times \(L^{C_r+2}\) puts the ceiling strictly below
the minimum log abundance of a counted layer.
Thus each counted layer owns a terminal at most
\(X\). The layers are disjoint, and the number
of pairs \((b,h)\) with \(2^b r^h\le X+1\) is
\(O_r((\log(2X))^2)\), proving the claim.

In particular, when \(u<k\) all layers are counted
with \(L=u\), so \(\tau(m)\ll_r (\log(2u))^2\).
For arbitrary \(u\), taking \(L=k-1\) leaves at
most \(O_r((\log k)^2)\) layers below deficit \(k\).
All other layers cost at least \(k\) each in the
sum \(u=\sum_{d\mid m} j_d\).

Without any rounding assumption, the first divisor
index in the Möbius expansion is
\(d/\operatorname{rad}(d)\). For \(d=1\) use index 1
and add one to the initial binary coefficient.
The error in approximating log abundance by
\(C_d\log 2-j_d\log r\) is therefore
\(O_r(r^{-k d/\operatorname{rad}(d)})\).
The nonzero linear form has coefficients \(O_r(u)\),
so its absolute value is at least \(c_r u^{-C_r}\).
For \(k d/\operatorname{rad}(d)\ge K_r\log(2u)\),
the error is smaller than half this lower bound.
Positivity of the actual log abundance then makes
the approximation positive and bounds the abundance
away from 1. The same terminal count proves
\[
 \#\{d\mid m:k d/\operatorname{rad}(d)
        \ge K_r\log(2u)\}\ll_r (\log(2u))^2.
\]
For example, if \(m=\ell^v\) for an odd prime
\(\ell\), at most \(O_r(1+\log\log(3u))\) of its
divisors miss this threshold. Thus
\(v\ll_r (\log(2u))^2\).

The same method gives a restriction on distinct
prime factors of \(m\) without assuming exact rounding.
Put \(R=r^k\), and let \(s\) count the distinct primes
\(\ell\mid m\) above \(K\log(2u)\), for a sufficiently
large constant \(K\) depending only on \(r\). For each
squarefree divisor \(d\) of the product of those primes,
the leading term of \(\log\omega_d\) is
\(\mu(d)\log(1+R^{-1})\). For \(d>1\) the error is at
most \(2R^{-\ell_{\min}}\), where \(\ell_{\min}\) is
the least prime of \(d\). This follows by summing
\(R^{-b}\) over the possible divisor indices
\(b\ge\ell_{\min}\). For \(d=1\) the error is zero.

The corresponding approximation to log abundance
is a linear form in \(\log 2,\log r,\log(1+R^{-1})\),
using \(C_1+1\) as the binary coefficient for the
initial layer. It is nonzero because \(R+1\) has an
odd prime factor coprime to \(r\), which occurs in
neither of the first two bases. Its coefficients
are \(O_r(u)\) and the height of the last rational
base is \(O_r(k)\). Matveev's theorem therefore bounds
its absolute value below by
\(\exp(-K_0 k\log(2u))\) for an effective constant
\(K_0\) depending only on \(r\). Taking \(K\) large enough
makes the approximation error less than half that
bound. Since the actual log abundance is positive,
it is at least half the bound as well.

The terminal-tail estimate now gives a distinct
terminal below \(\exp(O_r(k\log(2u)))\) for each of
these \(2^s\) layers. Counting pairs \((b,h)\) yields
\[
 2^s\ll_r (k\log(2u))^2.
\]
For fixed \(k\), the prime counting upper bound
\(\pi(x)\ll x/\log x\) handles the primes below
\(K\log(2u)\). Thus
\(\omega(m)=O_{r,k}(\log(2u)/\log\log(3u))\).
This yields \(u\ge\exp(c_{r,k}\omega(m)\log\omega(m))\)
for sufficiently large \(\omega(m)\).

### Layers without small primes

Let \(X\) be the cutoff for the known support and let
\(E_X\) be the usual terminal tail at \(X\). If a
layer contains no simple prime at most \(X\), its
abundance is at most \(1/(1-E_X)\). The same bound
holds for the product of the abundances of all such
layers, since their terminal sets are disjoint and the
tail covers their union once. In particular, when
\(u<k\) so that each index rounds exactly, the set \(I\)
of these layers obeys

\[
 \prod_{d\in I} T_R(j_d)\le\frac{F^{|I|}}{1-E_X}.
\]

The verifier screens a single layer without small primes
using this tail and the abundance of the whole visible
prefix, which must fit in the complement. It then
exhausts the surviving forest states, starting with no
visible primes. The bounds are:

| Prefix cutoff \(X\) | Maximum number of layers meeting the prefix | Lower bound on \(j_d\) for any other layer | Lower bound on \(C_d-8j_d\), for \(d>1\) |
|---:|---:|---:|---:|
| 5,056 | 3 | 41,781 | 235 |
| 4,840 | 4 | 41,781 | 235 |
| 3,528 | 3 | 41,781 | 235 |

Each layer meeting the prefix must own at least one of
its visible connected components, since simple supplier
edges never cross between layers. This gives the second
column. The last column follows by comparing
\(G^{j_d}\omega_d\) with the appropriate power of 2 exactly,
as in the preceding cost bound. The initial layer has
one unit less in the same comparison.

Writing \(t=\tau(m)\), let \(g_X\) and \(J_X\) denote
the second and third columns. Their contribution is

\[
 u\ge40001t+(J_X-40001)\max(0,t-g_X).
\]

The cost bound also gains
\(10\max(0,t-g_X)\) units above \(225t-1\) whenever the number of
layers exceeds the number of visible components.
With at least five layers, one layer avoids the visible
components in every cutoff configuration. This gives
\(u\ge4\cdot40001+41781=201785\) even at the
4,840 cutoff, which has four visible components.

### A joint check for two repeated-seed layers

If \(m>1\) and \(u\le15002\), even the initial bound
\(u\ge5342\,\tau(m)\) forces \(\tau(m)=2\). Thus
\(m\) would be prime and there would be just the initial
factor and one other cyclotomic factor. Since
\(u<2^{19}\le k\), both layer indices round exactly.
For \(f(j)=\lfloor\log_2(r^j)\rfloor\) they must satisfy

\[
 j_1+j_2=u,\qquad f(j_1)+f(j_2)+1=f(u).
\]

Their visible supports must also be disjoint and have
union equal to the visible repeated-side support in the
ordinary binary-transfer partition. The verifier forms
all such pairs from the wider cut windows. It uses
\(j_i\ge5342\), the stronger bound for a layer with no
visible primes where applicable, and both equalities
above. It excludes each remaining pair by exhausting
one of its two cut allocations. At the 4,840 cutoff
the candidate \(u=13690\) with all visible primes on
the repeated side is excluded directly by the ordinary
binary forest, which has an empty visible support.

Consequently \(m>1\) forces \(u\ge15003\) and therefore
\(a\ge120120\) in the phase \(a\equiv8\pmod{16}\).

### A repeated-seed root needs an ordinary child

Put \(v=v_2(e)\). A simple root \(q\mid r^e+1\) has
\(v_2(\operatorname{ord}_q(r))=v+1\), since the order
divides \(2e\) and does not divide \(e\). Hence
\(q\equiv1\pmod{2^{v+1}}\). In particular when \(v\ge19\),
its successor has 2-adic valuation exactly one.

If that root were a terminal, write \(q=2r^h-1\).
Here \(h>0\). The root congruence gives
\(2^v\mid r^h-1\). Since \(r=257\equiv1\pmod4\) and
\(v_2(r-1)=8\), lifting the exponent gives
\(v_2(r^h-1)=8+v_2(h)\). Consequently \(h\) is a positive
multiple of \(2^{v-8}\).

Write \(e=th+s\) with \(0\le s<h\). Reduction modulo
\(q\) gives \(q\mid 2^t+r^s\), since \(2r^h\equiv1\) and
\(r^e\equiv-1\). This positive multiple of \(q\) is at
least \(2r^h-1\). Thus
\(2^t\ge2r^h-1-r^s>r^h>2^{8h}\), giving \(e>8h^2\).
Together the two bounds imply

\[
 e>2^{2v-13},\qquad m=e/2^v>2^{v-13}.
\]

In particular no repeated-seed root can be terminal
when \(e\) is a power of two in any remaining dyadic
phase. More generally the same holds whenever the odd
part of \(e\) is at most \(2^{v-13}\). In these cases each
repeated-root tree contains at least two simple primes.

If \(m<2^{v-17}\), a repeated-root tree with exactly two
vertices must return valuation at both vertices. This
includes \(e=2^v\) in all remaining phases. To
see this, write the root and its one child as
\(p+1=2r^h q\) and \(q+1=2^c r^j\). From
\(p\equiv1\pmod{2^{v+1}}\) we get
\(q\equiv r^{-h}\pmod{2^v}\). Thus \(q\equiv1\pmod4\)
and \(c=1\). If \(j=0\) then \(q=1\), impossible.
If \(h=0\) then \(p=4r^j-3\) and
\(v_2(p-1)=10+v_2(j)\). Hence \(j\ge2^{v-9}\ge1024\).

Choose \(t\) nearest to \(e/j\) and put \(s=e-tj\), so
\(0\le t\le512m\) and \(|s|\le j/2\). From \(4r^j\equiv3
\pmod p\) and \(r^e\equiv-1\pmod p\), we have a positive
multiple \(4^t+3^t r^s\) of \(p\) if \(s\ge0\), or
\(4^t r^{-s}+3^t\) if \(s<0\). Either way it is at
most \(2^{1+1024m}r^{\lfloor j/2\rfloor}<r^j<p\),
since \(1+1024m<2^{v-7}\le 8\lceil j/2\rceil\).
This contradiction forces \(h>0\). Neither vertex can
be 3 or 5, since \(q\ge2r-1\) and \(p>q\); both are
therefore \(1\bmod3\). Their successor equations then
give that \(h\) and \(j\) are even. Thus every repeated-root
tree either costs at least three dyadic units or consists
of two vertices with one dyadic unit and a positive even
return at each.

At least one repeated-seed root contributes no direct
return. Their odd product is \((r^e+1)/2\), which is
\(129\bmod257\). If every root returned valuation
directly, each would be \(-1\bmod257\) and their product
would be \(1\) or \(-1\bmod257\). Thus in the power-of-two
case at least one root tree has three or more simple
vertices. If there are \(N\) repeated-seed roots, the
simple repeated forest then costs at least \(2N+1\)
dyadic units.

For \(e=2^v\), write each repeated root as \(q_i=1+2e c_i\).
The roots are \(1\bmod3\), so \(3\mid c_i\), and hence
every root is at least \(6e+1\). If its immediate children
have product \(P_i\) and its direct return is \(h_i\),
the root equation gives \(r^{h_i}P_i\equiv1\pmod{2^v}\).
Thus \(P_i\equiv1\pmod{256}\). Once \(P_i\) is given,
the direct return is fixed modulo \(2^{v-8}\), since
\(257\) has order \(2^{v-8}\) modulo \(2^v\).

Expanding the product of the \(1+2e c_i\) and dividing
its difference from 1 by \(2e\) gives
\[
 \sum_i c_i \equiv \frac{r^e-1}{4e}
 \equiv -8128\pmod{2^{19}}.
\]
For the second congruence expand \(r=1+2^8\).
The first two terms are \(64+8192(e-1)\). For
\(i\ge3\), the \(i\)-th term after division by
\(4e\) is divisible by \(2^{8i-2-v_2(i)}\),
using \(i\binom ei=e\binom{e-1}{i-1}\).
All these terms vanish modulo \(2^{19}\).
Because the sum is positive and divisible by 3,
it is at least \(1{,}040{,}448\).

For any transfer \(u\), the simple repeated forest
has cost \(\lfloor\log_2(r^u)\rfloor\). The bound
\(2N+1\) on this cost and the positive lower bound
on \(\sum_i c_i\) constrain the largest repeated root
through \(\max_i c_i\ge\lceil1{,}040{,}448/N\rceil\).

### Phases that require more than one repeated root

If \(e=2^v\) and there is only one repeated-seed root,
it is \(q=(r^e+1)/2\). Its successor is
\((r^{2^v}+3)/2\). A prime divisor of this successor
can require a second root by contradicting the known
simple support:

| Class of \(v\) | Prime that would divide \(q+1\) |
|---|---:|
| \(v\equiv1\pmod2\) | 7 |
| \(v\equiv0\pmod6\) | 127 |
| \(v\equiv2\pmod{18}\) | 379 |
| \(v\equiv20\pmod{82}\) | 997 |
| \(v\equiv32\pmod{60}\) | 1801 |

The prime 7 is already supplied by 223. The other
four primes are absent in every prefix. The verifier
certifies the prime witnesses and each periodic residue
by checking \(r^{2^v}\equiv-3\) at the first
representative \(v\ge19\), and then squaring for one
full period. Thus each displayed class requires at
least two repeated roots and at least five dyadic
units in the simple repeated forest.

## Excluding deficits through 40,000

The static partition check leaves two allocations for
\(5342\le u\le5467\), both with \(u=5342\). They share the
repeated prefix \(\{3,5,7,19,223,607\}\). The binary prefix
is \(\{31,3967\}\) at cutoff 5,056 and \(\{31,4111\}\) at
cutoff 4,840. The exact binary forest search excludes the
first allocation by its abundance window alone.

For cutoff 4,840, the binary forest must contain 8,191 or
8,221. The repeated forest must contain all four primes
131,071, 263,167, 524,287 and 528,391. Each necessity
follows by exhausting the corresponding forest with the
stated primes forbidden. Every new vertex must avoid
supplying 5, which already has its supplier 19. A new
supplier of 223 on the repeated side is at least 1,079,542.

If 8,221 is binary, the binary forest also needs 263,167.
If 8,191 is binary, it needs at least one of the four
mandatory repeated primes. The conditional searches start
from the original prefix and select new primes in increasing
order. A search requiring a prime \(q\) discards a candidate
\(p>q\) if the last selected vertex is below \(q\). In both
cases a simple prime would belong to both forests, which
contradicts their disjointness.

At deficit 6,756 and cutoff 4,840, the selected
prefix is \(\{4111\}\). The selected forest needs
263,167, 524,287 and 528,391. Its complement needs
131,071 or 16,447, and in either case must also
contain one of those three selected primes. At cutoff
3,528 the selected prefix is empty and both forests
need 8,191. These searches give a collision in each
allocation.

At deficit 7,965, the only allocation is at cutoff
3,528. The selected prefix is \(\{7,223,1783\}\).
Forbidding 131,071 exhausts both the selected forest
and its complement. Hence both require 131,071.

At deficit 8,348 and cutoff 4,840, both forests
require 16,842,751. At deficit 8,578 and cutoff
3,528, both forests require 8,191. At deficit
9,735 and cutoff 4,840, both require 16,842,751.
Each requirement follows by exhausting the corresponding
forest with the shared prime forbidden.

At cutoff 4,840 there are two more collisions. At
deficit 13,113 the complement needs all three of
2,147,483,647, 2,164,293,631 and 4,311,744,511.
The selected forest needs at least one of the three.
At 13,504 both forests need 131,071.

At deficit 15,859 and cutoff 4,840 the selected forest
needs both 131,071 and 524,287, while the complement
needs at least one of them. At 16,499 and cutoff
3,528 both forests need 16,447.

At deficit 18,269 and cutoff 4,840 both forests need
131,071. At cutoff 3,528 and deficit 20,082 the
complement needs both 528,391 and 16,842,751, and
the selected forest needs at least one of them.
At 20,099 both forests need 131,071.

At cutoff 4,840 and deficit 22,038 both forests
need 524,287. At cutoff 3,528, the shared prime
is 263,167 at deficit 21,291 and 131,071 at
deficit 23,824. At the same cutoff, both sides
also need 131,071 at deficit 27,424. They need 8,191 at
deficit 30,394 and 131,071 at deficit 31,603.

The next 3,528 collisions use 8,191 at deficits 33,772,
34,981 and 35,594, and 131,071 at 36,759 and 38,581.
At cutoff 4,840 both sides need 131,071 at 35,211,
263,167 at 38,012, and 524,287 at 39,604.
At 38,980 the complement needs both 1,048,573 and
16,842,751, and the selected forest needs one of them.

Outside the collision cases, the exact prefix test leaves
420 allocations. The same abundance search excludes each
on the indicated side. A new supplier of the designated
prefix prime must also meet that prefix's lower bound.

| Prefix cutoff | Excluded on the complement | Excluded on the selected side |
|---|---|---|
| 5,056 | 5547, 7957, 8143, 8925, 9111, 9423, 9609, 13690, 14081, 17957, 18846, 22615, 22801, 25914, 26882, 27068, 27380, 27566, 27771, 27957, 30181, 31647, 32038, 34448, 35337, 35914, 36100, 36305, 36491, 36803, 39106 | 5733, 8348, 8534, 9814, 10000, 12224, 12410, 12615, 12801, 13113, 13299, 13876, 14267, 16882, 17068, 17380, 17566, 18143, 18348, 18534, 19032, 21149, 21335, 21647, 21833, 22038, 22224, 23113, 23299, 26100, 26305, 26491, 30367, 30572, 30758, 31833, 32224, 34634, 34839, 35025, 35523, 36989, 39292, 39604, 39790 |
| 4,840 | 5547, 6365, 6436, 6934, 7831, 7957, 8222, 8720, 8925, 9237, 9423, 9609, 9814, 10312, 10703, 12489, 13690, 14081, 15788, 16677, 16882, 17957, 18348, 18846, 19237, 19735, 21149, 22615, 22801, 23113, 24002, 25914, 26882, 27380, 27771, 28269, 30055, 30181, 31647, 32038, 33425, 34448, 35914, 36305, 36803, 37194, 39106 | 5468, 5733, 6045, 7254, 8143, 8534, 9111, 10000, 10126, 11023, 11201, 11521, 11912, 12224, 12410, 12615, 12801, 12987, 13299, 13876, 14002, 14267, 14393, 14970, 15290, 15468, 16179, 16756, 17068, 17254, 17380, 17566, 17645, 18143, 18534, 18660, 19032, 20055, 20126, 20446, 21335, 21521, 21647, 21833, 21912, 22224, 22536, 22927, 23299, 23425, 24322, 24393, 24713, 25211, 25602, 25788, 26100, 26179, 26305, 26491, 26677, 27068, 27194, 27566, 27692, 27957, 28660, 28980, 29158, 29478, 30367, 30446, 30572, 30758, 30944, 31070, 31461, 31833, 31959, 32224, 32350, 32927, 33247, 33745, 34136, 34634, 34713, 34839, 35025, 35337, 35523, 35602, 36100, 36226, 36491, 36617, 36989, 37692, 38083, 38403, 39292, 39478, 39790, 39869, 39995 |
| 3,528 | 5520, 6045, 6392, 6409, 6934, 7298, 7601, 8214, 8490, 8854, 9423, 9467, 9787, 10312, 10356, 10659, 10676, 11201, 11565, 11868, 12232, 12481, 12757, 13370, 13690, 13734, 14054, 14579, 14926, 14943, 15832, 16135, 16357, 16748, 17112, 17637, 17913, 17957, 18321, 18526, 18846, 19735, 21379, 21904, 22588, 23069, 23113, 24002, 24349, 24891, 25238, 25646, 26171, 26447, 26855, 27060, 27380, 27744, 28269, 28616, 29505, 29825, 30438, 31327, 31647, 32011, 32216, 32536, 32900, 33425, 34456, 34705, 35069, 35914, 36278, 36803, 37150, 37372, 38723, 38972 | 5476, 5725, 6089, 7281, 7645, 8170, 8534, 9103, 9379, 9743, 9992, 11023, 11548, 11912, 12437, 12801, 12845, 13121, 13646, 14010, 14259, 14535, 14623, 15290, 15468, 15815, 16179, 16704, 17024, 17068, 17388, 17593, 18001, 18277, 18802, 18890, 19210, 19415, 19557, 20446, 20624, 20766, 20971, 21335, 21655, 21860, 22180, 22224, 22268, 22544, 22793, 23157, 23433, 23477, 23682, 24046, 24366, 24713, 25033, 25255, 25558, 25602, 25922, 26127, 26491, 26535, 26811, 27336, 27700, 27949, 28313, 28633, 28980, 29158, 29522, 29869, 30189, 30714, 30758, 30802, 31078, 31691, 31967, 32580, 32883, 33247, 33789, 34092, 34136, 34661, 35025, 35345, 35550, 35870, 35958, 36234, 36483, 36847, 37167, 37514, 37692, 38039, 38056, 38359, 38403, 38928, 39248, 39292, 39336, 39612, 39817, 39861 |

For each index \(j\), the selected forest uses the
widened window from \(T_R(j)/F\) to \(F T_R(j)\);
its complement uses the window from
\(T_B(j)/(F^2(1+2^{-28040}))\) to \(F T_B(j)\).
With \(F=1+257^{-1024}\), these windows cover the
two full origin forests and the split into one
repeated-seed layer and its complement. The certificate
therefore applies to each separate layer.

The verifier rounds each lower endpoint down and
each upper endpoint up to a multiple of \(2^{-96}\)
before enumerating the forest. The resulting intervals
contain the stated windows, and all comparisons and
tail bounds still use exact rational arithmetic.

## Weighted paths with a compulsory larger step

The [weighted divisibility chains used for Erdős #1196 and #1217](https://arxiv.org/abs/2605.00301)
suggest tracking the mass lost along a supplier path.
Here an edge from a child \(q\) to its parent \(p\)
satisfies \(q\mid p+1\). For primes above the prefix
cutoff, both are \(1\bmod3\). The multiplier \((p+1)/q\)
is even and \(2\bmod3\), so it is 2 or at least 8.
Accordingly \(p-1\ge2(q-1)\) always, and
\(p-1\ge8(q-1)\) when \(p\ne2q-1\).

Let \(q=q_0,q_1,\ldots\) be a path from any simple
prime above the cutoff towards its suppliers. If
congruences force a multiplier of at least 8 within
the first \(s\) edges, every path position
\(i\ge s\) has \(q_i-1\ge4\cdot2^i(q-1)\).
Summing the weights \(1/(q_i-1)\) gives the bound

\[
 \sum_i \frac1{q_i-1}
 \le \frac{2-3/2^{s+1}}{q-1}.
\]

It also bounds the logarithm of the path's abundance.
For \(q\equiv3\pmod5\), the first doubling step
would give a multiple of 5, so \(s=1\). For
\(q\equiv2\pmod5\), the second would give a multiple
of 5, so \(s=2\). The coefficients are \(5/4\) and
\(13/8\), respectively.

Any prime \(q\) that supplies 257 satisfies
\(q\equiv-1\pmod{257}\). Along consecutive doubling
steps we have \(q_i\equiv1-2^{i+1}\pmod{257}\).
Since 2 has order 16 modulo 257, the prime at
step 15 would be a proper multiple of 257.
Thus \(s=15\), and the coefficient is
\(2-3/65536\). A second supplier of 257 on the
same consecutive doubling path would require
at least 16 steps. Therefore each maximal path
of this form contains at most one supplier of 257.

### The cost of returning along an unbranched path

Suppose \(e=k=2^v\) with \(v\ge45\). A path from
a terminal returning \(h>0\) units at \(r\) to a
repeated-seed root must contain a step with
multiplier greater than 2.

Indeed, suppose its \(L\) edges all double in the
sense above. Then \(L\le14\). If the terminal is
\(q=2^b r^h-1\) with \(b\ge2\), then
\(v_2(q-1)=1\), so the root has
\(v_2(p-1)=L+1<v+1\), impossible. Thus \(b=1\),
when \(v_2(q-1)=9+v_2(h)\), so \(h\) is a positive
multiple of \(k/2^{L+8}\). The root has the form
\(p=Kr^h-(K-1)\) with \(K=2^{L+1}\le2^{15}\).
The [shifted-root estimates (1) and (3)](erdos1052-shifted-root-suppliers.md)
give \(h\le k/2\) and \(h^2<4k\), using
\(\log_r K<15/8\) and \(\delta=\log_r(r/(r-1))<1/4\).
Twice the least positive multiple of
\(k/2^{L+8}\) already has square at least \(4k\).
Hence \(h=k/2^{L+8}\) and \(t=k/h\le2^{22}\).
The root divides \(K^t+(K-1)^t\), since
\(r^k\equiv-1\pmod p\). But \(h\ge2^{23}\), so
\(K^t+(K-1)^t\le 2^{1+15\cdot2^{22}}<r^h<p\),
a contradiction.

If a repeated-seed tree is a path with exactly one
return, at its terminal, let \(S\) be its total
2-adic cost. The recurrence writes its root as
\(2^S r^h-C\), where the binary digits of \(C\)
are ones at the strict partial sums of edge costs
read from the root, including zero. If \(S\le v\),
the root congruence gives \(C\equiv-1\pmod{2^S}\).
Since \(0<C<2^S\), every bit below \(S\) is a one.
All costs, including the terminal cost, must then be
one, contradicting the preceding result.

Thus every such path costs at least \(v+1\) units.
If all returning trees have this form, their count
\(M\) is at most
\(\lfloor\lfloor\log_2(r^u)\rfloor/(v+1)\rfloor\).
The [quadratic exponent bound (2)](erdos1052-shifted-root-suppliers.md)
then gives \(k<2u+2M(u+\delta)\).
