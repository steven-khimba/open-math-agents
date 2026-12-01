# No nonempty pure binary forest at a large direct Fermat transfer

Let \(n\) be unitary perfect, with \(a=v_2(n)\). In the
[compressed supplier decomposition](erdos1052-compressed-suppliers.md),
suppose the total binary transfer is \(D=2^b+1\), where \(b\) is
a power of two, and that all of this transfer comes directly from
\(2^a+1\). Thus every simple row in the binary forest sends its
odd successor factors only to simple children in that forest. No
bound on the number of roots, terminals or branches is assumed.

If \(b\ge8\), the binary simple forest is empty and \(a=b\). In
particular, under these assumptions a growing three-root family
cannot occur at any fixed Fermat transfer with \(b\ge8\). The result
does not exclude the residual group at the bounded exponent \(a=b\).

## Exact abundance and leaf bounds

The binary group has abundance \(D/2^b\), since \(b=\lfloor\log_2
D\rfloor\). Its simple forest therefore has abundance
\[
 A=\frac{1+2^{-b}}{1+2^{-a}}.
\]
The condition \(D\mid 2^a+1\) gives \(a\equiv b\pmod{2b}\):
a prime factor of \(D\) has order exactly \(2b\) for base two, since
\(b\) is a power of two. If the forest is empty then \(A=1\) and
\(a=b\). If it is nonempty then \(A>1\) and \(a\ge3b\). In this
case its exact reciprocal abundance deficit satisfies
\[
 2^b(1-1/A)=\frac{1-2^{b-a}}{1+2^{-b}}\ge1-2^{-b}.
 \tag{1}
\]
This uses the finite binary component, rather than a limit as \(a\)
grows.

Every terminal prime is \(x=2^\ell-1\), since its successor has no
odd factor. Its exponent \(\ell\) is prime, as a composite exponent
would factor \(2^\ell-1\). Every such \(\ell\) is larger than \(b\):
otherwise the terminal alone has abundance
\(1+1/(2^\ell-1)>1+2^{-b}>A\). Thus terminal 3 is excluded from
a nonempty forest in this regime. The remaining terminal exponents
are odd and distinct.

Partition the simple forest into ancestry chains by assigning each
vertex to one of its terminal descendants. The vertices assigned to
a given terminal lie on its unique upward path, although the chain
may omit intermediate vertices. Each ancestor \(y\) of \(x\) is
at least \(2x-1\) if the vertices are distinct, since a simple
child divides the parent's even successor. For an assigned chain
beginning at \(x\), this bounds its abundance \(A_x\) by
\((x+1)/(x-1)\). For example, consecutive assigned vertices \(u,v\)
satisfy
\[
 1+1/u\le\frac{u+1}{u-1}\cdot\frac{v-1}{v+1}
 \qquad(v\ge2u-1),
\]
which telescopes, with the final factor at most \((v+1)/(v-1)\).
It follows that
\[
 1-\frac1A\le\sum_{x\text{ terminal}}\left(1-\frac1{A_x}\right)
        \le\sum_{\ell\text{ terminal exponent}}2^{1-\ell}.
 \tag{2}
\]
The first inequality uses \(1-\prod_i(1-d_i)\le\sum_i d_i\) for
\(d_i\in[0,1]\). In particular if every terminal exponent were at
least \(b+3\), distinct odd values would make the last sum at most
\[
 \sum_{j\ge0}2^{1-(b+3+2j)}=\tfrac13\,2^{-b},
\]
contradicting (1). The smallest terminal must therefore be
\(x=2^{b+1}-1\). This requires \(b+1\) to be prime, immediately
excluding \(b=8\).

## The smallest terminal cannot provide the required deficit

