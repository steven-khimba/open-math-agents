# A quadratic price for repeated exponents

This sharpens [the window argument](multiplicities.md) by summing over actual payment distances. Under the same prior inputs, suppose M≤C a along an unbounded sequence, for a fixed C. In the predecessor J before the last simple closure one necessarily has

    ∑_{q in J, e_q≥2} e_q ≫_C k²,      k=log₂ a+O_C(1).

In fact if r≥1 repeated bases occur, the sum is at least a constant times r²(2^((k−O_C(1))/(2r))−1)². No uniformity in C is claimed. This is a necessary lower bound, with no established contradiction for unrestricted exponents.

## Loss budget over all sorted cuts

Use the [group construction](README.md) with the same H,U,V,E,G, δ and stopping index j*. It does not depend on ε. By simple closure and the previous estimates, S=a−o(a), s≤log₂ M and k≤s+1. Therefore

    G_{j*} ≥ log₂(O/(2d)) ≥ S−log₂(2M) ≫ a,    2^k ≤2M.

Each group of length i has normalised gain G_{j+i}/(2^i G_j)≤1. Their product is G_{j*}/(9·2^j*)≫_C 1. In particular k−j*=O_C(1), and only O_C(1) rows lie in groups of length i≥2 by the (7/8)^i gain bound. For singletons the grouping criterion gives

    G_{j+1} ≤ 2G_j−6−log₂ E_j.

Using 1−z≤−ln z for 0<z≤1, the sum of log₂ E_j/G_j over singleton starts is O_C(1). At visited cuts G_j≤9·2^j. At skipped cuts and at j* one has G_j≤9·2^(j+O_C(1)) by monotonicity and the bounded total skip length. Since log₂ E_j≤G_j, altogether

    ∑_{j=0}^{j*} 2^(−j) log₂ E_j = O_C(1).              (1)

Likewise G_j≫_C 2^j at visited cuts by the product bound and at skipped cuts by monotonicity. Consequently log₂ x_i is comparable to 2^i with constants depending on C for all sufficiently large i≤j*. Indeed choose a constant integer h so G_{i−h}≤G_i/2 by the two-sided bounds. Then h log₂ x_i ≥ G_i−G_{i−h}≥G_i/2. For j*<i≤k the same lower bound up to a constant follows from monotonicity and k−j*=O_C(1).

## Assign to the last actual destination

Ignore the bounded initial indices, indices beyond j*, the at most one supplier of p, and rows of binary cost greater than one. The last exception removes only O_C(1) rows because the total cost is s+1≤log₂ M+1 and k=log₂ a+O_C(1). For each remaining i the odd part of x_i+1 has logarithm ≫_C 2^i, and its entire output is paid inside J.

Let l_i be the maximum of i and all recipient indices of this output. For each l≤j*, the product of all such odd parts with l_i=l divides E_l. Indeed it divides U_l by construction and V_l by simultaneous column capacity. Thus (1) gives

    ∑_i 2^(i−l_i) = O_C(1).                             (2)

Here l_i>j* costs at most ∑_{i≤j*}2^(i−j*)≤2. Drop the O_C(1) indices with l_i=i. Every remaining assignment points to a later repeated row since an odd factor of x_i+1 is smaller than x_i.

## Reuse and total multiplicity

For a used recipient index l write q_l for its base, e_l for its exponent and m_l for the number of assignments. If i is its earliest assigned source then

    e_l = log₂ x_l / log₂ q_l ≫_C 2^(l−i),

since q_l divides x_i+1. The latest assigned index is at least i+m_l−1. Its contribution to (2) is therefore at least a constant times 2^m_l/e_l. Thus

    ∑_{l used} 2^m_l/e_l = O_C(1),    ∑ m_l = k−O_C(1).

Cauchy gives ∑e_l ≫_C (∑_{l used} 2^(m_l/2))² ≫_C k². For the refined bound assign zero to unused repeated rows and apply convexity to 2^(m/2)−1 over all r. This avoids counting any physical exponent twice.

The proof permits arbitrary repeated valuations, many incoming edges and outputs split among multiple destinations. It does not cap the exponents from above.
