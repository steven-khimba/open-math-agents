# Direct returns from a high-phase successor

Let \(n\) be unitary perfect. An odd row \(x^f\) supplies
\(v_p(x^f+1)\) copies to an odd prime \(p\). This note bounds direct
returns to fixed receiving bases, including returns from immediate
factors of \(p^E+1\) when \(E=2^t\) grows. The approximation
bounds are ineffective. The cofactor and path identities are exact.

## A simultaneous bound at fixed receiving bases

Fix a finite set \(S\) of odd primes and \(\epsilon>0\). Put
\[
 b_p(x)=v_p(x^{p-1}-1)
 \quad\text{and}\quad
 W_S(x,f)=\sum_{p\in S}v_p(x^f+1)\log p.
\]
For integers \(x\ge2\) and \(f\ge1\),
\[
 \sum_{p\in S}b_p(x)\log p+v_2(x-1)\log2
    \le (1+\epsilon)\log x+O_{S,\epsilon}(1).             \tag{1}
\]
The term at 2 may be omitted or replaced by
\(v_2(Bx-A)\log2\), for fixed nonzero integer \(B\) and fixed
integer \(A\), when \(Bx\ne A\).

For each \(p\nmid x\), the \(p-1\) roots of unity of order
dividing \(p-1\) in \(\mathbb Z_p\) lie in distinct nonzero
residue classes. Only the root \(\zeta_p\equiv x\bmod p\)
contributes, so \(b_p(x)=v_p(x-\zeta_p)\). For \(p\mid x\),
\(b_p(x)=0\). Split into finitely many choices of these classes.
Apply the [\(p\)-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/Padicsubspace.pdf#page=2)
(Theorem 11.1.2) to \((x,1)\) with forms \(X,Y\) at infinity,
\(X-\zeta_pY,Y\) at the active odd primes, and \(BX-AY,Y\) at 2.
For each fixed choice, the product of form values is \(x\)
times the negative exponential of the sum of valuations in (1),
using the stated replacement at 2. A product at most \(x^{-\epsilon}\)
confines \((x,1)\) to finitely many rational lines, each meeting
\(Y=1\) at most once. Absorb the finite exceptional integers for
which the sum is defined into the constant.

For a prime \(p\in S\) actually dividing \(x^f+1\), let
\(d=\operatorname{ord}_p(x)/2\). Then \(f/d\) is odd, \(p\nmid d\),
and LTE gives \(v_p(x^f+1)=b_p(x)+v_p(f)\). In particular,
\[
 W_S(x,f)+v_2(x-1)\log2
 \le (1+\epsilon)\log x+\log f+O_{S,\epsilon}(1).         \tag{2}
\]
One may replace \(\log f\) by the log of the part of \(f\)
supported on \(S\), or sum only the lift terms at receiving primes
that are actually hit. In particular a repeated row \(x^f\) of
growing value sends at most \((1/2+o(1))\log(x^f)\) directly to
\(S\), uniformly for \(f\ge2\). If its 2-adic stratum
\(v_2(x-1)\) grows, (2) also deducts that stratum from the
available log weight. For the uniform \(o(1)\), divide (2)
by \(f\log x\), first fixing \(\epsilon\). The error and lift
terms divided by \(f\log x\) tend uniformly to zero as \(x^f\)
grows, since either \(x\) or \(f\) tends to infinity.

The replacement at 2 also handles short unary stretches. If a
simple primitive root \(z\) of a source of phase \(t\) and a
descendant base \(x\) satisfy \(z=2^k x-V\) with
\(0\le V\le2^k-1\) and \(k\le K\), use \(B=2^k,A=V+1\)
in (1). The order at \(z\) implies \(v_2(Bx-A)\ge t+1\).
There are finitely many affine forms at fixed \(K\), so their
constant can be taken uniformly. This gives
\(W_S(x,f)+(t+1)\log2\le(1+\epsilon)\log x+\log f+O_{S,K,\epsilon}(1)\)
whenever the path supplies one copy of \(x\) at its endpoint.

## The cofactor of an immediate receiving prime

Fix an odd prime \(p\) and write
\[
 p^E+1=Cq^b,\qquad q\text{ odd prime},\quad b\ge1.
\]
Here \(C\) includes the power of 2. Both \(q\) and \(C\) are
prime to \(p\). The congruence \(Cq^b\equiv1\bmod p^E\)
gives the exact identity
\[
 b_p(q)+v_p(b)=b_p(C)\qquad\text{if }b_p(C)<E.             \tag{3}
\]
Indeed \(q^{b(p-1)}\equiv C^{-(p-1)}\bmod p^E\) and the
valuation of the right side minus one is \(b_p(C)\). On the
left LTE gives \(b_p(q)+v_p(b)\).

By (1), with the term at 2 omitted, for \(0<\epsilon<1\)
this proves the uniform cap
\[
 b_p(q)\log p \le
     (1+\epsilon)\min(\log C,\log q)+O_{p,\epsilon}(1).    \tag{4}
\]
If \(C>q\), use (1) at \(q\). If \(C\le q\), then
\(C\le\sqrt{p^E+1}\) and (1) first ensures \(b_p(C)<E\)
for sufficiently large \(E\). Then apply (3) and (1) at \(C\).
The remaining bounded values of \(E\) supply only finitely
many factorizations. This distinction allows \(q^b\) to be
larger than \(C\) even when \(q\) itself is smaller.

### An obstruction to near-total direct return

Take \(E=2^t\) with \(t\ge1\), and factor the source's odd part as
\[
 \frac{p^E+1}{2}=\prod_{q\in Q}q^{b_q}.
\]
Write \(f_q=v_q(n)\) and \(s_q=v_2(q-1)\). Let \(D_p\) be the
log weight of the input at \(p\) from outside these immediate
receiving rows, including any seed contribution.
Put \(\mathcal E_p=\log p\sum_{q\in Q}v_p(f_q)\), an upper
bound on the direct return available through exponent lifts.
Write \(L=\log(p^E+1)\). Then for fixed \(p\), as \(t\to\infty\),
\[
 D_p+\mathcal E_p \ \ge\
 \max\left\{
   \sum_{q\in Q}(b_q-1)\log q+\sum_{q\in Q}s_q\log2,\
   2\max_{q\in Q}b_q\log q-L
 \right\}-o(E).                                          \tag{5}
\]
For the first bound, add (1) at the receiving primes \(q\).
Deduct their baseline sum from the required input \(E\log p\),
and use (2) for the lifting correction. For the second, fix
one \(q\) and put \(C=(p^E+1)/q^{b_q}\). Bound the baseline
at \(q\) by (4) and those at all other factors by (1), dropping
the term at 2. The sum of the other \(\log q'\) is at most
\(\log C\), so the total baseline is at most
\(2(1+\epsilon)\log C+O_{p,\epsilon}(|Q|)\).
Subtract from \(E\log p\) and maximise over \(q\).
Every \(q\in Q\) has order \(2E\) for \(p\), so \(q\ge2E+1\),
\(s_q\ge t+1\), and \(|Q|=O_p(E/\log E)\).
The error \(O_{p,\epsilon}(|Q|)\) is \(o(E)\) for fixed
\(\epsilon\), after which \(\epsilon\) can be taken arbitrarily
small. This proves the \(o(E)\) bounds uniformly in the
choice of solution and the final recipient exponents.

In particular, if outside input and exponent lifts both have
weight \(o(E)\), all of the following must hold.

- The log contribution from multiplicities beyond the first
  copy of each successor prime is \(o(E)\).
- The number of distinct immediate factors is \(o(E/\log E)\).
- No single odd prime-power factor accounts for more than half
  of the source's log weight up to \(o(E)\).

If a single block has log weight \((1/2+\eta)L\) for fixed
\(\eta>0\), an asymptotic fraction at least \(2\eta\) of the
valuation at \(p\) has to come from outside the immediate
receiving rows or from their exponent lifts. This applies even
if the dominating block has multiplicity greater than one.

## The single-prime case and paths from a large factor

If \(E=2^t\), \(t\ge2\), and the odd successor has only one
prime base \(q\), then \(p^E+1=2q\). For any putative exponent
\(b>2\), set \(X=p^{E/2}\) in \(X^2+1=2q^b\).
The sole nontrivial solution has \(X=239\), which is not a
square. For \(b=2\), use the classification of \(X^k+1=2Y^2\)
for \(k>2\), whose nontrivial solution has \(k=3\).
[Zhu, Le and Togbé, Lemmas 2.6 and 2.7](https://doi.org/10.1017/S000497271200010X).

More generally, any even exponent with just one odd successor
prime must be a power of two. Write \(E=2^t m\), with \(m\) odd
and \(x=p^{2^t}\). If \(m>1\), then \(x+1\) already contains the
same odd prime \(q\). Since both odd parts are powers of \(q\),
LTE gives \((x^m+1)/(x+1)=q^{v_q(m)}\le m\). In fact
\(x^m+1>m(x+1)\) for \(x\ge9,m\ge3\), a contradiction.

For the single-prime case \(C=2\), equation (3) gives
\(b_p(q)=b_p(2)\) when \(E>b_p(2)\). More precisely, for
\(f=v_q(n)\),
\[
 \min\bigl(E,v_p(q^f+1)\bigr)=\min\bigl(E,v_p(2^f+1)\bigr),
\]
since \(2q\equiv1\bmod p^E\). If \(q\) remains simple it can
return just one copy at \(p=3\), and none at other odd \(p\).
If it repeats and returns \(h\) copies, \(h\le E\) and
\(f\ge p^{h-b_p(2)}\). At the same time the other rows must
supply exactly \(f-1\) of its own incoming copies.

There is also an elementary cofactor bound along a path. Suppose
\(p^E+1=Cq\) and a path from simple \(q\) through simple rows leads
to a simple donor \(x\) with \(p^h\mid x+1\).
Write the exact successor at each step as the next prime times
an even multiplier. Let \(M\) be the product of the multipliers.
Any odd side factors at an ancestor are included in these
multipliers. Composing the affine steps gives \(q=Mx-V\),
\(0\le V<M\), including \(M=1,V=0\) for an empty path.
Then the exact input gives
\[
 p^{\min(E,h)}\mid C(M+V)+1,\qquad
 \min(E,h)\log p\le\log(2CM).
\]
In a unitary perfect number \(h\le E\). For a pure unary path
from the unique factor \(q=(p^E+1)/2\), with cumulative cost
\(S=\log_2 M\) above \(x\), this reduces to
\(h\log_2 p\le S+2\). Along more general paths the log weight
of other successor factors enters through \(M\).

These bounds constrain direct or individually tracked returns.
A branching successor can return through many paths and collect
input across arbitrarily large repeated support, which leaves
the uniform upper bound for \(v_2(n)\) open.

The [arithmetic replay](erdos1052-layer-return-replay.py) checks examples of the cofactor and path identities.
