# Binary transfer 15 is impossible at every residual width

Suppose the binary group in the compressed-supplier decomposition has transfer \(D=15\). Then its simple rows omit repeated bases 3 and 5, and their repeated odd output has product dividing 15. The exact abundance of these simple rows is \(A=(15/8)/(1+2^{-a})\), where \(a\) is the binary exponent.

The [exact replay](erdos1052-transfer15-replay.py) rules out any simple forest abundance in \([15/8-1/100,15/8)\). It uses the same [uncapped search](erdos1052-uncapped-243-gap.md#search-coverage) in increasing prime order, but bounds unseen terminal tails by the remaining transfer budget. If the remaining budget is \(B\mid15\), at most \(\Omega(B)\) unseen terminals can have a nontrivial repeated output. For omitted terminal \(t>2^L-2\), the relative inverse-abundance deficit of its ancestry chain is at most \(2/(t+1)\le2/2^L\). The uncharged terminals are distinct values \(2^j-1\) with \(j\ge L\), whose corresponding bounds sum to at most \(4/2^L\). Thus the total unseen-terminal bound is \((4+2\Omega(B))/2^L\). Existing visible roots contribute by the same ancestry bound. A prefix is discarded only if it overshoots the upper endpoint or cannot reach the lower endpoint. As before, leaving charge to the seed and admitting all primes other than 3 and 5 is a relaxation. The replay visits 75 states and its largest adaptive horizon is 126.

The gap forces \(2^a+1<100\cdot15/8<2^8\), hence \(a\le7\). The necessary Pratt identity in this transfer is \(W_2(2^a+1)=a+2\), since \(W_2(15)=5\) and \(\lfloor\log_2 15\rfloor=3\). For \(a=1,\ldots,7\) exact trial division and Pratt recursion give \(W_2(2^a+1)=a+1\) in every case. The replay verifies both steps without a residual width or simple forest terminal cap.

```sh
python3 erdos1052-transfer15-replay.py
```
