# The geometric supplier pattern has an arithmetic obstruction

All logs are binary. For any odd prime p of a unitary perfect n let A=log(p^e) for its full power. Write a=v₂(n), Y=2^a+1, m for the number of odd primes, and c=log(2m). At every other odd prime q keep just its largest incoming payment, allowing a payment from 2 and breaking ties arbitrarily. Let T be the product of all omitted payments at these q, counting every copy. Put

    t=log T,     g=log Y + 3t + c + 3.

List the logs of payments into p in decreasing order x₁,x₂,... including the binary payment if present, padding with zeros. Put S_j=Σ_{i≤j} x_i and S₀=0. Then

    2x_j ≤ A−S_{j−1}+g,        S₃ ≤ (6/7)A + g.                    (1)

If g≤A/65536 the supplier distribution (x_j/A) has Shannon entropy **greater than 2.03 bits**. As g/A tends to zero its lower limit is at least 2.03202 bits. This excludes the one-recipient equality mechanism of [the flow estimate](Entropy.md) even with arbitrary intermediate prime powers, chains and cycles.

For example, take p at peak height and A/a tending to infinity. If the total [weighted entropy](Entropy.md) outside p is o(A), then t=o(A) since each omitted payment has share at most one half. Consequently the weighted entropy is at least (2.03202−o(1))A. More generally, if the peak column itself has at most 2.03 bits then the other columns must have omitted payments of total log weight greater than (A/65536−log Y−c−3)/3. This does not exclude substantial merging across several primes.

## Selecting a forest

Follow kept parents backwards, stopping at 2 or p. At q≠p let y_q be the kept payment and I_q=X_q/y_q, where X_q is the full power. Thus ∏ I_q=T. A step from an odd parent to a child can raise the log height by at most log I_child because the payment is smaller than the parent. A path from 2 reaches height at most log Y+t. If a parent chain runs into a cycle, all incoming factors to the cycle from outside divide T in aggregate. Its minimum height is at most t+c by the integer cut inequality in [Entropy](Entropy.md), which works for every nonempty odd subset by the same cancellation. A simple path from this minimum reaches the original vertex with height at most 2t+c. Hence every payment into p of log weight greater than g comes from the forest rooted at p. The kept parent of each vertex there is unique.

## Retaining partial inputs along a return path

Select the first j payments when x_j>g and retain their suppliers and all ancestors up to p. Write b=e−S_j/log p, B=b log p=A−S_j. For retained vertices including p write

    X_v+1 = a_v p^(selected exponent at v) ∏_{retained children w} y_w.

The a_v are even positive integers. The selected exponent is zero at p and at every unselected vertex. With V the retained vertices other than p define

    L = (T/∏_{v∈V} I_v) ∏_{v∈V∪{p}} a_v,
    D = L−T p^b.

Multiplication gives L/(T p^b)=∏_{retained v}(1+1/X_v) strictly between 1 and 2. Every retained row has log height at least x_j−t by following its path to a selected supplier. Consequently

    1 ≤ D ≤ 2^G,       G=B−x_j+2t+c.

This proves the first inequality of (1). When x_j≤g it follows directly from S_j≤A.

For three payments x=x₁, y=x₂, z=x₃ all greater than g, compare j=2 and j=1, denoting the latter by primes. Here B=A−x−y, G=B−y+2t+c and G'=A−2x+2t+c. We claim

    z ≤ G+max(G,G')+3t+3.                                        (2)

Write p^h for the payment of log weight y. If its supplier survives removal of this selection, p^h divides its new multiplier and T p^(b+h), hence divides D'. This suffices.

Otherwise the vanished vertices form a path from the deselected supplier upwards. Number it 1 through s in that order. Write A_j for the product of its first j multipliers and T_j for the corresponding product of I_v, starting both at 1 for j=0. Set R_j=Σ_{l=1}^j T_{l−1}/A_l. Iterating the row equations, the top kept payment is (A_s/T_s)(p^h−R_s). It enters the surviving parent's multiplier. The fixed factor T in L therefore gives

    L'=L(p^h−R_s),     D p^h−D'=L R_s.

The following adapts [the simple return argument](ReturnRecurrence.md). Put θ=D p^(h−b)/T. Its denominator divides T p^max(0,b−h), which is at most T·2^G since G≥0 and G≥B−y. Moreover R_s<T and

    0 < θ−R_s = (D'+D R_s)/(T p^b) ≤ 2^(1+max(G,G')−B).

