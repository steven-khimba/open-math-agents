# A length bound for unpaired determinant-three chains and forks

**Paper deduction.** Assuming the earlier [prime-transfer results](PrimeTransfer.md), either remaining unpaired shape has at most **seven repeated odd bases**. Its least repeated base p is below 2^38. This does not yet exclude either shape.

Use the final section of [PrimeTransfer](PrimeTransfer.md). Put n equal to the number of repeated odd bases, with q the entry and p the chain terminal or smaller fork leaf. Then p²<q<p³, and the imported cutoff q≥524289 implies p>80. Every repeated exponent is a power of two. All stem neighbours pay one copy in each direction and every stem base has net indegree two. The chain terminal has net indegree three. In a fork only the larger leaf y pays back to the stem, and y²>pq.

## Tightening the least-base bound

From [Anchor](Anchor.md), p<2^49, so the total group cost C, the bit length of q, is at most 147. Apply the same deletion as in [PairedThree](PairedThree.md) with no pair. The retained forest is pure. By the [imported pure gap](../research/erdos1052/erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests), its deficit relative to two exceeds 1/(4·10^10). For p≥P=2^38 the log of the removed product is bounded by

    150/(P²−1) + 2/P² + H₁₄₉/(P−1) + H₁₄₉/(2^57−1).

Indeed q>p² and y>p^(3/2), and the last term can be dropped for a chain. This is below the deficit, a contradiction.

## Weighted cancellation

Index the stem in order starting at one. Give the terminal index n, or in a fork give y index n−1 and p index n. Let A_i be the abundance of group i and c_i its cost. Cancelling by the indicated powers yields

    ∏ A_i^i = 2^(∑ i c_i) / p³,      ∏ A_i = 2^C / q.

For each stem column the indices of its suppliers sum to twice its own index, counting the binary group as zero. In a chain the terminal receives three copies from index n−1. In a fork the suppliers of y have indices n−2 and n, while those of p have indices n−2 and n−1. Taking the ratio gives

    R = ∑ (i−1)(c_i−log₂ A_i) = log₂(p³/q) < log₂ p < 38.

Write W=∑ (i−1)c_i. Since ∏ A_i<2 we have R>W−(n−1), and W≥n(n−1)/2. This excludes n≥11. For n=10 the extra cost of at least one terminal group below will suffice.

## Adjacent stem groups

Two consecutive stem groups cannot both cost one. A group of cost one has only its repeated row, hence exponent two at net indegree two. For consecutive such bases u,v, each divides the other's square plus one. Thus u²+v²+1=Kuv for an integer K. In increasing order u<v, replacing v by Ku−v=(u²+1)/v decreases the larger entry and preserves the equation. For u>1 the replacement is strictly below u. At u=1, v divides 2 and K=3 in either case. Hence the larger entry is below three times the smaller.

But the entire suffix starting at the later stem base v has input v and pays u. Its cost is at least three, since it includes v and either two leaves or a terminal of cost at least two. The latter has power-of-two exponent ≥4, so it needs a simple self-return. As the suffix abundance is below two, v>4u, a contradiction.

## Endpoint costs

For a fork c_(n−1)+c_n≥4. First, any net-two group of cost two has exponent two. Its single simple row has cost one. If the exponent e≥4, all e−2 self-returns pass through this row, so for positive integers U,V

    b^e + 1 = 2U (2V b^(e−2) − 1).

Thus b^(e−2) divides 2U+1. Yet 2U≤(b^e+1)/(2b^(e−2)−1)<b²−1 for b≥3, impossible.

If p costs one then 2y=p²+1. If y also costs one, p divides y²+1 and hence 5. If y costs two, write x for the last stem base. Then y²+1=2U(2V−1), UV=px, V>1. If p divides U we again get p dividing 5. If V=px then 4px=y²+3 and p divides 13. If V=p then 2p−1 divides y²+1. Modulo 2p−1 we have 8y≡5, so 2p−1 divides 89, impossible. Finally if p costs two and y one then p²+3=4y and p divides y²+1, forcing p to divide 25. This proves the claimed total.

## Finishing the count

At n=10 even one extra terminal cost adds at least eight to W, enough to contradict R<38. For n=8,9 minimise the additional cost on the stem by taking a zero or one at each position with no consecutive zeros. Extra costs above one can only increase W. The [exact check](weighted3.py) gives the following lower bounds including the terminal costs.

| n | Chain W | Fork W |
|---|---|---|
| 8 | 44 | 46 |
| 9 | 56 | 59 |

Only the chain with n=8 needs a sharper estimate. If the terminal costs more than two then W≥51. Otherwise its only simple row returns to p and is at least 2p−1, while its repeated power is at least p⁴. Its abundance is below 1+1/(p−1) by multiplication. The first seven groups have weights at most six, so the weighted log abundance is below 6+log₂ A₈. As 2^38−1=(2^19−1)(2^19+1) is composite, p≤2^38−3. Therefore pA₈<p+1+1/(p−1)<2^38 and R>38−log₂ A₈>log₂ p. This finishes the bound.
