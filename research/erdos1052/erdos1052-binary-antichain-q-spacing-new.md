# Fixed-receiver spacing on antichains of the binary forest

Let

\[
 S=2^a+1
\]

be the binary seed of a unitary perfect number, and let \(F\) be its
actual simple binary forest, stopped at repeated odd bases.  Fix a
repeated odd prime \(q\).  This note gives a factorial spacing bound
for incomparable physical rows of \(F\) whose successors supply
\(q\).  It uses neither bounded transfer support nor bounded forest
width.

The result does not control a long unary chain of suppliers.  An
actual-prime fragment at the end shows both the local obstruction and
the additional global seed collision that occurs in that example.

## The antichain product lies in the seed budget

Let \(A\) be an antichain of simple rows in \(F\), where ancestry is
taken in the simple forest.  Then

\[
 \boxed{\qquad \prod_{p\in A}p\le S.\qquad}             \tag{1}
\]

To prove this, first separate the members \(A_0\subseteq A\) which
are simple seed roots.  For every member of \(A\setminus A_0\), retain
all of its strict simple ancestors, and call the resulting
ancestor-closed set \(U\).  No member of \(A\) lies in \(U\).  Every
prime in \(A\setminus A_0\) is an odd boundary child of \(U\), and it
occurs there once because a simple column has a unique supplier.

Let \(R_U\) be the product of the simple seed roots of \(U\), let
\(C_U\) be its total dyadic successor cost, and let \(O_U\) be its
complete odd boundary product, including multiplicity.  Exact cut
cancellation gives

\[
 \prod_{x\in U}\left(1+\frac1x\right)
   =\frac{2^{C_U}O_U}{R_U}.                            \tag{2}
\]

If \(U\ne\varnothing\), its abundance is at most the abundance of the
whole binary forest and hence is strictly below two, while
\(C_U\ge1\).  Therefore \(O_U<R_U\), and

\[
 \prod_{p\in A\setminus A_0}p\le O_U<R_U.
\]

The roots in \(A_0\) are distinct from the roots in \(R_U\): otherwise
a member of \(A_0\) would be an ancestor of another member of \(A\).
Thus \((\prod_{p\in A_0}p)R_U\) is a product of distinct simple seed
roots and divides \(S\).  This proves (1), including the edge case
\(U=\varnothing\).

## Exact \(q\)-adic height spacing

For \(p\in A\), put

\[
 h_p=v_q(p+1)>0,
 \qquad
 V_A=\sum_{p\in A}h_p,
 \qquad
 c_h=\#\{p\in A:h_p=h\}.
\]

Write

\[
 p+1=2q^{h_p}k_p,
 \qquad q\nmid k_p.
\]

At one fixed height \(h\), the positive integers \(k_p\) are distinct.
After ordering them, their product is therefore at least \(c_h!\).
Also \(p=2q^hk_p-1\ge q^hk_p\).  Multiplication over the antichain and
(1) give

\[
 \boxed{
 q^{V_A}\prod_{h\ge1}c_h!
 \le \prod_{p\in A}p
 \le 2^a+1.
 }                                                       \tag{3}
\]

There is a complementary bound which groups all valuations above a
common floor.  If \(h_p\ge H\) for all \(p\in A\), write
\(p+1=2q^Hn_p\).  The \(n_p\) are distinct positive integers, so for
\(m=|A|\),

\[
 \boxed{
 q^{Hm}m!\le\prod_{p\in A}p\le2^a+1.
 }                                                       \tag{4}
\]

Equations (3)--(4) are different refinements: (3) retains the full
valuation \(V_A\), while (4) retains one factorial across all height
classes.

Several consequences are immediate.

* Every antichain of `m` simple binary-forest rows has
  `m=O(a/log(a+2))`, with no receiver hypothesis: the distinct positive
  integers `(p+1)/2` have product at least `m!`, and each is at most
  `p`. Combine this with (1).
* Every fixed-\(q\) supplier antichain has
  \(m=O(a/\log(a+2))\).  Indeed (4) with \(H=1\) and
  \(\log(m!)\gg m\log(m+1)\) gives the claim.  The implied constant
  can be absolute after using \(q\ge3\).
