# The terminal product between two minimal dyadic cuts

Let the fixed limiting gain of an ordinary supplier forest be
\(R=q^w/2^D\), and let \(F\subsetneq F'\) be finite downward-closed
cuts containing all \(w\) charge units. Write \(S,S'\) for their total
dyadic valuations and \(P,P'\) for their products of terminal primes.
The charge-free extension has exact tails
\(P/2^{S+D}\) and \(P'/2^{S'+D}\). Call a cut minimal dyadic if its
tail is 1 plus one unit in its exact denominator. For two such cuts put
\[
 s=S+D,\qquad s'=S'+D,\qquad \Delta=s'-s>0.
\]
The terminal products are exactly \(P=2^s+1\) and \(P'=2^{s'}+1\).
There is no bound on the number of Mersenne leaves or terminal primes.

## Terminal primes that survive the extension

The product of the old terminal primes that remain terminal in \(F'\)
is exactly
\[
 Q=\gcd(2^s+1,2^{s'}+1)
 =\begin{cases}
 1,&v_2(s)\ne v_2(s'),\\
 2^{\gcd(s,s')}+1,&v_2(s)=v_2(s').
 \end{cases}
\]
The first equality uses distinct prime labels and squarefree terminal
products. For the second, put \(g=\gcd(s,s')\). A prime power dividing
both sides requires that the odd order part of 2 divide \(g\) and its
2-part equal both \(2^{v_2(s)+1}\) and \(2^{v_2(s')+1}\). When these
agree, both \(s/g\) and \(s'/g\) are odd, so \(2^g+1\) divides both.
Conversely choose Bézout coefficients for \(s/g,s'/g\). Their sum is
odd, and raising the two congruences to these coefficients gives
\(2^g\equiv-1\) modulo every common divisor.

In particular changing \(v_2(s)\) requires every old terminal to attach.
Since \(g\le\Delta\), the logarithmic mass of the attached terminals
is at least \(s-\Delta-1\). Their disjoint old subtree spans sum to
at least \(s-\Delta-1-w\log_2q\), since a terminal of span \(B_r\)
and subtree charge \(w_r\) satisfies \(r\le2^{B_r}q^{w_r}\).
If no old terminal attaches, \(s'\) is an odd multiple of \(s\), and in
particular \(s'\ge3s\).

## An exact insertion ledger

Insert the new vertices in any topological order, with children before
their suppliers. At step \(i\), let \(b_i\) be the valuation of the new
shift and \(B_i=b_1+\cdots+b_i\). If the new vertex consumes terminal
product \(X_i\) and leaves all other terminals with product \(Y_i\), then
its label is \(2^{b_i}X_i-1\). The terminal product changes by
\(P_i=2^{b_i}P_{i-1}-Y_i\). Iterating and comparing the exact endpoint
products gives
\[
 \sum_i 2^{\Delta-B_i}Y_i=2^\Delta-1,
 \qquad Y_i<2^{B_i}.
\]
The first available new vertex therefore consumes every old terminal
prime \(r\ge2^{b_1}\). In particular all eligible first vertices must
consume each old terminal \(r\ge2^\Delta\). If any such old terminal
exists, supplier uniqueness implies there is only one possible first
vertex. All new vertices then lie on one upward path. Indeed every new
vertex descends to an eligible first vertex, and from that single
vertex there is only one upward supplier path. The path can carry old
side children. If at least two old roots have size at least
\(2^\Delta\), the first vertex necessarily merges them.

There is a second criterion that needs no assumption on old root sizes.
For every new vertex \(p\), its single gain \(1+1/p\) is strictly below
\(1+2^{-s}\), because the full infinite tail contains at least one other
factor. Thus \(p>2^s\). If two first vertices were eligible, insert
both first. The first cannot be consumed by the second and contributes
to \(Y_2\). The ledger then gives \(2^s<Y_2<2^{B_2}\le2^\Delta\).
Consequently every extension with \(\Delta\le s\) is one upward path,
and in particular no new leaf can accompany a separate path.

If all inserted shifts are units, then the weights in the ledger
already sum to \(2^\Delta-1\) with every \(Y_i=1\). Hence all \(Y_i=1\),
the first step consumes every old root, and all later steps are pure
unit steps.

## The new terminal on a short extension

When the new vertices lie on one path, exactly its final vertex \(p\)
is a new terminal at \(F'\), so \(p=P'/Q\). If the 2-adic exponents of
\(s,s'\) differ, this requires a single Fermat terminal
\(p=2^{s'}+1\), necessarily with \(s'\) a power of two. If the 2-adic
exponents agree, write \(s'=2^a n\) and \(g=2^a m\), with \(m\mid n\)
both odd. The one-terminal condition is
\[
 p=\frac{2^{2^a n}+1}{2^{2^a m}+1}
   =\prod_{d\mid n,\ d\nmid m}\Phi_{2^{a+1}d}(2).
\]
Every cyclotomic factor here exceeds 1, for example by the lower bound
\(|2-z|>1\) for roots \(z\ne1\) on the unit circle. Thus either
\(m=n\), in which case there is no new terminal and the transition is
impossible, or exactly one divisor of \(n\) is missing among those of
\(m\). This forces \(n=\ell^k\), \(m=\ell^{k-1}\) for an odd prime
\(\ell\) and \(k\ge1\). To see this, if \(n\) has two different prime
divisors and the exponent of one is smaller in \(m\), the full power
of that one and its product with the other prime are both missing.
For a prime power, exactly one exponent can be missing. The resulting
new terminal is \(\Phi_{2s'}(2)\).

These conclusions concern pairs of minimal dyadic cuts. They do not
assert that an arbitrary rational forest has such cuts, or that minimal
cuts recur at comparable scales.
