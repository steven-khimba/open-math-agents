# Height gaps for the giant telescope with many small receipts

This quantifies the argument in `erdos1052-fixed-giant-support-telescope.md`. Keep its exact retained row equations, valuation/cut assumptions and high primes `p>3`. Drop the fixed bound on the number of receipts and marks. Keep `|K|≤a` and set `B=log(∏D_p)`, where the odd omitted factors `D_p` are as in that proof. Let `r` count rows with `D_p>1`. Choose thresholds `1≤H<F` and assume every marked base satisfies `1+log p≤H` or `log p≥F`. Call the two kinds ordinary and giant, respectively. All genuine receipts at giant marks must be exact designated seed receipts. The number of ordinary receipts is unrestricted. For the seed allow an identity

```
Σ v_i log P_i + Σ c_ν log S_ν − A log 2 = δ,
```

where `P_i^{v_i}` are designated exact seed receipts in the block, `S_ν` are positive odd integers, `c_ν≥0`, and their coefficients and `A` have bit height `O(log a)`. All nonzero `δ` starting cases below have either fixed positive sign or a two-sided estimate. The number of designated ordinary input logarithms can be counted among the controlled seed logarithms once the giants are classified.

## Weighted bound for ordinary forward closure

Let `J_*` be all genuine and omitted receipts into the retained block. The full cut gives `log J_*≤a log 2+B`; the transient and cycle height arguments of the fixed-support note also show `log x_p=O(a+B)`. For a compressed forward orbit starting from an ordinary-to-giant spine, count the distinct giant marks until it reaches an ordinary mark or repeats a cycle. Every giant mark beyond the first has an extra payment, from a genuine/omitted receipt or a retained predecessor outside the orbit, except possibly the single entrance at the transient-to-cycle join. The extra payment at each counted mark contributes at least `F` bits. For each such mark choose just one extra payment and charge it to its mass in `J_*`. The retained ancestors of any off-orbit payments into distinct marks are disjoint, since each retained vertex has at most one outgoing edge and a unique first point of the orbit that it reaches. Each of their subtree cuts bounds its output by its own mass in `J_*`. This accounting is at the retained level, where omitted input is counted as a direct receipt and omitted output can only reduce the subtree payment. Thus the number of encountered giant marks is at most

```
g = 3 + floor((a log 2+B)/F).
```

The anchored-surrogate proof now holds with a single numerical error bound. Suppose `F` exceeds a sufficiently large absolute constant times `1+B`. At every step traversing a giant spine, the identity has shape `V log p=E log b−A' log 2−log U+η`, with `η>0`. Its denominators `V` are nested products because the next denominator is `V u`. All its coefficient logarithms are `O(g log(a+B+3))`. Hence the error after any multiplication or cycle substitution in the proof is at most `exp(C g log(a+B+3)−F)`. At most `min(r,g+1)` nontrivial omitted-spine factors occur in `log U`. Their weighted loss satisfies

```
log U/E ≤ C(B/F) log b.
```

Indeed the initial `(log D)/e` divided by `log b` is at most `C log D/F`; the increment from any later spine is `(log D)/(f(E/V))`, whose ratio to `log b` is at most `C log D/F`. Sum the disjoint omitted costs, including the initial ordinary-to-giant spine. If a cycle closes, one common denominator is the last `V`, since all earlier `V` divide it. The cycle nonvanishing remains strict positivity after substitution in the sum of its inverse forms. At an ordinary endpoint, the inverse form still strictly increases after substitution. A centred backward form that vanished would force `fE log b≤f log U+V log(D'Y)`, hence `f log p≤2log(D'Y)+o(1)` when `F≫B`.

For explicit bounds choose an absolute constant `C` sufficiently large throughout and set

```
G1 = (g+2)log(a+B+3) · exp(C(r+2)log(r+3)) · (1+B)^(r+2).
```

Matveev for the inverse endpoint has negative-log bound `G1 H²`, because there are two ordinary prime logarithms. A centred step has bound `G1 H Z`, with `Z=1+B+log Y`; combine `D'Y` as one rational integer logarithm. The next frontier costs at most `C G1 H Z` after one branch crossing, using the exact centred recurrence. There are at most `r` crossings on the final spine. The cycle estimate uses only one ordinary source base and the omitted factors, so it is smaller than the same bound. Thus a sufficient forward-closure condition is

```
F > C [(C G1 H)^(r+2)(H+B+1)] .                            (F)
```

This absorbs the coefficient-rescaled error as well as `B`; it makes every potential ordinary-endpoint peel finish with full head bit height <F. It also makes the cycle contradiction go through. No term in (F) counts ordinary receipt vertices.

Once closure holds, let `j` count giant-to-ordinary terminal spines. It is at most the number of designated giant seed receipts. Each giant terminal with no giant source at its head has an internally retained giant predecessor by full valuation. Taking ancestors until a source cannot run into a cycle, since a retained cycle cannot reach this terminal. Distinct terminals have disjoint giant ancestral sets because each vertex has only one outgoing retained edge. Each terminal therefore consumes some designated giant source, proving the bound. The sharper direct inequality `Σ_(terminal spines) u_i log q_i≤Σ_(giant sources) v_i log P_i` follows by summing their disjoint giant ancestor cuts. This can separately bound the number of terminal payments above any prescribed size.

