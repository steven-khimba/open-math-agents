# A binary-weight bound for odd-index transfers

Let \(a=v_2(N)\) for a unitary perfect number, \(a\) even
with an odd prime divisor \(\ell\). Write \(M=2^{v_2(a)}\)
and choose \(1\le j\le v_\ell(a)\). Set
\[
a'=\frac{a}{\ell^{v_\ell(a)-j+1}},\quad X=2^{a'},
\quad Q=M\ell^j,\quad m=a/a'.
\]
Call an odd row high if its base is 1 modulo \(2Q\)
and does not divide the old seed \(X+1\).
Let \(D\) be the odd product paid by high rows to
low ones, \(I\) the odd product paid back, and \(R\)
the high-to-high odd product whose recipients are
repeated bases. Every product includes multiplicities.

For any sequence of such solutions with \(a\to\infty\)
and \(\log_2 I\le a/10\), one has
\[
\log_2(DR)\ \ge\ (1-o(1))\log_2 a\,\log_2(Q+1).
\]
In particular, at the top odd layer for a fixed remaining
odd index, the right side is \((1-o(1))(\log_2 a)^2\).
There is no bound on the number, sizes, or exponents
of the repeated high rows.

## The high seed and the forest of simple rows

Write \(F=(X^m+1)/(X+1)\). A seed prime not dividing
\(X+1\) has order for 2 with dyadic part \(2M\) and
odd part divisible by \(\ell^j\), so is high. LTE
at the old seed primes shows that their only extra
factor at \(a\) is \(\ell^c\), where \(c=v_\ell(m)\)
if \(\ell\mid X+1\) and \(c=0\) otherwise. Thus the
actual binary input to high rows is \(S_H=F/\ell^c\).

Cut every high edge into a repeated base, keeping
those payments in \(R\). Each remaining simple row
has at most one parent, since its total valuation
is one. Edges between simple rows strictly decrease
the base. The high rows now form a forest, with full
repeated rows and externally paid simple rows at its
roots. Their product is
\[
T=S_H I R
\]
by valuation balance at these roots.
For each row \(v\), let \(E_v\) be the product of its
odd outputs to low or repeated high rows. Hence
\(\prod_v E_v=DR\). Its dyadic cost is one, so for
its full value \(x_v\),
\[
x_v=2 E_v\prod_{w\text{ child of }v} x_w-1 .
\]
Each \(E_v\) is 1 modulo \(Q\): the full odd
successor and the removed simple-child primes are all
1 modulo \(Q\). In particular, if \(B\) rows have
\(E_v>1\), then \(B\le\log_2(DR)/\log_2(Q+1)\).

Put \(\delta_v=E_v-1\) and treat just the nonzero
\(\delta_v\) as formal variables. The recurrence for
\(x_v-1\) multiplies the product of \(1+\delta_v\)
and the child factors \(1+(x_w-1)\), subtracts its
constant term, and doubles the result. Variables
at different child subtrees are disjoint. Thus each
nonempty subset of variables gives at most one
monomial, with coefficient a power of 2. Multiplying
the root factors and subtracting one preserves this
property. Every evaluated monomial before its dyadic
shift has value at most \(DR\). If \(w_2\) is binary
Hamming weight and \(L=\log_2(DR)\), subadditivity
under addition gives
\[
w_2(T-1)\le (2^B-1)(\lfloor L\rfloor+1).
\]
The same expansion and submultiplicativity give the
separate bound \(w_2(T-1)\le\prod_{v:E_v>1}
(1+w_2(E_v-1))-1\), useful if the exit factors have
small binary weight.

## A lower bound from the alternating digits

Write \(W=IR\). If \(1\le W\le X\), the base-\(X\)
digits of \(FW-1\), from low to high, alternate
between \(W-1\) and \(X-W\), ending at \(W-1\).
Each pair consists of bitwise complements in
\(a'\) bits, so
\[
w_2(FW-1)=(a-a')/2+w_2(W-1).
\]
Also \(FW-1=\ell^c(T-1)+(\ell^c-1)\).
Binary weight is submultiplicative under multiplication,
so the right side has weight at most
\(w_2(\ell^c)w_2(T-1)+w_2(\ell^c-1)\).
These give an exact finite inequality whenever \(W\le X\).

For larger \(W\), note that \(\gcd(W,X+1)=1\) since
all its receiving bases are high. Write
\(W=(X+1)U+V\) with \(1\le V\le X\).
Then \(FW-1=2^a U+(FV-1)+U\), where \(FV-1\)
has the complementary digits just described.
If \(U>0\) has \(s\) base-\(X\) digits, adding it
changes only the first \(s+2\) digits: a carry
beyond its own digits stops after at most one
digit equal to \(X-1\), because the next digit
is that digit's complement. The term \(2^a U\)
does not change any lower digits. Thus the unchanged
pairs give
\[
w_2(FW-1)\ge (a-a')/2-a'\lceil(s+2)/2\rceil
             \ge (a-\log_2 U-5a')/2 .
\]
A negative right side is harmless.

To derive the stated asymptotic, suppose that
\(L\le (1-\eta)\log_2 a\log_2(Q+1)\) for a fixed
\(\eta>0\) along a subsequence. Then \(L=O(\log^2 a)\)
and \(\log_2 W\le a/10+O(\log^2 a)\).
When \(m=3\) or \(5\) this ensures \(W<X\).
When \(m\ge7\), the carry estimate with \(U\le W\)
still gives \(w_2(FW-1)=\Omega(a)\).
Since \(\ell^c\le m\le a\), it follows that
\(w_2(T-1)=\Omega(a/\log a)\). But the forest
upper bound is \(O(a^{1-\eta}\log^2 a)\), a
contradiction. Thus either payments to low rows
or internal payments to repeats must spend the
stated logarithmic budget when return from low is modest.
