# Removing a passive group from exact Fermat denominator walks

Suppose an ordinary supplier forest has seed-root product
\((2^E+1)/M\), with \(M\) odd. The ordinary labels are odd
primes, and each vertex satisfies
\(p+1=2^b Q\prod_c c\), where \(c\) runs through its ordinary
children and \(Q\) is its odd core multiplier. Select any
root-to-leaf path. Let \(P>1\) be the product of a nonempty
group of other seed roots, and write
\[
 P=G2^S(1-\tau),\qquad 0<\tau<1/4,
\]
with \(G\) a positive odd integer and \(S\) an integer. In the
forest application \(S\) is the group's total shift valuation and
\(G\) its total core multiplier. The group's gain is then
\((1-\tau)^{-1}\).

Let \(W\) be the product of \(MG\), the external seed roots outside
the group, all odd side-child labels along the selected path, and
all of its core multipliers, including the leaf's multiplier.
Put
\[
 L=\max(1,\lceil\log_2 W\rceil),\qquad
 K=\left\lfloor \log_2\frac{1-\tau}{\tau}\right\rfloor-1 .
\]
Then every such path satisfies
\[
 \boxed{\min(E-S,K)\le 5W^2+2L+3.}
\]
The bound charges the passive group only for its core product \(G\).
Its seed labels and its number of components can be arbitrarily
large. The argument works for an exact binomial seed with any
fixed odd \(M\).

## Exact states and entry into the range

At a path vertex \(p\), let \(d\) be the sum of strict ancestor
shifts, and let \(H\mid W\) be the product of \(MG\), the
unremoved external roots, and the side-child and core factors
collected through strict ancestors. In the
[exact seed walk](exact-seed-denominator-walk.md) the actual odd
denominator is \(PH/G>1\). Its exact ceiling formula gives
\[
 n=E-S-d,\qquad
 p=\left\lceil\frac{2^n}{(1-\tau)H}\right\rceil .
\]
For \(0\le n\le K\) the perturbation above \(2^n/H\) is at most
\(1/(2H)\). If \(H>1\), then \(2^n/H\) is nonintegral since \(H\)
is odd, and its distance to the next integer is at least \(1/H\).
The state is \(u_H(n)=\lceil 2^n/H\rceil\).
If \(H=1\), the perturbation is positive and less than one,
so use \(u_1(n)=2^n+1\).

Consider a step from prime \(p\) with shift \(b=v_2(p+1)\)
and odd multiplier \(V\), including all side labels on that step.
Temporarily holding \(H\) fixed, the rounded state at shift
\(1\le j\le b\) is exactly \((p+1)/2^j\).
Indeed repeated rounded halving is the same as one rounded
division by \(2^j\), and \(p\equiv-1\pmod{2^j}\).
Every strict intermediate state is even. At shift \(b\),
applying the new denominator \(HV\) divides the rounded state by
\(V\), again by the ceiling identity. This also applies at a
leaf with \(V=Q\) and a formal endpoint labelled \(1\), using
the full denominator \(W\). The endpoint exponent \(n_{\rm end}\)
satisfies \(2^{n_{\rm end}}\le(1-\tau)W\), hence
\(n_{\rm end}\le L\). This last argument permits negative
endpoint exponents.

For \(H>1\), at least one of any \(L+1\) consecutive normalized
states \(u_H(n)\) is odd. To see this, write
\(a_n=Hu_H(n)-2^n\in[1,H-1]\).
An even \(u_H(n+1)\) requires \(u_H(n+1)=2u_H(n)\),
so \(a_{n+1}=2a_n\). The correction cannot double \(L\)
times since \(H\le W\le2^L\). For \(H=1\), every
\(u_1(n)\) at \(n\ge1\) is odd.

Let \(K_0=\min(E-S,K)\). The desired inequality is immediate
when \(K_0\le2L+3\). Otherwise the first exponent in the
normalized range is at least \(K_0-L\). This is immediate
if the root begins at \(E-S\le K\). In the other case, the
step by which the path first crosses \(K\) cannot skip all
\(L+1\) exponents from \(K-L\) through \(K\). At an odd
normalized state this would contradict strict intermediate
evenness with the old denominator. The first exponent is
therefore greater than \(L+2\), so its label is an actual
prime rather than the formal endpoint.

## Summing the stationary and changing parts

