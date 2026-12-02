# A uniform transfer bound through five residual rows

For unitary perfect numbers with at most five odd residual rows, the binary transfer takes only finitely many values. More generally, at any fixed residual width, a sequence with unbounded transfer has a subsequence on which at least four residual rows tend to infinity.

The squarefree odd part has no repeated receiving bases and needs no unbounded-transfer argument. Otherwise take a sequence of transfers tending to infinity. By the [least repeated base and downstream bound](erdos1052-bounded-denominator-finiteness.md#an-obligatory-bounded-group-at-every-fixed-residual-width), at least two physical rows remain bounded. Taking a further subsequence, every residual row is either constant or tends to infinity, and the same dichotomy holds for every base. A growing repeated row must have a growing base by the [one-fixed-base bound](erdos1052-bounded-denominator-finiteness.md#fixed-physical-width-and-one-fixed-repeated-base). At least three physical rows grow by the [two-growing-row exclusion](erdos1052-residual-width-transfer.md#an-unbounded-transfer-needs-three-growing-rows).

Suppose precisely three rows grow. The constant rows have bounded exponents and successors. Eventually they send no odd factors to a growing prime. The odd output from the three growing rows into the others has bounded multiplicity at each recipient, so all these exterior products can be fixed on a subsequence. Each growing simple row has only one supplier, and the chain of simple suppliers starts at a growing repeated row. There are three cases.

1. [All three growing rows are repeated](erdos1052-width5-three-growing-repeated.md).
2. [Exactly one growing row is simple](erdos1052-width5-one-simple.md).
3. Exactly two growing rows are simple. Apply the [odd-exponent argument](erdos1052-width5-two-simple.md) or the [even-exponent argument](erdos1052-width5-two-simple-even.md) to their repeated origin.

The proofs in the linked cases use the constant rows only through bounded exterior products and bounded total dyadic cost. Their number does not enter. This excludes every three-growing-row limit, including limits with more than two constant rows. In particular at width six, any unbounded-transfer sequence admits a subsequence with exactly two constant and four growing rows.

With at most five residual rows, at least two constant rows leave room for at most three growing rows, a contradiction. By [fixed-transfer enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite), the possible residual tuples at these widths also form a finite set. Such a tuple does not determine the simple binary forest or the exponent of two. The [bounded-transfer binary-forest cases](erdos1052-fixed-transfer-dichotomy.md#the-escape-dichotomy) and unbounded transfer at width six and above remain relevant to the full problem. The argument here is written in ordinary mathematics.
