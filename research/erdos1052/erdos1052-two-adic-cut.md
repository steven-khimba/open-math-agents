# Odd successor ratios and 2-adic phase budgets

## A congruence for a residual cut

Suppose a prefix of odd prime-power components has been removed from the abundance equation. Write the target for the remaining components as \(2^hN/M\), with \(N,M\) odd. For each remaining component \(w\) put
\[
 c(w)=v_2(w+1),\qquad u(w)=\frac{(w+1)/2^{c(w)}}w .
\]
Then \(\sum_w c(w)=h\), and the exact identity \(\prod_w u(w)=N/M\) holds in the rationals. Since every denominator is odd it also holds modulo every power of two.

If \(c(w)=1\) and \(w\equiv1\bmod 2^{j+1}\), then \(u(w)\equiv1\bmod 2^j\). In particular an odd base with exponent divisible by \(2^{j-1}\) is neutral modulo \(2^j\) for \(j\ge2\), by the order of odd units modulo \(2^{j+1}\). If all remaining factors but one are either neutral or specified modulo \(2^j\), isolate the last factor as \(u(w)\equiv R\bmod 2^j\). When that component has cost one,
\[
 w\equiv (2R-1)^{-1}\pmod{2^{j+1}}.
\]
Indeed \(2u(w)-1=1/w\) for a cost-one component. The factor \(2\) accounts for the extra bit of precision in the congruence for \(w\).

### The prefix ending at 139021

At binary transfer \(q=65537\), removing \((3,5,7,13,109,157,139021)\) leaves target
\[
 T=\frac{304520495744}{304520488591}
  =2^7\frac{2379066373}{304520488591}.
\]
The prefix saturates \(3,5,7,13\), and the four compulsory bases are \(q,11,79,5347\). The powers at \(11,79,5347\) have even exponents since an odd exponent would supply \(3,5,7\), respectively. The exponent at \(q\) is a multiple of \(4\) by the same checks at \(3,5\). The number of remaining components is odd by reduction of the abundance equation modulo \(3\), since each remaining component is \(1\bmod 3\). A prime factor of the odd successor of \(q\) has order for base \(q\) divisible by \(8\). The known bases other than \(q\) have no such order, so at least one new base occurs. With five components, that sole new base would be \(1\bmod8\), giving all five components cost one and contradicting the residual cost of seven. Hence there are seven components of cost one, including three optional ones.

The whole odd target is \(3\bmod4\). The four compulsory powers have \(u(w)\equiv1\bmod4\), as does any optional recipient of the \(q\)-successor. Exactly one of the three optional components is therefore \(5\bmod8\). It has odd exponent and cannot receive the \(q\)-successor.

There is a stronger conditional check. Suppose the exponents at \(11,79,5347\) are multiples of \(16\), and the exponent at \(q\) has 2-adic valuation at least five. Any odd prime factor of its successor is \(1\bmod64\). Their powers occupy at most two optional slots, since the component \(5\bmod8\) cannot receive the successor of \(q\). Hence one such component exceeds \(q^{15}\), since \((q^{32}+1)/2>q^{30}\). This component and all four compulsory powers are neutral modulo \(32\). For the other optional components \(x,y\) the odd target gives
\[
 u(x)u(y)\equiv11\pmod{32}.
\]
For \(x=43652593\) one has \(u(x)\equiv9\bmod32\), forcing \(y\equiv45\bmod64\). To check the abundance interval, put \(A(v)=1+1/v\) and
\[
 B=A(q^{32})A(q^{15})A(11^{16})A(79^{16})A(5347^{16}),\qquad T_x=T/A(x).
\]
The interval \([\lceil1/(T_x-1)\rceil,\lfloor1/(T_x/B-1)\rfloor]\) is \([1720454738,1720454802]\). A remaining candidate must be \(1\bmod12\), from cost one and saturation of \(3\). Applying also \(\gcd(y(y+1),5\cdot7\cdot13)=1\) leaves \(1720454773,1720454797\), with residues \(53,13\bmod64\). The congruence excludes both. This computation covers the stated high-phase situation and specified \(x\).

## A weighted divisibility constraint on the raw graph