Continue until the first exponent at most \(L+2\), which
exists because the formal endpoint is at most \(L\). At any
prime with \(n>L+2\), the outgoing shift is at most
\(\log_2(2H)\). For \(H>1\), use \(2^n>2H\) and
\(v_2(p+1)=v_2(a_n+H)\). For \(H=1\), the shift is one.
This bounds the last step even if it leaves the normalized
range.

On any stationary stretch above the stopping threshold, the
states visit every odd normalized quotient in the stretch's
range. The [small Mersenne quotient argument](exact-seed-denominator-walk.md)
shows that for \(H>1\) an interval of such prime states has
span less than \(3H^2\). For \(H=1\), \(u_1(n)\) is composite
at every odd \(n\ge3\), giving span at most one. For each
distinct \(H\), charge its stationary span plus the one
outgoing edge that changes the denominator or reaches the
stopping threshold. The total is at most \(4H^2\) per
distinct \(H\). They increase by odd integer factors of
at least three, so the sum over them is at most \(9W^2/2\).
Adding the at most \(L\) bits skipped at entry and the
stopping threshold \(L+2\) proves the stated inequality.

## A growing fork despite many passive components

Fix \(M,q,e\), assume all ordinary primes in the forest are
distinct and all core multipliers are powers of \(q\) of total
exponent at most \(e\). Suppose the passive group comprises
all roots other than the selected root, or all except for
other roots of bounded product. Suppose also that the selected
root tends to infinity and the smallest passive leaf label
tends to infinity. Write \(x\) for the smallest passive leaf
label, and put \(T=\min(E-S,\log_2 x)\). Then \(T\to\infty\).

For this last claim, assign each passive vertex to any
descendant leaf. The assigned vertices for each leaf lie
on one path. For a parent and a child, \(p-1\ge2(c-1)\),
so the sum of \(1/p\) over the assigned vertices is at most
\(2/(\ell-1)\), where \(\ell\) is the leaf. The charged leaves
number at most \(e\). The neutral leaf labels are distinct
\(2^k-1\), and summing over \(k\) with \(2^k-1\ge x\)
gives \(O(1/x)\). Thus \(-\log(1-\tau)=O_e(1/x)\),
so \(K\ge\log_2 x-O_e(1)\). Also at the selected root \(r\),
\(2^{E-S}>(r-1)(1-\tau)H\). This proves \(T\to\infty\)
and gives \(\min(E-S,K)\ge T-O_e(1)\).

For any fixed \(0<\alpha<1/\sqrt8\), take
\[
 Y=\left\lfloor 2^{\,\alpha\sqrt{(\log_2 T)(\log_2\log_2 T)}}\right\rfloor .
\]
For sufficiently large \(T\) the selected subtree contains a
vertex with at least two ordinary children exceeding \(Y\).
Otherwise follow a largest child to a leaf. The removed side
subtrees are disjoint and each has a distinct leaf at most
\(Y\). A neutral leaf has label \(2^k-1\) with prime \(k\).
Consequently there are at most \(e+\pi(\log_2(Y+1))\)
side labels, each at most \(Y\). The passive and path core
multipliers together cost at most \(q^e\). Using the
[elementary prime count](exact-seed-denominator-walk.md),
\(\pi(z)\le(2+o(1))z/\log_2 z\), gives
\(W\le T^{4\alpha^2+o(1)}\), since the unremoved external
roots have bounded product. This contradicts the boxed
inequality.

One may take the fork prime to be at least
\(2^{T-T^{8\alpha^2+o(1)}}\). Follow the same path up to the
first qualifying fork, including that vertex, and use the same
bound on \(W\) for the strict ancestors. If the fork occurs
before the first entry into the normalized range, its exponent
exceeds \(K_0\). Otherwise the entry argument still applies
with this shorter path. Reaching the threshold \(L+2\) on
or before the fork is impossible, since the proof of the boxed
inequality only uses steps through that threshold. Stop the
same summation at the fork to get
\(n_{\rm fork}\ge K_0-L-9W^2/2\), and use
\(p_{\rm fork}\ge 2^{n_{\rm fork}}/W\).
The resulting size estimate is measured from the available
precision \(T\). The normalized range may begin much deeper
than the selected root.

The [independent replay](check_fermat_neutral_denominator_rescaling.py)
checks 162,372 exact rounded states, including
nonzero passive charge and the denominator-one case.
