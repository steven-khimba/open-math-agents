# Large-order payments must escape a high-exponent small-base set

Let \(n\) be unitary perfect, and let \(e_q=v_q(n)\) for an odd
prime \(q\). Treat the direct successor \(q^{e_q}+1\) of each
repeated base as paying \(v_r(q^{e_q}+1)\) copies at an odd base
\(r\). The log weight of a payment is its number of copies
times \(\log r\). In particular independent payments to the same
base share its full capacity \(e_r\log r\). All logarithms are
natural unless otherwise specified.

Fix \(B>\lambda>1\). There is \(Q_0=Q_0(B,\lambda)\) such that,
for any \(U\ge Q_0\) and any nonempty set
\[
 S\ \subseteq\ \{q:Q_0\le q\le U,\ q\text{ repeated},\ e_q\ge q^B\},
\]
the direct payments from \(S\) to primes outside \(S\) with
\(r>q^\lambda\) when the donor is \(q\) have total log weight
\[
 O_S\ \ge\ \frac1{2J}\sum_{q\in S}e_q\log q,\qquad
 J=1+\left\lfloor
 \log_\lambda\left(\frac{\log U}{\log Q_0}\right)
 \right\rfloor .
 \tag{1}
\]
The bound does not require distinct recipient primes between
different sources. The branches through simple primes play
no role until interpreting the outgoing weight.

## Most of one large exponent's successor is at large orders

Write \(e=e_q=2^s m\), with \(m\) odd, and \(P=q^{2^s}\).
The raw layers of \(q^e+1\) are
\[
 F_d=\Phi_{2d}(P),\qquad d\mid m.
\]
Möbius inversion gives
\[
 \left|\log F_d-\varphi(d)\log P\right|
 \le\sum_{u\ge1}P^{-u} =\frac1{P-1}.
 \tag{2}
\]
For an odd prime \(r\mid q^e+1\), let
\(b_r=\operatorname{ord}_r(q)/2^{s+1}\) when used as a layer
index. The order divides \(2e\) but not \(e\), so \(b_r\mid m\)
is an odd integer prime to \(r\). Its raw layer appearances
are \(d=b_r\) with valuation \(v_r(q^{2^s b_r}+1)\)
and \(d=b_r r^j\), \(1\le j\le v_r(m)\), each with valuation
one. Indeed for \(b_r\mid d\) the valuation of \(q^{2^s d}+1\)
is \(v_r(q^{2^s b_r}+1)+v_r(d/b_r)\) by odd lifting, and it
is zero for other \(d\). Inverting on divisors proves the
appearance formula. The total log weight of all imprimitive
copies for all \(r\) is at most \(\log m\).

The primitive occurrence of \(r\le Y\) has
\(2^{s+1}b_r=\operatorname{ord}_r(q)\le r-1<Y\).
Thus the log weight of all odd recipients at most \(Y\) is
\[
 \begin{split}
 \sum_{\substack{r\le Y\\r\text{ odd prime}}}
       v_r(q^e+1)\log r
 &\le \log m+
     \sum_{\substack{d\mid m\\2^{s+1}d<Y}}\log F_d\\
 &\ll \log m+Y\tau(m)\log q .
 \end{split}
 \tag{3}
\]
For the last inequality use \(\varphi(d)\le d\), (2), and
\(\log P=2^s\log q\). The factors of two in \(F_1\) only
enlarge this upper bound. The total odd output is at least
\(e\log q-\log(q+1)\), since the dyadic part of \(q^e+1\)
is at most that of \(q+1\) for any exponent \(e\).
Set \(Y=q^\lambda\) and use the elementary divisor bound
\(\tau(m)\ll_\epsilon m^\epsilon\) with
\(\epsilon=(B-\lambda)/(2B)\). Then
\[
 \frac{Y\tau(m)}e
 \ll q^\lambda e^{-1+\epsilon}
 \le q^{-(B-\lambda)/2}.
\]
The relative errors \(\log m/(e\log q)\) and
\(\log(q+1)/(e\log q)\) are also \(O_{B,\lambda}(q^{-\kappa})\)
for some \(\kappa>0\). Thus every \(q\in S\) sends good
log weight at least \((1-\delta_q)w_q\), with
\(w_q=e_q\log q\) and \(0\le\delta_q\ll_{B,\lambda}q^{-\kappa}\).
A payment is called good here if its recipient exceeds
\(q^\lambda\).

## The weighted rank inequality

For \(q\in S\) set
\[
 j(q)=1+\left\lfloor
 \log_\lambda\left(\frac{\log q}{\log Q_0}\right)
 \right\rfloor .
\]
Then \(1\le j(q)\le J\), and every good edge within \(S\)
has \(j(r)\ge j(q)+1\). In the sum of each origin's good
outgoing weight times \(j(q)\), an internal edge is therefore
weighted at most \(j(r)-1\), using its recipient's rank.
The total internal good weight into \(r\) is at most
\(w_r=e_r\log r\) by the full valuation balance. Every
external edge has rank weight at most \(J\). Consequently
\[
 \sum_{q\in S}j(q)(1-\delta_q)w_q
 \le\sum_{r\in S}(j(r)-1)w_r+J O_S .
\]
Choose \(Q_0\) large enough for \(j(q)\delta_q\le 1/2\)
for every \(q\ge Q_0\), uniformly independently of \(U\).
This is possible since \(j(q)\ll_\lambda1+\log\log q\)
for \(Q_0\ge3\), whereas \(\delta_q\ll q^{-\kappa}\).
Rearranging proves (1).

