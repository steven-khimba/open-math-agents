# Bounding transient trees of a selected source component

Let \(K\) be a nontrivial strongly connected component of the residual odd-row graph of a unitary perfect number. Assume it is a source in that residual graph, so all input from outside \(K\) comes from the binary group. Assume every base in \(K\) is \(1\bmod 2Q\), with \(Q\) even. In particular every row in \(K\) has dyadic cost one. The proof below applies equally with any specified external input in place of the binary input.

Write the full row at \(v\) as \(x_v=p_v^{e_v}\), and choose one internal receiving base \(f(v)\) with one positive retained valuation on its edge. Then
\[
x_v+1=2D_v p_{f(v)}^{u_v},\qquad D_v\ge1.
\]
No maximal-weight or minimum-phase property of the choice is required. Put \(D_{\mathrm{all}}=\prod_{v\in K}D_v\), \(B=\log_2D_{\mathrm{all}}\), and \(r=|\{v:D_v>1\}|\). Each omitted factor contributes to \(D_{\mathrm{all}}\) regardless of its receiver. Let \(J_0\) be the total input to \(K\) from the binary group. In the applications \(J_0\) divides the full binary transfer, which is at most \(2^a+1\) at binary exponent \(a\).

Call a vertex funded outside the selected edges if it receives at least one unit from \(J_0\) or an omitted payment. This includes every vertex of retained indegree zero. Let \(s\) be the number of funded vertices and let \(H_0\ge2\) bound the base-two logarithms of their bases. We may take
\[
s\le\omega(J_0)+B/\log_2(2Q+1),\qquad
H_0=\max\{2,B,\max_{p\mid J_0}\log_2p\},
\tag{1}
\]
and \(r\le B/\log_2(Q+1)\). The last assertion uses \(D_v\equiv1\bmod Q\). Payments from \(K\) to low rows, if any, do not invalidate this calculation.

**Bound.** Put \(N=20(1+|K|+\log_2J_0+B)\). With an absolute effective constant,
\[
\log(|K|+2)\ll
(r+1)(s+1)\left[
\log(2+B)+\log(2+H_0)+\log\log(N+2)+\log(s+2)
\right].
\tag{2}
\]
In particular, at binary exponent \(a\), if \(Q\asymp a\), the binary input has bounded support and bases of bit height polynomial in \(\log a\), and
\[
B=o\!\left(\frac{(\log a)^{3/2}}{\sqrt{\log\log a}}\right),
\]
then \(|K|=a^{o(1)}\). This treats selected transient trees as well as selected cycles.

## Incoming receipts and exponent bounds

In the retained graph, every vertex has one outgoing edge. Its components are cycles with reverse trees attached. Write \(S(v)\) for the actual product of binary and omitted inputs at \(v\). The product of all \(S(v)\) is at most \(J_0D_{\mathrm{all}}\), since omitted inputs whose receivers stay in \(K\) form a subproduct of \(D_{\mathrm{all}}\).

Let \(T_v\) be the whole reverse subtree of a transient vertex \(v\), including \(v\). Every retained edge entering \(T_v\) has its source in \(T_v\), and the sole retained edge leaving it comes from \(v\). Cancelling selected internal payments gives
\[
p_{f(v)}^{u_v}
=\frac{\bigl(\prod_{w\in T_v}S(w)\bigr)A(T_v)}
       {2^{|T_v|}\prod_{w\in T_v}D_w}
<\prod_{w\in T_v}S(w).
\tag{3}
\]
The strict inequality follows row by row from \((1+1/x_w)/2<1\). Thus every transient full height \(\log_2x_v\) is at most \(1+\log_2J_0+2B\).

For a retained cycle \(C\), put \(n=|C|\), let \(D_C=\prod_{v\in C}D_v\), and let \(J_C\) be the product of all its input not supplied by its retained cyclic predecessors. This includes sources at cycle vertices and retained outputs of attached transient trees. Those trees are disjoint, so (3) gives \(J_C\le J_0D_{\mathrm{all}}\). The cycle balance gives
\[
2^nD_C=J_CA(C),\qquad 1<A(C)<2.
\tag{4}
\]
In particular every cycle has at least one entrance, a vertex receiving input outside its retained cyclic predecessor. The positive integer gap \(2^nD_C-J_C\ge1\) yields
\[
\min_{v\in C}x_v<n\,2^nD_C.
\]
The relation \(x_{f(v)}>x_v/(2D_v)\) bounds the ratio of any two cycle row values by \(2^nD_C\). Thus the cycle full heights are also at most \(O(|K|+\log_2J_0+B+1)\). Every full exponent, retained exponent, and length of a spine below is bounded by \(N\).

