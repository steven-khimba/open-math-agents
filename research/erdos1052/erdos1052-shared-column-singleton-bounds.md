# Aggregate receiving bounds for shallow singleton routes

Use the
[local cyclotomic divisor gap](erdos1052-local-cyclotomic-divisor-gap.md)
in a downstream-closed collection \(\mathcal Q\) of repeated
origins. Let \(P\) bound the repeated bases in this collection,
and assume every residual physical row in it exceeds \(P\).
No repeated bases outside the collection are bounded here.
Write
\[
 E_q=e_q\log q,\qquad E=\max_{q\in\mathcal Q}E_q .
\]
A singleton origin here means a low-phase origin whose whole
simple quotient is one prime
\(z=(Q^\ell+1)/(Q+1)\), \(Q=q^{2^s}\), with \(\ell>P\).
All logarithms are natural.

Fix a maximum chosen path depth \(d\ge0\) and an off-path
log-height threshold \(H\ge0\). Consider every simple physical
row \(x\) whose origin is a singleton, whose path from its
singleton prime has depth at most \(d\), and for which every
omitted simple child at every ancestor on that path has log
height at most \(H\). Call these the selected rows.
For any set of receiving bases \(T\subseteq\mathcal Q\), the
total log payment to \(T\) from all selected rows is at most
\[
 (a+1)(1+(a+1)H)F_*(F_*+2)^d,\qquad
 F_* = C(1+P)^4(\log(3P))^2\log(E+3).
 \tag{1}
\]
The same bound therefore applies to one shared receiving
column, even when every selected donor group pays it.

## Proof of the aggregate bound

