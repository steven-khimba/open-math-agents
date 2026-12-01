# Growing layers with five and six binary terminals

Use the binary exponent \(a=km\) with \(k\) a power of two and \(m\) odd.
Fix the binary transfer \(D\) and consider an unbounded family of exponents.
The [fixed-transfer enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite)
allows us to fix the repeated core along a subsequence. Write
\(F_e=\Phi_e(-2^k)\) with absolute values, and \(D_e\) for the return at
layer \(e\), including direct repeated factors. A layer has abundance
\(2^{C_e}D_e/F_e\). Primes occurring in the simple forest of one layer
are unavailable in the other layers, by uniqueness of the supplier.

## Terminal bounds without fixing a particular transfer

For fixed \(k\), write \(m=d\prod_i\ell_i^{v_i}\) along a subsequence,
with fixed \(d,v_i\) and distinct growing primes \(\ell_i\). This is
possible by the [bound on \(\Omega(m)\)](erdos1052-compressed-suppliers.md#elementary-bounds-in-terms-of-binary-transfer-multiplicity).
For \(c\mid d\) and any nonempty subset \(S\) of the growing primes,
take the layer \(e=c\prod_{i\in S}\ell_i\). The normalized cyclotomic
factor has limit
\[
 \frac{F_e}{2^{k\varphi(e)}}\longrightarrow
 \left(\frac{F_c}{2^{k\varphi(c)}}\right)^{(-1)^{|S|}}.
\]
Indeed, in its Möbius product each term with a growing prime in the
exponent tends to 1, and the remaining terms have the Möbius exponents
of the fixed factor, multiplied by \((-1)^{|S|}\). The limiting
abundance is a dyadic multiple of \(D_eF_c^{(-1)^{|S|+1}}\), after fixing
\(D_e\) and the bounded dyadic offset along a subsequence.

Every such layer has a primitive simple root, since the order tends to
infinity and the transfer is fixed. With one terminal, it would be
unary. If its limiting abundance \(V\) is greater than 1, the
[unary gap argument](erdos1052-one-terminal-chain.md#large-exponents-at-fixed-transfer-with-two-binary-terminals)
applies. For odd \(|S|\), the target is dyadic. For even \(|S|\), any odd
prime in its reduced denominator divides \(F_c\), so it is either
repeated or already in the fixed \(c\)-layer. A finite unary prefix
could equal \(V\) only if its root were such a prime, since the
uncancelled simple root appears in the reduced denominator. The
finite-prefix argument therefore gives the same gap on both sides of
\(V\), since an infinite retained path would have rational abundance.
The only way to use fewer than two terminals is \(|S|\) even with
\(V=1\), which requires \(D_e=F_c\) exactly. If \(r\) primes grow,
this yields the bound
\[
 L\ge 2\tau(d)(2^r-1)-\sum_{c\mid d}e_c,
 \qquad \prod_{c\mid d}F_c^{e_c}\mid D,
\]
where \(L\) is the binary terminal count and \(e_c\) counts the even
subsets whose layers have limit 1. In particular \(\sum_c e_c\le
\Omega(D)\).

There is also a separate uniform bound for prime-power layers. For
\(e=\ell^j\), set \(B=k\ell^{j-1}\). If \(B\) tends to infinity, a
positive return gives a dyadic limit greater than 1, hence at least
two terminals. For a pure unary layer, the
[bit-block identity](erdos1052-one-terminal-chain.md#the-exponent-shapes-with-three-binary-terminals)
forces terminal \(M=2^{B+1}-1\) and \(B-1\) consecutive cost-one edges
above it. For \(B\ge19\), all those nodes exceed 19. Modulo 11 and 19,
2 is primitive, so the recurrence \(p\mapsto2p-1\) would hit zero unless
\(M\equiv1\) in both moduli. This would require both \(10\mid B\) and
\(18\mid B\), impossible for a power of two times a power of a single
odd prime. Thus each prime-power layer with \(B\to\infty\) needs two
terminals. For fixed \(k\) the first layer of a growing prime also
needs two by its dyadic limit greater than 1.

## Power-of-three transfers

For \(D=3^u\) even the apparent one-terminal exception for a squarefree
subset disappears. In fact \(F_c\) can be a power of 3 only when
\(k=1\) and \(c=1,3\), with \(F_c=3\). For even \(k\), \(F_c\) divides
\(2^{kc}+1\), which is 2 modulo 3. For \(k=1\), LTE gives
\(v_3(2^c+1)=1+v_3(c)\), so 3 occurs in the layers \(c=3^j\) exactly
once and nowhere else. For \(j\ge2\) the layer is greater than 3.

In that exception let \(F\) be the growing layer factor and suppose it
is the sole simple root. It is the entire factor because the index is
not a prime power, and \(F\equiv\Phi_e(1)=1\pmod3\). The exact Möbius
product gives \(F\equiv3\pmod{2^{\min_{i\in S}\ell_i}}\), since factors
with growing primes are 1 modulo that power. Its first edge is pure
of cost 2, giving \((F+1)/4\), which is 2 modulo 3 and is 2-adically
near 1. The next edge has cost 1 and spends the only factor of 3,
giving a node 2-adically near \(1/3\). This node must be 1 modulo 3
and has dyadic cost 2. Its pure child is then 2 modulo 3, which would
need a second return at 3. None of these bounded steps can terminate
early, since the nodes tend to infinity and their successors have
bounded cost and charge. This contradicts \(D_e=3\).

### Five binary terminals

With fixed \(k\), two growing primes would already use six terminals
in their two prime layers and their product layer. With just one
\(\ell\), the bounds permit only \(m=\ell,\ell^2,q\ell\) with \(q\) a
fixed odd prime. Indeed \(c\ell\) needs two terminals for every
\(c\mid d\), and each higher \(\ell\)-power takes at least two. If
\(m=q\ell\), there must be \(k=1\): otherwise the two fixed layers
\(1,q\) have no direct factor 3 and require two more terminals.

When \(k\) grows, the initial layer cannot be pure because its
abundance would tend to at least 2. The initial and every prime-power
layer need two terminals. A squarefree product of two distinct primes
also needs two: if pure, its positive cyclotomic sign forces abundance
tending to at least 2; if charged, its limit is dyadic and greater
than 1. Thus \(m=1\) or \(m=\ell\) is prime, with both layers charged
in the latter case.

There are two groups with positive limiting transfer mantissas in each
of the following split branches:

- Fixed \(k\), \(m=q\ell\). Pair each fixed layer \(c=1,q\) with its
  growing layer \(c\ell\). The fixed \(F_c\) denominator cancels with
  the growing layer's limiting \(F_c\) numerator, so the group limit is
  the mantissa of \(D_cD_{c\ell}\).
- Fixed \(k\), \(m=\ell^2\) with charged top layer. Pair layers \(1,\ell\)
  in one group and leave \(\ell^2\) alone. The same cancellation gives
  the first mantissa and the normalized top factor tends to 1.
- Growing \(k\), \(m=\ell\). Each layer is a group by itself. Both are
  charged and the normalized factors tend to 1.

In each case the groups have between two and three terminals, and
with five total at least one group has two. The transfer exponents
are positive integers \(n_1,n_2\) with sum \(u\). This follows because
both limits exceed 1 and are strictly below 2. The total return of
a group is \(3^{n_i}\), prior to any restriction on how much is direct.
If the top layer in \(m=\ell^2\) is pure, its removal instead gives
a [solution with exponent \(k\ell\)](erdos1052-seed-and-mersenne.md#keeping-only-the-layers-that-supply-repeated-primes)
and at most three binary terminals, keeping the repeated core and
transfer.

The [two-terminal mantissa gaps](erdos1052-one-terminal-chain.md#splitting-a-power-of-three-transfer-between-two-growing-layers)
cover \(n\le5000\) with arbitrary return. The same verifier with return
bounded by \(3^n\) and three terminals verifies two-sided gaps for
\(n\le12\). For the split branches, if \(u\le5013\) at least one group
lies within its certified range: a two-terminal group beyond 5000 and
a second group beyond 12 would require \(u\ge5014\). Thus these splits
cannot support unbounded families at those transfers. As before, a
partition of \(u\) into positive (n_i) also requires that the sum of
the fractional parts of \(n_i\log_2 3\) equal \(\{u\log_2 3\}\), so the
split branches are impossible at every record low of this sequence.

### Six binary terminals

For fixed \(k\) the one-growing-prime possibilities are \(\ell,\ell^2,
\ell^3,q\ell\). To see this, three fixed divisors (c) already use all
six terminals in their (c\ell)-layers, leaving none for the fixed
layers. The fixed part would then be \(q^2\) with \(2^{kq^2}+1\mid3^u\),
impossible by the power-of-3 restriction above applied to its
cyclotomic factors. With two fixed divisors, (v\ge2) would give at
least four terminals in \(\ell,q\ell\), two in \(\ell^2\), and one more
in \(q\ell^2\). With two growing primes the only shape is
\(m=\ell_1\ell_2\), since the three squarefree growing layers exhaust the
terminals. Then the initial layer is direct, so \(k=1\). Likewise
\(m=\ell^3\) forces \(k=1\). When \(k\) grows, the only composite
shape is \(m=\ell^2\), since the initial and every prime-power layer
need two and a product of distinct primes also needs two.

In all three maximal shapes \(a=\ell^3,\ell_1\ell_2,k\ell^2\) with growing
\(k\) in the last, each of the three growing layers has exactly two
terminals. For \(\ell^3\) all three limiting mantissas are powers of 3:
use \(n_1=h_\ell+1\), \(n_2=h_{\ell^2}\), \(n_3=h_{\ell^3}\), writing
\(h_e\) for the return exponent at 3. The last two layers cannot be
pure by the [negative-layer test](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index)
with odd reduced exponent. The (+1) accounts for the initial direct
layer. For growing (k) and (m=\ell^2), use the three return exponents
themselves. The initial and prime-index layers are charged and the top
may have limit 1 if pure. For \(\ell_1\ell_2\), the two prime layers
have parameters \(h_{\ell_i}+1\). The product layer tends to a dyadic
multiple of \(3^{h_{\ell_1\ell_2}-1}\), by the even-subset formula. If
it is pure, the limit is \(4/3\), excluded by a separate exact
two-terminal gap. Otherwise its exponent parameter is nonnegative,
with 0 giving limit 1.

Thus these maximal shapes have two or three positive mantissas with
parameters summing to \(u\), and each belongs to a two-terminal layer.
They cannot support an unbounded family through \(u=10001\). The
cutoff extends to \(u=15002\) when all three parameters are positive,
since the smallest parameter is then at most 5000. There are also the
same record-low no-carry exclusions without a cutoff on \(u\).

```sh
python3 erdos1052-bounded-terminal-transfer.py --three-terminal-mantissa-gaps
python3 erdos1052-bounded-terminal-transfer.py --pure-cross-layer-gap
```
