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
