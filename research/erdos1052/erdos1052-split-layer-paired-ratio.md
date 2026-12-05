# A reduced-ratio height obstruction for paired signed seed layers

Let \(m\ge3\) be odd and write
\[
 S_\pm=2^m+1\pm2^{(m+1)/2},\qquad G_\pm=S_\pm/c_\pm,
\]
where the actual two seed factors \(G_\pm\) are coprime. In a
unitary-perfect binary forest let the simple subforests initiated
from these factors be \(B_+\) and \(B_-\). They are disjoint by
uniqueness of the incoming valuation at a simple row. For each
side, let \(T_\pm\) be its whole repeated payment, including its
direct portion of the seed, and let \(C_\pm\) be its simple dyadic
cost. The exact cuts read
\[
 G_\pm\mathcal A(B_\pm)=2^{C_\pm}T_\pm,\qquad
 \mathcal A(B)=\prod_{p\in B}(1+1/p).
\]
Assume the fixed layer divisors \(c_+c_-\) have prime support
disjoint from \(B_+\cup B_-\). In the prime-index Sophie Germain
split at binary phase \(a=2m\), this applies to the factor
five removed on one side: it is already supplied by the
initial layer, so a simple vertex 5 cannot belong to either
other subforest. Repeated vertex 5 is also outside the two
simple forests.

Put
\[
 Q=\frac{T_+c_+}{T_-c_-},\qquad d=C_+-C_-,\qquad
 F=B_+\cup B_-,\qquad N=|F|.
\]
The ratio \(Q\) is reduced before taking its logarithmic rational
height \(h(Q)\). In particular all equal payment at a receiver,
whether direct or indirect, cancels regardless of which side
provided it. The exact ratio is
\[
 \frac{\mathcal A(B_+)}{\mathcal A(B_-)}
 =2^d Q\frac{S_-}{S_+}.
\]
As \(m\) grows, the last logarithm has size
\(O(\exp(-m\log2/2))\). In fact
\(|\log(S_-/S_+)|\le 6\exp(-m\log2/2)\) for \(m\ge3\).

Let \(H_{\rm cap}=m\log2/4\). When \(2^dQ=1\) and \(F\ne\varnothing\)
charge \(b_*=\log(p_*+1)\), where \(p_*=\min F\). Otherwise
take \(b_*=0\). Define
\[
 T_0=1+h(Q)+\log(4N+20)+b_*.
\]
Let \(L\) count the simple primes in \(F\) with
\(\log(p+1)<H_{\rm cap}\), excluding \(p_*\) if charged separately.
The explicit necessary bound is
\[
           H_{\rm cap}\le 8\cdot 9^L T_0. \tag{1}
\]
Equivalently, if a proposed ledger has at most \(k\) rows below
the cap after the optional charge, it is impossible once
\(m>32\cdot9^k T_0/\log 2\). If \(T_0\le m^\theta\) for any
fixed \(\theta<1\), then
\[
 L\ \ge\ \frac{(1-\theta)\log m-\log(32/\log2)}{\log 9}.
\]
The common repeated payment can have arbitrary size and
cardinality.

In the prime-index case \(a=2m\), \(N\le 2m+1\) by the total
dyadic budget. The adjusted balance is measured directly by
\[
 h(Q)=\max\left(\sum_{\delta_r>0}\delta_r\log r,\
                 \sum_{\delta_r<0}(-\delta_r)\log r\right),\qquad
 \delta_r=v_r(T_+)-v_r(T_-)+v_r(c_+)-v_r(c_-).
\]
In particular, raw equality \(T_+=T_-\) after dividing one of the
two seed halves by five gives \(Q=5\) or \(Q=1/5\). Then
\(T_0=O(\log m)\) with no assumption on the least simple prime,
and \(L\ge(\log m-\log\log m-O(1))/\log9\).
When the adjusted ratio is \(Q=1\), the same conclusion holds
either if \(d\ne0\) or if \(p_*\) is polynomially bounded in \(m\).

## Why the low-prime quotient cannot coincide

For a threshold \(H\le H_{\rm cap}\), retain the actual rows with
\(\log(p+1)<H\) and form their signed product \(\beta\), retaining
the plus or minus sign according to the side's abundance. It has
height at most the sum of their \(\log(p+1)\) values.

