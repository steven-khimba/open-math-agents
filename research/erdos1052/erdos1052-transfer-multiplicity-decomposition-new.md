# Transfer multiplicity: lifts, Wieferich baselines and Pratt collisions

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be a unitary perfect number with \(a\ge1\), let \(S=2^a+1\), and let \(D\) be the
odd transfer from the binary group to repeated odd bases.  Write
\(J=\Omega(D)\).  This note separates three arithmetically different
sources of transfer multiplicity:

1. one initial copy at each receiving prime;
2. ordinary LTE amplification coming from prime factors of a donor
   exponent;
3. minimal-order, or Wieferich, multiplicity and branching collisions
   in the binary simple forest.

The resulting formulas are unconditional, but they do **not** bound
\(J\) uniformly.  They isolate the two terms which a uniform argument
would still have to control.

## Direct seed receipts

Let \(R_0\) be the repeated odd bases which divide \(S\), and put

\[
 D_0=\prod_{q\in R_0}q^{v_q(S)}.
\]

For every odd prime \(q\mid S\), set

\[
 d_q=\frac{\operatorname{ord}_q(2)}2,
 \qquad
 \lambda_2(q)=v_q(2^{d_q}+1).
\]

Then \(d_q\mid a\), \(a/d_q\) is odd, and \(q\nmid d_q\).  Odd-prime
LTE therefore gives the exact identity

\[
 v_q(S)=\lambda_2(q)+v_q(a).                         \tag{1}
\]

Moreover,

\[
 \lambda_2(q)=v_q(2^{q-1}-1),                       \tag{2}
\]

because \(\operatorname{ord}_q(2)=2d_q\), the factor
\(2^{d_q}-1\) is not divisible by \(q\), and \(q\) does not divide
\((q-1)/(2d_q)\).  Thus \(\lambda_2(q)-1\) is precisely the base-two
Wieferich excess at \(q\).

Define

\[
 W_2=\sum_{q\in R_0}(\lambda_2(q)-1).
\]

Every seed prime outside \(R_0\) has seed valuation one: otherwise the
seed alone would make it a repeated base.  Summing (1) consequently
gives

\[
 \boxed{
 \Omega(D_0)=|R_0|+W_2+\sum_{q\in R_0}v_q(a)
 \le |R_0|+W_2+\Omega(a).
 }                                                       \tag{3}
\]

In particular, after excluding Wieferich excess, all direct-seed
amplification beyond one copy per receiver is at most
\(\Omega(a)\le\log_2 a\).  This concerns only \(D_0\); indirect
payments made by simple descendants are not included.

## The same decomposition on direct odd edges

Let \(p\ne q\) be odd primes and suppose \(q\mid p^e+1\).  Put

\[
 d_{p,q}=\frac{\operatorname{ord}_q(p)}2,
 \qquad
 \lambda_p(q)=v_q(p^{d_{p,q}}+1).
\]

As above, \(d_{p,q}\mid e\), \(e/d_{p,q}\) is odd, and
\(q\nmid d_{p,q}\).  Hence

\[
 \boxed{
 v_q(p^e+1)=\lambda_p(q)+v_q(e).
 }                                                       \tag{4}
\]

For any set of distinct direct receivers of the same donor, (4) gives

\[
 \sum_q\bigl(v_q(p^e+1)-\lambda_p(q)\bigr)\le\Omega(e),
 \qquad
 \sum_q\bigl(v_q(p^e+1)-\lambda_p(q)\bigr)\log q
 \le\log e.                                             \tag{5}
\]

Thus a direct repeated-donor cycle can carry large multiplicity only
through prime factors of donor exponents or through the generalised
Wieferich baselines \(\lambda_p(q)\).  Formula (5) does not apply to
an indirect terminal equation \(x+1=2^c q^h m\), where the simple row
has exponent one and all \(h\) copies belong to its baseline.

## Primitive seed primes forced by ordinary amplification

There is a complementary size restriction on the terms \(v_q(a)\) in
(3).  For \(q\in R_0\), put \(s=v_2(a)\) and \(k_q=v_q(a)\).  For
every \(1\le j\le k_q\), Bang--Zsigmondy supplies a prime
\(r_{q,j}\) with

