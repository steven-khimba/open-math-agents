# A polynomial bound on valuation returned through a simple forest

Let $n$ be unitary perfect and fix a repeated odd prime
$r$ with exponent $e$. Use the group rooted at $r^e$ in
the [compressed supplier decomposition](erdos1052-compressed-suppliers.md).
Write $H$ for the exponent of $r$ transferred back by
this group and $d=e-H$ for the exponent supplied from
outside it. Let $M$ be the number of simple primes in the
group whose successors contain $r$. If $M=0$, then $H=0$.

If all $M$ of those primes lie on a single ancestor path,
each of them returns at most $d$ units of valuation at $r$.
In particular $e\le(M+1)d$. This still holds if the group
branches elsewhere. With one simple supplier returning
valuation to $r$ inside the group, at least half the
exponent of $r$ must therefore come from outside it.

In the general case, retain just the nodes with a
charged descendant, counting the node itself as a
possible descendant. Let $L\ge1$ be the number of
terminals in this retained forest, and let $n_i$
be the lengths of a partition into $L$ chains.
Put $Q=\min(2^M,\prod_{i=1}^L(n_i+1))$. Then
$$
H\le (Q-1)
\left(d+\left\lceil\log_r\bigl(2(2^L-1)\bigr)\right\rceil-1\right).
\tag{1}
$$
In particular $e\le Qd$ if $r\ge2(2^L-1)$.
These bounds apply even when $r$ is one of several
repeated prime bases.

## Polynomial for the forest

For a simple prime $v$ in the group, write
$$
v+1=A_v r^{h_v}\prod_{z\text{ simple child of }v}z,
$$
where $A_v$ is the product of its power of two and its
transfers to other repeated bases. In particular
$A_v\ge2$ is even. Recursively introduce
$$
P_v(X)=A_v X^{h_v}\prod_{z\text{ simple child of }v}P_z(X)-1 .
$$
Thus $P_v(r)=v$. Let $W$ be the part of $r^e+1$ left
after dividing out its simple prime factors. Then $W$
is even and coprime to $r$. With the product over
the simple roots, put $F(X)=W\prod_v P_v(X)-1$.
The root identity gives $F(r)=r^e$. Every nonconstant
coefficient of $F$ is even and its constant coefficient
is odd. Also the degree of $F$ is exactly $H$ when
$H>0$. At each node, the degree is the sum of the
charges in its subtree. If that degree is zero, the
polynomial is a positive constant since it equals the
node's prime. If the degree is positive, its leading
coefficient is positive and unaffected by subtracting 1.

## Removing branches with no return valuation

An entire subtree with no positive $h_v$ has constant
polynomial equal to its root prime. Replace it by this
constant and absorb the constant into the parent
coefficient $A_v$ or into $W$ if it is a root. The
polynomial $F$ is unchanged and $W$ remains even.
In an uncharged subtree, each replacement value is
strictly less than the product of the coefficients
$A_v$ it replaces, by induction from the node formula.
Consequently the product of the new $W$ and all new
$A_v$ is at most the old product
$2^{c_{r^e}}(D_{r^e}/r^H)=r^d A_{r^e}<2r^d$.
All the new $A_v$ are still even and every terminal in
the retained forest is charged. In particular $L\le M$.
If the charged nodes lie on a single ancestor path,
the retained forest is one chain.

The uncollected expansion of $\prod_vP_v(X)$ has a
distinguished term of degree $H$ from choosing the
first alternative at every node. Its coefficient
is $\prod A_v$. The other terms are indexed by choices
of nodes at which to take the summand $-1$, with no
choices below a chosen node. Such choices are
antichains in the ancestor order. To partition the
forest into $L$ chains, assign each node to any one
of its terminal descendants. Nodes assigned to a given
terminal lie on its unique ancestor path. Each
antichain selects at most one node from each chain,
so the expansion has at most $\prod_i(n_i+1)$ terms.
The external $-1$ in $F$ changes an existing degree-zero
coefficient, since choosing $-1$ at all roots contributes
a constant. Every degree is a sum of a subset of the
$M$ positive charges. Consequently there are at most
$Q$ distinct degrees.

