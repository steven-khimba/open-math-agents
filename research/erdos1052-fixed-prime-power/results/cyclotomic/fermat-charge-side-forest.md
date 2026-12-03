# Binary charge spent by charged roots without a high fork

Fix any core \(3^e\) and a pure Fermat packet \(F_t=2^{2^t}+1\). Let \(W\) be the total 3-charge in the binary forest and let \(J_{\rm root}\) be the part spent at its seed roots. Write \(C\) for the number of charged seed roots, so \(C\) is odd and positive. Fix \(Y=6\cdot10^{15}\). A high fork has at least two ordinary children above \(Y\).

For all sufficiently large \(t\) depending only on \(e,Y\), the number of charged root components without a high fork is at most
\[
 \boxed{\quad \min\left(2,\left\lfloor\frac{W-J_{\rm root}}2\right\rfloor\right).\quad}
\]
Consequently at least \(C-\min(2,\lfloor (W-J_{\rm root})/2\rfloor)\) of the charged roots lie in distinct high-fork components whenever this lower bound is positive. If \(W\le2\), every charged root has such a fork. The assertion allows arbitrarily many ordinary leaves and root components, and does not require the special core reservations known for \(3^{11},3^{13},3^{19}\).

## Why a component without a high fork spends extra charge

Start at a charged Fermat root and follow its unique high child if the component contains no high fork. At each step record the low ordinary side children. The [denominator walk](fermat-root-forks.md) starts with denominator \(3^{j_r}D\), where \(D\) is the initial side product. Every later denominator uses only 3 and the low side primes encountered so far. Distinct attached side primes cannot recur, by uniqueness of suppliers, and its 3-exponent is at most \(e\).

If no Wieferich prime occurs among the recorded side primes, the largest prime divisor \(\lambda\) of each reduced denominator \(M\) is non-Wieferich. For \(\lambda^b\parallel M\), the order modulo that prime power has \(\lambda\)-valuation \(b-1\). The orders modulo the smaller prime powers in \(M\) have no factor \(\lambda\). Thus
\[
 v_\lambda(2^{\operatorname{ord}_M(2)}-1)=b.
\]
The [effective denominator walk](../scouting/fermat-fork-effective.md) therefore applies to this component as long as it records no Wieferich side prime. For large \(t\), the assumed lack of a high fork is impossible unless the walk encounters such a side prime. In fact one can use the same explicit threshold in that proof, restricting its denominator hypothesis to the prime powers and products encountered before the first Wieferich occurrence. That proof bounds the spent precision and the possible number of attachments uniformly in this initial portion.

The published census gives only 1093 and 3511 as possible Wieferich primes below \(Y\). Each demands at least two further units of 3-charge inside its own ordinary subtree:

| Side prime | Forced descendants | Two vertices spending 3-charge |
|---:|---|---|
| 1093 | \(1093\to547\to137\to23\) | \(137+1=2\cdot3\cdot23\), \(23+1=8\cdot3\) |
| 3511 | \(3511\to439\to\{5,11\}\) | \(5+1=2\cdot3\), \(11+1=4\cdot3\) |

These charges are all below the relevant root, not part of \(J_{\rm root}\). Distinct root subtrees are disjoint, and each actual ordinary side prime occurs at most once in the entire forest. Hence the number of charged components avoiding a high fork cannot exceed either 2 or \(\lfloor(W-J_{\rm root})/2\rfloor\). Finally \(F_t\equiv-1\pmod3\) forces an odd number of charged roots because an ordinary root is charged exactly when it is \(-1\bmod3\). [Dorais and Klyve, *A Wieferich Prime Search up to \(6.7\times10^{15}\)*](https://cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.html)

If a side prime is incompatible with a fixed core or a forced binary supplier, remove it from the count of two. For instance, a repeat of any ordinary member in its listed closure is enough. An unavailable predecessor in the [order-dependency walk](fermat-root-forks.md) can remove another possible endpoint even when its ordinary closure alone does not collide. For the all-root leaf budget, the resulting lower bound for \(H\) can be used directly in [the component inequality](fermat-component-budget.md), independently of the size and number of the other components.

## Logarithmic mass at the first high forks

Put \(b=\min(2,\lfloor(W-J_{\rm root})/2\rfloor)\), and let \(M_b\) be the sum of the \(\min(b,C)\) largest values of \(\log_2 r\) among charged roots. For sufficiently large \(t\), there are distinct first high-fork vertices \(v_r\) in charged-root components with
\[
 \sum_r\log_2 v_r\ \ge\ \sum_{r\text{ charged}}\log_2 r-M_b-O_{e,Y}(1).
\]
To see this, discard every charged component containing either 1093 or 3511. The preceding charge argument bounds the number discarded by \(b\). For a retained component the effective denominator walk encounters its first high fork within uniformly bounded spent dyadic precision. At each preceding step along the high child, write \(p+1=2^a3^jD p'\), with \(D\) the low ordinary side product. Thus \(p' > p/(2^a3^jD)\). The product of these multipliers is bounded in terms of \(e,Y\): the sum of the exponents \(a\) is the spent precision, the sum of the charges is at most \(e\), and each prime at most \(Y\) can occur in the recorded side products at most once. Telescoping the inequalities bounds \(\log_2 r-\log_2 v_r\) uniformly. There are at most \(e\) charged components. When \(W\le2\), the first high-fork labels consequently retain the entire logarithmic mass of the charged roots up to a bounded loss.