A simple prime outside \(S\) can be used once; all values
of such simple recipients up to \(Y\) together contribute
at most \(\vartheta(Y)=\sum_{r\le Y,\ r\ {\rm prime}}\log r\).
A repeated external recipient at \(r\) contributes at most
\(e_r\log r\). Thus if there are no simple recipients above
\(Y\) among the good outward edges, then the actual set
of external repeated recipients satisfies
\[
 \sum_{r\notin S\ {\rm repeated,\ reached}} e_r\log r
 \ \ge\ \frac1{2J}\sum_{q\in S}w_q-\vartheta(Y).
 \tag{4}
\]
For a positive right-hand side, either many distinct
external repeated bases are used or some such base has a
full log height at least that amount divided by their count.
More generally the same inequality holds after also adding
the sum of \(\log r\) over distinct simple external
recipients above \(Y\) to the left-hand side.

## Application to the local middle-mantissa ledger

In the [middle-mantissa coupling](erdos1052-middle-mantissa-coupling.md)
the absence of a bounded charged simple donor on the selected
side gives, for any fixed \(B,M_1>0\), an arbitrarily large
reciprocal mass threshold \(M_1\) among recipients
\(q\le U=(\log(a+3))^C\) with actual local receipt \(V_q>q^B\).
Then \(e_q\ge V_q>q^B\), so these primes above \(Q_0\)
can be used in \(S\), after choosing \(M_1\) above the
reciprocal mass of primes below \(Q_0\). This imports (1)
into the branch of that result with no bounded donor.
It is also possible to force as many such sources above
a fixed \(Q_0\) as desired by increasing \(M_1\).
A bounded donor, by itself, does not imply a growing
exponent at its receiver.

## Exponentially near the ceiling

Write \(D\) for the binary transfer, \(b=\lceil\log_2D\rceil\),
\(G_*=2^b-D\), and set \(g=\log(D/G_*)\).
The abundance of the whole residual odd configuration is
\(1+G_*/D\). Hence every residual full row \(r^{e_r}\)
satisfies \(e_r\log r\ge g\).
Every repeated odd row is residual, and a simple prime
directly supplied by a repeated row also lies in the
residual configuration by the unique-supplier rule.

Assume \(g\ge\gamma a\) for some fixed \(\gamma>0\) as
\(a=v_2(n)\) grows. Equivalently, \(G_*/D\le e^{-\gamma a}\).
Fix \(0<\theta<1/B\), put \(U=a^\theta\), and take \(S\) to be
**all** repeated base primes in \([Q_0,U]\).
For sufficiently large \(a\), every such prime has
\[
 e_q\ge \frac{\gamma a}{\log U}\ge U^B\ge q^B .
\]
If a good outward recipient were a repeated prime
\(r\le U\), then \(r>q^\lambda>Q_0\), so it would be in
\(S\). If it were simple and \(r\le U\), its residual
physical row would contradict \(r\ge e^g\).
Thus all the weight in (1) goes above \(U\), and, whenever
\(S\ne\varnothing\), this weight is at least
\[
 \frac{\gamma a\,|S|}{2J}
 \gg_{B,\lambda,\theta,\gamma}
 \frac{a\,|S|}{1+\log\log(a+3)} .
 \tag{5}
\]
The same deduction works with any \(U\ge Q_0\) and \(g\)
satisfying \(g\ge U^B\log U\) and \(e^g>U\), replacing
\(\gamma a\) by \(g\). This assertion concerns the
escaping log weight; a bounded number of very large
full recipient rows can still absorb it.

## Including fixed small bases

The lower cutoff \(Q_0\) in (1) can be replaced by 3 if
the exponent threshold is \(e_q\ge C_0 q^B\), where \(C_0\)
depends on \(B,\lambda\). Indeed the main relative error
\(q^\lambda e_q^{-1+\epsilon}\) then has the additional
factor \(C_0^{-1+\epsilon}\). The other relative errors
are bounded by a constant times \(e_q^{-1/2}\), and likewise
gain a power of \(C_0^{-1}\). Since all these errors decay
as a fixed inverse power of \(q\), one can make their sum
at most \(1/(2j(q))\) for all \(q\ge3\), with rank now
defined using \(Q_0=3\). The weighted proof is unchanged.

At the exponentially near-ceiling scale this strengthened
threshold holds eventually at every repeated base up to
\(a^\theta\) if \(\theta<1/B\). Their set is nonempty for
large \(a\) by the
[polylogarithmic indirect-receiver bound](erdos1052-local-receiver-sieve.md).
Take \(S\) to be the entire set of repeated bases at most
\(a^\theta\). All escaping good payments go above \(a^\theta\)
and satisfy (5), now also charging the fixed bounded bases
when they are present.

