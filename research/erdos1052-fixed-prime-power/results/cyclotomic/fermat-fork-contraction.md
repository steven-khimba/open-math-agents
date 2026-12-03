# Finite completion and contraction of escaping Fermat forks

Consider a fixed core \(q^e\) and the pure Fermat branch \(a=2^t\), along a sequence with \(t\to\infty\). Write \(w\) for the total charge of the ordinary forest from the binary seed. Its gain tends to \(R=2^kq^w\), with \(k\) fixed, by the exact binary and core balance. The [uniform tail estimate](limit-abundance.txt) shows that the gain of any collection of removed ordinary primes that escapes every fixed cutoff tends to 1. This includes deleting crowded high vertices, whether or not their number is bounded.

## Finite completion is unique

Remove a finite stabilized ordinary set \(D\) and any escaping ordinary primes from the binary support. Add a finite ordinary set \(E\) and an auxiliary component \(q^r\), where the ordinary sets exclude \(q\) and all their primes are odd. If the limiting gain after the operation is 2, then

\[
 \frac{\rho(E)}{\rho(D)}=rac{2^{1-k}q^{r-w}}{q^r+1}.
\]

Let \(s_p=1\) for \(p\in E\setminus D\), \(s_p=-1\) for \(p\in D\setminus E\), and zero otherwise. For an odd prime \(p\ne q\), taking valuations yields

\[
 s_p=v_p(q^r+1)+\sum_{u>p}s_u v_p(u+1).
\]

Indeed if \(u<p\) is odd then \(u+1<p\), and \(p\nmid p+1\). Starting above all support and seed primes and descending proves \(s_p\ge0\) for every \(p\). Hence \(D\subseteq E\), and \(E\setminus D\) must be exactly the ordinary seed closure of \(q^r+1\). If any of its ordinary primes is demanded twice, the equation would force \(s_p\ge2\), so there is no such completion. At \(q\), the equation gives \(w=r-j_r\), where \(j_r\) is the charge in the auxiliary seed and its forced closure. These are precisely the original matching conditions without a finite swap.

In particular no squarefree completion is possible for \(w>1\), because adjoining the simple component \(q\) sets \(r=1\). If no \(q\) is adjoined, take the auxiliary factor to be 1. Descending again gives \(E=D\), and then \(w=0\). For a general auxiliary power, finite swaps and arbitrary escaping deletions do not enlarge the list of effective charges. Hargrave's recorded exact \(w\)-side searches for \(q=3\) list \(r=11\) as the sole core at \(w=8\), \(r=13\) at \(w=9\), and \(r=19\) at \(w=14\). Thus in these three pure branches this operation cannot recover a smaller fixed \(3\)-power gap. [Hargrave, archive and `proofs/frontier-z3/wsearch_z3.out`](https://doi.org/10.5281/zenodo.24709184)

## Rational 2-adic limits pass the charge denominator through forks

Specialize to \(q=3\) and cores \(3^{11},3^{13},3^{19}\). Put \(Y=6\cdot10^{15}\), as in the [large-fork result](fermat-root-forks.md), and start at a charged Fermat root. A high fork has at least two ordinary children above \(Y\). Assume a sequence of putative witnesses with \(t\to\infty\) has a uniform bound on the number and arity of high forks in that root component. The conclusion below also requires only a uniform bound on the number of high children at such a fork, since its low children are distinct ordinary primes at most \(Y\).

Pass to a diagonal subsequence of the descending component. At each escaping ordinary vertex the number of high children is fixed on the subsequence, and each child's label either stabilizes or tends to infinity. The labels of the bounded children and the shift charges stabilize. Every escaping label also has a subsequential limit in the odd units of \(\mathbb Z_2\). The Fermat root limits to 1 in \(\mathbb Z_2\), and its shift has 2-valuation 1 and positive 3-valuation. The product of its escaping child limits is therefore a rational 2-adic unit with reduced denominator divisible by 3. There is at least one escaping child, since the finite vertex itself tends to infinity while each stabilized child and its charge are bounded.

Now consider an escaping vertex whose 2-adic limit is a rational unit \(\alpha=N/M\) with \(3\mid M\) in reduced form. It cannot equal \(-1\), so the 2-valuation of its shift stabilizes at \(v_2(\alpha+1)\). The product of its escaping child limits equals