## Spines and the merge lemma

Mark every source-supported transient vertex and every transient vertex with at least two retained predecessors. The remaining transient vertices have exactly one retained predecessor and no source, so their full demand equals the payment from that predecessor. In a retained reverse tree, the number of vertices with at least two predecessors is at most the number of leaves minus one, by summing indegrees. Each transient leaf is a source. Thus there are at most \(2s\) transient marked vertices, and at most \(2s\) directed paths from one such mark to the next mark or to the cycle, with no intervening marks. Call these paths spines.

A spine from controlled head base \(p\), paying \(q^u\) at its endpoint, satisfies
\[
p^e=2^L D_*q^u-W,\qquad 0<W<2^L D_*,
\tag{5}
\]
where \(L\ge1\) is its length and \(D_*\) the product of omitted factors along it. This follows by composing \(x\mapsto 2D_vx-1\). The endpoint input is the selected \(q^u\), whether or not it satisfies the endpoint's full exponent. The absence of extra receipts at intermediate vertices is what makes the same affine relation valid across the whole spine.

Suppose two spines from distinct controlled heads \(p,r\) deliver \(q^u,q^v\) to the same endpoint. Write \(L,K\) and \(D_1,D_2\) for the two lengths and omitted products. Eliminate \(q\) from (5): the form
\[
\mathcal L=
v(e\log p-L\log2-\log D_1)
-u(f\log r-K\log2-\log D_2)
\tag{6}
\]
has absolute value \(O(Nq^{-\min(u,v)})\). Indeed the two ratios before eliminating \(q\) are
\[
\frac{p^e}{2^L D_1 q^u}=1-\epsilon_1,\qquad
\frac{r^f}{2^K D_2 q^v}=1-\epsilon_2,
\quad 0<\epsilon_1<q^{-u},\quad 0<\epsilon_2<q^{-v},
\]
so the logarithm errors are at most twice these bounds.

The form (6) cannot vanish. If its two powered rational factors were equal, comparing their valuations at the distinct odd head prime \(p\) would give
\[
v(e-v_p(D_1))=-u\,v_p(D_2)\le0.
\]
Then \(p^e\le D_1\), contrary to (5): \(q^u<(p^e/(2^L D_1))+1\le 3/2\). Matveev's rational linear-form estimate, in the five bases \(p,r,2,D_1,D_2\), now gives
\[
1+\log_2 q\ \ll\
(1+\log_2p)(1+\log_2r)(1+B)^2\log(N+2).
\tag{7}
\]
Here coefficients are at most \(2N^2\), since they are products of at most two lengths or exponents. Factors equal to 1 can be omitted. This applies to nondominant or dominant retained choices alike.

## Bounding all marked bases

Process the transient reverse trees from their leaves toward the cycle. Bases of source marks already satisfy (1). At any nonsource merge, two distinct incoming spines have controlled marked heads, so (7) bounds its base even if its full row absorbs very large valuation units.

For a quantitative bound, put
\[
F=C_0(1+H_0)(1+B)^2\log(N+2)
\]
with a large enough absolute constant. If a marked transient row has \(w\) source vertices in its reverse subtree, its base bit height plus one is at most \(F^{2w-1}\). At a source mark the claim is immediate. At a nonsource merge, the chosen two predecessor head subtrees have disjoint source sets of sizes \(w_1,w_2\), because \(f\) has only one outgoing edge at every vertex. Apply (7), with the extra factor at most \(F\), to get exponent
\((2w_1-1)+(2w_2-1)+1\le2w-1\).
Every transient subtree considered in this induction has at least one source.