Let \(n\) be unitary perfect, \(a=v_2(n)\), and let \(p,q\) range over its odd prime bases. Write \(e_p=v_p(n)\), \(t_p=v_2(e_p)\), \(s_q=v_2(q-1)\), and \(d_p=(p^{e_p}+1)/2^{v_2(p^{e_p}+1)}\). For an immediate edge \(p^{e_p}\to q\), the order of \(p\bmod q\) has 2-adic valuation \(t_p+1\), so \(t_p\le s_q-1\). The binary origin follows the same rule with \(t_0=v_2(a)\) and odd successor \(2^a+1\). Summing the incoming valuations at each \(q\) gives
\[
 (2^a+1)^{t_0}\prod_p d_p^{t_p}\ \mid\
 \prod_q q^{e_q(s_q-1)} .
\]
More generally, for \(j\ge1\) the binary successor if \(t_0\ge j\), together with all \(d_p\) with \(t_p\ge j\), divides \(\prod_{s_q>j}q^{e_q}\). In logarithmic form, let \(E_j=\sum_{t_p\ge j} e_p\log p\) and \(F_j=\sum_{s_q>j} e_q\log q\). Since \(t_p\ge j\) makes the successor cost one and \(e_p\log p\ge2^j\log3\),
\[
 F_j\ge \left(1-\frac{\log2}{2^j\log3}\right)E_j
       +\mathbf{1}_{t_0\ge j}\log(2^a+1).
\]

In particular, mark repeated vertices with \(t_p\ge s_p\). Every immediate edge between marked vertices increases \(s_p\) strictly. The induced raw graph is acyclic, and every raw cycle meets a simple vertex or an unmarked repeat. On this acyclic graph the sum of the log sizes at any antichain is at most the flux received from outside the marked subgraph, counting the binary origin, unmarked repeats and simple vertices. This follows by processing the strict ancestors of the antichain in topological order, since each odd vertex sends out an odd product smaller than its own size. Suppressing a simple vertex can create an edge across which \(s_p\) decreases, so the argument applies to the raw graph.

## Where the valuation from a large exponent can go

Include the binary origin and let \(H_p=e_p\log p\), with
\(e_2=a\). Put \(m_p=\operatorname{odd}(e_p)\) and
\(z_p=e_p/\tau(m_p)\). For each source and real \(Y\ge1\),
the log weight received by odd bases at most \(Y\) satisfies
\[
 F_p(Y)=\sum_{3\le q\le Y}v_q(p^{e_p}+1)\log q
 \le \frac{Y}{2}\tau(m_p)\log(p+1)+\log e_p.
\]
Here and below the sums over bases are over primes.
For an odd factor \(q\), put \(d=\operatorname{ord}_q(p)/2\).
Then \(d\mid e_p\) with \(e_p/d\) odd and
\(2d\mid q-1\). Lifting the exponent gives
\(v_q(p^{e_p}+1)=v_q(p^d+1)+v_q(e_p/d)\).
The first contributions at each fixed \(d\) total at most
\(\log(p^d+1)\le d\log(p+1)\). For \(q\le Y\) there
are at most \(\tau(m_p)\) possible \(d\), all less than
\(Y/2\). The second contributions total at most \(\log e_p\),
since each is bounded by the valuation of \(e_p\) at its
own prime.

This gives a bound across the full valuation ledger. For
\(Z\ge3\) and \(Y\ge1\),
\[
 \sum_{q>Y,\ q\ \mathrm{odd}} H_q \ge
 \left(1-\frac{Y}{Z}-\frac{2}{Z}
            -\frac{\log Z}{Z\log2}\right)
 \sum_{p:z_p\ge Z}H_p.
\]
Indeed, a source sends at least \(H_p-\log(p+1)\) in odd
log weight. For an odd base its 2-adic cost is either one
or \(v_2(p+1)\) according to exponent parity. For base 2
the successor is odd. Subtract the bound for \(F_p(Y)\),
use \(\log(p+1)\le2\log p\),
\(Y\tau(m_p)/e_p\le Y/Z\), and the decrease of
\((\log t)/t\) for \(t\ge Z\). Finally sum the outgoing
weights and use exact incoming balance at every odd base.
In particular, for fixed \(0<\delta<1\), sources with
\(z_p\ge Z\) force almost all of their log weight into
bases above \(Z^{1-\delta}\) as \(Z\) increases.