\[
 \frac{\alpha+1}{2^{v_2(\alpha+1)}3^jD},
\]

where \(D\) is the product of stabilized ordinary children and \(j\) is its shift charge. This rational number still has 3 in its reduced denominator because \(N+M\) is coprime to \(M\). If some escaping child limit is irrational over \(\mathbb Q\), at least two are irrational because their product is rational and nonzero. Otherwise at least one escaping child has a rational limit whose reduced denominator contains 3, and the same argument descends through that child. At the charged root the same two choices apply to its rational child product.

If this descent does not produce an irrational fork, it eventually passes the last high fork along the path. On the subsequent unary continuation, every stabilized side child is at most \(Y\), and each is attached at most once by supplier uniqueness. Charges are also finite in number. After the last attachment, the odd rational denominator is fixed. The numerator map \(N\mapsto\operatorname{oddpart}(N+M)\) eventually enters \(0<N<M\) even if the entering numerator is negative or exceeds \(M\). For \(N>M\) it decreases, for \(N<-M\) its magnitude decreases, and for \(-M<N<0\) the next numerator is positive below \(M\). Equality with \(\pm M\) cannot occur because the fraction is reduced and \(3\mid M\).

The stationary argument in the [large-fork proof](fermat-root-forks.md) now implies that a prime factor of \(M\) is Wieferich to base 2. In these cores the increasing order-dependency chain from 3 cannot end at either 1093 or 3511, which are the only Wieferich primes in the published range through \(Y\). Consequently some earlier stabilized side child must be an actual ordinary Wieferich prime greater than \(Y\). Such a child can enter only at a high fork, where it is bounded along the sequence but still exceeds \(Y\). It cannot come from the later unary continuation. Thus an unbounded pure-Fermat family must have at least one of the following properties in the charged root component.

- The number of high forks or their high arity is unbounded.
- Some finite-depth fork has at least two irrational escaping 2-adic child limits.
- A stabilized side child at a high fork is an ordinary Wieferich prime greater than \(Y\).

The irrational fork alternative in fact gives two disjoint infinite pure escaping descents with irrational 2-adic limits, under the same boundedness hypotheses. At an irrational parent the shift valuation again stabilizes. Its product of escaping child limits is irrational, since it is obtained by adding 1 and dividing by a nonzero rational factor. At least one escaping child is therefore irrational. Follow one such child on each branch. There are finitely many later high forks, and after the last fork only finitely many side children and charges can occur. The resulting infinite paths above the cutoff have pure shifts and irrational limits at every depth.

The rational descent can be applied independently in distinct charged root components. A fixed side prime cannot serve two components because it would have two suppliers. The statement restricts the structure of the escaping trees, and none of these alternatives is excluded by the current results.

## A parity countermodel at a binary fork

For a charged root with shift \(6pq\), the two escaping child limits have product \(1/3\). Parity alone permits indefinite unary continuations on both children. The rational 2-adic values \(1/21\) and \(7\) have product \(1/3\). The odd-part descent of the first cycles \(1/21\to11/21\to1/21\) with shift valuations 1 and 5. The second follows \(7\to1\to1\) with valuations 3 and then 1 forever. In each path all the valuations are odd. The actual-prime order obstruction eliminates the first rational path, but the example shows why the product congruence and the parity of shifts alone do not eliminate a binary high fork.


## Arity when the Fermat seed is itself prime

If \(F_t\) is prime, deleting it gives an actual balance with binary exponent \(b=2^t-1\) and the same odd core, because \(F_t+1=2(2^b+1)\). For odd \(t\), \(3\nmid b\). Each divisor \(d>1\) of \(b\) supplies a primitive prime divisor of \(2^{2d}-1\) by Bang–Zsigmondy. Its order is \(2d\), so it divides \(2^d+1\) and hence \(2^b+1\). The exceptional exponent 6 does not arise since \(3\nmid b\). These primes are distinct for distinct \(d\), and all are ordinary children of \(F_t\) in the original forest. In particular there are at least \(\tau(b)-1\) ordinary children, and at least \(\#\{d\mid b:d>Y\}\) high children because a prime of order \(2d\) exceeds \(d\). If the ordinary arity is at most two and \(t\ge3\), then \(b\) is a prime or prime square. The square is excluded by \(b\equiv3\pmod4\), and primality of \(2^t-1\) forces \(t\) itself to be prime.
