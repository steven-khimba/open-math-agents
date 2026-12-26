# Secondary returns after deleting the largest binary payments

This written deduction uses the rational abc inequality in
[OpenAI, log_radical_bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L19-L26).
The statement was checked against that revision. The external proof
has not been rebuilt here. The graph argument and the accounting do
not use abc. All logarithms are binary.

Take any unitary perfect n, a=ν₂(n), X_q=q^ν_q(n). Each odd
vertex q receives exactly X_q in prime payments by multiplication,
and sends the factors of X_q+1. Write h_q=ν₂(X_q+1). For a set
of arrows its weight is the log of the product of its payments.

## A bound for an arbitrary set of suppliers

Partition the odd vertices into U and R. Put Y≥2. Call a base
small if it is at most Y. Choose any set K of k vertices in R,
for example those with the k largest h_q, and let

    H = Σ_{q in R outside K} h_q,       J_R = weight from R to U.

At each vertex of R, disregard all inputs from U or 2 **if the
target is small**. Of the remaining inputs keep at most one, for
example a largest one. Let M count the rest in weight, with the
disregarded inputs excluded. Let M_big be its part at targets >Y.
Write I_q for the input weight from U or 2 to each small q in R.

**Theorem.** For each fixed 0<η<1/2 there is a set T of at most
k small vertices in R such that

    (1−η) Σ_{q small in R outside T} I_q
      ≤ 2(H+J_R+M) + (1+η)M_big + O_η(Y log(2Y)).                (1)

The sum may instead delete the k largest I_q. On the right one
may count just the unkept inputs in M and M_big that target the
ancestor set defined below. There is no restriction on the numbers
of suppliers, the exponents on the small primes or the lengths of
the chains. In particular M never counts the incoming payments on
the left. The result is useful when that incoming weight is large
compared with Y log Y. It permits substantial additional merging.

## Ancestors of the deleted returns

Use only kept arrows within R. Let C contain K and all vertices
able to reach K by these arrows, and W=R minus C. No kept arrow
runs from W to C. Attach a separate formal leaf to
each vertex of K, carrying its binary payment to 2. Thus the
augmented graph has |C|+k vertices, exactly k sinks, and at most
|C|+k−b edges where b counts vertices of indegree zero. By summing
outdegrees there are at most k−b vertices with two or more outgoing
arrows. Cut all outgoing arrows at those branch vertices. The
remaining graph is a union of directed paths including singletons.
An uncut cycle could not reach a formal leaf since every vertex
on it had just its cycle edge out. Every path ends at a branch
vertex or at a formal leaf.

In a path ending at a branch vertex put the last small vertex, if
present, in T. In a path ending at a formal leaf add nothing to T.
Pair each small odd vertex not excepted with the next small vertex
along the path, counting the formal leaf as small with base 2.
In particular the number of exceptions is at most k−b, which
is zero for one deleted return in an acyclic ancestor graph.

These segments have disjoint edges and disjoint interiors. The
sending rows exclude all branch vertices. Each has only one
outgoing edge in the augmented graph, so any sender in K uses its
binary edge as the last edge of its segment. Every strictly
intermediate vertex is large. This is why a deleted return can
be handled directly at the end of a path.

## Cost of a segment between small primes

Take a segment from q to r. Write r^b for the entire final
edge, V for the product of all remaining output factors of the
sending rows, and I for the product over strict intermediates
of the full power divided by its entering payment. Elimination
as in [PathSpacing](PathSpacing.md) gives

    I X_q + E = V r^b,        1≤E≤2IV.

Indeed the last sending row satisfies X+1=o r^b. When a relation
I' X_child + E' = V' r^b is prepended with
i(X_parent+1)=o X_child, the new triple is
(iI', iI'+oE', oV'). Dividing the constant by the product of
the two multipliers gives at most 1/(oV')+E'/(iI'V').
Each multiplier before the last is even. The last can be one
when r=2. The resulting sum of reciprocal suffix products is
still bounded by two.

Let g=gcd(I X_q,E). After division the radical of the triple is
at most q r I V (E/g). Apply the stated abc estimate, absorbing
the bounded heights into an additive constant. This gives

    (1−η)(log X_q+log I−log g)
      ≤ log(qr)+log I+log V+log E−log g+O_η(1).

In particular

    (1−η)log X_q ≤ 2 log V+(1+η)log I+O_η(log(2Y)).              (2)

The common divisor costs nothing after rearrangement. Crucially,
incoming factors at the initial q and the final r are not charged
to I. The last edge need not be the whole receiving power.

## Accounting without an overlap assumption

Write B_{AB} for the weight from A to B for disjoint sets.
Let M_CC count unkept C to C edges, and M_C count all inputs in
M at targets in C. There are at most Y segments. Their input costs
sum to at most M_big at targets in C. Their output costs sum to

    Σ log V ≤ H_C + B_CU + B_CW + M_CC,

where H_C excludes K. This counts every remaining output of a
sending row, since no other kept arrow there stays in C and a sender in K
has already used its binary payment as the segment endpoint. Summing
(2) bounds the contribution from C outside T because I_q≤log X_q.

Let I_W sum the designated incoming weights on W. Cancelling the
internal arrows of W gives

    I_W+B_CW ≤ H_W + B_WU + B_WC.

This uses only that the abundance of W is at least one.
Multiply this inequality by two to absorb the side outputs into W.
Now M_CC+B_WC≤M_C since no kept arrow from W enters C, and
H_C+H_W=H. This proves (1), including the refinement.

## Applying it to the original binary paths

Use [SharedFlow](SharedFlow.md) with t=log log a, G its divisor
factor, A=G√(at), P=a+1−Σh_last+J, and Y as defined there.
Take U to be **all** selected odd interiors. Every payment from
R into U is an extra input. The counted terminal payments into U
itself are also extra inputs because their suppliers are last
on their paths. These two types together cost at most J.

Fix c>1 and allow k≤t^(c²/(c²−1)). Use the T of (1) for the
target deletion in SharedFlow. Its F is bounded by the sum of
the left-hand inputs before multiplication by 1−η, plus the
terminal payments into U itself. Thus

    P + (c²−1)(H+J+M+M_big/2) ≥ (c−o(1)) A.                     (3)

Indeed Y log(2Y)=a^o(1), so divide by 1−η and let η decrease
after taking the lower limit. The inequality is automatic if
any of the nonnegative quantities on the left divided by A tends
to infinity. The refinement counting M only in C is valid here too.

For example, if P≤C₀ A for a fixed C₀≥1, take c=2C₀. Even
after deleting the largest floor(t^(4C₀²/(4C₀²−1))) binary
returns outside U, we have

    H+J+M+M_big/2 ≥ (C₀/(4C₀²−1)−o(1)) A.

Thus if J and M are o(A), a fixed fraction of this scale must
remain outside all the deleted binary returns. Conversely, if H
and J are o(A), there is another order-A merging cost even after
the original payments to small primes have been set aside.
This does not yet rule out either large tail or large merging cost.

[Lean](SecondaryTail.lean) checks local rearrangements, the branch
count and the combined cut inequality ([axioms](SecondaryTail.log)).
[Finite controls](check_secondary_tail.py) exhaust 65,536 choices
of kept parents, marks and small bases on four vertices. They also
check 88 exact segment identities in the five known examples,
including 54 ending at 2 ([counts](secondary_tail.log)). These
checks do not test the external abc estimate.
