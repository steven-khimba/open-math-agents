# Prime-ray recurrence models surviving an infinite sieve

Fix any finite set \(S_0\) of odd sieve primes. There exist finitely many disjoint increasing sequences with the ordinary pure shift recurrence
\[
 p_{i,n+1}=2^{g_{i,n+1}}p_{i,n}-1,\qquad g_{i,n+1}\ge1,
\]
with prime starts, uniformly bounded gaps, and irrational real mantissas \(\lambda_i\). All endpoints avoid every prime in \(S_0\) and every member of an additional infinite set \(S_\infty\) of primes. Indeed, for some \(\nu>0\), this additional set can have \(\#(S_\infty\cap[1,X])\asymp X^\nu\) as \(X\to\infty\). All endpoints are 1 modulo each prime in \(S_0\). The entire union of endpoints can be chosen primitive, meaning that no endpoint divides another distinct endpoint. The mantissa product is exactly \(2^s/B\) with \(B\) an odd prime.

This extends the [fixed-sieve models](parallel-ray-obstructions.md) by permitting finitely many rays in place of two. It models the recurrence, irrationality, disjointness and residue constraints. There is no claim of primality for later endpoints or closure of the starts under odd suppliers. The additional sieve omits infinitely many primes.

## A product fiber with branching at each digit

Take \(w\ge4\) divisible by 4 and by \(\operatorname{ord}_r(2)\) for each \(r\in S_0\). Put \(Q=2^w\), \(N=8Q\), and choose \(0<\varepsilon<1/(100N)\). For a sufficiently large number \(C\), choose \(N\) distinct positive even integers \(C_i\) in \([C,(1+\varepsilon/2)C]\) such that each \(C_i+1\) is prime and 1 modulo every prime of \(S_0\). The prime number theorem in arithmetic progressions gives these starts in the single prescribed class 1. Enlarge \(C\) so that \(1/C\le\varepsilon/2\). For \(0\le u\le1\), put
\[
 F_i(u)=C\log\frac{C_i+u}{C_i}.
\]
Then \(1-\varepsilon\le F'_i(u)\le1\).

Choose a rational \(R=2^s/B\) with \(B\) an odd prime so that
\[
 T=C\log R-C\sum_{i=1}^N\log C_i\in(3Q,5Q).
\]
The permitted interval for \(R\) is open and positive. For sufficiently large \(s\), the corresponding interval for \(B\) contains a prime by the prime number theorem. Alternatively, for any fixed odd prime \(q\) one can choose \(R\) in this interval with prescribed prime support \(R=2^s/q^j\) for some \(j>0\), by density of the irrational rotation \(j\log_2q\bmod1\).

At stage \(n\) let \(u_i\) be the current lower endpoint determined by the first \(n\) base-\(Q\) digits of coordinate \(x_i\). These digits are all either 0 or \(Q-1\). Inductively require
\[
 r=Q^n\Bigl(T-\sum_iF_i(u_i)\Bigr)\in[3Q,5Q].
\]
At the next stage let \(t\) be the nearest integer to \((Qr-4Q)/(Q-1)\). It satisfies \(3Q-2\le t\le5Q+2\). Choose any \(t\) coordinates to receive next digit \(Q-1\), with all others receiving 0. By the derivative estimate the next scaled residual differs from \(Qr-(Q-1)t\) by at most \(\varepsilon(Q-1)N\). Rounding changes the target \(4Q\) by at most \((Q-1)/2\). Their sum is less than \(Q\), so any such subset preserves the invariant. The initial prefix also satisfies the invariant. Along every infinite path the unscaled residual tends to 0, giving
\[
 \sum_i F_i(x_i)=T,\qquad \prod_i(C_i+x_i)=R.
\]

Choose each of the valid subsets uniformly at each digit. This gives a probability measure on the tree of allowed paths. At each step and conditionally on the full past, every specified choice of the next digit of any single coordinate has probability at most \(\gamma=3/4\), since \(t/N\) and \(1-t/N\) are both below \(3/4\). It follows by conditioning one step at a time that any specified string of \(j\) next digits in one coordinate has conditional probability at most \(\gamma^j\), uniformly over all full prefixes.

## A delayed sieve on this tree

Set \(\theta=1/8\), \(\beta=-\log_Q\gamma\), and \(\kappa=-\log_Q(1-\theta)\), so that \(0<\kappa<\beta\). Pick \(0<\nu<\beta-\kappa\). We will take the primes of \(S_\infty\) large enough, and with \(\sum_{r\in S_\infty}r^{-(\beta-\kappa)}\) small enough, as specified below. Such a set can be chosen by taking \(\lfloor 2^{j\nu}\rfloor\) primes from each dyadic interval \([2^j,2^{j+1})\) for all sufficiently large \(j\). The prime number theorem supplies enough choices, and the sum of weights tends to zero as the initial \(j\) tends to infinity.

Put \(\lambda_i=C_i+x_i\). At stage \(n\) and for each prime \(r\in S_\infty\), reject the prefix if any of its closed coordinate intervals for \(\lambda_i\) meets a band
\[
 2^b\lambda_i\in[jr-1,jr]
 \quad\text{for an integer } j\ge1\text{ and }w(n-1)<b\le wn.
\]
Outside these bands, \(1+\lfloor2^b\lambda_i\rfloor\) is not divisible by \(r\). The inclusive endpoints make the constraint hold at every infinite path through the accepted prefixes.

Let \(d_r=\lceil\log_Qr\rceil\) and \(a=\max(0,n-d_r)\). Within any depth-\(a\) prefix, the range of \(2^b\lambda_i\) has length at most \(Q^{n-a}\le Q^{d_r}\le Qr\). Thus it meets at most \(O_Q(1)\) of the specified bands. Each band meets at most \(O_Q(1)\) of the coordinate grid cells of length \(Q^{-n}\): its width is \(2^{-b}\le Q^{1-n}\). Each such cell prescribes a digit string of length \(n-a\) for that coordinate, and thus has conditional probability at most \(\gamma^{n-a}\). Summing over the fixed \(wN\) choices of position and coordinate gives a conditional bound \(A\gamma^{n-a}\). If the event is nonempty then \(r\le Q^n(C_{\max}+1)+1\). Combining this with the choice of \(d_r\) gives \(\gamma^{n-a}\ll r^{-\beta}\) even when \(n<d_r\). Thus the conditional rejection probability is at most \(A' r^{-\beta}\), with \(A'\) independent of \(n,r\) and the prefix at depth \(a\).

Also reject every rational outcome for any coordinate by assigning the rationals \(z_1,z_2,\ldots\) to distinct stages starting at some large fixed delay \(D_0\). At the assigned stage, reject if any closed coordinate interval for \(\lambda_i\) contains that stage's rational. Conditional on depth \(n-D_0\), the probability is at most \(2N\gamma^{D_0}\), since a point belongs to at most two coordinate grid cells. Finally reject a run of \(L\) successive digits \(Q-1\) in any coordinate. At stage \(n\ge L\), test the run ending at \(n\). Conditional on depth \(n-L\), its probability is at most \(N\gamma^L\).

Let \(E_n\) be the event of surviving through stage \(n\). We prove \(\mathbb P(E_n)\ge(1-\theta)\mathbb P(E_{n-1})\) inductively. If a stage-\(n\) rejection has conditional probability at most \(b\) given all prefixes of depth \(a\le n-1\), its mass among survivors of stage \(n-1\) is bounded by \(b\mathbb P(E_a)\). By induction this is at most \(b(1-\theta)^{-(n-1-a)}\mathbb P(E_{n-1})\). Apply this separately to the rejection for each \(r\) with \(a=\max(0,n-d_r)\), and to the rational and run rejections with their stated delays. The total relative loss is no larger than
\[
 A''\sum_{r\in S_\infty} r^{-(\beta-\kappa)}
 +2N\left(\frac\gamma{1-\theta}\right)^{D_0}
 +N\left(\frac\gamma{1-\theta}\right)^L.
\]
Make each term at most \(\theta/3\) by choosing the initial dyadic band, \(D_0\), and \(L\) sufficiently large. Require also that the added primes exceed every start. This proves the induction. Every depth has surviving prefixes, so the finite branching tree has a surviving infinite path by König's lemma. Each rejection tests closed coordinate intervals at a finite level, so the resulting limits satisfy every condition.

## Turning the path into the pure recurrence

The binary digits of \(x_i\) are concatenated blocks of \(w\) zeros or \(w\) ones. Mark the positions with binary digit 0. Irrationality supplies infinitely many marks, and the ban on runs of \(L\) all-one blocks makes the gaps bounded. Each gap from the start or between marks is 1 modulo \(w\). At any mark position \(b\), take
\[
 p_{i,b}=1+\lfloor2^b\lambda_i\rfloor,
 \qquad p_{i,0}=C_i+1.
\]
It is odd at a mark. Between consecutive marks all intermediate binary digits are ones, so the truncation identity gives exactly \(p_{i,b'}=2^{b'-b}p_{i,b}-1\). The normalized endpoints tend to \(\lambda_i\). The recurrence preserves residue 1 modulo every \(r\in S_0\), since \(2^g\equiv2\pmod r\) when \(g\equiv1\pmod w\). The construction rules out division by every \(r\in S_\infty\) at every endpoint, including the starts by size. Finally \(p_{i,b}/2^b\in[C_i,C_i+1]\). These intervals are disjoint, and the ratio of any two of their points is strictly between 1/2 and 2. Thus two rays cannot meet at any pair of aligned or unaligned indices.

For the fixed sieve \(\{3,5\}\), the choice \(w=4\) uses \(N=128\) rays. With \(\gamma=3/4\) and \(\theta=1/8\), one may take any \(\nu<\log_{16}(7/6)\) in the added sieve count, for instance \(\nu=1/20\).

## Making the endpoint union primitive

This can be imposed simultaneously with every preceding condition. Use an extra delayed rejection and allocate at most \(\theta/4\) to each of the four losses. Let \(\rho=\gamma/(1-\theta)<1\). Choose a large integer \(L_1\), then take \(\varepsilon<Q^{-L_1-2}\) in the choice of starts, and finally enlarge \(C\). The constants of the new conditional count below depend only on \(Q,N\), independently of \(\varepsilon,C\).

For any two distinct endpoints, write \(u_{i,s}=p_{i,s}/2^s\). The normalizations of different rays lie in disjoint intervals, and those of a single ray strictly decrease at successive marks, including comparison with the start. All normalizations lie in \([C,(1+\varepsilon)C]\). If \(s\ge b\) and \(2^{s-b}\varepsilon\le1/2\), then
\[
 \frac{p_{i,s}}{p_{k,b}}=2^{s-b}\frac{u_{i,s}}{u_{k,b}}
\]
is within \(1/2\) of \(2^{s-b}\) and is unequal to it. Hence it is not an integer. In particular a divisibility with a current position in block \(n\) and an earlier position in block \(j\) requires \(n-j\ge L_1\). The initial index \(b=0\) is treated as block 0. For \(s>b\) the ratio is greater than 1, so only divisibility by the earlier position needs testing.

For a possible later divisibility, the earlier endpoint \(m=p_{k,b}\), when position \(b\) is a mark, is known by depth \(j\). A starting endpoint is known at depth zero. For the prescribed earlier and later positions and rays, set
\[
 d_j=j+\lfloor\log_Q C\rfloor,\qquad a=\max(j,n-d_j).
\]
Conditional on any prefix of depth \(a\), either there is no earlier endpoint at the prescribed position or the modulus \(m\) is fixed. It is at least \(CQ^{j-1}\), so \(Q^{d_j}\le Qm\). Reject by the same closed bands as before with modulus \(m\). Within the ancestor, the range of \(2^s\lambda_i\) has length at most \(Q^{n-a}\le Qm\). Each band again meets \(O_Q(1)\) late grid cells, so the conditional probability of rejection is at most \(A_1\gamma^{\min(n-j,d_j)}\), with \(A_1\) independent of any prefix or chosen modulus. The originating prefix determines this modulus, which may be composite.

The relative loss given survival through level \(n-1\) is therefore at most
\[
 A_2\sum_{j=0}^{n-L_1}\rho^{\min(n-j,d_j)}
 \le \frac{A_2}{1-\rho}\left(\rho^{L_1}+\rho^{\lfloor\log_Q C\rfloor}\right).
\]
Here \(A_2\) includes the bounded number of coordinates and binary positions for each pair of blocks. The last inequality uses \(\rho^{\min(u,v)}\le\rho^u+\rho^v\). By choosing \(L_1\) and then \(C\) large enough, the extra loss is at most \(\theta/4\). Thus the induction and the extension to infinite paths still hold, and no two endpoints are related by divisibility.

In particular every ray avoids its own prime start at all later endpoints. More generally, the [finite-group recurrence obstruction](prime-ray-recurrence.md) applies modulo every starting endpoint of every suffix. That obstruction uses only invertibility of 2 modulo the endpoint and absence of later divisibility, and neither requires the endpoint to be prime. Thus every suffix of each constructed gap word is isolated in its orbit closure by the same argument as for actual prime rays. Within this class, isolated suffixes, the infinite modular sieve, and rational mantissa product coexist.

## Two rays and a denser infinite sieve

Without a prescribed permanent finite sieve, two rays suffice, and the added sieve can have \(\#(S_\infty\cap[1,X])\asymp X^\nu\) for any prescribed \(0<\nu<1\). One can keep the exact rational product and arbitrarily long initial portions of both rays from either explicit two-ray model in [the fixed-sieve note](parallel-ray-obstructions.md). This preserves the fixed sieve on those initial portions.

To see this, fix the model's rational product \(R\). Choose a short closed dyadic interval \(I\) containing its first mantissa in its interior, with limits \(f_1(x)=x\) and \(f_2(x)=R/x\) on \(I\). Make the interval short enough to fix both requested binary prefixes and to keep \(f_i\) within their original mantissa intervals. Both derivatives have absolute values bounded above and bounded away from zero. Equip \(I\) with normalized length measure and subdivide it into dyadic cells at each depth. The actual intervals for each \(f_i\) associated to a prefix are their images of the corresponding closed cell. At depth \(n\), reject the cell if either image meets a band \(2^n f_i(x)\in[jr-1,jr]\) for any selected prime \(r\). Conditional on a cell of depth \(a=\max(0,n-\lceil\log_2r\rceil)\), the upper derivative bound limits the number of such bands to a fixed constant. By the lower derivative bound, each intersects only a fixed number of depth-\(n\) cells. The conditional loss is therefore \(O(2^{-(n-a)})=O(1/r)\), whenever the event is nonempty. The last bound again follows from \(r\ll 2^n\) on a nonempty bad event. This construction imposes no permanent residue restriction at any fixed small prime.

To bound a run of ones, reject by the same band procedure with modulus \(2^L\) at every level \(n\ge L\). Here \(\lfloor 2^n f_i(x)\rfloor\equiv-1\pmod{2^L}\) includes precisely the binary strings whose last \(L\) digits are ones. The conditional loss given level \(n-L\) is \(O(2^{-L})\). Exclude one rational \(x\) per stage starting at a sufficiently large delay, so both \(x\) and \(R/x\) are irrational. Conditional on depth \(n-D_0\) this loses at most \(2^{1-D_0}\). Apply the same surviving-measure induction with any \(\theta>0\) such that \(\nu<1+\log_2(1-\theta)\). Taking large \(L,D_0\) and choosing the sieve primes from sufficiently late dyadic bands gives total relative loss less than \(\theta\) at every level. The two limits yield the pure recurrence as before, with bounded gaps, exact product \(R\), and no collisions since their original dyadic mantissa intervals were disjoint.
