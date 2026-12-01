# Uncharged seed components: exact parity lemma and scope

Work in the `D=3^5` binary simple forest.  For a simple row `p`, write

\[
 p+1=2^{b_p}3^{v_p}\prod_{q\in C(p)}q,
\]

where `C(p)` is its set of binary-simple children.  Call `p` charged
when `v_p>0`: this means its successor emits a factor of 3, not that the row is repeated. A seed root is a simple prime whose unique incoming copy comes directly from the seed. Let `c_p` be the number of charged children of `p`; simple children have capacity one.

## Lemma

If `p` is an **uncharged seed root** (so `v_p=0` and
`p | 2^a+1`), then

\[
 b_p=1 \quad\Longleftrightarrow\quad c_p\text{ is even},
 \qquad
 b_p=2 \quad\Longleftrightarrow\quad c_p\text{ is odd}.
\]

In particular, an uncharged seed root with no charged child has
`b_p=1`.  Hence the root of a descendant-closed, completely uncharged
seed component has cost one, where descendant-closed means closed under all children in the original forest.  The conclusion does not apply merely
because `p` lies in a connected component of the graph obtained after
deleting charged vertices: such a component can have a charged child
on its deleted boundary.

## Proof

An uncharged prime row is `1 mod 3`, while a charged prime row is
`2 mod 3`.  Reducing the row identity modulo 3 gives

\[
 -1\equiv p+1\equiv(-1)^{b_p+c_p}\pmod3,
\]

so `b_p+c_p` is odd.

Every seed divisor satisfies `2^a=-1 mod p`, and therefore the order
of 2 modulo `p` is even.  If `b_p>=3`, then `p=-1 mod 8`.  Thus 2 is a
quadratic residue modulo `p`; its order divides `(p-1)/2`, which is odd
for `p=7 mod 8`.  This contradiction proves `b_p<=2`.  Combining
`b_p in {1,2}` with `b_p+c_p` odd gives the two alternatives.

## Sharp examples and counterexamples to stronger readings

1. A completely uncharged fork need not force the seed root to be
   `5 mod 8`, nor force `a=2 mod 4`:

   \[
   1777+1=2\cdot7\cdot127,
   \quad 7+1=2^3,
   \quad127+1=2^7.
   \]

   All three primes are simple and uncharged, and `ord_1777(2)=74`,
   so `1777 | 2^37+1`.  The root has cost one but is `1 mod 8`, and
   the compatible exponent is odd.  The `5 mod 8` conclusion is valid
   for a unary arm whose child is `7 mod 8`, not for arbitrary forks.

2. A root of a connected component after charged-vertex deletion need
   not have cost one:

   \[
   19+1=2^2\cdot5,
   \qquad 5+1=2\cdot3.
   \]

   Here 19 is uncharged, its child 5 is charged, and
   `ord_19(2)=18`, so `19 | 2^9+1`.  Deleting charged vertex 5 leaves
   the singleton uncharged component `{19}`, whose seed root has cost
   two.  This is exactly the odd-`c_p` alternative of the lemma.

The lemma is local and rigorous.  It does not by itself bound the
number of uncharged terminal descendants or exclude nine-terminal
forests; several terminal paths may branch below one cost-one root, and
charged boundary children permit the cost-two alternative.

The examples are local role assignments, not full solutions of the transfer-243 conditions. Verify their primality and orders with `python3 erdos1052-uncharged-seed-components.py`.