The cyclotomic factor gives a sharper bound when the
exponent has many divisors. The baseline contribution for
a fixed \(d\) belongs to \(\Phi_{2d}(p)\), since any
\(q\) of order \(2d\) is absent from every smaller factor
of \(p^{2d}-1\). Its total log weight is at most
\(\varphi(2d)\log(p+1)\), by expressing the cyclotomic
polynomial as a product over roots of unity. Write
\(e_p=km_p\), with \(k\) a power of two, and \(d=kc\).
The weights \(\varphi(2d)/e_p=\varphi(c)/m_p\) give the
distribution of the order \(c\) of a uniform element of a
cyclic group of size \(m_p\). Equivalently \(U=m_p/c\) has
the distribution of \(\gcd(t,m_p)\) with uniform \(t\)
modulo \(m_p\).

For sufficiently large \(e=e_p\), take
\(\alpha=1/\log\log e\le1/2\). The geometric valuations
of \(U\) are independent by the Chinese remainder theorem,
so
\[
 \mathbb E[U^\alpha]\le
 \prod_{\ell\mid m_p}
 \left(1+\frac{\ell^\alpha-1}{\ell-\ell^\alpha}\right)
 =O(1).
\]
For primes \(\ell\le (\log e)^2\), the log of this product
is \(O(\alpha\sum_{\ell\le(\log e)^2}\log\ell/\ell)=O(1)\)
by the elementary Chebyshev bound and partial summation.
For larger primes each term added to 1 is
\(O((\log e)^{-2})\), and there are at most
\(\log e/\log2\) primes dividing \(m_p\).
Since \(q\le Y\) implies \(U>2e/Y\), Markov's inequality at
\(Y=e/(\log e)^L\) gives
\[
 F_p\!\left(\frac{e_p}{(\log e_p)^L}\right)
 \ll \exp(-L)H_p+\log e_p\qquad(L>0).
\]
The constants are absolute. If the threshold is below 1,
the prime sum is empty. Thus the loss can be made arbitrarily
small by fixing \(L\) large and then taking large exponents.

There is also a global moment bound. Put
\(M(e_p)=\sum_{\ell\mid m_p}\log\ell/(\ell-1)\).
Since \(\mathbb E\log U\le M(e_p)\), and the deficit of a
recipient of order \(2d\) is
\((\log e_p-\log q)_+\le\log(e_p/d)=\log U\),
the baseline deficit for source \(p\) is bounded by
\(e_p\log(p+1)M(e_p)\). The lifting correction adds at
most \((\log e_p)^2\le e_p\). Replacing its sent odd
weight by \(H_p\) costs at most
\(\log(p+1)\log e_p\le2H_p\).
Summing and applying the incoming balance yields
\[
 \sum_p H_p\log e_p
 \le \sum_{q\ \mathrm{odd}}H_q\log q
     +2\sum_p H_p M(e_p)+4\log n.
\]

These inequalities control prime-base sizes under log weight
\(H_q\). The height-gap question for simple rows instead
weights a row \(x\) by \(1/(x+1)\); that conversion remains
open.

### At least half the logarithmic size lies above a growing cutoff

Write \(L=\log n\), and let \(K\) be the number of repeated odd
bases. For each fixed \(0<\delta<1/2\), as \(n\) grows through
unitary perfect numbers,
\[
  \sum_{\substack{q>L^{1/2-\delta}\\q\text{ odd}}} e_q\log q
  \ge (1/2-o(1))L.
\]
If \(K\) stays bounded, the same statement holds with cutoff
\(L^{1-\delta}\) for each fixed \(0<\delta<1\).

To prove this, fix \(A>0\), use the indicated cutoff \(Y\), and
put \(E=Y(2\log L)^A\). For large \(L\) each exponent satisfies
\(\log e_p\le 2\log L\). The total \(H_p\) from sources with
\(p\le Y\) and \(e_p\le E\) is \(O(YE)\) by Chebyshev's bound
on \(\sum_{p\le Y}\log p\). With at most \(K\) repeats, the
simple bases instead contribute \(O(Y)\), and the remaining
sources contribute at most \((K+1)E\log Y\), including the
binary origin. Both estimates are \(o(L)\) with their respective
cutoffs for any fixed \(A\).