## Two-step pressure from one even-exponent receiver

Suppose \(q^e\) is one repeated source with \(e=2^s m\),
\(s\ge1\). Every immediate odd receiver has base
\(r\equiv1\bmod2^{s+1}\) and therefore, if \(r\) is simple,
the cost of \(r+1\) is one. Write
\[
 r+1=2q^{h_r}D_r,\qquad (q,D_r)=1,\qquad h_r\ge0.
\]
Let \(N\) count the immediate simple recipients and put
\(u=\operatorname{ord}_{2^s}(q)\), taking the group modulo
2 to have order one. For each fixed \(D\), the exponents
\(h_r\) of those recipients with \(D_r=D\) lie in one
progression modulo \(u\), since \(q^{h_r}D\equiv1\bmod2^s\).
They are distinct because \(r=2q^{h_r}D-1\).
If \(n_D\) such exponents have sum \(E_D\), then
\(E_D\ge u n_D(n_D-1)/2\). The complete incoming
capacity at \(q\) gives \(\sum_D E_D\le e\). Thus
Cauchy–Schwarz gives
\[
 \#\{r\text{ immediate simple}:D_r\le Y\}
 \le \lfloor Y\rfloor+\sqrt{2\lfloor Y\rfloor e/u}.
 \tag{6}
\]
If \(Y=\lfloor\min(N/8,N^2u/(128e))\rfloor\ge1\),
then at least \(3N/4\) immediate simple rows have
\(D_r>Y\). Each such row pays at least one base other
than \(q\). At most \(\pi(L)\) of them can pay only simple
bases at most \(L\) outside \(q\), since no two can pay the
same simple prime. The rest each supply a distinct simple
grandchild above \(L\) or make a payment to an external
repeated prime other than \(q\). Thus for a sufficiently
small absolute \(c>0\), taking \(L=cN\log(2N)\) gives at
least \(N/2\) rows of this latter type for large \(N\).
Deduplicating the repeated primes can lose at most the
number of available valuation units at those primes.
For example if the external repeated recipients have
exponent at most \(E_0\), a family of \(M\) rows of this
type without a large simple grandchild uses at least
\(M/E_0\) distinct external repeated bases.

Another estimate controls the log mass of cheap-to-external
immediate simple rows. For fixed \(D\), the relations
\(r\mid q^e+1\) and \(2Dq^{h_r}\equiv1\bmod r\) imply
\(r\mid (2D)^{2e}-1\). Distinct such \(r\) therefore obey
\[
 \sum_{\substack{r\text{ immediate simple}\\D_r\le Y}}\log r
 \le 2e\sum_{1\le D\le Y}\log(2D).
 \tag{7}
\]
For growing \(q\), the fraction of total source log weight in
such rows is \(O(Y\log(2Y)/\log q)\). Unlike (6), this is a
mass bound even if there are few immediate simple recipients.

### A linear two-step bound when \(2q\mid e\)

Write \(v=v_q(m)\ge1\). The raw layers \(d\mid m\) with \(q\mid d\)
have combined leading log degree
\[
 2^s\log q\sum_{\substack{d\mid m\\q\mid d}}\varphi(d)
 = e\log q(1-q^{-v}).
\]
This follows from multiplicativity and
\(\sum_{i=1}^{v}\varphi(q^i)=q^v-1\).
By (2) and the raw appearance formula, the total log weight
\(M\) in primitive copies of these layers is at least
\[
 e\log q(1-q^{-v})-\frac{\tau(m)}{q^{2^s}-1}-\log m.
\]
Each retained receiving prime \(r\) satisfies \(r\equiv1\bmod q\)
as well as \(r\equiv1\bmod2^{s+1}\). If \(r\) is repeated,
count the selected primitive copies delivered to this external
base at the first step. If \(r\) is simple, the odd part
\((r+1)/2\) is prime to \(q\), so count its full odd payments
at the second step. Their log weight is at least
\(\log r-\log2\). The resulting transfers away from \(q\)
at these two steps have total log weight at least
\[
 e\log q(1-q^{-v})-o(e\log q)\qquad(e\log q\to\infty),
 \tag{8}
\]
uniformly in this phase. For the loss from the simple roots,
split their count at \(Z=(e\log q)^{1/2}\): there are at most
\(Z\) below this bound, and at most \(M/\log Z\) above it.
The other errors are \(o(e\log q)\) by the divisor bound.

Each simple second-step recipient is distinct, and those up
to \(Y\) contribute at most \(\vartheta(Y)\). Each repeated
recipient is charged at most its full exponent: if it appears
at both steps, the two payments have distinct suppliers.
Consequently large simple second-step rows and the sum of full
log heights at distinct external repeated recipients together
account for (8) less \(\vartheta(Y)\). For example, when there
is no simple second-step row above \(Y=o(e\log q)\), at least
\((1-q^{-v}-o(1))e\log q\) of capacity is imposed on the
external repeated set. If there are at most \(K\) of those bases,
one of their full rows is at least
\(q^{(1-q^{-v}-o(1))e/K}\). Condition \(2q\mid e\) is not implied
by middle-mantissa localization and is essential to this version
of the argument.