If at least one row is retained, let \(p\) be the largest retained
prime. Its occurrence in \(\beta\) is exactly one signed
denominator occurrence. Every other retained \(q\) is at most
\(p-2\), so \(q+1<p\), and \(p\) does not divide its own
successor. Consequently \(v_p(\beta)=1\) or \(-1\).
The prime \(p\) is simple, so it does not divide \(T_+T_-\), and
it also does not divide the \(c_\pm\). Hence
\(\beta\ne2^dQ\). If no row is retained, \(\beta=1\);
it is still different from \(2^d Q\) whenever \(2^dQ\ne1\).
Oddness makes \(2^dQ=1\) equivalent to \(d=0\) and \(Q=1\).
The charged prime \(p_*\) ensures that the gap includes a row
in that remaining case. If \(Q=1\) with no simple rows, the
exact ratio would make
\(S_-/S_+\) a power of two, impossible for the distinct odd
numbers \(S_-\) and \(S_+\).

## Adaptive gap and elementary rational separation

Order the \(L\) uncharged logged heights below \(H_{\rm cap}\)
and append the artificial height \(H_{\rm cap}\). Start a
running budget at \(T_0\). If every next entry is at most
eight times the current budget, we have (1), since every addition
multiplies the budget by at most nine. Otherwise stop at the
first gap and call the next height \(H\) and current budget
\(T\), so \(H>8T\). A charged \(p_*\) is then below \(H\).
All omitted rows contribute at most \(2Ne^{-H}\) to the
signed log abundance. Since \(H\le H_{\rm cap}\), the signed
seed ratio supplies another \(O(e^{-H})\). Thus
\[
 \left|\log\frac{\beta}{2^dQ}\right|
 \le(2N+6)e^{-H}.
\]
On the other hand \(M=h(\beta)+h(Q)\le T\). As \(T\ge1+\log(4N+20)\), this upper bound is at most
\(\exp(-7T-1)\), giving
\(|d|\log2\le M+1\). Therefore the rational
\(\beta/(2^dQ)\ne1\) has height at most \(2M+1\). For any
positive rational \(u/v\ne1\),
\[
 \left|\log(u/v)\right|\ge\frac{|u-v|}{\max(u,v)}
                    \ge\exp(-h(u/v)).
\]
This gives a lower bound \(\exp(-2T-1)\), contrary to the
upper bound.
This proves (1).

The proof uses actual simple prime factors in the low product.
It therefore keeps its nonvanishing guarantee without bounding
receiving support, but the count in (1) is a count of rows
rather than compressed blocks. Some relation between the two
counts is needed to apply (1) to very long periodic runs.


## The least-row alternative under adjusted balance

Suppose \(Q=1\). Both forests cannot be empty. With
\(p_*=\min F\), either \(p_*\le4N\), or
\(\left|\log(\mathcal A(B_+)/\mathcal A(B_-))\right|\le N/p_*<1/4\).
For \(m\ge9\) the parameter \(z=2^{(m+1)/2}/(2^m+1)\) is less
than \(1/16\), so the signed seed ratio has log of size less than \(1/4\),
so the exact identity gives \(|d|\log2<1/2\) and thus \(d=0\).
Putting \(t=2^{(m+1)/2}\) and \(z=t/(2^m+1)\), we then get
\[
 N/p_*\ge \log\frac{1+z}{1-z}\ge 2z,\qquad
 p_*\le \frac{N(2^m+1)}{2t}.
\]
This only guarantees a simple row near the square-root seed scale.
The logarithmic growth criterion still uses the stronger input
\(b_*=\log(p_*+1)\le m^\theta\) when the adjusted ratio is one.


## Exact exclusion of adjusted balance when one side has a lone row

Assume \(Q=1\) and \(m\ge9\). Since both partial abundances lie
in \([1,2)\) and \(S_-/S_+>4/5\), the exact relation restricts
\(d\) to \(0,1\): a negative \(d\) would give a ratio below
\(1/2\), and \(d\ge2\) would give a ratio above \(2\).

Every odd prime factor of \(2^{2m}+1\) is \(1\bmod4\). Indeed
the order of \(2\) modulo it has 2-adic valuation two.
Therefore a half with one simple row has cost one, because that
row is a seed factor and its successor has valuation one at 2.
A half with no simple row costs zero. If either half has at most
one row and \(d=1\), the positive half has cost at most two and
hence at most two rows. Its abundance is at most
\((4/3)(6/5)=8/5\), whereas the exact ratio requires more than
\(8/5\). If \(d=0\), both halves have at most one row. The cases
with an empty half fail by comparing dyadic valuations in the
abundance ratio, or by \(S_+\ne S_-\) if both are empty.