At a cycle, an entrance supported directly by binary or omitted input is already controlled; an entrance with two or more incoming transient spines is controlled by (7). Suppose a cycle has no controlled entrance yet. Each entrance \(q_i\) then has exactly one incoming transient spine from an already controlled marked base \(b_i\) and no direct source. Denote the entire external exponent there by \(d_i\), and its cyclically retained exponent by \(u_i\). Its transient input satisfies
\[
\frac{b_i^{f_i}}{2^{L_i}D_i}=q_i^{d_i}(1-\epsilon_i),
\qquad 0<\epsilon_i<q_i^{-d_i}.
\]
As in the cycle product calculation,
\[
0<\log(2^nD_C/J_C)\le\sum_i-\log(1-q_i^{-u_i}).
\]
Consequently the homogeneous combined form
\[
\mathcal L_{\mathrm{init}}
=(n+\sum_iL_i)\log2+\log(D_C\prod_iD_i)
-\sum_i f_i\log b_i
\]
is strictly positive: it is the preceding cycle form plus \(\sum_i-\log(1-\epsilon_i)\). Its size is \(O(\sum_i(q_i^{-u_i}+q_i^{-d_i}))\). The spines indexed here and the cycle have disjoint edges, so the total length coefficient is at most \(|K|\) and the omitted factors in this form divide \(D_{\mathrm{all}}\). Matveev therefore makes at least one \(q_i\) a controlled anchor. Starting at that anchor, visit the other entrances in cyclic order. Each unknown entrance has a saturated spine from the previous controlled cycle entrance and its existing transient spine from another controlled base off the cycle. The two heads are distinct, so (7) controls the new entrance. If an entrance is controlled already, it can replace the current anchor without applying (7).

There are at most \(s\) cycle entrances over all cycles: every entrance either is a source vertex or has a distinct attached transient tree with a source witness, and those witnesses can be chosen disjointly. Also, the controlled heads \(b_i\) of transient spines entering any given cycle have disjoint reverse source subtrees. Thus the product of their bit-height bounds costs at most \(F^{2s}\) when used in the initial form or in propagation around a cycle, rather than a power proportional to \(s^2\). The dimension of Matveev's initial form is at most \(s+2\). Consequently all transient marks and all cycle entrances have bit height at most \(H_*\), where
\[
\log(2+H_*)\ll s\bigl[\log F+\log(s+2)\bigr].
\tag{8}
\]

## Bounding length, including the final pure segment

Now every relevant spine, including the cyclic spines between consecutive entrances, has controlled endpoint bases \(p,q\). From (5),
\[
0<\log\!\left(\frac{2^L D_*q^u}{p^e}\right)\ll q^{-u}.
\]
Matveev in \(p,q,2,D_*\) therefore bounds \(u\log_2q\) by \(C(1+B)(1+H_*)^2\log(N+2)\). This holds also if \(p=q\), as on a cycle with only one entrance: combine the repeated logarithm, and the affine subtraction still makes the form nonzero.

Start backwards with \(W=q^u-1\), whose bit height is bounded. If the remaining spine head has \(n\) edges and its final \(h\) edges have omitted factor 1, composition of \(x-1\mapsto 2D_j(x-1)+2(D_j-1)\) gives
\[
p^e-1=2^nD_*W+E,\qquad
\frac{E}{2^nD_*}=
\sum_{j<n}2^{j+1-n}\frac{D_j-1}{D_jD_{j+1}\cdots D_{n-1}}
<2^{1-h}.
\]
The sum only has terms with \(j+1\le n-h\). If the remaining head is fully pure, \(E=0\) and \(h=n\). In both cases the nonzero multiplicative difference satisfies
\[
0<\frac{p^e}{2^nD_*W}-1<\frac{3}{2^hW}.
\]
A further four-log Matveev bound gives
\[
h+\log_2W \ll (1+B)(1+H_*)(1+\log_2W)\log(N+2).
\tag{9}
\]
After a branch, the new value less one is \(2D_b2^hW+2(D_b-1)\), increasing its bit height by at most \(h+B+2\). In a final pure remainder use (9) with \(h=n\), where the \(+1\) in the exact error makes the form strictly nonzero. Thus each spine has a length bound whose logarithm is
\[
O\!\left((r_{\rm spine}+1)
[\log(2+B)+\log(2+H_*)+\log\log(N+2)]\right).
\]
There are at most \(2s\) transient spines and at most \(s\) cyclic spines. Their edge lengths sum to \(|K|\), since every vertex supplies exactly one retained edge. Sum the length bounds and substitute (8) to obtain (2).

