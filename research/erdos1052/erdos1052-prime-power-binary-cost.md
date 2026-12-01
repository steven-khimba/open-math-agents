# A quantitative dyadic cost for a fixed prime-power transfer

Fix an odd prime \(q\). If the binary transfer is a power of
\(q\), write \(a=v_2(n)\) and \(B=C_{2^a}\), the total dyadic
cost of the simple descendants assigned to the binary group.
For sufficiently large \(a\),
\[
 B\ \ge\ \log_2\log a-\log_2\log\log a-O_q(1).
\]
The exponents in the transfer and the repeated bases outside
this group are arbitrary.

Use the [signed expansion of the binary successors](erdos1052-s-unit-binary-cost.md#expanding-the-actual-successors).
It expresses \(2^a+1\) as at most \(2^B\) signed terms, each
with absolute value dividing \(2^BD_{2^a}\). Subtract 1 and
\(2^a\), and choose a minimal vanishing subcollection containing
\(-2^a\). Group the other selected terms by their powers of
\(q\), giving
\[
  2^a=\sum_{i=1}^{t} c_iq^{d_i},\qquad
  d_1>\cdots>d_t=0,\qquad
  1\le t\le 2^B+1,\qquad
  1\le |c_i|\le M:=(2^B+1)2^B .
\]
Every coefficient is nonzero by minimality, and the least
exponent is zero since \(q\) does not divide \(2^a\). No
nonempty proper subsum on the right vanishes. The binary
group abundance is at most 2, so
\(D_{2^a}\le 2^{a+1}\). In particular all \(d_i\) are
\(O_q(a)\). The triangle inequality also gives
\[
  a\log 2\ \le\ d_1\log q+\log(tM).
\]

For each \(i<t\), set \(S_i=\sum_{j\le i}c_jq^{d_j}=q^{d_i}U_i\)
and \(\Delta_i=d_i-d_{i+1}\). Here \(U_i\) is a nonzero
integer with
\[
   \log |U_i|\ \le\ \log(tM)+(d_1-d_i)\log q.
\]
If \(\Delta_i\le \log_q(2tM)\), the bound
\[
 \Delta_i\ \ll_q\ (1+\log a)(B+1+d_1-d_i)
 \tag{1}
\]
holds immediately. Otherwise the remaining sum has absolute
value at most \(tM q^{d_{i+1}}<q^{d_i}/2\le |S_i|/2\).
Since \(S_i\) plus the remaining sum equals \(2^a>0\),
this forces \(S_i>0\) and \(U_i>0\). The remainder is
nonzero by minimality. Thus
\[
  0<\left|\frac{2^a}{q^{d_i}U_i}-1\right|
   \le tM q^{-\Delta_i}<1/2.
\]
Take the real logarithm of the positive ratio.
[Matveev's Corollary 2.3](https://www.mathnet.ru/eng/im314)
bounds the logarithm of the absolute value of this nonzero
linear form in \(\log 2,\log q,\log U_i\) from below by
\[
  -O_q\!\bigl((1+\log a)(1+\log U_i)\bigr).
\]
The logarithm of 1 can be omitted if \(U_i=1\). The coefficients
in the form have size \(O_q(a)\), and \(U_i\) is a positive
rational integer. The mean-value bound on the real logarithm
gives the upper bound \(2tM q^{-\Delta_i}\) for the absolute
value of the linear form, hence (1) follows in the large-gap
case as well.

Writing \(d_1-d_{i+1}=(d_1-d_i)+\Delta_i\) and iterating (1)
from \(i=1\) through \(t-1\) gives
\[
  d_1\ \le\ (B+1)\bigl(K_q(1+\log a)\bigr)^{t-1}
\]
for a constant \(K_q\ge1\). Combining this with the bound on
\(a\log 2\) and taking logarithms yields
\[
  \log a\ \ll_q\ 1+\log(B+1)+(t-1)\log\log a
  \ \ll_q\ 2^B\log\log a .
\]
This proves the claimed lower bound on \(B\).