\[
 \operatorname{ord}_{r_{q,j}}(2)=2^{s+1}q^j,           \tag{6}
\]

apart from the single order-six exception
\((s,q,j)=(0,3,1)\).  Such a prime divides
\(2^{2^s q^j}+1\), and it also divides \(S\), since
\(a/(2^s q^j)\) is odd.  The primes in (6) are distinct for distinct
pairs \((q,j)\), because their orders are distinct.  Since
\(r_{q,j}\equiv1\pmod {2^{s+1}q^j}\), selecting one copy of each in
\(S\) gives

\[
 \boxed{
 \sum_{q\in R_0}\sum_{j=1}^{k_q}{}'
   \bigl((s+1)\log2+j\log q\bigr)
 <\log(2^a+1),
 }                                                       \tag{7}
\]

where the prime denotes omission of the order-six exception.  The
unweighted count \(\sum_{q\in R_0}k_q\le\Omega(a)\) is already logarithmic;
(7) additionally prevents many large amplification powers from being
hidden in that count.

## Adding the binary simple forest

Let \(F\) be the actual simple odd rows reachable from the binary seed,
stopping at repeated bases.  Let \(M_F\) count the Mersenne primes in
\(F\), and define the branching excess

\[
 B_F=
 \sum_{x\in F:\,\Omega_o(x+1)>0}
       \bigl(\Omega_o(x+1)-1\bigr),                    \tag{8}
\]

where \(\Omega_o\) counts odd prime factors with multiplicity.  The
exact binary Pratt identity from
[the Pratt replenishment note](erdos1052-pratt-replenishment.md#all-primitive-layers-with-a-shared-mersenne-budget)
is

\[
 \Omega_o(S)-J=M_F-B_F.                                \tag{9}
\]

Applying (1) to every seed prime, and observing again that every seed
valuation above one belongs to a base in \(R_0\), turns (9) into the
exact decomposition

\[
 \boxed{
 J=\omega(S)+W_2+\sum_{q\in R_0}v_q(a)-M_F+B_F.
 }                                                       \tag{10}
\]

Equivalently, if the Wieferich-excess sum is initially taken over all
distinct primes dividing \(S\), every term outside \(R_0\) is zero;
thus that whole-seed sum is exactly the \(W_2\) used above.

Consequently

\[
 \boxed{
 J\le \omega(S)+W_2+\Omega(a)+B_F.
 }                                                       \tag{11}
\]

The related full-Pratt collision identity in
[the transfer-multiplicity note](erdos1052-pratt-transfer-multiplicity.md)
states that

\[
 \frac{D}{\operatorname{rad}(D)}\mid P_T,              \tag{12}
\]

where \(P_T\) is the integer collision product of the complete virtual
Pratt closure.  Equations (10)--(12) describe the same obstruction in
two forms: excess transfer multiplicity must be present either already
in the seed valuations or in collisions created by simple-row
branching.

The companion `erdos1052-transfer-decomposition-replay.py` reconstructs
the binary forests and checks (10) on the five known examples. In Wall's
example, it obtains `D=125`, `J=3`, seed width `4`, `M_F=2` and
`B_F=1`, with zero Wieferich excess and ordinary lift. This is a finite
regression check, not a proof of (10) for arbitrary numbers.

## Limitation

Neither \(W_2\) nor \(B_F\) currently has an absolute uniform bound.
The elementary estimate in `erdos1052-seed-sublinear-multiplicity-new.md`
does give \(W_2=O(a/\log a)\), but does not bound \(B_F\). Direct
cycle conservation controls logarithmic transfer mass and (5) controls
ordinary LTE lifts, but neither controls a high-power terminal payment
\(q^h\mid x+1\).  The residual Pratt identity also need not grow with
\(h\): a repeated receiver exponent which is a power of two has only
one odd divisor layer.  Therefore (10) is a precise unrestricted
decomposition, not an upper bound for \(J\) in terms of exterior width
or \(\tau(\operatorname{oddpart}a)\).  A uniform argument still needs
new control of Wieferich excess, binary branching collisions, or the
successor closure forced by such concentrated terminal payments.