The proof uses the standard coarse effective rational linear-form bound from [Matveev](https://www.mathnet.ru/eng/im314). It does not impose a cycle-cover hypothesis or require a priori height bounds on transient landing bases. The restriction left for the unrestricted problem is quantitative: many binary-supported bases, or secondary transfers large enough to create many extra sources and branches, can evade the resulting bound.

## Consequence for the binary transfer

Let \(D_{\mathrm{out}}\) be the total odd payment from the source component \(K\) to rows outside it. Exact cancellation over all rows gives
\[
 J_0 A(K)=2^{|K|}D_{\mathrm{out}}.
\]
Every such output is omitted in the selected internal graph, so \(D_{\mathrm{out}}\mid D_{\mathrm{all}}\). Consequently \(\log_2 J_0\le |K|+B\). Under the sparse-input and small-omission hypotheses of (2), a high source component can absorb only \(a^{o(1)}\) bits of the binary transfer. This applies to each such component, and the number with nontrivial binary input is bounded by the size of the binary transfer support. It does not bound binary payments into components outside these hypotheses.

## Partial selection in a high block

The same bound applies to any block of high rows, with \(J_0\) the actual input from outside the block, whether from binary or odd rows. At a row with no retained internal edge, set \(D_v=(x_v+1)/2\), so all its output is omitted. The retained graph can now end at sinks as well as cycles. A sink has \(x_v=2D_v-1\), so its base is already controlled by \(B+1\). Each acyclic component has an indegree-zero vertex with input from \(J_0\) or an omitted payment, so there are at most \(s\) such sinks. Mark them as endpoints. The reverse-tree argument and the merge and spine estimates are unchanged, with the sink height replacing the cycle entrance estimate at a terminal spine. There are still \(O(s)\) spines and each spine consumes no more than the total number of rows with omitted payment in the block. The bound also applies if some sinks are deliberately created by omitting every outgoing payment at those rows.

## Separating genuine input from omitted payments

Let \(s_0=\omega(J_0)\), and let \(C\) be the forward closure under the selected edges of the vertices receiving genuine outside input. Here genuine input means input from outside the block, before distinguishing selected edges from omitted payments within the block. The complement \(S=K\setminus C\) receives no genuine input and no selected edge from \(C\). Hence its total input from \(C\) has at most \(B\) bits. Cancelling its internal payments gives
\[
 |S|+\log_2 D_{S\to C\ \text{or outside the block}}<B+1
\]
when \(S\ne\varnothing\), since its abundance is less than two. In particular every payment from \(S\) into \(C\), including selected ones, lands at a base of bit height at most \(B+1\).

Now process \(C\), treating receipts from \(S\) as extra known-base marks. Every vertex of \(C\) is on one of at most \(s_0\) genuine forward paths. An unknown transient merge can occur only where two such paths meet, and after they meet they share the rest of their trajectory. There are at most \(s_0\) such merges. Similarly at most \(s_0\) cycle entrances can have unknown bases, since an unknown entrance must get its extra selected receipt from one of the genuine transient paths. If a cycle has no known entrance, its initial logarithmic form therefore uses at most \(s_0+2\) logarithms. Known marks may be numerous, but their bit heights are bounded by \(\max(2,B+1,H_0)\) and encountering them only resets the height estimate. In particular the proof of (8) holds with \(s_0\) in place of \(s\) and this adjusted initial height.

There are at most \(O(s_0+B/\log_2 Q+1)\) spines in \(C\). Indeed, each extra mark either receives an omitted high payment, receives a high payment from \(S\), or is among the genuine merges and cycle entrances counted above. The total log mass of those payments from \(S\) is less than \(B+1\). Peeling a spine still uses at most \(r+1\) steps. Adding the size of \(S\) gives the refined estimate
\[
 \log(|K|+2)\ll (r+1)(s_0+1)
 \big[\log(2+B)+\log(2+H_0)+\log\log(N+2)+\log(s_0+2)\big].
\]
The bound is useful when omitted payments support many marked rows but the genuine input uses few bases. In particular, if \(Q\asymp a\), the genuine input has bounded support and its bases have polylogarithmic bit heights, then \(B=o((\log a)^2/\log\log a)\) forces the entire high block to have \(a^{o(1)}\) rows.
