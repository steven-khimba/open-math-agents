# Repeated bases at determinant two and three

**Paper result.** For physical determinant Δ equal to 2 or 3 the binary transfer D must have one of the following forms. Here q and r are distinct repeated odd bases in the unique nonunit component and ε is 0 or 1.

| Repeated vertices in that component | D divided by 3^ε | Δ |
|---|---|---|
| One | q^Δ | 2 or 3 |
| Chain with a single entry | q | 2 or 3 |
| Stem ending in a fork | q | 3 |
| Two vertices with distinct entries | qr | 3 |

The extra 3 occurs precisely when the binary group supplies the external copy for a separate closed pair 9,5. In that case neither q nor r is 3. The pair can instead be fed by the nonunit component. The table gives necessary conditions only.

## Compressing simple vertices

Orient each payment from supplier to recipient, counting copies separately. Every simple odd target has a forced parent. Following such parents backwards must arrive at the binary row or a repeated vertex because simple odd suppliers increase strictly on this walk. Assign each payment into a repeated vertex to the origin obtained this way. Delete payments whose origin is the target itself. Write d_q for the remaining indegree of q, its exponent less all these self-returns.

This preserves the [rooted tree count](Trees.md). The forced edges cannot cycle by themselves. A cycle after choosing one incoming copy per repeated target is exactly a cycle after compression, including a loop for a selected self-return. Paths between repeated vertices also survive compression, so the strongly connected components correspond on repeated vertices. The same count applies locally with exterior suppliers replaced by a single root. A simple vertex inside a component containing repeated vertices has its forced parent inside it. A route from an internal repeated vertex back into the component cannot pass outside it. Thus the local determinants agree too.

**Indegree one is rigid.** If d_q=1 then q of exponent e receives e−1 copies from its own simple descendants. Retain the paths from q to all these suppliers. Forced parents make them a tree and each leaf returns at least one copy. Absorb every omitted factor in the even coefficient of its row. These are precisely the hypotheses of equation (1) and the subsequent branching and chain proof in [UniqueComponent](UniqueComponent.md). That argument needs no uniqueness of the ambient tree once the returns are given. It forces the closed pair 9,5. Reachability ensures d_q≥1. Consequently every vertex in a nonunit compressed component has d_q≥2.

For any Δ the number of binary transfer copies Ω(D) is at most Δ+1. Each nonunit component takes at most its determinant in exterior copies by [Anchor](Anchor.md), their sum is at most their product when there is at least one, and the optional pair takes one. For Δ=1 only the pair can take a copy.

## Counting the possibilities

Work in one nonunit compressed component with local determinant δ in {2,3}. Keep all exterior copies as edges from a new root. A singleton has δ exterior copies. Suppose henceforth there are at least two vertices. Every exterior edge starts a tree using only that entry by strong connectivity.

If all entries hit the same vertex, each such tree has a leaf other than the entry vertex. Changing that leaf's parent to any other incoming copy keeps a tree. Thus there are at least two trees per entry and only one entry is possible.

If two entries hit distinct vertices, a tree using both exists by growing from both targets. Together with the one-entry trees this forces δ=3 and exactly two entries. There is only one two-entry tree. Any further vertex would give a nonentry leaf with a second parent choice. Hence there are exactly two vertices and each supplies the other once, since each one-entry tree is unique.

Now take a unique entry. If a tree has two or more leaves, changing just one leaf's parent gives at least one new tree per leaf. Hence δ=3, there are exactly two leaves x,y, each has indegree two, and the two changes exhaust the alternatives. Changing both parents must create a cycle. As x and y were leaves, their alternative parents must therefore be each other. Neither old parent can become a leaf after losing its child, since changing that new leaf's parent would produce a fourth tree differing at a third vertex. A tree with two leaves has exactly one branching vertex, so the leaves are siblings at the end of a common stem. Every unused edge into the stem must come from a strict descendant, since otherwise changing just that edge gives a fourth tree.

Finally suppose every tree is a chain. Every incoming copy to its last vertex must come from the penultimate vertex, since a different parent would produce a fork. Thus there are at least two parallel choices. Any change of parent elsewhere that preserves a tree would combine with both choices and yield at least four trees. So every other unused edge comes from a strict descendant and there are exactly δ final parallel copies.

For prime Δ there is just one nonunit component and the only possible other repeated component is terminal. Thus all exterior copies into the nonunit component come from the binary group, giving the table.

## Finite check

[Enumeration](shapes.py) tests all labelled loopless incoming multisets of degrees two and three through four vertices with one to three entries, retaining strongly connected examples with two or three trees. It counts parallel copies separately even when their parent labels coincide. The [output](shapes.log) includes 15 three-vertex forks and 540 four-vertex forks. The proof above allows arbitrary component size and indegrees.
