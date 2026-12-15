# Every non-boundary repeated row has binary ancestry

The exact threshold-nine complement classification has a global consequence
that is stronger than its three local abundance values.  Every repeated odd
physical row other than the possible boundary row `3^2` belongs to the
stopped closure.  Hence it is connected by an actual successor path to a
high repeated row receiving the complete binary transfer.

Combining this with the established squarefree replacement theorem gives a
clean reduction:

> Every unitary perfect number outside `6, 60, 90, 87360` has a repeated
> physical row larger than `9` which receives a factor from the even row and
> its complete simple descendant forest.

This does not bound that transfer or its downstream closure, so it is not a
proof of finiteness.

## The ancestry theorem

Let $N$ be unitary perfect, and use the actual binary simple forest and the
threshold-nine stopped closure $U_9$.  Let $q^{e_q}$ be any repeated odd
physical row other than the exact boundary row $3^2$.  Then

\[
 q\in U_9.                                             \tag{1}
\]

Indeed, binary-reachable odd rows are simple, so $q$ belongs to the
residual set.  If $q\notin U_9$, it belongs to the remaining complement
$R$.  The kernel-checked threshold-nine trichotomy says that $R$ is one
of

\[
 \varnothing,
 \qquad \{3,5\}\text{ with }e_5=1,
 \qquad \{3\}\text{ with repeated }5\in U_9.          \tag{2}
\]

None can contain the proposed row: both nonempty cases have exponent exactly
two at base $3$, and in the middle case the only other base is the simple row
at $5$.  This proves (1), including a repeated base $3$ whose exponent is not
two.

Membership in $U_9$ is the inductive predicate `StoppedReachable`.  Its
base case is a member of `highTransferSeeds`, and every step follows a
genuine divisibility edge

\[
 q_{i+1}\mid q_i^{e_{q_i}}+1
\]

without entering a low repeated physical row.  Induction on the reachability
proof therefore gives a seed $s$ such that

\[
 s^{e_s}>9,
 \qquad s^{e_s}\text{ is repeated},
 \qquad s\mid D_{\rm bin},                            \tag{3}
\]

where $D_{\rm bin}$ is the complete odd transfer from the binary origin
and every simple row reachable from it.  Thus (1) is actual ancestry, not
merely membership in an abstract closure.

The companion Lean file
[`erdos1052-x9-repeated-ancestry.lean`](erdos1052-x9-repeated-ancestry.lean)
formalises (1) and the non-emptiness of the seed set.  Its upstream
classification dependency is the independently checked theorem
`x9_remaining_complement_classification`.  The pinned
[`check-x9-repeated-ancestry.sh`](check-x9-repeated-ancestry.sh) checks six
reported theorems and rejects `sorryAx` or any non-whitelisted axiom.

## Collapse when there is no high binary receiver

Suppose `highTransferSeeds h 9` is empty.  Then `StoppedReachable` is empty,
because every constructor chain begins at a seed.  Hence $U_9$ is empty.
The trichotomy (2) now leaves only two possibilities.

1. The odd part is squarefree.
2. Its sole repeated component is $3^2$, the row at $5$ is simple, and
   the remaining complement is exactly $\{3^2,5\}$.

The repeated-$5$ singleton is impossible here because it explicitly puts
the row at $5$ in $U_9$.

In the first possibility, Graham's squarefree odd-part classification gives

\[
 N\in\{6,60,87360\}.                                  \tag{4}
\]

In the second, take the odd unitary divisor $X=3^2\cdot5=45$ and its
squarefree replacement $Y=3$.  They have equal unitary abundance:

\[
 A(X)=\frac{10}{9}\frac65=\frac43=A(Y),              \tag{5}
\]

and $Y$ is coprime to $N/X$.  The established dyadic squarefree replacement
theorem gives

\[
 M=Y(N/X)=N/15\in\{6,60,87360\}.
\]

If $M=60$ or $87360$, then $5\mid M$, so $5^2\mid N=15M$, contradicting
the simple-$5$ conclusion of the trichotomy.  Hence

\[
 N=90.                                                \tag{6}
\]

Equations (4)--(6) prove the stated reduction.  The ancestry part is a direct
consequence of the Lean trichotomy. The final four-number corollary also
uses the separately established squarefree classification and replacement
theorem. It has since been formalised in
[`erdos1052-x9-seedfree-four.lean`](erdos1052-x9-seedfree-four.lean), using
the pinned Graham classification and the `45`-to-`3` replacement; its
independent checker is `check-x9-seedfree-four.sh`.

## What remains

For every putative new example, the result forces at least one high repeated
receiver of complete binary transfer and places every repeated row other than
the possible $3^2$ boundary downstream of such a receiver.  It rules out
an autonomous repeated component disconnected from the binary system.

It does not bound the number of binary-funded seeds, the valuations they
receive, or the size and determinant of their overlapping downstream
closures.  Those are precisely the quantities still needed for a uniform
bound on the binary exponent.