With exactly one row per half, write \(S_+=Up\) and \(S_-=Vq\)
with odd, coprime \(U,V\). The identity at \(d=0,Q=1\) is
\[
 S_+(1+1/p)=S_-(1+1/q),\qquad V-U=\Delta=S_+-S_-
                  =2^{(m+3)/2}.
\]
As \(8S_\pm=\Delta^2\pm4\Delta+8\), reduction modulo \(U,V\) gives
\[
 U\mid V^2+4V+8,\qquad V\mid U^2+4U+8.
\]
Thus
\[
 U^2+V^2+4(U+V)+8=kUV
\]
for a positive integer \(k\). For any pair in this equation order
it by \(U\le V\). The Vieta move
\(V'=(U^2+4U+8)/V\) preserves the equation and gives a positive odd
integer coprime to \(U\), since a common divisor would divide 8.
If \(V>U+4+8/U\), then \(V'<U\), so reordering decreases the
maximum. In a terminal pair \(V-U\le4+8/U\). If \(U=1\) the
only possibilities are \(V=1,13\), both giving \(k=18\).
If \(U=3\), then \(V=5,7,9\), none dividing 29. If \(U\ge5\)
the only positive differences are two or four, and
\(U\mid20\) or \(U\mid40\) forces \(U=5\); neither \(V=7\)
nor \(V=9\) divides 53. Equal coprime coordinates are both one.
Thus \(k=18\) for the initial pair.

Substituting \(V=U+\Delta\) gives
\[
 8(U-1)(2U+1)=\Delta(\Delta+4-16U).
\]
If \(U=1\), this forces \(\Delta=12\), impossible. If \(U>1\),
positivity gives \(U<(\Delta+4)/16\). Since
\(\Delta\) is a power of two divisible by eight,
\(\Delta+4-16U\equiv4\bmod8\), so the same equation gives
\(v_2(U-1)=v_2(\Delta)-1\), contradicting that upper bound.
Adjusted balance therefore requires at least two simple rows on
each half, with no restriction on receiving support.

## Signed Pratt multiplicities

For an odd prime \(r\), define the completely additive weight by
\(W_r(2)=0\) and \(W_r(p)=[p=r]+W_r(p+1)\) at odd primes \(p\),
and extend to positive rationals by subtraction. Apply it to
each cut and cancel the simple-row increments. This gives
\[
 W_r(S_+)-W_r(S_-)
   =W_r(Q)+[r\in B_+]-[r\in B_-].
\]
In particular \(Q=1\) requires every signed multiplicity difference
to be in \(\{-1,0,1\}\). The positive and negative supports specify
the only possible two simple forests' vertex sets independently
of how many repeated primes receive payments. The largest prime
factor across both \(S_\pm\) must then be simple with multiplicity
one because the signed factors are coprime and every odd Pratt
descendant of a prime is smaller.

The [exact replay](erdos1052-split-layer-paired-ratio-replay.py)
checks all 17 odd prime indices through 61 for the phase with one
initial five removed. Fifteen fail the signed Pratt multiplicity
condition, and the other two put the simple prime 5 into one of
the two vertex sets despite its initial-layer receipt. This is a
finite audit of adjusted balance. The same replay checks the
finite terminal list for the Vieta descent.

More generally, put \(\Delta_r=W_r(S_+)-W_r(S_-)\) and write
\(Q=N_Q/D_Q\) in lowest terms. For any plus-Pratt antichain
\(\mathcal E\) of odd primes,
\[
 \prod_{r\in\mathcal E}r^{(\Delta_r-1)_+}\le N_Q,\qquad
 \prod_{r\in\mathcal E}r^{(-\Delta_r-1)_+}\le D_Q,
\]
where \(t_+=\max(t,0)\). Indeed the cut identity bounds each
positive excess by \(W_r(N_Q)\) and each negative excess by
\(W_r(D_Q)\). For an antichain the additive weight
\(\sum_{r\in\mathcal E}W_r(k)\log r\) is at most \(\log k\):
at a prime in the antichain it is exactly its logarithm, and
at every other odd prime it is the weight of the smaller odd
part of its successor. Induction and additivity prove the
inequality. Each dyadic band is an antichain because an odd
successor is smaller than its predecessor's dyadic band.
Thus a mandatory imbalance lower bound can be computed
directly from the two signed seed factors. At a prime known
to lie in neither forest, such as the initially supplied 5,
one can omit the allowance of one for that prime.
