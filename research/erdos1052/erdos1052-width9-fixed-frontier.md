# Unbounded binary transfer requires at least five fixed rows

At any fixed residual width, suppose the binary transfer of a sequence of unitary perfect numbers tends to infinity. After passing to a subsequence, at least five residual rows are constant and at least four tend to infinity. In particular at width nine there must be exactly five constant rows and four growing rows. The number of growing rows does not enter the exclusion of the smaller fixed sets.

## The least fixed repeated prime

Let $a=v_2(n)$ and let $P_R=\prod_{r\in R}(1-1/r)^{-1}$ for the repeated odd bases. Pass to a subsequence on which each residual row and each base is either constant or tends to infinity. A repeated row is bounded whenever its base is bounded, by the [one-base result at fixed width](erdos1052-bounded-denominator-finiteness.md#fixed-physical-width-and-one-fixed-repeated-base). The [fixed-width downstream bound](erdos1052-bounded-denominator-finiteness.md#an-obligatory-bounded-group-at-every-fixed-residual-width) gives at least two fixed rows including a repeated row. Since the transfer is at most $1+2^a$, we have $a\to\infty$.

Suppose there are at most 49 fixed repeated bases. The [terminal-prime mass obstruction](erdos1052-terminal-prime-bounds.md#a-bound-for-the-least-repeated-prime-for-any-bounded-count) says that if every repeated base exceeds $Y=10^{13}$ and $a\ge14$, then $P_R-1>1/200000000000$. If every fixed repeated base exceeded $Y$, then eventually so would every growing base. The finitely many growing bases contribute a product tending to one. The limit of $P_R$ would be at most

\[
 (1-1/(Y+1))^{-49}
 \le \exp(49/Y)
 \le \frac{1}{1-49/Y}
 < 1+\frac{1}{200000000000},
\]

where the first inequality uses $\log(1+1/Y)\le 1/Y$. This contradicts the obstruction. Thus the least repeated base is fixed and is at most $10^{13}$ whenever the number of fixed repeated bases is at most 49, regardless of the total residual width.

## Applying the fixed-set exclusions

Let $S$ be the set of fixed rows. A successor of a fixed row has no growing odd recipient eventually, so $S$ is closed. Remove the simple binary rows that supply any growing repeated base, together with their simple ancestors towards the seed. The [deletion estimate](erdos1052-width6-transfer-bound.md#the-binary-forest-after-deleting-the-large-base-supply-paths) gives a loss of log abundance tending to zero at every fixed width. The retained forest therefore approaches $2/A_S$ strictly from below. Here $A_S=\prod_{x\in S}(1+1/x)$, and the receiving capacities available to the forest are the fixed repeated exponents minus their supply from $S$ itself. Cancellation gives $A_S D_S=2^{C_S}$, where $D_S$ is the product of all input to $S$ and $C_S$ is the dyadic cost of $S$.

For two fixed rows the [closed pair exclusions](erdos1052-width6-transfer-bound.md#two-exact-gap-searches) apply directly. For three, the [absorption and proper-closure exclusion](erdos1052-width6-transfer-bound.md#extending-the-anchor-exclusion-past-two-fixed-rows) and the [fixed triple proof](erdos1052-width7-fixed-triple.md) apply with the same least-base bound. For four, the local fixed-set arguments indexed in the [width-eight conclusion](erdos1052-width8-four-repeats.md#consequence-for-width-eight) use the closed factorisations and receiving capacities in $S$, the upper bound $10^{13}$ on the least repeated base, and the same limiting forest with arbitrary width. These are precisely the hypotheses just verified. Thus there are at least five fixed rows. The [three-growing-row exclusion](erdos1052-width5-transfer-bound.md) already gives at least four growing rows at any fixed width.

At width nine, the union of the downstream closures of all fixed repeated bases must include all five fixed rows. Otherwise every fixed row outside that closed union is simple. Absorb those simple rows into the retained binary forest as in the [two-anchor absorption argument](erdos1052-width6-transfer-bound.md#extending-the-anchor-exclusion-past-two-fixed-rows). A simple row of the core is downstream of a repeated base, so its unique supplier lies in the core. A simple row of the old forest also has its original supplier in the binary group. Thus absorbed rows cannot supply either set. The enlarged forest approaches the core target from below with the remaining receiving capacities at its repeated bases. This gives a core of at most four rows to which the preceding exclusions still apply. In particular with one fixed repeat, its downstream closure includes all five rows.
