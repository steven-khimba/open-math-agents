# Adding all positive limiting binary shares under a linear size bound

**Conditional written result.** Assume the geometric input and local deductions of [SaturatedPaths](SaturatedPaths.md) and [RadicalLayers](RadicalLayers.md), including the derivative estimate and the no-return result on the surface. The external truncated Vojta statement and these geometric deductions have not been independently verified here. Logs are binary.

For unitary perfect n let a=ν₂(n), and sort t_p=ν₂(p^e_p+1) for odd prime factors p in decreasing order t₁,t₂,…, padding by zeros. Here e_p=ν_p(n). Suppose a→∞ and log n≤Ca for fixed C. Pass to a subsequence on which each t_i/a converges to c_i. Put

    α = ∑_{i≥1} c_i ≤ 1.

If α>0 then

    liminf log rad(n)/a > 2+α.                                      (1)

Consequently liminf log n/a > 3+α, since the binary exponent alone costs a−1 additional bits. The conclusion allows a diffuse remainder 1−α and infinitely many strictly positive c_i. In particular for every fixed C,k,ε>0 with k integral there exists δ>0 such that for sufficiently large a,

    log n≤Ca,   ∑_{i≤k} t_i ≥ εa
      ⇒  log rad(n) ≥ 2a + ∑_{i≤k} t_i + δa.                         (2)

Otherwise take counterexamples with δ→0, diagonalise their shares and apply (1). This adds the shares without a distinct-supplier or external-radical condition. The price compared with [TerminalRadical](TerminalRadical.md) and [SharedTerminals](SharedTerminals.md) is the linear size bound.

## Visible ancestors with possible losses

Take a subsequence realising the liminf and a nonprincipal ultrafilter on it. Use [the construction in ReverseDepth](ReverseDepth.md#a-limiting-graph), with the following adjustments. Keep 2 and the odd ancestors of **all** positive limiting binary payments along finite positive-weight odd paths, including the suppliers themselves. Weights are limits of log payments divided by a. Vertices are indexed by decreasing log full height in each n, with 2 kept separately. Each positive limiting height occurs at bounded rank, and the sum of all limiting heights is at most C. In particular the binary inputs retained have total weight α. Indeed t_p≤log(p+1), so each positive ordered share is realised by a bounded rank, and conversely each positive limiting payment has bounded position in the ordered shares.

Each retained odd vertex has positive limiting base weight b_z=lim log z/a and fixed exponent e_z. Otherwise take a finite path to a positive binary supplier and restart at its last zero-base vertex. Its full height is comparable to a, its exponent tends to infinity and all later exponents are bounded. [SaturatedPaths (2)](SaturatedPaths.md) with prime set {2} contradicts that supplier's positive payment. Write H_z=e_z b_z. Every supplier to z has log full height at least log z−1, hence bounded rank. All such inputs are retained and have total weight H_z. Its retained outputs have total weight **at most** H_z, by the successor identity. Some weight may leave the retained set.

For any set W of retained odd vertices we therefore have

    weight entering W ≥ weight leaving W,                           (3)

counting only retained edges in both terms. This follows by cancellation of the internal weights, justified by summability. Every retained vertex is reachable from 2, since the unreachable set has no entering weight but every member has a finite positive path to 2. We never apply (3) to a set containing 2.

## A cut before the second generation

Use the notation of [RadicalLayers](RadicalLayers.md). The small field K consists of rational sequences of height o(a), P=2^a, and F is the relative algebraic closure of K(P) in the sequence field. Let U contain 2 and all retained odd primes algebraic over K(P). Write S for the vertices reachable from 2 within U, including 2. A prime is covered if its moving valuation is nontrivial on F. Let A consist of the covered vertices outside U, B of the retained recipients of A and T of all vertices outside U with a positive payment to U.

We use only the following local conclusions of RadicalLayers, which concern finite paths or finite lists of incidences.

* Every odd recipient of U is covered, as is every odd member of U. No odd member of S pays positive weight to 2.
* Each member of A sends no positive weight to 2 or to a covered vertex. Its visible payments have multiplicity one, and distinct rows of A have disjoint visible targets.
* No member of B sends positive weight to U. For any z outside U its weight L_z sent to U satisfies L_z≤b_z. The finite path from 2 needed for this derivative estimate exists by (3). For infinitely many targets use the supremum of finite subsums.

In particular A, B and T are disjoint. The original equality between the full output of A and the weight reaching B might fail here. Instead take W equal to the complement of S∪A in the retained graph. All α units entering 2 come from W. Every payment entering W comes from A, since every odd recipient of S is in S or A. Thus (3) and the unit multiplicities and disjointness give

    ∑_B b_z ≥ α.                                                     (4)

Next take W=U outside S. No edge from S enters W, so the weight from outside U into W is at least the binary contribution of W by (3). Adding the direct payments to 2 from outside U gives

    ∑_T b_z ≥ ∑_T L_z ≥ α.                                           (5)

Both cuts permit arbitrary leakage from the visible graph.

## Counting the diffuse part only once

All primes dividing P+1 together contribute one unit to the radical rate by the line inequality at P. Their binary contributions are negligible since each pays at most two bits and there are o(a) odd primes by the factorial bound. Every retained prime dividing P+1 belongs to S or A. In particular B and T are disjoint from these primes.

For any finite set D of retained odd vertices containing no prime of P+1, the remaining nonseed primes contribute at least 1−α in radical rate. Indeed subtract the binary contributions of D and of the seeds from a+1, then use t_p≤log(p+1) and the o(a) bound for the number of primes. Hence the radical rate is at least

    1 + (1−α) + ∑_{z in D} b_z.

Taking finite subsets of B∪T and using (4) and (5) gives 2+α. Any odd member of U outside S would be another nonseed with strictly positive base weight, giving strictness.

At equality U=S, so every positive binary supplier belongs to T. Equation (5) is tight and all its weight is direct binary payments. In particular at any such supplier z we have lim t_z/a=b_z>0. This ratio is rational by [SaturatedPaths (3)](SaturatedPaths.md) along a finite retained path from 2. Write it m/d. The exponent e_z is odd and t_z=ν₂(z+1). The odd cofactor of z+1 has log o(a), as does the height of the residual binary power after taking the ratio

    (z+1)^d / P^m ∈ K.

This makes z algebraic over K(P), contradicting z outside U. This proves (1).

The argument gives no positive premium for α=0. When log n/a is unbounded, summability in (3) is no longer available from the size hypothesis.
