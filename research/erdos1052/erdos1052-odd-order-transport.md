# Odd factors of the source exponent restrict short transfers

Let \(p^e\) be a source in the successor graph of a unitary perfect number,
including the binary source. For each odd prime \(z\mid p^e+1\), put
\(d_z=\operatorname{ord}_z(p)/2\). Write \(e=2^t m\) with \(m\) odd. The
[cyclotomic order bound](erdos1052-two-adic-cut.md#where-the-valuation-from-a-large-exponent-can-go)
assigns baseline weight at most \(\varphi(2d)\log(p+1)\) to the layer
\(d_z=d=2^t c\), \(c\mid m\). The total lifting correction is at most
\(\log e\). The normalized layer weights are \(\varphi(c)/m\).

For any set \(Q\) of odd prime divisors of \(e\), the weights of layers
omitting at least one member of \(Q\), and of layers omitting every member,
respectively, are
\[
 1-\prod_{q\in Q}(1-q^{-v_q(e)}),
 \qquad \prod_{q\in Q}q^{-v_q(e)}.
\]
Indeed \(\varphi\) is multiplicative and
\(\sum_{j=0}^{v_q(m)}\varphi(q^j)=q^{v_q(m)}\). Omission at \(q\) selects
the summand at \(j=0\), and the selections at different primes are independent
under these weights. The same calculation shows that the weight of layers
with \(v_q(d)\le j\) is \(q^{j-v_q(e)}\) for \(0\le j\le v_q(e)\).

## Short unary paths

Suppose a simple root \(z\) of \(p^e+1\) reaches a simple terminal \(x\)
along a pure unary path. Each row above \(x\) has only the next simple
prime as its odd successor. Write \(S\) for the total dyadic cost above
\(x\), excluding the terminal. The [affine path identity](erdos1052-primitive-relays.md#an-order-constraint-for-other-receiving-primes)
gives \(z=2^S x-V\) with \(0\le V\le 2^S-1\). For each repeated receiver
\(q\mid x+1\) with \(q\mid e\),
\[
 q^{\min(v_q(d_z),v_q(x+1))}\mid 2^S+V+1\le 2^{S+1}.
\]
If \(S\le K\) and \(q>2^{K+1}\), the root's layer must omit \(q\).
The same omission holds for a direct transfer to \(q\), since \(d_q\mid q-1\).

Take \(Q\subseteq\{q:q\mid e,\ q>2^{K+1}\}\). The total log weight
transferred directly or through these short unary paths to members of \(Q\)
is at most
\[
 e\log(p+1)\left(1-\prod_{q\in Q}(1-q^{-v_q(e)})\right)+\log e.
\tag{1}
\]
When counting only paths that each supply every member of \(Q\), the
parenthesized factor can be replaced by \(\prod_{q\in Q}q^{-v_q(e)}\).
To see this, charge the selected weight to its simple root, or directly to the
receiving prime in the direct case. Each root has at most one qualifying
terminal because a row with repeated output cannot be above a terminal in a
pure unary path. The selected odd product at that terminal is at most
\((x+1)/2\le x\le z\). The total is thus bounded by the cyclotomic weights
of the eligible immediate factors, with a single lifting correction.

For example, when \(p\mid e\), all pure self returns with \(S+1<\log_2 p\)
together transfer at most \(e\log(p+1)/p^{v_p(e)}+\log e\). This holds
with arbitrarily many roots and allows other repeated outputs at each terminal.

## Branching with small competing output

Take a complete simple subtree with immediate root \(z\). Fix an odd
prime \(q\mid e\). Stop exploring a branch at its first row that supplies
\(q\), called a marked row. At each unmarked row \(v\), write \(c_v\ge1\)
for its dyadic cost and \(D_v\) for its repeated odd output product. Assign
an integer \(F_v=-1\) to each marked row, and evaluate upward at each
unmarked row using
\[
 F_v=2^{c_v}D_v\prod_{w\text{ child of }v}F_w-1.
\]
The actual prime at \(v\) is congruent to \(F_v\) modulo \(q\). In
particular, \(q\mid d_z\) implies \(q\mid F_z-1\). The evaluation also
works modulo \(q^j\) if \(q^j\mid d_z\) and every marked row supplies
at least \(q^j\).

Write \(C=\sum c_v\) and \(D=\prod D_v\), over the unmarked rows in this
pruned tree. All \(F_v\) are odd and nonzero. The bound
\(2^{c_v}+1\le3^{c_v}\) applied recursively gives
\[
 |F_z-1|\le 3^C D+1.
\]
There is an exact description of the exceptional equality \(F_z=1\).
Every unmarked row must have cost one, repeated output product one, and an
even number of marked children. Indeed \(F_v=1\) forces the product before
subtracting one to be two, so \(c_v=1\), \(D_v=1\), and each child value
is \(\pm1\). An unmarked child cannot have value \(-1\), since its
product is nonzero. The conditions follow by descent, and conversely imply
\(F_z=1\) by ascent. A marked root has value \(-1\) and never falls into
this exception.

Consequently, a branching subtree with \(q>3^C D+1\) must lie in an
order layer omitting \(q\), unless the marked rows occur in even groups
of siblings with only unit-cost rows and no other repeated outputs above
them. Below a marked row there is no restriction. The bound (1) also applies
to all transfers through subtrees satisfying this omission criterion for
the particular receiver being counted. Each subtree is charged only once
and sends out total repeated log weight at most \(\log z\): at each simple
row the odd successor product is smaller than the row, so induction bounds
the product of all repeated outputs by the root.

## The first correction when the branching terms cancel

In the exceptional case \(F_z=1\), let \(h_i\) be the valuation at \(q\) of
the successor of marked row \(i\). Write that row as \(q^{h_i}A_i-1\), with
\(A_i>0\) prime to \(q\), and put \(h=\min_i h_i\). If there are marked
rows, and their depths below \(z\) are \(s_i\), then
\[
 z\equiv 1-q^h\sum_{i:h_i=h}2^{s_i}A_i\pmod{q^{h+1}}.
\tag{2}
\]
To prove this, vary the marked values from \(-1\) to \(-1+q^{h_i}A_i\).
The constant term at the root is one. At the parent of row \(i\), the
other marked children have product \(-1\), since the marked children
occur in an even number. The linear coefficient there is \(-2\). At
each higher ancestor it gains a factor of two, since the path child
has constant term one and the other children have product one. Terms
of degree at least two are multiples of \(q^{2h}\), and terms with
\(h_i>h\) vanish modulo \(q^{h+1}\). This gives (2).

Whenever the cofactor sum in (2) is prime to \(q\), one has
\(v_q(z-1)=h\) and \(v_q(d_z)\le h\). This holds if the sum is less than
\(q\), or if exactly one marked row attains the minimum valuation, since
its cofactor is prime to \(q\). In particular, if every marked successor
is \(2q^{h_i}\), all the \(h_i\) are distinct: equal valuations would give
the same simple prime in two positions. Thus in this pure unit-cost case
the restriction applies at every depth and for every number of marked rows.
When \(v_q(e)>h\), the eligible layers carry a fraction \(q^{h-v_q(e)}\)
of the baseline weight. For a collection of subtrees satisfying the
cofactor condition with \(h\) bounded by a common \(H<v_q(e)\), their
full transfer to \(q\) is at most
\(e\log(p+1)q^{H-v_q(e)}+\log e\).

## Transfers to other receivers by reducing their output products

Let \(\ell\mid e\) be odd and consider a simple root subtree in which every
repeated output prime is different from \(\ell\). For each row \(v\), let
\(D_v\) be its actual repeated output product and choose a nonzero odd
integer \(R_v\equiv D_v\pmod{\ell^j}\). Evaluate the root using
\[
 T_v=2^{c_v}R_v\prod_{w\text{ child of }v}T_w-1.
\]
This gives \(z\equiv T_z\pmod{\ell^j}\). All \(T_v\) are odd and cannot
equal \(-1\), since the preceding product is nonzero. So \(T_z=1\) if
and only if \(c_v=1\) and \(R_v=1\) at every row. The necessity follows
by descending from the root, since \(2^{c_v}R_v\prod T_w=2\) forces all
factors other than the two to have absolute value one. Any child with
absolute value one must equal one, so \(R_v\) must also be positive.

If the exact exception fails, then
\[
 \ell^j>1+3^{\sum_v c_v}\prod_v|R_v|
 \quad\Longrightarrow\quad v_\ell(d_z)<j.
\]
This follows from the same magnitude bound as above, and applies even
when \(\ell\) receives no transfer from the subtree. For instance, if all
receiving primes are \(1\bmod\ell^j\), take \(R_v=1\). If they are all
\(\pm1\bmod\ell^j\), take the corresponding sign for each \(R_v\). Either
a nonunit row or a negative sign forces the order loss when the bound is
small enough. The layers eligible for such subtrees carry fraction
\(\ell^{j-1-v_\ell(e)}\) of baseline weight for \(j\le v_\ell(e)\).

There is a separate first correction when every row has cost one and each
\(D_v\equiv1\pmod\ell\). If some actual \(D_v\ne1\), put
\(u=\min_{v:D_v\ne1}v_\ell(D_v-1)\). Then
\[
 z\equiv 1+\sum_v 2^{s_v+1}(D_v-1)\pmod{\ell^{u+1}},
\tag{3}
\]
where \(s_v\) denotes the depth of row \(v\). The constant term with
all \(D_v=1\) is one at each row. At each ancestor the linear term
acquires a factor of two, and terms of degree at least two are multiples
of \(\ell^{2u}\). Thus if there is just one row attaining \(u\), then
\(v_\ell(z-1)=u\), without any cost or depth cap.

In particular, suppose the only receiver is a prime \(q\equiv1\pmod\ell\),
and the nontrivial output products are \(q^{h_v}\). Put
\(k=\min_{h_v>0}v_\ell(h_v)\). Lifting gives
\(u=v_\ell(q-1)+k\) and reduces the question of whether the correction
in (3) vanishes to
\[
 \sum_{v:v_\ell(h_v)=k}2^{s_v}\frac{h_v}{\ell^k}\equiv0\pmod\ell.
\]
Indeed \((q^{h_v}-1)/\ell^u\) is congruent to
\(((q-1)/\ell^{v_\ell(q-1)})(h_v/\ell^k)\) at each minimal row.
Finally, actual transfers through distinct subtrees in any common eligible
set of layers can again be charged once to each root. This can suppress
short transfers using a prime divisor of the source exponent wholly
separate from the set of receivers.