* If all suppliers have the same height \(h\), then
  \[
    hm\log q+\log(m!)\le\log(2^a+1).
  \]
* If their positive heights are distinct, then
  \(V_A\ge m(m+1)/2\), and (3) gives
  \[
    m(m+1)\le\frac{2\log(2^a+1)}{\log q}.
  \]
* If the heights occupy at most \(L\) distinct values, the multinomial
  bound \(m!/\prod_hc_h!\le L^m\) turns (3) into
  \[
    V_A\log q+\log(m!)-m\log L\le\log(2^a+1).          \tag{5}
  \]

If the supplier ancestry poset has bounded height \(r\), it is a union
of \(r\) antichains.  Thus it has \(O_r(a/\log(a+2))\) physical sites.
This counts sites, not their total \(q\)-valuation: even one site may
still have height comparable with \(a\).

## Why paths remain open

The product estimate (1) is false for a comparable collection.  Along
a unary path, a parent can multiply the child by the new repeated
payment, so the top root already absorbs the product of the successive
transfer factors.  The ordinary binary balance only gives

\[
 v_q(D_1)\log_2q+C_{\rm bin}\le a+1,
\]

where \(D_1\) is the indirect binary transfer.  If \(m\) physical
sites supply \(q\), then \(C_{\rm bin}\ge m\), but this still permits
linear \(q\)-valuation at \(o(a)\) sites.

There is a short actual-prime fragment at \(q=3\):

\[
 5+1=2\cdot3,
 \qquad
 29+1=2\cdot3\cdot5,
 \qquad
 173+1=2\cdot3\cdot29.                                \tag{6}
\]

Thus \(173\to29\to5\) is a unary simple recurrence in which all three
prime rows supply the same receiver and every row has dyadic cost one.
It shows that primality, the fixed congruence \(-1\bmod3\), and unique
supply do not by themselves create a factorial penalty down a path.

The fragment is deliberately **not** claimed as a global binary
forest.  In fact

\[
 \operatorname{ord}_{173}(2)=172,
 \qquad 173\mid2^{86}+1
\]

to valuation one.  A direct modular certificate is

\[
 2^{86}\equiv-1\pmod {173},
 \qquad
 2^{86}\equiv14704\not\equiv-1\pmod {173^2};
\]

also \(2^4\not\equiv1\pmod {173}\), which together with
\(172=4\cdot43\) certifies the displayed order.  However,
\(5\mid2^{86}+1\) as well because
\(\operatorname{ord}_5(2)=4\) and \(86/2=43\) is odd.  At the natural
seed exponent the seed and row 29 would both supply the simple column
5.  This global collision excludes this particular embedding.  It
also indicates the missing input for the general path problem: one
must couple the orders of the top seed root and its lower supplier
primes, or use residual completion, rather than only local congruence
and size.

A shorter fragment is even compatible with its binary seed locally:
at `a=34`, the prime `137` divides `2^34+1` exactly once, while `23`
does not divide that seed, and

\[
 137+1=2\cdot3\cdot23,\qquad
 23+1=2^3\cdot3.
\]

Thus a simple seed root and its simple child can both pay one copy to
the repeated receiver `3` without a duplicate seed receipt at the
child. This is still only a local fragment; no completion to a unitary
perfect number is asserted.

## Scope

The factorial bounds apply to actual physical prime rows and use exact
simple-column uniqueness.  They improve the raw transfer budget when
many suppliers are incomparable or repeat the same \(q\)-adic height.
They do not prove

\[
 \sum_{p\in F}v_q(p+1)=o(a)
\]

for a fixed receiver.  The remaining escapes are a narrow deep forest
and a bounded or sublinear set of sites carrying individually large
valuations.  Existing fixed-support gcd and resultant estimates control
bounded marked configurations under additional cofactor hypotheses,
but are not uniform over an arbitrary sublinear number of sites.  A
global order/collision theorem for the path escape, or a uniform bound
on one-site valuations using the complementary seed factor, would be
needed to turn the concentration result into a contradiction.
