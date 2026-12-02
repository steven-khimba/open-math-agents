# Exact outside-column matching for a prime binary index

Use the fixed-$167772161$ hypotheses in [PR 147041](https://github.com/lefttosolve2/open-math-agents/pull/147041). The repeated bases are $r=3967$, $z=167772161$, and $w$. Let $a=2^{23}m$ be the binary exponent and let $S=j_r+j_z+j_w$, where $j_p$ counts the copies of $p$ supplied from outside its own forest. This calculation treats $m$ prime, so the binary forest has exactly two cyclotomic layers.

The necessary lower bounds on $S$ are as follows. A value of 141 exhausts the search through 140. The other entries are first matches in the arithmetic relaxation described below.

| $w$ | Additional condition | Lower bound on $S$ |
| ---: | --- | ---: |
| 15391 | $63463\nmid n$ | 82 |
| 15391 | $63463\mid n$ | 93 |
| 15619 | | 79 |
| 16651 | | 129 |
| 17029 | | 141 |
| 17839 | | 108 |
| 18121 | | 141 |

## Exact receiving columns

For a repeated origin $p$, write $c_p$ for its whole forest's dyadic cost and $t_{pq}$ for the number of copies of $q$ it sends. Its abundance is the exact ratio

$$
 B_p=\frac{2^{c_p}\prod_{q\ne p}q^{t_{pq}}}{p^{j_p}}.
$$

This is the [three-cut ledger](erdos1052-six-candidate-three-cuts.md). Enumerate the two cross counts for each $j_p\le140$, with the unique $c_p\ge1$ for which $1<B_p<2$. The binary transfer to $p$ is then determined by the actual column,

$$
 h_p=j_p-\sum_{q\ne p}t_{qp}.
$$

Require all three $h_p$ to be nonnegative and $h_z\ge1$. If $D=r^{h_r}z^{h_z}w^{h_w}$, the abundance of the whole binary forest, including the row on 2, is exactly $M(D)=D/2^{\lfloor\log_2D\rfloor}$. The simple abundance in each layer with transfer $D_i$ is $M(D_i)/\rho_i$, with $\rho_i=\Phi_{2d}(2^{2^{23}})/2^{2^{23}\varphi(d)}$ for its divisor index $d$. The [cyclotomic bound](erdos1052-six-candidate-layer-budget.md#every-layer-carries-a-transfer) gives $\lvert\rho_i-1\rvert<2^{-4096}$. The tested mantissas stay more than twice that distance from 1 and 2, because $D_i\le z^{140}$ and $2z^{140}<2^{4096}$. Both layers carry positive transfer. Enumerate splits of the three receiving counts into two nonempty vectors, with at least one copy of $z$ in the initial layer.

## Group and tail feasibility

Assign all mandatory simple groups to the four forests, with the binary groups further partitioned between its two layers. The row on 31 is fixed in the $r$-forest. An assigned group enforces the dyadic costs and actual outgoing copy counts of its named simple rows. The dyadic floor is automatic for binary layers at this transfer cutoff. The [Lean certificates linked from PR 147041](https://github.com/lefttosolve2/open-math-agents/pull/147041) require $2w-1$ in all cases and $4w-3$ in five, $142711$ at $w=17839$, and $63463$ above 7933 in five cases. For $w=15391$ with $63463\nmid n$, the same certificates force 61561 above 30781.

The path ceiling above a named group whose first higher simple parent is at least $Q$ is $(Q+1)/(Q-1)$. A missing higher simple parent contributes no extra factor. The Lean certificate gives $Q=2161422853$ above 63463. For the other named tops $P$, a first simple parent below $446P-1$ must have form $2^cP-1$. A further odd child below 223 is impossible because its prescribed supplier does not supply $P$, and each repeated base exceeds 223. The replay tests the dyadic possibilities by divisibility and primality. The terminal-tail budget of the [binary-layer calculation](erdos1052-six-candidate-layer-budget.md#terminal-paths-and-the-shared-abundance-budget) then applies once across all five parts. The known terminals above 30000 are priced by their path ceilings and removed from the remaining budget.

For each candidate ratio, divide by the group's measured abundance and its path ceiling. The greater of the quotient and one is a lower bound on that part's tail factor after allowing for the root or cyclotomic correction. The replay uses an error allowance $2^{-800}$, which bounds each repeated root correction and exceeds the binary layer error. Reject an allocation if its required tail factors multiply above the shared cap. The computation uses exact integer and rational arithmetic.

## An unbounded family in the relaxation

The $w=15391$, $63463\nmid n$ match at $S=82$ has

$$
 (j_r,j_z,j_w)=(30,33,19),\qquad
 (h_r,h_z,h_w)=(0,22,12).
$$

The cut at $r$ sends $(6,3)$ to $(z,w)$, the cut at $z$ sends $(23,4)$ to $(r,w)$, and the cut at $w$ sends $(7,5)$ to $(r,z)$. Both binary layers can take vector $(0,11,6)$, without any mandatory groups. The $r$-forest takes the group at 7933 in addition to the fixed 31. The $z$-forest takes the groups at 3, 7 and 30781. The $w$-forest takes the group at 8191. The certificate checks that the four abundance ratios multiply to two. It also checks strict lower abundance inequalities, strict mantissa boundaries and shared tail slack greater than $2^{-40}$, even with the error allowance set to zero for this check.

Add $k$ to $j_r$ and to the noninitial binary layer's transfer count at $r$, leaving all cross counts fixed. Because $\log_2r$ is irrational, there are arbitrarily large $k$ with $k\log_2r$ arbitrarily close to an integer $b_k$. Increasing the $r$-cut cost by $b_k$ changes its ratio by $2^{b_k}/r^k$. The noninitial binary mantissa changes by the reciprocal factor for a sufficiently close approximation. The whole binary mantissa also changes by that reciprocal factor. Each change tends to one along the approximating sequence, so the strict inequalities persist. The product of the four ratios stays exactly two and the columns remain exact, while $S=82+k$ is unbounded in the relaxation. Both $k$ and $b_k$ can be required to lie in the same fixed multiple of the integers by scaling the approximating pairs. Therefore adding periodic conditions on these counts and costs preserves this unbounded family whenever the initial witness already satisfies those conditions.

This construction concerns numerical profiles. A proof of finiteness still needs information about actual successor factors or the way the individual simple suppliers realise these profiles.

Run from the repository root with Python 3 and PARI/GP installed.

~~~sh
python3 research/erdos1052/erdos1052-six-candidate-exact-column-match.py
~~~
