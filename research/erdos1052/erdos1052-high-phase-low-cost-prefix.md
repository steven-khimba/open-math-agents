# A growing low-cost prefix at the seed root supplying 3

Let \(D>1\) be a fixed binary transfer and \(a=v_2(n)\) the binary exponent of a unitary perfect number. Put \(t=v_2(a)\), and let \(t\) grow with \(D\) fixed. At some simple seed root \(r\), either \(r+1\) supplies a repeated \(3\) or a direct simple child of \(r\) is \(3\). In the first case \(r\) is itself a charged seed root. At this root consider the prefix of simple descendants reachable from an immediate child using only rows with dyadic cost \(<t\), and omit the child \(3\) when it is present. If \(N\) is the size of that prefix, then
\[
 t+1\le 2^N\bigl(1+\lceil\log_2(3D+1)\rceil\bigr).
\tag{1}
\]
The bound does not restrict branching, the total number of terminals, or where the other transfer units are spent.

For \(a\) a growing power of two this gives \(N\ge \log_2\log_2 a-O_D(1)\). If \(3\mid D\) and there is a single charged seed root, the bound applies to its own tree. If \(3\nmid D\), the component through the simple child \(3\) need not be the charged component.

## Selecting the root

Every prime divisor \(p\) of \(2^a+1\) has order for \(2\) of exact dyadic part \(2^{t+1}\), so \(p\equiv1\bmod 2^{t+1}\). The part of \(2^a+1\) directly supported on repeated primes also has this congruence and divides \(D\); for \(2^{t+1}>D-1\) it equals \(1\). This is the [high-phase seed normal form](erdos1052-high-phase-pure-root.md). Furthermore \(t\ge1\) gives \(2^a+1\equiv2\bmod3\). Thus at least one simple seed root \(r\) is \(2\bmod3\), and its successor supplies \(3\). If \(3\) is repeated, its factor in \(r+1\) uses the binary transfer. Otherwise \(3\) is a child, and its sole successor is \(4\), so it is terminal. If \(3\nmid D\), it cannot be repeated and receive from the binary group, so this second alternative holds. In that case the root \(r\) with residue \(2\bmod3\) is unique, by capacity one at simple \(3\).

Write the row equations as
\[
p_v+1=2^{c_v}m_v\prod_{w\text{ child of }v}p_w,
\qquad \prod_v m_v\mid D ,
\]
where \(m_v\) is the repeated output at \(v\). The root \(r\) has cost one and can be written
\[
r+1=2F,\qquad
F=L\prod_{w\in W}p_w\equiv1\bmod2^t.
\tag{2}
\]
If \(3\mid m_r\), take \(L=m_r\) and keep all children in \(W\). Otherwise freeze the simple child \(3\), take \(L=3m_r\), and let \(W\) be the remaining children. In either case \(3\mid L\).

## Truncation by dyadic cost

For any integer \(1\le h\le t\), replace every first row of cost at least \(h\) along a path below \(W\) by the value \(-1\), removing its descendants from the calculation. Evaluate the remaining rows from the bottom using their original integer formulas. Let \(F_h\) be the result substituted in (2). The active rows are precisely those in the prefix reachable below \(W\) through costs \(<h\). All substitutions preserve the values modulo \(2^h\), since a discarded row has \(p_v\equiv-1\bmod2^h\). Therefore \(F_h\equiv1\bmod2^h\). It is divisible by \(3\) because the factor \(L\) was frozen. Hence \(F_h-1\) is a nonzero multiple of \(2^h\).

All evaluated values are odd integers and have absolute value at least one. At any active row, the absolute value of \(2^{c_v}m_v\prod_w p_w-1\) is at most \(2^{c_v+1}m_v\prod_w|p_w|\) for the evaluated child values. A discarded row has absolute value one. Multiplying along the active prefix gives
\[
|F_h|\le 3D\,2^{\sum_{\mathrm{active}\ v}(c_v+1)}.
\]
We used disjointness of the child trees and counted each \(m_v\) once, including \(m_r\). Consequently with \(K=\lceil\log_2(3D+1)\rceil\),
\[
h\le K+\sum_{\mathrm{active}\ v}(c_v+1).
\tag{3}
\]
This inequality holds at every truncation threshold, including when several rows share the same cost.

List the costs in the active prefix for \(h=t\) in increasing order as \(c_1,\dots,c_N\). When \(h=c_i\), the active prefix is contained in the rows from this list of cost strictly below \(c_i\). Thus \(c_i\le K+\sum_{j<i}(c_j+1)\). Setting \(B_i=K+\sum_{j\le i}(c_j+1)\), we obtain \(B_i\le2B_{i-1}+1\), hence \(B_i+1\le2^i(K+1)\). Equation (3) at \(h=t\) now gives (1).

In particular, this branch requires total cost at least \((t-K)/2\) in an active prefix below the root, since \(c_v+1\le2c_v\). The count and cost apply to the prefix after the frozen child is removed and before any high-cost row is reached. They leave open arbitrarily large such prefixes.

## A transfer-support obstruction for a Fermat-prime seed

Suppose all prime divisors of \(D\) are \(1\bmod3\). If the binary exponent \(a\ge3\) is odd, the seed \(2^a+1\) supplies simple \(3\), since direct repeated \(3\) would divide \(D\). The seed therefore has \(v_3(2^a+1)=1\), and LTE gives \(3\nmid a\). No other simple binary row can be \(2\bmod3\), as it would supply a second copy of \(3\). Every simple binary row other than \(3\) has only children congruent to \(1\bmod3\), and its repeated output \(m_v\) is also \(1\bmod3\). Its row equation modulo \(3\) therefore forces its dyadic cost to be odd.

A prime dividing the seed at odd \(a\) has order for \(2\) with exact dyadic valuation one. The quadratic character of \(2\) leaves only residues \(1,3\bmod8\): for \(p\equiv7\bmod8\) the order is odd, and for \(p\equiv5\bmod8\) it has dyadic valuation two. A simple seed prime other than \(3\) cannot have residue \(3\bmod8\), since its dyadic cost would be two. With the simple seed prime \(3\) and all other simple seed primes \(1\bmod8\), the repeated-supported seed part must be \(3\bmod8\) to give \(2^a+1\equiv1\bmod8\). Some repeated seed prime \(r\) in that part is thus \(3\bmod8\). In particular
\[
 r\mid D,\qquad r\equiv19\pmod{24},\qquad h_r=\operatorname{ord}_r(2)/2\mid a,\qquad 3\nmid h_r.
\]

If \(a=2^t\ge4\) and the seed \(q=2^a+1\) is prime, then \(q\) is simple: otherwise it would divide \(D\), contradicting that \(q\equiv2\bmod3\). Removing \(q\) and reducing the binary exponent by one replaces the two unitary-divisor factors \((2^a+1)(q+1)\) with \(2^{a-1}+1\). Their ratio is \(2q\), exactly the ratio of the two integers, so \(n/(2q)\) is unitary perfect. The new seed \(2^{a-1}+1\) replaces the odd part of \(q+1\) in the binary group with the same simple and repeated factors. Hence the transfer stays \(D\).

Applying the odd-exponent obstruction to \(2^t-1\) shows that \(t\) is odd and that some \(r\) as above has \(\operatorname{ord}_{h_r}(2)\mid t\). Here \(h_r>1\) because order two would force \(r=3\). In particular, if every prime divisor of \(D\) is \(1\bmod3\) and none of the admissible \(r\) have odd \(\operatorname{ord}_{h_r}(2)\), this rules out the Fermat-prime seed case at every \(a\ge4\).
