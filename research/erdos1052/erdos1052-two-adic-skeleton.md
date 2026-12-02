# A 2-adic skeleton for fixed branching trees

This is a local structural lemma for one simple tree in a binary forest. It is not a unitary-perfect-number construction or a finiteness proof.

Let a finite rooted tree have prime values at its vertices. At every nonterminal vertex `v`, assume

\[
 p_v+1=2^{b_v}m_v\prod_{w\text{ child of }v}p_w,
 \qquad b_v\ge1,
\]

where the positive odd multiplier `m_v` is fixed. At terminal `i`, assume

\[
 p_i=2^{\ell_i}m_i-1
\]

with fixed positive odd `m_i`; each terminal dyadic exponent `ell_i>=1` may vary.

Define the integer 2-adic skeleton recursively by replacing every terminal value with `-1`:

\[
 S_i=-1,\qquad
 S_v=2^{b_v}m_v\prod_{w\text{ child of }v}S_w-1.
\]

Put `L=min_i ell_i`. Since each terminal value is `-1 mod 2^L`, induction up the tree gives

\[
 p_{root}\equiv S_{root}\pmod {2^L}.                 \tag{1}
\]

If the root is supplied by the binary seed, `p_root | 2^a+1`, and `t=v_2(a)`, then the order of 2 modulo the root has 2-adic valuation `t+1`. Hence

\[
 p_{root}\equiv1\pmod {2^{t+1}}.                    \tag{2}
\]

Combining (1) and (2), when `S_root != 1`,

\[
 \boxed{\min(L,t+1)\le v_2(S_{root}-1).}             \tag{3}
\]

Thus a fixed cost-labelled topology cannot support both unbounded seed phase and minimum terminal dyadic exponent `L` tending to infinity unless its skeleton is exactly one.

There is also a quantitative form that allows the topology and costs to vary. Let `B` be the sum of the dyadic costs over the internal vertices, let `n` be the number of internal vertices, and let `M` be the product of their odd multipliers. Since every skeleton value is a nonzero odd integer, induction gives

\[
 |S_{root}|\le 2^{B+n}M\le2^{2B}M.                  \tag{4}
\]

Indeed, at one internal vertex the main term has absolute value at least two, so

\[
 \left|2^{b_v}m_v\prod_wS_w-1\right|
 \le2^{b_v+1}m_v\prod_w|S_w|,
\]

and `n<=B` because every internal cost is positive. In a genuine fixed-transfer forest the product of all repeated odd row outputs divides the transfer `D`, so in particular `M<=D`. If `S_root!=1`, equations (1)--(2) and (4) yield the explicit bound

\[
 \boxed{\min(L,t+1)
 \le\left\lfloor\log_2(2^{B+n}M+1)\right\rfloor
 \le\left\lfloor\log_2(2^{2B}D+1)\right\rfloor.}   \tag{5}
\]

Therefore exceeding the right-hand threshold forces the neutral skeleton classification below even for a varying topology. This is not a uniform fixed-transfer bound by itself, because the internal dyadic cost `B` can grow with the seed exponent.

A convenient structural corollary is obtained by putting

\[
 c_D=\lceil\log_2(D+1)\rceil.
\]

Every nonneutral seed-root tree satisfies

\[
 \min(L,t+1)\le2B+c_D.                               \tag{6}
\]

Thus if all terminal dyadic exponents are at least `t+1`, a nonneutral tree must spend

\[
 B\ge (t+1-c_D)/2
\]

units of internal dyadic cost. Any tree below that cost threshold is forced into the pure unit-cost, even-terminal neutral class. This is a local phase/cost dichotomy, not a bound on the forest's total cost.

The skeleton-one case has an exact recursive classification. A nonterminal skeleton can never equal `-1`. If `S_v=1`, then

\[
 2^{b_v}m_v\prod_wS_w=2.
\]

All factors except the power of two are odd integers. Therefore `b_v=1`, `m_v=1`, and the child skeletons have product one. Each child skeleton must be `+1` or `-1`; a `-1` child is necessarily a terminal, while a `+1` child is another skeleton-one subtree. The number of immediate terminal children is even. Conversely these conditions visibly give `S_v=1`.

Consequently every skeleton-one tree has:

1. cost one and no repeated odd output at every internal row;
2. an even number of immediate terminal children at every internal vertex;
3. an even total number of terminals.

Repeated output is still allowed at terminal rows, because a terminal tends to `-1` 2-adically regardless of its fixed odd multiplier.

For fixed topology, fixed internal costs, and fixed odd multipliers, (3) gives a constant obstruction. For varying data, (5) is the available cost-dependent bound. If some terminal exponents remain bounded, their actual fixed values should be used as anchors instead of replacing them by `-1`; the skeleton-one classification above then need not apply.

## A checked neutral two-terminal fork

Let

\[
 x=2^{31}-1,\qquad y=2^{89}-1,
 \qquad z=2xy-1.
\]

The companion PARI replay proves that `x`, `y`, and

\[
 z=2658455990331891706522233841366597633
\]

are prime, that `z+1=2xy`, and that

\[
 \operatorname{ord}_z(2)
 =1329227995165945853261116920683298816.
\]

This order has 2-adic valuation 31. Therefore for

\[
 a_0=\operatorname{ord}_z(2)/2
\]

one has `v_2(a_0)=30` and `z | 2^{a_0}+1`. The root is a genuine prime seed divisor with a large binary phase, while its tree has only two Mersenne terminals. Its skeleton is

\[
 2(-1)(-1)-1=1.
\]

The neutral skeleton identity shows that the **2-adic root congruence alone** permits arbitrarily high phases with two formal terminal inputs. The prime example verifies this mechanism at phase 30. It refutes any proposed local threshold that would already force more terminals, a longer path, or an internally charged row by that phase. One example does not refute an asymptotic theorem in which primality or exact seed orders force the terminal count or path length to grow as the phase tends to infinity; no infinite prime family is asserted. It is only a local seed-compatible component: the remaining factorisation of `2^{a_0}+1` and all global abundance and transfer identities are not asserted.

Replay with `python3 erdos1052-two-adic-skeleton-replay.py` (PARI/GP required).