For j<s rational separation and the geometric tail give

    2^(−G−t)/A_j ≤ θ−R_j ≤ 2T/A_{j+1} + 2^(1+max(G,G')−B).

The same holds at j=s with zero tail. If a_{j+1}>4 T² 2^G then A_j≥2^(B−G−t−max(G,G')−2). This bound holds also at s. As L<2^(B+t+1), every path multiplier and the product of the multipliers off the path are at most 2^(G+max(G,G')+2t+3). The third supplier either survives at j=2 with p^(z/log p) inside a multiplier, or its highest omitted ancestor pays a kept factor of log weight at least z−t into a surviving multiplier. This proves (2).

## From three payments to entropy

Using max(G,G')≤G+G', (2) implies

    z ≤ 2(A−x−2y+g) + (A−2x+g) + g = 3A−4S₂+4g.

Adding this to three times 2z≤A−S₂+g gives 7S₃≤6A+7g. If z≤g and g≤A/7, use S₂≤3(A+g)/4 and add g. If g>A/7 the claim is automatic.

Set δ=g/A. Iterating the first inequality from the improved third partial sum gives

    S_j/A ≤ 1−2^(3−j)/7 + δ     for j≥3.

For δ≤1/65536 the following decreasing probability vector therefore majorises the supplier shares (pad with zeros as needed). Start with 1/2+1/65536, 1/4, 3/28, then append 1/(7·2^j) for j=1,...,11 and finally the remainder. Concavity of Shannon entropy gives the stated finite bound by [rational calculation](check_merge.py). For the limit use any fixed truncation in place of 11 with δ itself in the first entry. First let δ tend to zero, then let the truncation grow. The limiting entropy is

    1 + (3/28)log(28/3) + (log 7+2)/7 = 2.0320213197…

[Lean](MergeGap.lean) checks three local steps. The [exact replay](merge.log) tests constructed partial trees with actual prime divisibility, including incomplete payments. It checks the identities and estimates on those trees, not a population of new solutions. The parent selection, cut argument and entropy deduction are written proofs.

## Localising the extra payments

Fix any real cutoff U≥0. In t count omitted factors only at q≠p with log X_q≥U, giving t_U. In (1) one can replace g by

    g_U = max(U,log Y)+3t_U+c+3.

Indeed stop the parent walk also upon reaching a vertex below U. A supplier reached from there has height at most U+t_U, and the cycle argument only uses vertices above the cutoff. Thus all selected payments larger than g_U have their paths to p entirely in the counted part, apart from p itself. All products, path expansions and upper bounds in the proof work with T replaced by 2^t_U.

There is a stronger conclusion when z=x₃>g_U. In that case the three selected suppliers are already in the forest. In both cut comparisons the error terms contain only t_U and c. Thus

    S₃ ≤ (6/7)A + 3t_U+c+3.

For example, if A/a tends to infinity and the three largest shares tend to 1/2, 1/4, 1/8, take U=A/16. If z≤g_U we obtain t_U/A≥1/48−o(1). Otherwise S₃/A tends to 7/8 and t_U/A≥(7/8−6/7)/3−o(1)=1/168−o(1). Thus in either case the extra payments at other rows of height at least A/16 must total at least (1/168−o(1))A bits. Merging at small prime powers alone cannot support these three shares.
