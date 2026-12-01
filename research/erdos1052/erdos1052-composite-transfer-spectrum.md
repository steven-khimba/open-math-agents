# Prime and composite transfers that vary with the solution

Write \(a=v_2(n)\), \(D\) for the binary transfer, and
\(T=D/2^{\lfloor\log_2 D\rfloor}\). The binary forest has abundance
\(A=T/(1+2^{-a})\). Removing its charged vertices and their upward
paths leaves a pure forest at an abundance loss of at most
\[
 K(D)=\prod_{r\mid D}\left(\frac r{r-1}\right)^{v_r(D)}
\]
by the [charged-path deletion bound](erdos1052-prime-transfer-spectrum.md#removing-charged-paths).
For the uniform families below, a uniform bound on \(a\) gives only
finitely many unitary perfect numbers by the
[Lean-checked bounded-exponent result](https://lefttosolve.com/p/Erdos1052.erdos_1052.R3.H1).

## Uniform prime-transfer exclusions

Let \(\mathcal E\) be the [open set of mantissa intervals](erdos1052-prime-transfer-spectrum.md#exact-interval-coverage)
of length \(39646883/49995000\). On every compact subset of
\(\mathcal E\), \(a\) is bounded uniformly over prime transfers
\(q\ge10000\) that do not divide any Fermat number.

To see why the prime-transfer exponent shapes are still available
when \(q\) varies, suppose there were an unbounded sequence of
\(a=km\) with mantissa tending to a point of the compact subset.
The [elementary bound in terms of \(\Omega(D)\)](erdos1052-compressed-suppliers.md#elementary-bounds-in-terms-of-binary-transfer-multiplicity)
bounds the divisor patterns of \(m\) uniformly. If \(k\) is fixed,
write \(m=d\prod_i\ell_i^{v_i}\) as usual. Each paired even/odd
squarefree-growing layer must receive positive return. If both were
pure, their opposite normalized cyclotomic limits would give a
product that is a power of two greater than 1. This contradicts
that the total limiting abundance is below 2. Since there is only
one unit of return, there is just one such pair, so \(d=1\) and
one prime \(\ell\) grows. The higher prime-power layers are pure,
and consecutive pure layers are impossible. The growing prime
layer must be charged by the unrestricted pure prime-index gap,
so the fixed initial layer is pure. This gives \(a=\ell,2\ell\)
or \(2\ell^2\), using the initial pure-layer classification and
the test at odd reduced exponent. If \(k\) grows, the initial
layer must be charged, since its pure abundance would tend to 2.
Every prime-index layer must also be charged if present, so the
single unit of return forces \(m=1\).

The fixed pure initial components in the first three shapes are
again 3 or \(5\to3\). In the growing power-of-two branch no transfer
prime can be a direct seed factor under the Fermat-divisor
exclusion. All seed primes are simple, so one supplies 3 and
can be removed to isolate it, with an abundance loss tending to
1. The loss of the charged path is at most \(10000/9999\).
Passing to a limit of mantissas in the compact set leaves strict
margins at the gap endpoints. The same interval test as before
therefore rules out the sequence.

The exceptional primes form a sparse set \(\mathcal F\). A prime
dividing \(F_s=2^{2^s}+1\) has order \(2^{s+1}\), hence is 1 modulo
\(2^{s+1}\). For any integer \(S\), the numbers \(F_s\) with \(s<S\)
have at most \(\sum_{s<S}\log_2 F_s\le2^S+S\) distinct prime divisors.
Primes up to \(X\) dividing any \(F_s\) with \(s\ge S\) are all in
one progression modulo \(2^{S+1}\), so there are at most
\(X/2^{S+1}+1\) of them. Choosing \(2^S\le\sqrt X<2^{S+1}\) gives
\(\#(\mathcal F\cap[1,X])\le3\sqrt X\) for \(X\ge64\).
In particular the exceptional primes have relative density zero
among primes in dyadic blocks. Exhausting \(\mathcal E\) by compact
subsets, the upper proportion of primes in those blocks that
actually occur as binary transfers is at most
\(1-39646883/49995000\), about 20.70 percent. This is stronger than
finiteness separately at each fixed prime transfer.

## Carrying semiprime transfers with two large factors

Consider \(D=pq\) for distinct primes and prime mantissas \(T_p,T_q\).
In a family with both primes tending to infinity, suppose the two
prime mantissas stay in compact subsets of \((1,2)\) and
\(T_pT_q\ge2+\epsilon\) for some fixed \(\epsilon>0\). Also take the
combined mantissa in a compact subset of \(\mathcal E\). When the
primes are outside \(\mathcal F\), this family has a uniform bound
on \(a\) once the smaller factor is sufficiently large.

Indeed, the [layer pairing](erdos1052-fork-and-layer-bounds.md#pairing-layers-without-a-terminal-cap)
can again be applied along a putative unbounded sequence. Every
paired group uses positive return, and any charged higher-power
layer (or any charged layer for growing \(k\)) is its own group.
Its normalized cyclotomic factor tends to 1 after the pairing.
If there are two groups, they must carry \(p\) and \(q\) separately.
Since the separate prime mantissas stay away from both 1 and 2,
their limiting abundances are those mantissas, with no possible
extra dyadic scaling. Their product exceeds 2, a contradiction.
Thus just one group is possible, and the same pure prime-index
and consecutive-layer tests give the same four exponent shapes.
For fixed \(k\), both transfer primes eventually exceed every
possible successor in the fixed initial layer, which is then
pure and forces \(k=1\) or 2. For growing \(k\), non-Fermat-divisor
support gives the isolated terminal 3. Deleting the two charged
paths costs at most \(K(D)\le10000/9999\) once both primes exceed
20000, and the existing interval margins apply.

For example, the theorem gives finitely many solutions with
both nonexceptional primes sufficiently large and both prime
mantissas in \([3/2,31/20]\): this is a strict carry with combined
mantissa in a compact subset of \((1,4/3)\subset\mathcal E\).

## Transfers 3q

Let \(D=3q\) with prime \(q\ge10000\). Remove the path from the
single \(q\)-charged vertex if there is one. The multiplicative
abundance loss is at most \(q/(q-1)\). The residual forest excludes
simple 3 and may contain at most one unit of return at 3. Exact
search for such forests gives 21 intervals with certified gaps.
For the horizon proof, add \(2/H\) to the log tail for at most one
unseen charged terminal. The other contributions are the same
\(2j/H\) for \(j\) visible roots and \(8/H\) for unseen pure
Mersenne terminals. Inflating their lower endpoints by
\(10000/9999\) gives open mantissa intervals of total length
\(3234251/9999000\), about 32.35 percent. Every compact subset
of that set gives a uniform bound on \(a\), without a terminal cap.

The same search certifies a gap around \(3/2\) of radius \(2^{-40}\)
for forests without simple 3 and with at most one return at 3.
For \(q>65537\) this implies that \(a\) is odd, has \(v_2(a)=1\),
or is a power of two. In fact for \(k\ge64\) a pure initial layer
would violate the existing global pure-forest gap below 2. If
\(m>1\), a prime-index layer must be charged as well. Thus these
two layers use 3 and \(q\) separately. The one using 3 has
abundance either \((3/2)/(1+2^{-k})\) or
\((3/2)(1+2^{-k})/(1+2^{-k\ell})\), both in the certified gap.
For \(k=4,8,16,32\) the fixed initial layers already demand more
than one unit of return at 3. The primes 17 and 65537 give a
factor 9 directly. For 257 the successors 43 and 11 force a
second factor 3, and for 641 the successor 107 gives a factor
27. All primes in these forced paths are below \(q\), so they
cannot be absorbed as the other repeated prime of the transfer.

If \(a\) is odd, the seed spends 3 directly and deleting the
\(q\)-path leaves a pure forest without 3. If \(v_2(a)=1\), the
fixed seed root 5 is terminal and spends 3, so after deleting
it the residual is again pure without 3, scaled by the isolated
abundance \(6/5\). If \(a\) is a power of two, assume \(q\notin
\mathcal F\) or \(q\equiv1\pmod3\). Even if a direct \(q\) factor
occurs in the second case, the product of simple seed roots is
2 modulo 3. The root supplying 3 is at least \(2a+1\) and can
be removed along with the \(q\)-path, at additional loss tending
to 1. This leaves the same unscaled pure spectrum as for odd
\(a\). For each fixed \(q\) the direct-factor concern disappears
as \(a\) grows, regardless of which residue class \(q\) lies in.

The intersections of the unscaled and \(6/5\)-scaled no-3 gaps
can therefore be added to the 21 direct gaps, using the same
\(10000/9999\) inflation. This gives total mantle length
\(1679054/2083125\), about 80.60 percent, with uniform bounds on
compact subsets under the stated condition on \(q\), and
finiteness for each fixed \(q>65537\) without that condition.

```sh
python3 erdos1052-semiprime-three-intervals.py --list
```

## One small prime factor

The one-return search can keep one unit of return at any given
odd prime \(p\) in place of 3. Reserve \(p\) as repeated, allow
simple 3 when \(p\ne3\), and replace the optional charged
multiplier 3 by \(p\). The same tail bound applies because it
only counts at most one new charged terminal. The [exact replay](erdos1052-semiprime-three-intervals.py)
gives two-sided gaps at the mantissas of every odd prime
\(p\le61\), in 86,829 states. The radius is \(2^{-40}\), except
for \(53,61\) where it is \(2^{-50}\), and 13 where it is
\(2^{-80}\).

For \(D=pq\) with \(p\le61\) fixed and \(q\) varying over distinct
odd primes, this rules out \(k\ge128, m>1\) without any terminal
cap. The initial layer and any prime-index layer must both
be charged at this \(k\), by the pure forest bound and pure
prime-index test respectively. They must then split the two
units of return. The layer receiving only \(p\) has the mantissa
of \(p\) with an error at most \(2\cdot2^{-k}\), putting it inside
its forbidden gap. The same proof rules out \(k=64,m>1\) except
possibly at \(p=13\).

For \(q\to\infty\) the remaining \(k=64,p=13\) option is
impossible, since \(274177\mid2^{64}+1\) gives the simple chain
\(274177\to137089\to13709\), with two distinct suppliers of 5
at 137089 and 13709. At \(k=4\), 17 must be repeated, since its
successor has a factor \(3^2\), giving the option \(p=17\).
At \(k=8\), the contributions of 257 and 11 would supply 3
twice via \(257\to43\to11\), unless the path ends at repeated
43 or 11, giving \(p=43,11\). At \(k=16\) simple 65537 supplies
\(3^2\); at \(k=32\) simple 641 supplies 107 and the latter
supplies \(3^3\). These two choices are impossible for large
\(q\). Thus the bounded choices are \(k=1,2\), plus \(k=4\)
for \(p=17\) and \(k=8\) for \(p=11,43\).

There is a further restriction on unbounded sequences with
mantissas in a compact subset of \((1,2)\). In the layer grouping,
each reciprocal pair must carry a positive factor of the
transfer, since a pure pair would have product tending to at
least 2. Charged higher-power layers are individual groups.
Two positive groups would require a group with return \(p\)
alone. Its abundance converges to the mantissa of \(p\), since
its normalized cyclotomic factors cancel or tend to 1. Its
forest has no simple \(p\) and at most one unit of return at
\(p\), contradicting the certified gap. Therefore only one
group is possible. It follows that bounded \(k\) has
\(m=\ell\) or \(\ell^2\) for a growing prime \(\ell\), with pure
top layer in the latter case. At \(k=1\) that top layer cannot
be pure, so only \(m=\ell\) remains. Growing \(k\) requires \(m=1\)
by the large-\(k\) argument above. This holds without a terminal cap.

```sh
python3 erdos1052-semiprime-three-intervals.py --small-prime-gaps
```

## A positive-density exclusion for arbitrary odd transfers

There is a separate class with no restriction on the number of
prime factors of \(D\). Suppose all prime factors of \(D\) are
at least \(R=10^6\), none belongs to \(\mathcal F\), and
\(K(D)\le10000/9999\). In the initial layer of an even exponent,
every prime of \(2^k+1\) is simple, since it is a Fermat divisor.
Thus the initial layer contains a root supplying simple 3. At
\(k=2\) this gives the fixed component \(5\to3\), while odd \(a\)
gives the isolated seed terminal 3. Values \(k=4,8,16,32\) give
the same duplicate or repeated supply of 3 in their fixed
initial layers just described, now impossible because 3 is
simple and all forced primes are below \(R\). If \(k\ge64\),
remove the initial root supplying 3 to isolate the terminal.
This root is at least \(4k+1\) by quadratic reciprocity: it has
order \(2k\), is 1 modulo 8, and hence the order divides half
of its predecessor. The abundance loss from its removal is at
most \(258/257\). Removing the charged paths as well therefore
leaves pure forests omitting 3 after the isolated 3 or the
\(5\to3\) component is divided out.

The whole-forest gaps and the intersections of the scaled gaps
apply as in the prime-transfer certificate, now inflating the
lower endpoints in the \(4/3\) case by
\((10000/9999)(258/257)\). The resulting open set has length
\(877753939/1284871500\), about 68.31 percent of \((1,2)\).
On every compact subset of it the same strict interval margins
give a uniform bound on \(a\), no matter how many primes occur
in \(D\).

For completeness this yields a density statement among all odd
transfer values. Within any fixed mantissa interval in a growing
dyadic block, the proportion of odd integers having no prime
factor below \(R\) tends to
\[
 \rho_R=\prod_{3\le p<R}(1-1/p).
\]
This is the Chinese remainder theorem with a fixed modulus. Under
that conditioning a prime \(p\ge R\) has mean valuation tending
to \(1/(p-1)\). The limiting mean of
\(\sum_{p\ge R}v_p(D)/(p-1)\) is at most \(1/(R-2)\), by summing
\(1/(p-1)^2\). The passage from finite sums is justified by
bounding unconditioned counts of multiples of \(p^e\) by the
interval length divided by \(p^e\), plus one. For a fixed mantissa
interval the resulting contribution of the plus-one terms is
\(O((\log X)^2/X)\) in a block of size \(X\); the remaining tail
beyond \(M\) is \(O(1/M)\). Dividing by the fixed positive
conditioning proportion and sending \(M\) to infinity gives the
claim. Since \(\log K(D)\le\sum v_p(D)/(p-1)\), at most a fraction
\(10000/(R-2)\) of the conditioned integers fails the bound on
\(K(D)\) in the limit. The union bound for divisibility by a prime
of \(\mathcal F\) above \(R\) costs at most \(6/\sqrt R\), by the
counting estimate above and partial summation. The same multiple
count proves the conditional bound: the tail has summable
reciprocals and its plus-one error is \(O(X^{-1/2})\).

The [exact replay](erdos1052-rough-transfer-intervals.py) checks the
interval length and computes a downward-rounded lower bound for
\(\rho_R\). The product of the interval length, \(\rho_R\), and
\(1-10000/(R-2)-6/\sqrt R\) exceeds 5.4 percent. Exhaust the open
mantissa set by compact intervals and apply bounded-exponent
finiteness on each. Therefore **at least 5.4 percent of odd
transfer values in the dyadic-block limit do not occur** as
binary transfers of unitary perfect numbers. This conclusion uses
no cap on the number of transfer factors or binary terminals.

```sh
python3 erdos1052-rough-transfer-intervals.py --list
```


## Raising the odd-transfer exclusion to 22.9 percent

The lower mantissa strip can be counted without roughness. Let
\(\mathcal B\) consist of 3 and the primes congruent to 2 modulo 3
that divide any Fermat number. If \(D\) has no factor in \(\mathcal B\),
simple 3 is mandatory. For odd \(a\) it occurs in the seed since
\(3\nmid D\). For even \(a=km\), the initial factor \(2^k+1\) is
2 modulo 3 and every direct repeated factor in it is 1 modulo 3.
The product of its simple primes is therefore 2 modulo 3, and
one supplies 3. Since 3 cannot be repeated, it is a simple
terminal. In either case the binary forest has abundance at
least \(4/3\), forcing \(T>4/3\). Thus the entire lower third of
the mantle range is forbidden for \(\mathcal B\)-avoiding values,
regardless of \(K(D)\), the number of factors, or how small they are.

The counting bound for Fermat divisors sharpens for \(X\ge65536\).
Among the two adjacent powers of two around \(\sqrt{X/2}\), one
has \(2^S+X/2^{S+1}\le3\sqrt X/2\). To see this, write the lower
power as \(y\), so \(X\) ranges from \(2y^2\) to \(8y^2\). The
smaller of the two ratios to \(\sqrt X\) is maximized at the
crossing \(X=4y^2\), giving \(3/2\). The remaining \(S+1\) in the
counting estimate is at most \(\sqrt X/20\) on this range. Thus
\(\#(\mathcal F\cap[1,X])\le31\sqrt X/20\), giving the reciprocal
tail bound \(31/(10\sqrt X)\) by partial summation.
For primes below \(10^6\), the Fermat divisors are detected exactly
by the order of 2 being a power of two: it suffices to raise 2
to the full power-of-two factor of \(p-1\). The certified finite
product of the primes in \(\mathcal B\) below this threshold,
with the tail excluded by a union bound, gives **16.58 percent**
as a lower bound from the mandatory-3 strip alone.

For the remaining mantissas above \(4/3\), use the rough-transfer
intervals with inflation \(1+\delta\) in place of \(10000/9999\).
The proof only needs roughness above 107 to ensure the fixed
small initial paths cannot supply a repeated base, since the
Fermat-divisor exclusion already makes the seed roots simple.
The power-of-two restriction and the extra \(258/257\) loss are
unchanged. The interval sets shrink as \(\delta\) increases.
Use consecutive differences of these nested sets above \(4/3\)
as disjoint ranges. For each range, choose a roughness cutoff
from the finite list in the certificate. If the cutoff is \(R\),
the good conditional proportion in that range is at least
\[
 1-\sum_{p\in\mathcal F,\,p\ge R}\frac1p
   -\frac{\sum_{p\ge R}(p-1)^{-2}}{\delta/(1+\delta)}.
\]
This is the same conditional mean argument as before, using
\(\log(1+\delta)\ge\delta/(1+\delta)\). Sum the finite prime terms
below \(10^6\) with directed rounding and use the explicit tails
above that threshold. Negative conditional lower bounds may be
replaced by zero. The best of the finitely many certified
roughness choices for each range can be used, since the ranges
are disjoint. The replay gives another **6.32 percent** in the
mantissa range above \(4/3\), for a combined lower bound greater
than **22.9 percent** of all odd transfer values. The finite
unions of compact subintervals argument again transfers uniform
bounds on \(a\) to exclusion in the dyadic-block limit.

```sh
python3 erdos1052-rough-transfer-intervals.py
```

## Low mantissa forces direct Fermat factors

Assume \(3\nmid D\) and \(T\le4/3\). The binary forest cannot contain
simple 3 since its abundance is strictly below \(T\). Odd \(a\) is
impossible because the binary seed would supply simple 3 directly.
Write \(a=km\) with \(k=2^s\) even and \(m\) odd. The initial factor
\(F_s=2^k+1\) divides \(2^a+1\). Any prime divisor of the full seed \(2^a+1\) that is 2 modulo 3 must
be repeated, since its successor would otherwise supply 3. The full
part of that seed supported on such primes divides the direct transfer
\(D_0\) and hence \(D\). In particular the same holds for the
corresponding part of \(F_s\), which is nontrivial since
\(F_s\equiv2\pmod3\). For every such prime \(p\mid F_s\), lifting
the exponent gives \(v_p(D_0)\ge v_p(F_s)+v_p(m)\). These parts are
pairwise coprime for distinct \(s\), so fixed \(D\) allows at most
\(\omega(D)\) choices of the dyadic factor \(k\) in this branch.

The [deletion bound](erdos1052-prime-transfer-spectrum.md#removing-charged-paths)
can use \(K(D/D_0)\) instead of \(K(D)\), because every chosen
charged vertex spends an *indirect* unit of return. In this branch
the pure remainder omits simple 3. For example, transfer \(D=641\)
would force \(k=32\) and \(D_0=641\), since 641 divides \(F_5\)
and is 2 modulo 3. Its mantissa \(641/512\) lies in the pure
no-3 gap \([1.245,1.252)\). The gap bound gives
\(2^a< (249/200)/(641/512-249/200)=15936/89<180\), contradicting
\(32\mid a\). Thus 641 cannot occur as a binary transfer at all.

## Four disjoint transfer classes and refined counting

The four classes below extend the density theorem without a cap
on the number of transfer factors or terminals. They use the
same [pure intervals](erdos1052-prime-transfer-spectrum.md#exact-interval-coverage)
and the [one-return intervals](#transfers-3q), with new intervals
for two returns at 3. Write \(\mathcal B\) for 3 together with the
Fermat-divisor primes congruent to 2 modulo 3 as above.

1. **Avoid \(\mathcal B\).** The lower third \(T<4/3\) is still
   excluded outright by mandatory simple 3. The upper mantle
   argument can also use this avoidance condition alone, without
   requiring roughness or excluding every Fermat divisor. For
   even \(a\), the initial factor has simple-root product 2
   modulo 3, since its direct repeated primes all have residue
   1. Its unique seed root supplying 3 can be removed to
   isolate 3. For \(k=2\) the fixed chain \(5\to3\) remains
   intact. The cases \(k=4,16\) are impossible since their simple
   initial roots supply \(3^2\). At \(k=8\) the removed root is
   257, and at \(k=32\) it is 641. At \(k\ge64\), Fermat-factor
   order and quadratic reciprocity give \(p\ge4k+1\ge257\) for
   that root. For odd \(a\), 3 is isolated already. Thus in the
   \(4/3\)-scaled spectrum case the deletion inflation is at most
   \(K(D)\cdot258/257\), and in the \(8/5\)-scaled case it is
   at most \(K(D)\). The uniform interval construction applies
   to both cases, as well as the unscaled pure gaps.
2. **Only one permitted prime from \(\mathcal B\).** Let
   \(D=pM\) where \(p\in\{5,17,257,641,65537\}\) and \(M\) has no
   prime from \(\mathcal B\) except possibly \(p\). Restrict to
   \(T<4/3\). Direct capture forces the initial Fermat factor
   to be the one divisible by \(p\). For the four Fermat primes the
   factor is \(p\) itself. For 641 it is \(F_5=641\cdot6700417\),
   where only 641 is 2 modulo 3. In each case at least one factor
   \(p\) is spent at the seed, so \(K(M)\) suffices for deletion
   and the pure remainder omits 3. Use the no-3 gaps in the
   lower third with inflation \(K(M)\). These five cases are
   disjoint since \(p\) is the only prime of \(\mathcal B\)
   permitted to divide \(D\).
3. **Exactly one unit at 3.** Write \(D=3M\) with \(3\nmid M\).
   Delete all paths returning a prime of \(M\), at loss at
   most \(K(M)\). The remaining forest omits simple 3 and has
   at most one unit of return at 3. Use the existing 21
   one-return gaps with inflation \(K(M)\).

   For even \(a\), let \(B_s\) be the part of \(F_s\) supported
   on primes \(2\bmod3\). All but at most one prime-power factor
   of \(B_s\) must appear directly in the transfer. Any exception
   must be a prime to exponent one whose successor has valuation
   one at 3. It supplies the sole unit of 3 in the binary forest.

   If \(M\) avoids \(\mathcal B\), there is also a pure remainder.
   For odd \(a\) the seed spends 3 directly, so the first deletion
   already leaves a pure forest omitting 3. For even \(a\) the
   simple-root product in the initial layer is 2 modulo 3 since
   its direct repeated factors are all 1 modulo 3. Thus one
   of its roots spends the sole unit at 3. At \(k=2\) it is
   terminal 5, which contributes \(6/5\) and remains isolated
   after deletion. At \(k=4,16\) the mandatory simple roots 17
   and 65537 would spend two units at 3, which is impossible.
   At \(k=8,32\) the root spending 3 is 257 or 641,
   respectively. For \(k\ge64\) every initial root is at least
   \(4k+1\ge257\) by the same order argument as in the first
   class. Deleting the seed root spending 3 costs at most
   another factor \(258/257\). Use the intersection of the pure
   no-3 intervals at scale 1 with loss \(K(M)\,258/257\) and
   at scale \(6/5\) with loss \(K(M)\). Take its union with the
   one-return intervals.
4. **Exactly two units at 3.** Write \(D=9M\) with \(3\nmid M\).
   The same deletion leaves at most two returns at 3. The
   [generalisable gap verifier](erdos1052-semiprime-three-intervals.py)
   allows any power of 3 up to the remaining budget at each
   successor. With two units it certifies \([1.006,1.007)\),
   \([1.018,1.021)\), \([1.922,1.929)\) and \([1.937,2)\).
   The bound on unseen charged terminals is two reciprocal
   tails instead of one. No terminal cap is used.

   When \(M\) avoids \(\mathcal B\), the same root deletion
   reduces the budget further. For odd \(a\) at least one unit
   was spent directly. At \(k=2\), terminal 5 spends one unit
   and can be divided out at scale \(6/5\). At \(k=4,16\), the
   roots 17 and 65537 spend both units. Deleting the root in
   those cases leaves a pure no-3 forest at loss at most
   \(18/17\) in addition to \(K(M)\). In the other even cases
   at least one unit is spent at an initial root of size at
   least 257. Deleting that root adds at most \(258/257\) to
   the loss. Thus intersect the one-return intervals at scale
   1 with loss \(K(M)\,258/257\), the pure no-3 intervals at
   scale 1 with loss \(K(M)\,18/17\), and the one-return
   intervals at scale \(6/5\) with loss \(K(M)\). Take the union
   with the generic two-return intervals.

### Counting with the distribution of the charge

Fix a prime cutoff \(P\) and round \(10^4\log(p/(p-1))\) upwards
to an integer weight \(w_p\) for each odd prime \(p<P\). In an
asymptotically long interval the finite valuations are independent
by the Chinese remainder theorem, with mass
\((p-1)/p^{e+1}\) at exponent \(e\). We keep bins of total weight
up to 2000, discarding the rest. After adding prime \(p\), the
true bin masses satisfy
\[
 pC_i^{\rm new}=(p-1)C_i^{\rm old}+C_{i-w_p}^{\rm new},
\]
with the second term omitted for negative indices or a prime
required to be absent. Rounded-down scaled integers preserve
lower bounds in this recurrence. The finite bin classes are
finite unions of valuation patterns and have the same densities
in every fixed mantissa subinterval.

For each bin the expected tail charge is bounded by the sum of
\(1/(p-1)^2\) for \(p\ge P\). This remains true conditional on the
bin, by the same finite-CRT and summable-tail argument as above.
Choose a margin \(e/10^4\) for the tail. Markov's inequality and
any outstanding forbidden-prime union bound give a lower
conditional proportion with total log charge at most
\((i+e)/10^4\). Inflate the interval bounds by a rational upper
bound for \(\exp((i+e)/10^4)\), computed by the exponential series
and a geometric tail. For the individual prime log weights,
the odd truncation at term five of \(\log(1+1/(p-1))\) is an
upper bound. All density arithmetic is directed outwards. For
each bin one can choose the best of finitely many margins, since
the bins themselves are disjoint. The fixed scaling \(D=cM\)
contributes a density factor \(1/c\); for \(c=3,9\) also multiply
by \(2/3\) and skip prime 3 in the distribution of \(M\).

For \(v_3(D)=1,2\), split each bin for \(M\) into the mass \(C_i\)
avoiding \(\mathcal B\) below \(P\) and the mass \(H_i\) hitting
at least one such prime. When adding a forbidden prime \(p\),
the avoiding mass becomes \((1-1/p)C_i\). The hitting mass
obeys
\[
 H_i^{\rm new}=\frac{p-1}{p}H_i^{\rm old}
 +\frac{H_{i-w_p}^{\rm new}}p
 +\frac{p-1}{p^2}C_{i-w_p}^{\rm old}.
\]
The last term starts the first hit. A non-forbidden prime uses
the ordinary recurrence separately on each mass. In the avoiding
part count the generic intervals and the additional shaped
intervals outside them separately, using the same tail margin.
The extra intervals also need the union bound for a forbidden
prime above \(P\). The hitting part uses only the generic
intervals. Each bin chooses its best margin. The resulting
contributions are 7.6468 percentage points for exactly one
factor of 3 and 0.1922 points for exactly two.

The [convolution certificate](erdos1052-transfer-density-convolution.py)
rechecks the gaps and evaluates these four disjoint families
at \(P=20000\). It counts the upper intervals in the first
class separately from the mandatory lower strip. Uniform
exponent bounds on compact subintervals again exclude all but
finitely many actual transfers there. Taking compact exhaustion
and adding the disjoint lower bounds gives the displayed
combined density among odd transfer values in dyadic blocks.
The exact lower bound exceeds **33.56 percent**.

```sh
python3 erdos1052-transfer-density-convolution.py
```