Suppose \(b\ge16\). Write \(b=2^k\). Primality of \(b+1=2^k+1\)
requires that \(k\) also be a power of two, since an odd factor
of \(k\) larger than one gives a factorisation. Thus \(4\mid k\),
so \(b\equiv6\pmod{10}\). A unary parent of cost one at the
smallest terminal would be \(2x-1=2^{b+2}-3\). This is divisible
by 11, since \(b+2\equiv8\pmod{10}\) and \(2^8\equiv3\pmod{11}\),
and exceeds 11. A unary parent of cost two would be \(4x-1\),
which is divisible by 3 since \(x\equiv1\pmod3\), and exceeds 3.
Every other unary parent is at least \(8x-1\).

A branching parent has another simple child. That child is at
least the smallest terminal \(x\), by descending in its subtree
to some terminal. Hence the branching parent is at least
\(2x^2-1\ge8x-1\). In either case every proper ancestor of \(x\)
is at least \(8x-1\), if there are any.

If the first further vertex assigned to the chain of \(x\) is
\(Y\), its remaining abundance is at most \((Y+1)/(Y-1)\).
With \(Y\ge8x-1\), this improves the deficit of that chain to
\[
 1-\frac1{A_x}
 \le 1-\frac{x}{x+1}\frac{Y-1}{Y+1}
 \le\frac{5}{4(x+1)}=\frac58\,2^{-b}.
\]
If the chain has no further vertex, its deficit is even smaller.
All other terminals contribute at most \(\tfrac13\,2^{-b}\) in
(2). The whole forest then has deficit at most
\((\tfrac58+\tfrac13)2^{-b}=\tfrac{23}{24}2^{-b}\), strictly
smaller than (1) for \(b\ge16\). This proves the assertion.

The small cases \(b=2,4\), where \(D=5,17\), are already excluded
for actual unitary perfect numbers by the
[small-transfer certificate](erdos1052-compressed-suppliers.md#exact-searches-on-the-binary-forest).
The present argument closes the genuine all-growing three-pure-root
Fermat branch when the direct factor is also the total transfer.
It is stronger in arm count and branching, but requires that no
repeated output be spent anywhere in the simple forest. An exact
product of three primes on paths from arbitrary fixed anchors need
not be the simple forest of a unitary perfect number and is outside
this conclusion.

## Exact total Fermat transfer forces the empty forest

The direct-transfer assumption above follows from the value of the
total transfer alone. Suppose \(D=2^b+1\) is the total binary
transfer for a power of two \(b\ge8\), and write \(D_0\) for the
part supplied directly by \(2^a+1\). Irrespective of branching or
where the transfer is spent, the binary simple forest has abundance
\[
 A=\frac{1+2^{-b}}{1+2^{-a}}<1+2^{-b}.
\]
It cannot contain a simple prime at most \(2^b\). Also \(3\nmid D\),
so any 3 supplied within the binary group would be a simple base
in that forest. If \(a\) were odd, the seed would supply 3,
a contradiction. Thus \(a\) is even. Each simple seed root is
\(1\pmod3\): it cannot be 3, and a root \(2\pmod3\) would supply 3
in its successor. Factoring the seed into \(D_0\) and the simple
seed roots now gives
\[
 D_0\equiv 2^a+1\equiv2\pmod3.
\]
In particular \(D_0>1\). Any prime factor of \(D_0\) divides both
\(D=2^b+1\) and the seed, and has order \(2b\) for base two.
It follows that \(a\equiv b\pmod{2b}\), so the entire \(D\) divides
the seed.

If \(D\) is prime, the nontrivial divisor \(D_0\) of \(D\) already
equals \(D\). If \(D\) is composite, each of its prime factors
is strictly below \(2^b\). Every such prime occurs in the seed and
cannot be simple there, by the abundance bound above. Thus all
multiplicities of these primes in \(D\) are booked directly from
the seed, so \(D\mid D_0\). Again \(D_0=D\).

The preceding theorem now applies and forces \(a=b\) with an
empty binary simple forest. This is a restriction on the total
Fermat transfer, including composite Fermat values, with no
assumption on the shape of the binary forest. The residual groups
at \(a=b\) remain to be checked separately.