In a tree with $\ell$ terminals and product $A$ of
its coefficients $A_v$, the sum of absolute values
of the uncollected terms is at most $2^\ell A-1$.
For a leaf it is $A+1\le2A-1$. For a nonleaf, apply
induction to its children. Their product of absolute
sums is at most the product of the corresponding
$2^{\ell_i}A_i$ minus one, since each is a positive
integer strictly less than its corresponding bound.
Multiply this by the node coefficient and add one.
Applying the bound to the forest gives at most
$2^L\prod_v A_v-1$ before including $W$ and the
external $-1$. Subtract the distinguished degree-$H$
term to bound the sum of absolute coefficients in
degrees strictly below $H$ by
$$
C=K(2^L-1)-1,\qquad K=W\prod_v A_v<2r^d .
$$
Terms of degree $H$ can cancel in part, which does not
affect this bound on lower degrees.

## Consecutive degrees and the chain case

For consecutive nonzero degrees $j<k$ of $F$, the
sum of the terms of degree at most $j$ evaluated at
$r$ is divisible by $r^k$. Indeed all later terms
have that factor, as does $F(r)=r^e$ since $k\le H\le e$.
The partial sum is odd by the coefficient parity, so
it is nonzero. Its absolute value is at most $Cr^j$.
Thus
$$
r^{k-j}\le C<2(2^L-1)r^d.
$$
There are at most $Q-1$ gaps, and they sum to $H$.
Taking the integer upper bound on each gap proves (1).

For a single chain, below the degree of the
distinguished term the coefficients are all negative:
the only ways to cut are to stop at one node. The
degrees of these cut terms are the successive sums
of $h_v$ viewed from the root towards the terminal.
Repeated degrees merely add negative terms. The
leading degree $H$ remains present as proved above.
Consequently the gaps between distinct degrees are
exactly the positive $h_v$. Since $L=1$ and $r\ge3$,
each gap is at most $d$. Hence $H\le Md$, which proves
the chain and individual-supplier bounds.

## Bounds for a sole repeated prime

For a sole repeated prime, the outside valuation is
exactly the binary transfer exponent $u$. The repeated
group has 2-adic cost $b=1+\lfloor\log_2(r^u)\rfloor$
and contains at most $b-1$ simple primes. Without any
branching restriction one can use the original forest
to bound the sum of absolute coefficients of $F$ by
$3^b$ before pruning. At a node the absolute sum
is at most $2^k$ times the product of the children's
absolute sums plus one, and therefore at most
$(3/2)2^k$ times that product. The same inequality
holds at the factor $W=2^{v_2(r^e+1)}$ followed by
subtracting one. There are at most $b$ such operations
and the powers of two have product $2^b$. Together
with at most $2^{b-1}$ distinct degrees, the gap bound
gives
$$
e-u\le (2^{b-1}-1)b\log_r 3 .
$$

