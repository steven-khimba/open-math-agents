# Prime-transfer exclusions from pure forests

## Removing charged paths

Let \(A=T/(1+2^{-a})\) be the simple abundance of the binary forest,
where \(T=D/2^{\lfloor\log_2D\rfloor}\). Remove every vertex whose
successor supplies a repeated base, and remove all of its ancestors.
The remaining set is closed under simple children, because any
ancestor of a removed vertex was removed as well. Its forest is
pure, since no remaining vertex supplies a repeated base. Denote
its abundance by \(P\).

Choose one repeated divisor \(r\) of the successor of each removed
charged vertex \(p\). Its whole upward path has abundance at most
\((p+1)/(p-1)\), by the telescoping bound for growth \(p'\ge2p-1\).
Since \(p+1\ge2r\), this contribution is at most \(r/(r-1)\).
There can be at most \(v_r(D)\) choices of any given \(r\). Overlap
of removed paths only decreases their combined abundance, so
\[
 P\le A\le KP,
 \qquad K=\prod_{r\mid D}\left(\frac r{r-1}\right)^{v_r(D)}.
\]
In particular for prime transfer \(q\), \(K=q/(q-1)\). This argument
uses no bound on the number of simple vertices or terminal primes.
If pure forests avoid a half-open interval \([L,U)\) and
\(L<T/K\), \(T\le U\), then \(P<T\le U\) forces \(P<L\).
Consequently \(2^a<L/(T/K-L)\). This part applies to general
odd transfer products as well.

## Isolating the small pure component at prime transfer

Fix a prime transfer \(q\ge10000\). The
[unrestricted exponent reduction](erdos1052-fork-and-layer-bounds.md#pairing-layers-without-a-terminal-cap)
puts every unbounded family in the following branches after passing
to a subsequence.

- At \(a=\ell\) for a growing odd prime \(\ell\), the pure initial
  layer is the isolated terminal 3, of abundance \(4/3\). It is
  unaffected by deleting the charged path in the growing layer.
- At \(a=2\ell\) or \(2\ell^2\), the fixed pure initial layer is
  \(5\to3\), of abundance \(8/5\). It is likewise unaffected. The
  uniqueness of each supplier prevents any vertices from the
  other layers supplying either 5 or 3.
- At a growing power of two \(a\), every seed root is simple for
  large \(a\), because its order is \(2a\) and it cannot be the
  fixed repeated prime \(q\). Their product \(2^a+1\) is 2
  modulo 3, so at least one root \(p_3\) supplies 3. Since 3 is
  simple, that root is the unique supplier, and \(p_3\ge2a+1\).
  Remove \(p_3\) as well as the charged path. It is a seed root,
  so removing it keeps child closure and isolates terminal 3.
  The extra factor in the upper bound on \(A/P\) is at most
  \(1+1/(2a+1)\), which tends to 1. In fact \(p_3\) must fork
  for large \(a\), since its dyadic cost is 1 and a sole simple
  child 3 would give \(p_3+1\le6q\).

In each branch write \(P=cP_0\) for the retained fixed component
and the rest. The value of \(c\) is \(4/3\) in the first and third
branches and \(8/5\) in the second. The forest for \(P_0\) is pure
and omits 3. We therefore have \(T>c\). If these forests avoid
\([L,U)\) and \(cLq/(q-1)<T\le cU\), this branch cannot be
unbounded. The extra Fermat removal factor tends to 1 and does
not affect the strict lower endpoint. This tests each possible
branch using the same pure gap certificate.

## Exact interval coverage

The [certificate](erdos1052-prime-transfer-intervals.py) checks 53
half-open intervals for all pure forests and 28 for pure forests
omitting 3. It reuses the
[pure first-omitted-vertex search](erdos1052-pure-prime-layer-gap.py),
whose horizon bounds the contribution from known roots and from
unseen Mersenne terminals. It does not impose a terminal cap.

For any \(q\ge10000\) the inflation \(q/(q-1)\) is at most
\(10000/9999\). For a pure gap \([L,U)\) retain the open interval
\((L\cdot10000/9999,U)\). This excludes all branches by the first
argument. Separately, for each \(c=4/3,8/5\) exclude \((1,c)\)
and the intervals \((cL\cdot10000/9999,cU)\) formed from the pure
forests omitting 3. The intersection of these latter two sets
excludes every asymptotic exponent shape. Take its union with
the exclusions that apply to all shapes, and intersect with
\((1,2)\).

The resulting finite open set has exact length
\(39646883/49995000\), approximately \(79.30\%\) of \((1,2)\).
Every fixed prime transfer \(q\ge10000\) whose mantissa lies in
this set gives finitely many unitary perfect numbers, without
limiting the binary terminal count. By the prime number theorem,
prime mantissas in each dyadic block \([2^j,2^{j+1})\) become
uniformly distributed on \([1,2)\). Thus this excludes unbounded
families for asymptotically at least this fraction of prime
transfers in those blocks. The remaining intervals leave the
general fixed-prime-transfer question open.

```sh
python3 erdos1052-prime-transfer-intervals.py --list
```
