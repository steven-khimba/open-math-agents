# Fixed seeds with four or five pure prime paths

Fix an odd positive integer \(D\) and at most five fixed prime anchors.
Let \(P_i\) be endpoints of paths using only prime vertices and steps
\(p\mapsto2^u p-1\) with positive integral \(u\). Consider solutions of
\[
D\prod_i P_i=2^a+1,\qquad a=bm,\quad b=2^{v_2(a)},\quad m\text{ odd}.
\]
The
[two-root theorem](erdos1052-fixed-seed-uniform.md),
[small three-root certificates](erdos1052-three-root-coupled.md),
and [large three-root certificate](erdos1052-three-root-uniform.md)
give finiteness for at most three paths at every fixed \(D\). The
three-root reduction also handles the non-Fermat seeds and the
case \(D=3\). This leaves the following cases for four or five paths.

- With four roots, an infinite family would have all roots growing
  and \(D=2^b+1\) with fixed \(b\) and growing prime \(m\).
- With five roots, either all roots grow and \(D=2^b+1\), or exactly
  one root \(P\) is fixed and \(DP=2^b+1\). In the latter case the
  other four roots give an instance of the remaining four-root
  problem.

In particular, at unit seed \(D=1\) there are only finitely many
solutions with at most four roots. A potential unit-seed family with
five roots must contain a fixed Fermat prime root and reduce to the
case of four growing roots at that Fermat seed.

## Excluding composite odd parts and growing dyadic parts

Suppose an infinite family has composite odd part \(m\). The
[charged layer-count bound](erdos1052-charged-layer-count.md)
gives \(\Omega(m)\le2\) eventually for at most five roots, and
the paths here are a special case with odd step multipliers one.
Let \(d\) be the largest prime divisor of \(m\). On an unbounded
sequence \(bd\) must grow, because \(m\le d^2\). Split the seed
into \(2^{bd}+1\) and \((2^{bm}+1)/(2^{bd}+1)\). Each factor
exceeds \(D\) and, by the single-root obstruction for growing
layers, takes at least two endpoint prime copies. Allocate the
fixed prime copies of \(D\) between the two factors first, and
then the endpoint prime copies, counting multiplicity. The first
factor therefore takes at most three copies besides its multiplier
\(E\mid D\). Fix \(E\) and its endpoint indices on a subsequence.
It then gives a two- or three-root equation at fixed multiplier
\(E\) and growing exponent \(bd\), which is impossible.

If \(m\) is prime and \(b\) grows, the same split at \(d=1\) has
both layers growing. Its first factor again takes two or three
endpoint copies besides a fixed multiplier, which excludes it.
If \(m=1\) and \(D>1\), a prime divisor of \(D\) has order
\(2b\), fixing \(b\). Finally, for \(m=1\), \(D=1\) and growing
\(b\), every root has order \(2b\), so all roots grow and are
\(1\bmod4\). Their product is \(2\bmod3\), and hence some root is
\(2\bmod3\). Its final step must have cost one and predecessor 3,
giving the fixed endpoint 5. This contradiction disposes of \(m=1\).

## Bounded roots for fixed dyadic part

With \(b\) fixed and \(m\) an unbounded prime, the bounded roots
divide \(F=2^b+1\). The other roots have order \(2bm\), so are
\(1\bmod m\). Taking a subsequence on which the bounded roots are
fixed, write \(B\) for their product counting multiplicity. The
original equality gives \(DB\equiv F\pmod m\). Since both sides
are bounded, \(DB=F\). If at most three growing roots remain,
absorb the bounded roots into the multiplier to obtain a finite
family by the two- or three-root theorems (the single-root case
is also finite). Thus four roots must all grow and five roots
can have at most one bounded root, as claimed.