Every other source with \(p\le Y\) has
\(Y<e_p/(\log e_p)^A\). By the cyclotomic moment bound above,
these sources together send
\(O(e^{-A}L)+o(L)\) log weight to odd receivers at most \(Y\).
For the lifting corrections,
\(\log e_p/H_p\le \log E/(E\log 2)\) once \(E\) is large,
so their sum is \(o(L)\). The total log loss to the dyadic
valuation from all odd sources at most \(Y\) is
\(O(\sum_{p\le Y}\log(p+1))=O(Y)\), and the binary successor
has no dyadic loss.

Let \(W=\sum_{q>Y}H_q\), with the sum over odd primes.
The sources at most \(Y\) therefore send at least
\(L-W-O(e^{-A}L)-o(L)\) to the receivers above \(Y\).
The latter can receive exactly \(W\), by the valuation balance.
Thus \(2W\ge L-O(e^{-A}L)-o(L)\). First let \(L\) grow for
fixed \(A\), then let \(A\) grow.

Likewise the odd receivers at most \(Y\) get at most
\(O(e^{-A}L)+o(L)\) of their log weight from sources with
\(e_p>E\), irrespective of their bases. The other sources
at most \(Y\) carry only \(o(L)\), so the remaining incoming
weight must come from bases above \(Y\) with exponent at most
\(E\). The corresponding constraint on the reciprocal weight that controls
abundance remains open.

### An explicit cutoff from the internal valuation sum

Put \(L=\log n\), and for \(Y\ge3\) set
\[
 W(Y)=\sum_{\substack{q>Y\\q\ {\rm odd\ prime}}}e_q\log q.
\]
There is an absolute constant such that
\[
 2W(Y)\ge
 L-O\left(Y^2\log Y+\frac{Y\log(2L)}{\log Y}\right).
 \tag{4}
\]
In particular at least \((1/2-o(1))L\) lies above
\(Y=\sqrt{L}/(\log L)^{1/2+\epsilon}\) for each fixed
\(\epsilon>0\). More generally the same holds whenever
\(Y=o(\sqrt{L/\log L})\).

