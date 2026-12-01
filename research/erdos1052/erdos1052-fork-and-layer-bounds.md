# Explicit fork bounds and unrestricted layer restrictions

## A short trunk with two terminal primes

Suppose the binary forest is a single tree with two terminals. Let its
fork have immediate children \(x,y\). Below the fork there are two
unary paths, with combined abundance \(B/(xy)\), where \(B\) is the
product of their terminal successors and their edge multipliers.
Treat \(xy\) as the first head of a spine, followed by the fork node
and then the actual trunk up to the seed root \(P\). Each step is
\(p'=2^bc\,p-1\), including the fork step from the abstract head
\(xy\). Here \(c\) is the odd return factor on that step. Put
\(T=D/2^{\lfloor\log_2D\rfloor}\) and scale the initial reference
\(B/T\) by the successive multipliers. Subtract the current reference
from the current head to give the error \(E\).

The exact abundance and seed balances give \(E=1/D_0\) at the root,
where \(D_0P=2^a+1\). Backwards every step obeys
\[
 E_{\rm lower}=\frac{E_{\rm upper}+1}{2^bc}.
\]
Thus \(0<E\le1\). The reduced denominator is exactly the part of
\(D\) left after the odd factors below the current head have been
spent. This follows because the reference is an integer times
\(2^{\lfloor\log_2D\rfloor}/D\), and the odd part spent so far divides
\(D\). The numerator in lowest terms is odd. At the abstract head,
writing \(E=k/d\), the exact relation is
\[
 dxy=2^{a-S}+k,\qquad d\mid D,\qquad 0<k\le d,
\]
where \(S\) is the total dyadic cost through the fork and trunk.
The dyadic balance subtracts this cost from \(a\) because the initial
reference uses only the dyadic multipliers below the fork plus
\(2^{\lfloor\log_2D\rfloor}\).

The possible errors can be enumerated backwards from \((1,D_0)\).
At a state \((k,d)\), choose \(c\) with \(cd\mid D\), put
\(b=v_2(k+d)\), and take the new state
\(((k+d)/2^b,cd)\), discarding a fraction that is not reduced. For
non-Wieferich support, the [pure-run transport](erdos1052-one-terminal-chain.md#an-explicit-one-terminal-bound-uniform-in-the-transfer)
bounds the total cost while denominators are nontrivial by
\(O(D^2)\), or \(O(D)\) if the support is fixed. The first head
\(xy\) also avoids divisibility by each repeated base, since both
children are simple, so it can be used as the starting residue of a
pure run. Any charged edge has multiplier at most \(2d\), and reduces
the denominator by a factor at least 3 in the forward direction.

An error of 1 can continue only by pure unit-cost steps. In that case
\(D_0=1\) and the root is the Fermat prime \(2^a+1\). For \(a\ge4\),
a last unary step of cost one is impossible: its child would be
\(2^{a-1}+1\), composite and divisible by 3. If the last step is the
fork itself, the children have product \(2^{a-1}+1\), so one is the
simple terminal 3. Thus there is at most one unit-cost step after
the error first equals 1, and that exception requires the fork at
the root. The same \(O(D^2)\) or fixed-support \(O(D)\) bound holds
for the full trunk including the fork.

## Explicit bounds for the terminals

Here is a quantitative gap for a unary path with odd return product
at most \(D\) in the divisibility sense. Use target \(T\) above.
At a prefix with head \(p\), let \(E=p-B_p/T\), where its abundance
is \(A=B_p/p\). The numerator of \(E\) is odd in lowest terms and
its denominator divides \(D\). In particular \(E=0\) is impossible.
If the initial prime exceeds \(4D+3\), the whole path has abundance
at most \((p+1)/(p-1)<1+1/(2D)\), whereas \(T\ge1+1/D\).

For bounded initial prime, let \(H\) bound the largest head that a
prefix can reach while all its errors are in \((0,1]\). Such an
explicit bound follows from the same pure-run proof. Up to the first
error equal to 1, take
\[
 X=(4D+3)D\,2^{2D^2+c\lceil\log_2(2D)\rceil},
 \qquad c=\lfloor\log_3D\rfloor,
\]
for non-Wieferich support. This multiplies the initial prime by the
maximum cumulative odd return and the dyadic cost bound. For fixed
non-Wieferich support replace \(2D^2\) by \(\lceil3r_{\max}D/2\rceil\).
An unconditional choice for \(X\) is \(X_{c+1}\), where
\(X_0=4D+3\) and \(X_{i+1}=2D X_i2^{D(X_i+1)}\), from the affine
permutation modulo the starting simple prime. If the error reaches
1, all further steps in the good region are pure and cost one.
The map \(p\mapsto2p-1\) recurs modulo its starting prime in at
most that many steps, so \(H=X2^X\) is sufficient. When the path's
return is a proper divisor of \(D\), its denominator cannot become
1, and \(H=X\) suffices.

The final abundance stays at distance at least
\[
 \eta=\frac{1}{D(4DH+1)}
\]
from \(T\). To see this, stop at the first error outside \((0,1]\).
For \(E\le-1/D\) the prefix overshoots \(T\) by at least \(T/(Dp)\).
For \(E\ge1+1/D\), even the extremal remaining path can multiply its
current abundance only by \(p/(p-1)\). Its total abundance is thus
at most \(T(1-(E-1)/(p-1))\). Either estimate supplies the gap if
\(p\le4DH+1\). A step from a good head \(q\le H\) to \(p>4Dq+1\)
also stays below \(T\) by at least \(T/(2Dq)\), since before the
step the missing abundance is at least \(T/(Dq)\), and the tail
starting at \(p\) multiplies the prefix by at most \((p+1)/(p-1)\).
Stopping while still good leaves a gap at least \(T/(DH)\).

In a two-terminal solution choose the unary path starting at the
smaller terminal, stopping below the fork if there is one. Its
abundance is below \(T\). In the fork case it uses a proper divisor
of \(D\) for \(a\ge4\): otherwise the abstract head would already
have error 1, forcing the root-fork exception described above.
In that exception the chosen path is the terminal 3 itself, with
no odd return. Thus use \(H=X\) for the single-root fork case,
and the general \(H\) for disjoint unary paths. If the other terminal
is \(q\), assign the fork and trunk to its path. The whole forest has
abundance at most \((T-\eta)(q+1)/(q-1)\). If
\(2^{-a}\le\eta/(2T)\), its actual abundance is at least
\(T-\eta/2\), giving \(q\le1+4T/\eta\). Otherwise the whole seed
and every simple descendant are at most \(2^a+1<1+2T/\eta\).
This proves an explicit bound for both terminals with arbitrary
transfer. For a fork and non-Wieferich support the terminal bound
is \(2^{O(D^2)}\), improving to \(2^{O(D)}\) with fixed support.
The two arm lengths still require a separate argument.

## Pure binary layers without a terminal cap

The [pure-forest certificate](erdos1052-pure-forest-gap.py) gives
abundance strictly below \(2-1/(20\,000\,000\,000)\) for such forests.
A pure initial layer has abundance \(2^{k+1}/(2^k+1)\), so it cannot
have \(k\ge64\). For the powers \(k=4,8,16,32\) there are direct
contradictions. The primes 17 and 65537 have successors divisible by
\(3^2\). The prime 257 supplies both 3 and 43, while 43 supplies 11
and 11 supplies 3. Finally 641 divides \(2^{32}+1\) and supplies 107,
whose successor is divisible by \(3^2\). Pure branches cannot supply
a simple prime twice, or send anything to a repeated base. This leaves
only \(k=1,2\), whose initial layers each contain 3. In particular with
transfer \(3^u\), \(u>0\), the initial layer is always charged.

The [pure prime-index gap replay](erdos1052-pure-prime-layer-gap.py)
checks the intervals \([V-2^{-80},V+2^{-80})\) at \(V=1+2^{-k}\)
for \(k=1,2,4\). It sets no terminal bound. It grows finite prefixes
from smallest to largest prime and reuses the pure-forest enumerator.
For a prefix with \(j\) roots, if all omitted primes exceed \(H\),
the log tail through the visible roots is at most \(2j/H\). A
remaining terminal must be a Mersenne prime. Summing the upper
bounds \(2/(2^b-2)\) over all exponents with \(2^b-1>H\) gives at
most \(8/H\). These bounds give a finite next-prime horizon. A
prefix at or above the upper endpoint cannot later reenter the
interval. The search exhausts 34, 14 and 9 states respectively.
A pure prime-index layer has abundance
\((1+2^{-k})/(1+2^{-k\ell})\), so these gaps apply when
\(k\ell\ge82\). For \(k\ge8\) the existing
[negative-layer test](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index)
rejects a pure prime-index layer already, without limiting its
terminal count. Therefore sufficiently large prime-index layers
always receive positive transfer.

```sh
python3 erdos1052-pure-prime-layer-gap.py
```

## Pairing layers without a terminal cap

Say an odd transfer \(D>1\) has an admissible factorisation if
\(D=\prod_i D_i\) with \(D_i>1\) and
\[
 \sum_i\lfloor\log_2D_i\rfloor=\lfloor\log_2D\rfloor.
\]
Let \(G(D)\) be the maximum possible number of factors. It is finite,
since each factor spends at least one unit of \(\Omega(D)\). It can be computed recursively over proper divisors \(d\) for which
\(\lfloor\log_2d\rfloor+\lfloor\log_2(D/d)\rfloor=\lfloor\log_2D\rfloor\),
by maximizing \(G(d)+G(D/d)\) and allowing the unsplit value 1.
For \(D=3^u\), \(G(D)=1\) exactly when \(\{u\log_2 3\}\) is a new
record minimum. Indeed a two-factor split exists exactly when some
\(0<n<u\) has \(\{n\log_2 3\}<\{u\log_2 3\}\), and any partition
with more than two factors can first be grouped into two. Primes
and transfers whose mantissa is a record minimum across their
proper divisors are further examples with \(G(D)=1\).

Fix \(D\). When \(k\) stays bounded, use the decomposition
\(m=d\prod_i\ell_i^{v_i}\) from the
[growing-layer profile](erdos1052-five-six-terminal-layers.md#terminal-bounds-without-fixing-a-particular-transfer).
At each \(c\mid d\), pair the layers with growing exponents in
\(\{0,1\}\) by toggling one specified growing prime. The two normalized
cyclotomic factors have reciprocal limits, with opposite powers
of \(F_c/2^{k\varphi(c)}\). Thus the limiting abundance of the pair
is the mantissa of the product of its two transfers. This product
must exceed 1: if both layers were pure their individual limiting
abundances would be dyadic multiples of opposite powers of the
same non-dyadic factor, so neither could equal 1 and their product
would be at least 2. Hence every pair uses a positive factor of
\(D\). For each remaining layer at least one growing exponent is
at least 2, making its normalized cyclotomic factor tend to 1.
A charged such layer supplies its own mantissa factor, and a pure
one contributes limit 1. The dyadic offsets can be taken constant
along a subsequence because all abundances are between 1 and 2, the
transfer factors are divisors of fixed \(D\), and the normalized
cyclotomic factors have finite positive limits.

All transfer factors have now been counted. The product of the
limiting group abundances is exactly the mantissa of \(D\), hence
this is an admissible factorisation. In particular
\[
 \tau(d)2^{r-1} +
 \#\{\text{charged layers with a growing exponent at least 2}\}
 \le G(D).
\]
For growing \(k\) every layer's normalized factor tends to 1 uniformly,
since \(D\) bounds the number of divisor layers and the individual
Möbius factors differ from 1 by \(O(2^{-k})\). Here the number of
charged layers is at most \(G(D)\). These
conclusions hold without a terminal cap.

If \(G(D)=1\), the consequences are particularly direct. At fixed
\(k\) there is one growing prime \(\ell\), no stable factor, and
all powers above the first layer are pure. Two consecutive such
layers are impossible, so \(m=\ell\) or \(\ell^2\), with pure top
layer in the latter case. If \(k=1\), that top layer cannot be
pure since its reduced exponent is odd. For growing \(k\), the
initial layer is charged and any prime-index layer would also
need a charge, forcing \(m=1\). In the fixed-\(k\) case with
prime transfer, the growing prime-index layer must be charged
and uses the whole transfer, so the initial layer is pure and
\(k=1\) or \(2\). Thus for any fixed prime transfer the possible
unbounded exponent shapes, without a terminal cap, are powers
of two, \(\ell\), \(2\ell\), and \(2\ell^2\), the last with pure top
layer. The general shape result also applies to infinitely many
fixed powers \(3^u\), including \(u=2,7,12,53\), independently of
the number of binary terminals.
