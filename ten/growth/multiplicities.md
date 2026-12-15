# Many large repeated exponents are necessary for a linear peak

Use [the grouped growth argument](README.md) with L now a freely chosen length, ε=1/(256L 2^L). This note concerns a hypothetical unbounded sequence with M=O(a) in arbitrary orders, subject to the same previous inputs. Let J denote the cut just before simple closure and k its row count. The earlier linear and closed-run estimates imply k=log₂ a+O(1), S=a−o(a) and s=O(k). Write e_q for the exponent of a row in J. Then

    ∑_{q in J, e_q≥2} e_q ≫ k²/(log₂ k)^5.                (2)

The sum is over physical rows, counting each exponent only once.

## What one good run forces

Suppose L≥4 consecutive good singleton groups start at j with H_j=H≥64L(s+4). Keep the first L−1 additions. All their odd output paid within the first j+L−1 rows divides E_{j+L−1}, even jointly. Indeed the product of those packets divides both U and V there, by column capacity. The estimate in the preceding note therefore leaves more than H/2 bits from each addition going to rows at or beyond x_{j+L}, or to the closing prime p.

There is a matching of these L−1 additions to distinct such recipients. If a nonempty subfamily had fewer neighbours than members, each member would send more than H/(2L) bits to some single neighbour, and two would choose the same one. Their shared prime power contradicts the preceding gcd bound H/(128L)+3. Apply the finite marriage theorem.

For the addition x_{j+i+1}, 0≤i≤L−2, a recipient q other than p satisfies

    e_q log₂ q ≥ log₂ x_{j+L} ≥ (1−ε)(2−ε)^(L−1) H ≥ 2^(L−2) H,
    log₂ q ≤ log₂(x_{j+i+1}+1) ≤ H_{j+i}+3 ≤ 2^(i+1) H.

The lower estimate uses Bernoulli's inequality and the upper one uses G_{j+i}≤2^i G_j. Thus e_q≥2^(L−3−i), and it is at least two by strict size increase and oddness. Dropping at most one match to p, the ℓ-th largest repeated exponent in J is at least 2^(L−3−ℓ) for 1≤ℓ≤L−2.

## Almost all positions start long runs

Choose L=floor(log₂ k−5 log₂ log₂ k), eventually at least four. Let j₀ be the first visited index reaching the H threshold. Such an index occurs because at stopping H≥log₂(O/(2d))≥S−log₂(2M)≫a. At the crossing G_{j₀}=O(k³) by the group estimate, including a possible long crossing group. Each subsequent group of length i has growth factor at most 2^i. Since 2^k=O(a), this already gives j₀=O(log k) and k−j*=O(log k) for the stopping index j*.

Let b count all subsequent rows outside good singleton groups. The stronger growth factors give

    a ≪ G_{j*} ≤ O(k³) 2^k (1−ε/2)^b.

Hence b=O((log k)/ε)=O(k/(log k)^3). Deleting every proposed length-L window containing a bad row loses at most Lb starts. Trimming ends loses O(log k+L). Thus k−o(k) positions begin such a run.

## Reusing a receiver

For each start j assign the first addition to any recipient beyond the kept prefix as above. At most one assignment can use p, since its capacity is one. Suppose a repeated q is assigned m≥1 starts, from earliest j to latest j'. The intervening m−1 assigned starts each increase H by a factor at least 2−ε, even for overlapping windows. All other steps increase H. The earliest assignment gives log₂ q≤2H_j, while the latest gives

    e_q log₂ q ≥ 2^(L−2) H_{j'} ≥ 2^(L−2) (2−ε)^(m−1) H_j.

Thus e_q≥m 2^(L−4), using (3/2)^(m−1)≥m/2. Sum once per q. Since 2^L≥k/(2(log₂ k)^5), this proves (2). The same proof shows that for any fixed C, if all e_q≤k^C, then each receiver is used O_C(log k) times. That forces Ω_C(k/log k) distinct repeated bases.

There is no established upper bound contradicting (2). A single low-cost power can have a very large exponent. The matching and assignment statements give necessary conditions only.
