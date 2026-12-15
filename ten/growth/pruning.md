# Removing large rows before pricing the final switch

Assume the inputs of [the peak reduction](two-radicals.md). Write c=2^(−15). At a simple final closing step let J be the predecessor, with k rows, O=2^s p+d, 2^s<M, d≤M and p the simple closer. Its only outside odd output is one copy of p. Write C for the total dyadic cost of the simple suppliers of p within J, following its unique incoming edge until reaching a repeated row or an external input. Then

    a ≪ M^(5/8) + (M/2^C)^(1−c).                           (1)

The same bound holds with C increased by the cost of the first repeated supplier when present. Thus if M≤a^β for fixed β<8/5 along an unbounded sequence, the total removed cost is at most (β−1/(1−c))log₂ a+O(1).

A simple ancestor y after j≥1 edges has y=Ap−K, 0<K<A, and y−1≥2^j(p−1), by iterating x↦mx−1 with even m≥2. If y has no internal supplier, then its column is uncancelled and y divides O. Write O=uy. Since uAp=2^s p+d+uK, we have uA≥2^s+1. Hence

    2^s p+d = uy > uA(p−1) ≥ (2^s+1)(p−1),

giving p<2^s+d+1. [Escape.external](Escape.lean) checks a slightly weaker exclusion. Thus for p>4M all the simple ancestors are internally supplied until the first repeated supplier. The repeated supplier need not have odd exponent when the last simple ancestor is 1 modulo 4.

Remove the j simple ancestors and optionally the repeated supplier. Every removed row x at depth i satisfies x−1≥2^i(p−1), including the repeated endpoint. In the retained cut, at most one outside prime receives output. All the intermediate simple columns, including p when j>0, are already supplied in full by the deleted rows. The only possible exception is the last removed base, or p if nothing was removed.

The old shortfall is d/O≤M/p. The new shortfall is at most

    M/p + ∑removed 1/(x+1) ≤ M/p+1/(p−1).

Apply the [boundary estimate](boundary.md) with z≤1 and at most s+1−C retained rows. Thus log₂ p≤O(log(2M))+O((M/2^C)^(1−c)). The cost of the closer is at most log₂(p+1). The closed-run estimate adds O(√(a log(2M))+M^(5/8)). Absorb the square-root term by Young's inequality. This gives (1), including p≤4M directly. The independent audit checked the simple-chain case. The endpoint extension uses the identical geometric bound and a single outside base.

Alternatively delete all h rows of J at least √p, with total dyadic cost R. The shortfall becomes at most M/p+h/√p, and z≤h+1. Since h≤k≤1+log₂ M the same argument gives

    a ≪ M^(5/8) + (M/2^R)^(1−c) · 2^(6ch).

This prices every removed cost with only a small loss per distinct deleted row. It does not show that sufficiently many large rows exist.
