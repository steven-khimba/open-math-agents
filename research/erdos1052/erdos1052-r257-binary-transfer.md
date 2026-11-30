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