The [singleton valuation estimate](erdos1052-singleton-primitive-descendant-cost.md#an-effective-bound-on-payments-anywhere-on-a-selected-path)
bounds the entire smooth part of the successor of a simple row
\(x\), on a path \(z=Ax-B\), by
\[
 \log\big((x+1)_{\le P}\big)
 \le F_q(1+\log A),
 \qquad
 F_q\le F_* .
\]
Here \(F_q\ll P^2(1+\log Q+\log P)^2\log(\ell+3)\);
the inequality follows from \(\log Q\le(P/2)\log P\) and
\(\ell\le e_q\le E/\log3\). Smooth payment includes the
dyadic cost, so this also bounds the full odd output to
repeated columns. The path multiplier multiplies in
\((x+1)_{\le P}\) and all the simple children omitted at that
step. The total log size of omitted children is at most
\((a+1)H\), by the total row budget. With \(Z_i=1+\log A_i\)
along the path, the exact multiplier therefore gives
\[
 Z_{i+1}\le(F_*+1)Z_i+(a+1)H,\qquad Z_0=1 .
\]
Thus \(Z_i\le(1+(a+1)H)(F_*+2)^i\).
The selected rows themselves number at most \(a+1\), and the
bound already accounts for all repeated factors from each
such row together. This gives (1) with no duplicate counting
of a receiving valuation.

## A heavy receiving column forces an expensive origin tree

Assume \(g_*=\log(D/G_*)\ge\gamma a\) and
\(P\le a^\theta\), \(0<\theta<1/2\), for the downstream
closure of a polylogarithmic indirect binary receiver.
Then the local height bound in the
[cyclotomic divisor gap note](erdos1052-local-cyclotomic-divisor-gap.md#the-small-receiver-height-bound-localises)
gives \(\log E\gg_{\gamma,\theta}
a^{1-\theta}\log a/\log\log(a+3)\), since the total local
simple-mediated log payment is at most \(|\mathcal Q| E\).
In particular \(\log a=o(\log E)\).

Fix \(0<\delta<1\) and \(c>0\) with \(c+\delta<1\). Set
\[
 H=E^\delta,\qquad
 d=\left\lfloor c\,\frac{\log E}{\log(F_*+2)}\right\rfloor.
\]
The bound in (1) is \(E^{c+\delta+o(1)}=o(E)\);
the \(o(1)\) comes from \(\log a=o(\log E)\) and
\(\log F_*=O(\log a+\log\log(E+3))=o(\log E)\).
In addition, all simple rows of log height at most \(H\)
together pay \(O(a(H+1))=o(E)\). The external input to
the downstream closure has log weight at most \(\log D=O(a)\),
and internal direct repeated payments have log weight
\(O(P^2)\), both \(o(E)\).

Thus any receiving base of weight \(E_q\ge\eta E\),
for a fixed \(\eta>0\), must get \(E_q-o(E)\) from
simple rows at origins of at least one of these types:

1. The origin is not a singleton.
2. The origin is a singleton and the actual supplier is
   reached after more than \(d\) simple edges from its
   singleton prime.
3. The origin is a singleton and its tree has two
   incomparable descendants of log height above \(H\).

For type 3, a nonselected path of depth at most \(d\) has
an omitted child above \(H\). The actual supplying row
has log height above \(H\) after removing the small-row
payments, and its own path through that ancestor then
gives the other large descendant.

There is an aggregate version. If \(k\) distinct receiving
bases have weight at least \(\eta E\), then at least
\(\eta k-o(1)\) distinct origin groups of the above types
must pay them, since any origin group's full output log
weight is at most \(E\). If all these origins are singleton
and none forks into two branches above \(H\), the distinct
costly paths pay more than \(d\) dyadic units per group,
and are disjoint between different origins. In particular,
if \(b\) is the total residual dyadic cost,
\[
 (\eta k-o(1))(d+1)\le b.
\]
If there are non-singleton groups or groups with a large
fork, subtract their count from the left-hand group count
before charging the remaining long paths. The bound
distinguishes costly donors even though their payments may
share the same column.

## An obstruction to a bound from local congruences alone

There is no uniform cap on the shared \(t\)-adic valuation
of shifted singleton expressions solely from the bases being
distinct and their exponents being odd primes.

Fix an odd prime \(t\) and distinct prime donor bases \(Q_i\)
that are \(-1\bmod t\). Put \(\sigma_i=v_t(Q_i+1)\).
For every \(k\ge1\), solve
\[
 (Q_i^2)^n\equiv 1-(Q_i+1)^2\pmod{t^{\sigma_i+k}} .
\]
Since \(v_t(Q_i^2-1)=\sigma_i\), the powers of \(Q_i^2\)
are exactly the subgroup \(1+t^{\sigma_i}\) modulo
\(t^{\sigma_i+k}\), by the odd lifting formula.
The target belongs to that subgroup, and lies in the
smaller subgroup \(1+t^{\sigma_i+1}\); hence the solution
is a class \(n\bmod t^k\) divisible by \(t\).
By [Dirichlet's theorem on primes in arithmetic progressions](https://www.e-rara.ch/download/pdf/5688045.pdf#page=2),
there are arbitrarily large prime exponents
\(\ell_i\equiv 2n-1\bmod2t^k\), since that residue is odd
and \(-1\bmod t\). For any such exponent,
\[
 Q_i^{\ell_i+1}\equiv-Q_i(Q_i+2)\pmod{t^{\sigma_i+k}}.
\]
Dividing by the unit \(Q_i\), then by the baseline factor
\(Q_i+1\), proves
\[
 v_t\!\left(\frac{Q_i^{\ell_i}+1}{Q_i+1}+1\right)\ge k .
\]
The choices of exponents for different bases are independent,
so any fixed number of distinct donor bases can satisfy all
these conditions at once. This construction does not assert
that the quotients are prime, nor that the resulting rows
have unitary perfect balance. It shows where the argument
would need to use those additional requirements, or an exact
relation coupling the exponents between distinct donors.

One can prescribe the valuations exactly. Pick any of the
\(t-1\) lifts modulo \(t^{k+1}\) of the solution class for
\(n\), except for the unique lift solving the congruence one
power of \(t\) deeper. Then \(\ell=2n-1\) in the resulting
prime progression pays exactly \(k\) copies. Its progression
modulus is \(2t^{k+1}\). [Linnik's bound](https://arxiv.org/abs/0906.2749)
allows a prime in that progression with
\(\log\ell=O_t(k+1)\). For fixed donor base and all sufficiently
large \(k\), every exponent achieving this exact valuation
exceeds any prescribed fixed cap, since finitely many bounded
exponents give only finitely many valuations.
Thus with distinct fixed donor bases at the same receiver, one
may prescribe incoming valuations whose sum is any chosen
sufficiently large number, maintaining prime exponents and
the single algebraic shift. The logarithmic-in-exponent
valuation scale is attained within a constant factor. The
quotient primality and the rest of the successor balance are
still absent from this construction.

## A multiplicity bound for synchronized prime exponents

Let \(t\) be an odd receiver, and let \(Q_i\le B\) be distinct
powered bases of singleton source rows. Their exponents
\(\ell_i\) are primes above \(t\). Set
\[
 z_i=\frac{Q_i^{\ell_i}+1}{Q_i+1},\qquad
 k=1+\lfloor 2\log_t B\rfloor.
\]
If all \(\ell_i\) are in one congruence class modulo
\((t-1)t^k\), then at most \(2t\) different sources satisfy
\(t^k\mid z_i+1\). This allows \(B\) and \(t\) to move.
The stronger baseline result below bounds heavy receipts from
nearby bases at any \(k\), without assuming \(k>2\log_t B\).

We use \(\log_t\) here for the real logarithm to base \(t\);
write \(\log_{(t)}\) for the \(t\)-adic logarithm.
Suppose \(Q\equiv-1\bmod t\) and put \(A=Q+1\).
For odd \(\ell\), define
\[
 \alpha_t(Q)=\frac{\log_{(t)}(1+A)}{\log_{(t)}(1-A)}\in\mathbb Z_t .
\]
Then
\[
 v_t(z+1)=v_t(\ell-\alpha_t(Q)).
 \tag{2}
\]
Indeed \(z+1=(1+A-(1-A)^\ell)/A\).
Since \(t\) is odd, the valuation of \(u-1\) for
\(u\in1+t\mathbb Z_t\) equals that of \(\log_{(t)}u\).
Take \(u=(1-A)^\ell/(1+A)\); the denominator \(\log_{(t)}(1-A)\)
in the definition of \(\alpha_t\) has valuation \(v_t(A)\).
Subtracting that baseline valuation proves (2).

The function \(\alpha_t\) is an isometry on this residue class.
In fact \(\alpha_t(Q)+1=A L_2(A)/L_1(A)\), where
\[
 L_1(A)=\sum_{n\ge1}\frac{A^{n-1}}n,\qquad
 L_2(A)=\sum_{n\ge1}\frac{A^{2n-2}}n .
\]
For \(A\in t\mathbb Z_t\) both belong to \(1+t\mathbb Z_t\)
and are 1-Lipschitz. For the latter claim, termwise
factor \(A^j-B_0^j\) by \(A-B_0\); every term's difference
has valuation at least \(v_t(A-B_0)\), since
\(n-2\ge v_t(n)\) for \(n\ge2\) and \(t\) odd.
This is the weaker inequality needed for \(L_1\) and also
suffices for \(L_2\). Their quotient \(L\) is therefore
1-Lipschitz and \(1\bmod t\). Now
\[
 A L(A)-B_0 L(B_0)
 =(A-B_0)+(A-B_0)(L(A)-1)+B_0(L(A)-L(B_0)).
\]
The two final terms are divisible by one more power of \(t\)
than \(A-B_0\). Thus
\(v_t(\alpha_t(Q_1)-\alpha_t(Q_2))=v_t(Q_1-Q_2)\).
In particular, when both sources pay \(t^u\), their
exponents are congruent modulo \(t^u\) if and only if their
powered bases are. A common exponent gives the pairwise cap
\(\min(v_t(z_1+1),v_t(z_2+1))\le v_t(Q_1-Q_2)\).
For our threshold \(k\), at most one source
in the baseline residue class can be heavy.

For a residue \(u\notin\{0,1,-1\}\bmod t\), the baseline
denominator \(Q+1\) is a unit. By exponent synchronization,
for all powered bases in this residue it suffices to study
\(f(X)=X^\ell+X+2\) for one representative prime \(\ell\).
Indeed the powers agree modulo \(t^k\) for all these units.
If \(f\) has a root at \(u\) and \(f'(u)\) is a unit, then
the first divided difference \( (f(Q_1)-f(Q_2))/(Q_1-Q_2)\)
of two bases in that residue is a unit. Two heavy sources
would force \(v_t(Q_1-Q_2)\ge k\), impossible since
\(k>2\log_t B\). If the root is singular, the equations
\(u^\ell=-u-2\) and \(f'(u)=0\) require
\(\ell\equiv u/(u+2)\bmod t\), and \(u+2\ne0\).
This residue for \(\ell\) is neither 0 nor 1.
Thus \(f''(u)/2\) is a unit. For three distinct bases in
the same residue the second divided difference
\[
 \sum_{i=1}^{3}\frac{f(Q_i)}
                    {\prod_{j\ne i}(Q_i-Q_j)}
\]
is an integer congruent to \(f''(u)/2\bmod t\), as follows
by expanding each monomial about \(u\).
If all three valuations were at least \(k\), each displayed
summand would have positive valuation, since both factors
of every denominator have size at most \(B\). This contradicts
the unit divided difference and leaves at most two heavy
sources in the singular residue. Finally, residues 0 and 1
make the alternating quotient equal to 1 modulo \(t\), and
cannot pay an odd \(t\). This proves the \(2t\) bound.

Consequently, for \(n_0\) such sources in one synchronized
class, with \(\ell_{\max}=\max_i\ell_i\), the
[pointwise two-log valuation estimate](erdos1052-singleton-primitive-descendant-cost.md#an-effective-bound-on-payments-anywhere-on-a-selected-path)
gives the stronger aggregate bound
\[
 \sum_i v_t(z_i+1)\log t
 \ll n_0\log(2B)
 +\frac{t^2}{\log t}\,(1+\log B+\log t)^2\log(\ell_{\max}+3).
 \tag{3}
\]
Every light donor contributes at most \(2\log B\),
and at most \(2t\) heavy donors need the two-log bound.
For fixed \(t\), the factor multiplying the logarithm of
the largest exponent no longer grows linearly with the
number of donors in the synchronized class.

### Transfer after affine path shifts

The generic divided-difference argument extends to the
numerators \(f(X)=X^\ell+KX+(K+1)\) of the affine paths
\(z=Ax-B_0\) in the singleton estimate, with \(K=A+B_0\).
Take a common shifted numerator modulo \(t^k\), meaning
that both \(K\) and the exponent phase are synchronized
to the precision above. A payment with valuation at least
\(k\) forces the numerator to vanish modulo \(t^k\), since
the denominator \(A(Q+1)\) is integral. At a unit root \(u\),
if \(f'(u)=0\) and \(\ell\equiv1\bmod t\), then
\(K+1\equiv0\bmod t\); this follows by combining the
root equality and \(\ell u^{\ell-1}+K=0\).
Therefore whenever \(t\nmid K+1\), every unit root is simple
or has unit \(f''(u)/2\). The same first and second divided
differences bound heavy donors in every residue by two.
The potentially degenerate recipient primes all divide
\(K+1=A+B_0+1\le2A\), so their distinct log weights are
at most \(\log(2A)\), a cost visible in the actual path
multiplier. This is a restriction on synchronized shifted
forms; it does not identify their phases along arbitrary
different donor paths.