## Pooled frontiers and the telescope loss

Sum all giant-headed inverse forms, exactly as in the fixed-support proof. Giant omitted receipts are impossible once `F>B`. Thus at a giant mark, cancellation leaves exactly its designated exponent. The resulting main form has ordinary seed logarithms with positive coefficients, the dyadic term, the combined omitted-factor logarithm and the ordinary terminal terms. One may initially centre any chosen set of ordinary terminals whose full paid powers have logarithmic sum `U0`, including arbitrarily many thin payments. Let `j0≤j` be the remaining uncentred count. At each step pool **all** centred frontiers and **all** current omitted factors in one integer logarithm, whose height is bounded by `Z=1+B+Σ log Y`. Let `b` count the other distinct controlled seed logarithms, including the ordinary designated prime contributions and the `S_ν`, and put `L_seed=∏ (1+log S)` over those controlled bases. Set

```
G2 = log(a+B+3) · exp(C(b+j0+2)log(b+j0+3)) · H^j0 · L_seed,
L2 = (C G2)^(r+j0+2)(1+B+U0).
```

Every nonzero main form has a Matveev negative-log bound at most `G2 Z`. Opening another centre adds at most `C G2 Z` to the pooled frontier height. Peeling a branch likewise increases `Z` by at most this factor, while peeling a whole pure remainder contradicts the giant head if `F>C L2`. There are at most `j0+r` increases. The proof uses the same nonzero tests as the fixed-support theorem. An uncentred endpoint or ordinary seed factor provides a positive odd factor. If there are centred frontiers and no uncentred factor, vanishing forces each remaining centred spine to be pure with a power-of-two frontier, and hence a Fermat head whose first pure successor contains 3. That contradicts the high-block condition. Pooling preserves these nonzero arguments because it is an exact positive integer product. It improves the cost from a product of the growing frontier heights to their sum, including when many centres are present at once.

If `0<δ≤e^(−T)` and `min(F,T)>C L2`, the telescope proves a contradiction under (F). When no ordinary terminal and no centre exist the initial form is a sum of strictly positive errors and is therefore nonzero. All giant-spine errors have total `O(ae^(−F))`. These and the seed error are below the Matveev lower bound throughout the bounded peeling process, so each application either centres one additional terminal, peels a branch, or contradicts a whole giant head. If the seed form is nonzero and both (F) and the displayed quantitative bounds hold, the same argument applies even when all designated primes are ordinary, by direct Matveev on the seed form instead of the giant telescope.

For a seed of either sign with `|δ|≤Ce^(−T)` and `|δ|≥c e^(−T)`, the same conclusion holds when also `F>T+C log(a+B+3)`, increasing the constant for the absolute prefactors `C,c`. Only the initial case with no ordinary endpoint and no centre requires an additional nonzero check. In that case the giant-spine errors total `O(ae^(−F))<|δ|`, so the initial form inherits the sign of `δ`. Once a centre or ordinary endpoint exists, the odd-prime and pure-Fermat checks handle nonvanishing regardless of the seed-error sign. In all cases the argument requires a certified height gap. A dense collection of intermediate marked heights can defeat (F) even when the ordinary sources themselves are small.

## Application to a complementary primitive layer

For `a=M m`, where `M` is a power of 2 and `m` is odd, the raw top layer is

```
Φ_(2a)(2) = ∏_(d|m)(2^(Md)+1)^μ(m/d).
```

After taking out `2^(M φ(m))`, the signed logarithmic error is `δ=Σ_(d|m) μ(m/d) log(1+2^(−Md))`. The smallest nonzero index is `d0=m/rad(m)`, with coefficient `μ(rad(m))`. All other nonzero indices are odd multiples of `d0` at least `3d0`. The geometric tail shows `|δ|≍2^(−M d0)` with absolute constants and sign `μ(rad(m))`. Thus `T=M d0 log 2` gives the two-sided seed estimate. If the designated receipts consume this raw layer up to controlled positive factors, they satisfy the permitted seed form with `A=M φ(m)`, even if the remaining complementary layers have enormous bit height. If a removed imprimitive or outward factor is controlled, put it among the positive `S_ν`. This step requires knowing the exact layer contributions at each chosen prime. Any uncontrolled portion that enters through older layers at that same giant base may remain outside this argument.

For an illustrative moving regime, take `B=O(log a)`, fixed `r=R`, `H` polylogarithmic, bounded controlled seed support, bounded designated giant support, and a certified giant floor `F≥a^θ` with `θ>(R+2)/(R+3)`. Then `g=O(a/F+1)` and `G1=O((a/F+1) polylog(a))`, so (F) holds. The telescope bound `L2` is polylogarithmic with `U0=0`. Thus it also holds whenever `T` exceeds the corresponding polylogarithmic bound and either the seed correction is positive or its signed scale satisfies `F>T+C log a`. The total number of ordinary receipts is unrestricted. If rows satisfy `p≡1 (mod 2Q)` for large `Q`, the omitted factor at every branch is `1 mod Q` by its exact row identity, so `r≤B/log(Q+1)` in this regime. None of these bounds currently follows solely from `R1.H2`.