To prove the estimate, let \(I\) be the total log valuation
sent between components with prime bases at most \(Y\), including
the binary component on both sides. At a fixed odd receiver
\(q\le Y\), the sum of the baseline valuations from donors with
prime bases at most \(Y\) is at most
\[
 \sum_{\substack{p\le Y\\p\ {\rm prime}}}
          v_q(p^{q-1}-1)\ \ll\ Y+q\log Y
\]
by the [multiplicative count for baseline valuations](erdos1052-large-exponent-cut.md#incoming-and-outgoing-estimates-at-different-heights).
Here the binary baseline belongs to the same sum with \(p=2\).
A contributing odd edge has \(v_q(p^d+1)=v_q(p^{q-1}-1)\)
for \(d=\operatorname{ord}_q(p)/2\), and its remaining term is
\(v_q(e_p)\). Multiply by \(\log q\) and sum over odd primes
\(q\le Y\). Chebyshev's estimate gives \(\sum_{q\le Y}\log q\ll Y\)
and \(\sum_{q\le Y}q\log q\ll Y^2\). Thus the internal baseline
is \(O(Y^2\log Y)\).

For each donor the sum of the exponent corrections is at most
\(\log e_p\le\log(2L)\), since \(e_p\log p\le L\).
There are \(O(Y/\log Y)\) prime bases at most \(Y\), including
two. The total internal output to two is at most
\(\sum_{3\le p\le Y}\log(p+1)=O(Y)\), since
\(v_2(p^{e_p}+1)\le v_2(p+1)\) for odd \(p\). These estimates
give the error term in (4) as an upper bound on \(I\).

The exact total incoming log valuation to bases at most \(Y\)
is \(L-W(Y)+\log2\). The complete outgoing valuation weight
from bases above \(Y\) is at most \(W(Y)+\log2\), because the
sum of all log abundances is \(\log2\). Hence
\(L-W(Y)+\log2\le I+W(Y)+\log2\), which proves (4).

The same estimate applies to a selected set \(S\) of odd bases
at most \(Y\), together with the binary component. In the bound
on \(I\), replace \(Y^2\log Y\) by
\[
 O\left(Y\sum_{q\in S}\log q
        +\log Y\sum_{q\in S}q\log q
        +\sum_{p\in S}\log(p+1)\right)
\]
and replace \(Y/\log Y\) by \(1+|S|\). The lower bound then
concerns the log weight of the complement of the selected set,
which may include bases at most \(Y\).

## A circulation that survives graph budgets

Compressed valuation balance and dissipation alone admit arbitrarily large repeated powers at fixed transfer. Take \(D=3\), two bases \(3,5\) with powers \(3^e,5^f\), and cost one at each. Give base \(3\) one unit from the binary origin, send \(5^f\) along \(3\to5\), and send \(3^{e-1}\) along \(5\to3\). Choose \(e,f\) with \(1/2<5^f/3^e<2/3\). The row abundances from the compressed identities are then \(2\cdot5^f/3^e\) and \(2\cdot3^{e-1}/5^f\), each in \((1,2)\) with product \(4/3\). An irrational rotation by \(\log_3 5\), restricted to arithmetic progressions for \(e,f\), gives arbitrarily large pairs satisfying the same inequality.

These pairs can satisfy the immediate support order tests \(e\equiv2\bmod4\), \(f\equiv1\bmod2\). For any fixed \(j\) they can also satisfy \(e\equiv2\bmod2^j\), \(f\equiv1\bmod2^j\). Then the odd successor identity modulo \(2^j\) agrees with that at \(3^2,5\), where it holds exactly. The normalized transition weights on the two directed edges have product \((e-1)/e\), so the spectral radius tends to one at fixed \(D\) and fixed graph size. Actual successor equalities exclude these growing pairs. Cost one leaves no simple descendants in either group, so the true local abundances tend to one. Any argument using a uniform gap for this normalized graph needs a constraint from the actual successors.

## Width or outgoing transfer above a dyadic stratum

Let \(S\) be any nonempty set of \(m\) odd bases of an actual
unitary perfect number. Suppose all its bases are \(1\bmod2^K\),
where \(K\ge2\), and all their exponents are at least \(b\ge1\).
Let \(P\) be the product of all outside odd input factors
entering these columns, including input from the binary origin,
and let \(O\) be the product of all outgoing odd factors to the
complement. Both products count the exact multiplicities.
Then
\[
  2^m O > (2^{\min(m,K)}-1)\frac{2^{Kb}}{Z_b(m)},
  \qquad
  Z_b(m)=\sum_{j=1}^m j^{-b}.                         \tag{5}
\]
Thus a set of small widths in this stratum must send out a large
odd product. For an outflow-closed set, such as a sink strongly
connected component, \(O=1\). In that case \(m>K\), and
\[
 m>(b+1)K+\log_2(1-2^{-K})-\log_2 Z_b(m).              \tag{6}
\]
For \(b\ge2\) this implies \(m\ge(b+1)K-1\).
For \(b\ge3\) it gives \(m\ge(b+1)K\).
The case \(b=1\) has \(Z_1(m)\le1+\log m\).
Every row in such a set costs one, so these lower bounds
also constrain \(a+1\) for any closed set of the stated kind.

To prove the bounds, observe that every row in the set costs
one since its power is \(1\bmod4\). Cancel the internal factors
using exact valuation balance. For the product of abundances
\(A=\prod_{q\in S}(1+q^{-e_q})\), this gives \(A=2^mO/P\).
Here \(1<A<2\), and \(P\equiv1\bmod2^K\) since all its prime
factors are in \(S\). The positive integer
\(\Delta=2^mO-P\) is therefore \(-1\bmod 2^{\min(m,K)}\).
It follows that
\[
 \log A=-\log\left(1-\frac{\Delta}{2^mO}\right)
   >\frac{\Delta}{2^mO}
   \ge\frac{2^{\min(m,K)}-1}{2^mO}.
\]
Order the distinct bases increasingly. The \(j\)-th is at
least \(1+j2^K\), so \(\log A\le2^{-Kb}Z_b(m)\), giving (5).
When \(O=1\), the interval \(2^{m-1}<P<2^m\) and its residue
exclude \(m\le K\). Substituting \(m>K\) yields (6).
The integer bounds use \(Z_b(m)<1+1/(b-1)\) for \(b>1\).

There is also a parity condition for closed sets. Let
\(K=\min_{q\in S}v_2(q-1)\ge2\). Writing
\(q=1+2^K r_q\), the normalised row factor is
\[
  \frac{q^{e_q}+1}{2q^{e_q}}
      \equiv 1+2^{K-1}e_q r_q\pmod{2^K}.
\]
The product of these factors is \(1/P\equiv1\bmod2^K\)
when the set is closed. Hence an even number of rows
with \(v_2(q-1)=K\) may have odd exponent. A unique such
row forces an edge leaving the set. More precisely, for
an arbitrary cut in this stratum, \(O\) modulo \(2^K\)
is \(1+2^{K-1}\sum_{q\in S}e_q r_q\).

An odd modulus gives a related condition without assuming
the rows cost one. If every base in an odd set \(S\) is
\(1\bmod M\) for an odd \(M>1\), write \(c_q=v_2(q^{e_q}+1)\)
and \(B=\sum_{q\in S}(c_q-1)\). The normalised row factors
have product \(2^B O/P\). All of them and \(P\) are
\(1\bmod M\), so \(O\equiv2^{-B}\bmod M\). In particular
\(\operatorname{ord}_M(2)\mid B\) if the set is closed.
If \(B>0\), this uses at least \(\operatorname{ord}_M(2)\)
units of the global dyadic budget. The odd-modulus condition
is automatic in a closed group consisting only of cost-one
rows.

## Exponential phase demand inside a closed region

Let \(W\) be an outflow-closed set of odd bases. Write
\(t_p=v_2(e_p)\), \(s_p=v_2(p-1)\), \(m_p=e_p/2^{t_p}\),
and \(H_p=e_p\log p\). For \(t_p\ge1\), put
\(\delta_p=\log(2p^{e_p}/(p^{e_p}+1))\).
For \(j\ge1\) define \(P_j=\{p\in W:t_p\ge j\}\)
and \(Q_j=\{p\in W:s_p>j\}\). Let \(F_j\) be the total
incoming log weight into \(Q_j\) from outside \(W\),
including the binary origin. The exact column balance
gives
\[
  \sum_{p\in P_j\setminus Q_j}H_p+F_j
   \le \sum_{q\in Q_j\setminus P_j}H_q
                       +\sum_{p\in P_j}\delta_p .      \tag{7}
\]
Indeed every row of \(P_j\) sends its entire odd output
to \(Q_j\) by the order condition. Its output has
logarithmic weight \(H_p-\delta_p\). The slack in (7)
is precisely the flow into \(Q_j\) from \(W\setminus P_j\).
This accounts for each closed region separately, so a
recipient in another region cannot absorb the phase demand.

Multiply (7) by \(2^{-j}\) and sum over \(j\).
A row with \(t_p\ge s_p\) appears on the left at every
level \(s_p\le j\le t_p\), and a row with \(t_q<s_q-1\)
appears on the right at \(t_q<j<s_q\). The geometric
sums give
\[
\begin{aligned}
 &\sum_{p:\,t_p\ge s_p} m_p(2^{t_p-s_p+1}-1)\log p
             +\sum_{j\ge1}2^{-j}F_j\\
 &\quad\le
   \sum_{q:\,t_q<s_q-1}m_q(1-2^{t_q-s_q+1})\log q
             +\sum_{p:\,t_p\ge1}\delta_p(1-2^{-t_p}).    \tag{8}
\end{aligned}
\]
The last sum is less than \(|W|\log2\). Thus a high
phase at a base with relatively small \(s_p\) requires
an exponentially large contribution from the odd parts
of exponents and the log bases on the other side of the
cut, unless such a closed region also has large width.
The estimate still permits unmarked bases of increasing
size or increasing odd exponent part.