When all charged primes lie on a single ancestor path
the stronger chain bound gives $e\le ub$. At $r=257$
and $u\le255$ this is at most
$255\cdot2042=520710<2^{19}$. Thus in the
[high-exponent phase](https://github.com/lefttosolve2/open-math-agents/pull/49724),
either the binary transfer exponent is at least 256 or
the charged nodes in the repeated-origin group do
not lie on a single ancestor path.

In fact at $u\le255$, if $M\le11$, then $Q\le2^{11}$
and $L\le11$. Since $2(2^{11}-1)<257^2$, (1) bounds
$H$ by $(2^{11}-1)(u+1)$. Adding $u$ gives
$e\le524287$, again strictly less than $2^{19}$.
Thus at such transfer exponents the high phase requires
at least twelve distinct simple successors in the
repeated-origin group that return valuation to 257.
Together with the
[general lower transfer bound](erdos1052-r257-binary-transfer.md),
this covers $186\le u\le255$ without a cap on the total
number of simple primes or on the branching of the whole
forest.

## A fixed set of repeated bases and bounded simple descendants

Fix a finite set of possible repeated odd primes $R_0$
and an integer $N_0$. In any unitary perfect number
with repeated bases in $R_0$, a repeated origin with at
most $N_0$ simple primes in its group has bounded
prime-power value. The bound depends only on $R_0$
and $N_0$. Neither its 2-adic cost nor its external
supply needs a bound in this statement.

To see this, use the unpruned expansion of
$W\prod_v P_v(r)-1-r^e=0$. All terms are signed
$S$-units for $S=\{2\}\cup R_0$: their magnitudes are
products of powers of 2 and of the repeated bases,
since each simple node was expanded via its successor.
There are at most $2^{N_0}+2$ terms, counting the
external $-1$ and $-r^e$. Every term from
$W\prod_v P_v(r)$ is even because $W$ is even.
Choose a minimal vanishing subsum containing $-r^e$.
Parity forces that subsum to include the external
$-1$. By minimality it has no proper vanishing
subsum: if one did not contain $-r^e$, deleting it
would leave a smaller vanishing subsum containing
$-r^e$. Moving the external $-1$ to the right gives
a nondegenerate signed $S$-unit equation with right
side 1 and with $r^e$ among its term magnitudes.
By the
[Evertse–Schlickewei–Schmidt theorem](https://annals.math.princeton.edu/2002/155-3/p04)
there are finitely many possibilities for all those
magnitudes, for each length and sign pattern. Since
both are bounded, this proves the assertion.

In particular if a repeated prime has exponent tending
to infinity along a family with a fixed finite set
of possible repeated bases, the number of simple primes
in its own group must tend to infinity. An upper bound
on that number would already rule out unbounded exponent
at that origin.

The same expansion bounds the binary exponent when the
binary group has at most \(N_0\) simple rows, fixed repeated
support and a nontrivial direct transfer \(A_0\mid 2^a+1\).
Every monomial is divisible by the odd integer \(A_0>1\).
A minimal vanishing subsum containing \(-2^a\) must also
contain \(-1\), since otherwise \(A_0\mid2^a\). The same
signed S-unit argument now has \(2^a\) among its term
magnitudes, so \(a\) is bounded without a dyadic cost cap.

## Cost above the first return on each branch

Use the notation of the whole simple forest of \(p^E\).
Let \(C\) be its dyadic cost, \(M\ge1\) the number of
simple rows returning to \(p\), \(H\) the returned exponent,
\(d=E-H\), and \(D\) the product of other repeated outputs.
Let \(C_0,D_0\) count the cost and other repeated outputs
only at rows strictly before the first returning row on
their branch, including branches with no return. Then
\[
 3^{C_0}\ge 2^{C-1}\frac{(p-1)D}{(p^d-1)D_0}.        \tag{*}
\]
In particular
\[
 (3/2)^{C-M}\ge
     \frac{2^{M-1}(p-1)}{p^d-1}.
\]
At deficit one, \(M\le [C\log(3/2)+\log 2]/\log 3\).
The constraint uses the placement of nonreturning rows as
well as the number of suppliers.

To see this, write \(p^E+1=W F(p)\), where \(F\) is the
product of the simple-root polynomials and \(W\) comprises
the source's dyadic factor and its direct repeated output.
At zero, each returning vertex becomes \(-1\), so only
the stated prefix contributes to the magnitude bound
\(\lvert F(0)\rvert\le3^{C_0}D_0\). The source identity
gives \(WF(0)\equiv1\bmod p\), and \(W\) is even.
An even integer in that residue class has magnitude
at least \(p-1\). Consequently \(p-1\le W3^{C_0}D_0\).
The exact forest abundance relation gives
\(W2^C D<2(p^d+p^{-H})\) and hence
\(W2^C D\le2(p^d-1)\) as \(W2^{C-1}D\) is an even
integer and \(H>0\). Eliminating \(W\) gives (*).
Finally \(C_0\le C-M\) and \(D_0\le D\).
