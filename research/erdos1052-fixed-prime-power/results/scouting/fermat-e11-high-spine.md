# A bounded side-product cut for the charged Fermat root

For the \(3^{11}\) core and \(a=2^t\) with \(t\ge94\), the previous
[terminal-charge cut](fermat-e11-reserved-cuts.md) shows that exactly
one Fermat root \(r\) is \(2\bmod3\). It spends one unit of charge,
and all other charged vertices are below \(H=2^{95}\).

For \(t\ge194\), start at \(r\) and follow its unique high child
whenever the current vertex has exactly one child at least \(H\).
Keep the product \(D\) of ordinary side children encountered along
the path. The path must either expose a child \(z< H\) with
\(z\equiv2\bmod3\), reach a vertex with at least two high children,
or accumulate \(D>10^7\). Here the side children counted in \(D\)
are the good ones, namely those \(1\bmod3\). The first alternative
gives a reserved-child cut even when several mixed vertices with
bounded side products lie above the reserved child.

## The residue walk

Since \(r\equiv1\bmod 2^{t+2}\), we have \(r+1=6D_0p\) at the
first step, where \(p\) is the high child and \(D_0\) the product of
the side children, assuming no bad child has already been found.
Thus
\[
  p\equiv \frac{1}{3D_0}\pmod{2^{t+1}},
  \qquad p\ge\frac{2^{t+1}}{3D_0}.
\]
The case of no high child and \(D_0\le10^7\) is impossible by size.

At a later high vertex \(p\), write its current congruence as
\(p\equiv n/(3D)\bmod 2^{t+1-s}\), where \(s\) is the sum of
previous internal shift exponents. Put \(k=v_2(n+3D)\).
As long as at least \(k+1\) bits of precision remain, the congruence
determines \(v_2(p+1)=k\). The vertex is uncharged, so it is
\(1\bmod3\). If \(k\) is even then an odd number of its ordinary
children are \(2\bmod3\), and each is below \(H\). Thus any
continuation with no exposed bad child must have \(k\) odd.
If there is still just one high child and the new side product is
\(E\), the next state is
\[
  (n,D,s)\longmapsto
  \left(\frac{n+3D}{2^k},\, DE,\,s+k\right).
\]
Its high child is at least \(2^{t+1-(s+k)}/(3DE)\).
If there is no high child, instead \(p+1=2^k E\); this and the
lower bound would imply \(2^{t+1-s-k}\le3DE\), impossible at
the stated precision and product bound.

## Exact coverage

The [replay](fermat-e11-high-spine.py) enumerates ordinary prime
closures up to \(10^7\). It rejects any closure that meets the
fixed core, repeats an ordinary supplier, or spends more than
seven units of charge. The side children along the path are
distinct and have disjoint ordinary closures. Their aggregate charge
is at most seven because \(r\) spends a separate unit. These are
necessary conditions, so the 36,797 surviving products cover all
possibilities with \(D\le10^7\).

For each product \(D\), the walk starts with numerator 1 or a numerator
reached immediately after an odd step at a proper subproduct \(D'\).
The latter entries account for attaching \(D/D'\) at that step.
At constant \(D\), iterate until the first even valuation or a cycle.
The exact search finds no all-odd cycle and the largest value of
\(s+k\), including the inspection of the first even \(k\), is 75.
In particular throughout the walk
\[
  p\ge\frac{2^{t+1-s}}{3D}>2^{t-99}\ge H .
\]
This also leaves enough congruence precision at every step and proves
the stated alternatives.

If the walk exposes a bad child \(z\), remove the path from \(r\)
through its current parent \(p\). This removes charge exactly one,
keeps the rest downward closed, and leaves \(z\) permanently
unavailable as an ordinary divisor in shifts, since its unique
supplier has been removed. The normalized deficit is less than
\(2\cdot2^{-2^t}+4/(p+1)\), by telescoping the gain of the removed
path. Hence any applicable reserved-child gap of width \(2^{-K}\)
excludes the branch at \(t\ge\max(194,K+102)\).
This includes reserve 5 at \(t\ge194\) and reserve 11 at \(t\ge210\).
The high fork, larger side product, and unsettled later reservations
remain possible under this argument.
