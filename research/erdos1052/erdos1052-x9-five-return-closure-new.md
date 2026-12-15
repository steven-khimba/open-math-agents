# Forced five-layers either spend cost or return through the five SCC

Keep the saturated both-odd phase of
[the repeated-five phase theorem](erdos1052-x9-repeated-five-phase-propagation-new.md).
Thus the stopped complement at \(X=9\) is \(\{3^2\}\), the row
\(5^e\) belongs to the stopped system, \(a\) and \(e\) are odd,
\(3\nmid ae\), and the binary origin together with \(5^e\) supplies
the two copies in the column at base 3. No other odd row may supply 3.

Suppose \(e\) has a prime divisor congruent to \(2\bmod3\). Let \(r\)
be the largest such prime and put

\[
 h=v_r(e).
\]

The preceding theorem supplies distinct primes \(q_1,\ldots,q_h\) such
that

\[
 q_j\mid5^e+1,\qquad
 q_j\equiv2\pmod3,\qquad
 q_j\ge2r^j+1,                                      \tag{1}
\]

each with odd valuation

\[
 w_j:=v_{q_j}(5^e+1).
\]

Every physical row at \(q_j\) has even exponent and dyadic cost one.
Define

\[
 Q=\prod_{j=1}^h q_j^{w_j},\qquad
 W=\log_2Q,
\]

and

\[
 L(h,r)=\sum_{j=1}^h\log_2(2r^j+1).
\]

Then

\[
 W\ge L(h,r)>
 h+\frac{h(h+1)}2\log_2r.                            \tag{2}
\]

The new conclusion is an exact cost-return alternative:

\[
 \boxed{W<C_K+u\log_2 5,}                            \tag{3}
\]

where \(K\) is the forward closure defined below, \(C_K\) is its total
dyadic cost, and \(5^u\) is its complete exterior odd output. Moreover

\[
 C_K\le a-1,\qquad 0\le u\le e-1.                   \tag{4}
\]

Consequently:

1. if the forced layers do not return to base 5, then
   \[
   \boxed{
   L(h,r)\le W<a-1,
   }                                                  \tag{5}
   \]
   and in particular \(h=O(\sqrt{a/\log r})\);
2. if \(L(h,r)\ge a-1\), then \(u>0\), and the row at 5 lies in the
   same strongly connected component as at least one forced row
   \(q_j^{e_{q_j}}\);
3. quantitatively,
   \[
   \boxed{
   u>\frac{W-(a-1)}{\log_2 5}
    \ge\frac{L(h,r)-(a-1)}{\log_2 5}
   }                                                  \tag{6}
   \]
   whenever the right side is positive.

Thus a high \(r\)-adic multiplicity in \(e\) cannot be hidden merely by
making all forced recipients even. It must either consume a quadratic
amount of dyadic-cost scale or create explicit recurrence through the
row at 5.

The preceding phase theorem stopped after proving that every \(q_j\)
needs an additional supplier. The present argument instead follows all
descendants and uses their exact physical cut. It is also compatible
with the finite reciprocal blocks in
[the singleton-block note](erdos1052-x9-singleton-internal-blocks-new.md):
those blocks show that recurrence through 5 is a genuine escape, whereas
(5) identifies when that escape becomes compulsory in the saturated
both-odd phase.

## The closure stopped only at base 5

Start with the physical rows at \(q_1,\ldots,q_h\). Recursively include
every physical recipient of every included row, except that an edge into
the row at base 5 is stopped and recorded as exterior output. Call the
resulting finite set \(K\).

There are no other exterior odd outputs. Indeed, a row at a base
\(p\equiv1\pmod3\) never supplies 3, while a row at a base
\(p\equiv2\pmod3\) supplies 3 only when its physical exponent is odd.
In the saturated phase the latter possibility is forbidden for every
base other than 5. Since the construction stops before entering the row
at 5, no row in \(K\) supplies the physical row \(3^2\).

Nor can the closure enter a simple row of the binary forest. Such a
simple column already receives its unique incoming copy from the binary
origin or its forest parent. An additional incoming edge from \(K\)
would exceed its physical exponent one. Every recipient other than the
rows at bases 3 and 5 is therefore included in \(K\), while base 3 is
unreachable. Hence the complete exterior odd output is exactly

\[
 O_K=5^u                                               \tag{8}
\]

for an integer \(u\ge0\).

The row at \(5^e\) lies outside \(K\), and it directly supplies
\(q_j^{w_j}\) for every \(j\). Thus

\[
 Q\mid I_K,                                           \tag{9}
\]

where \(I_K\) is the complete exterior odd input to \(K\). The exact
physical-cut identity is

\[
 I_K A_K=2^{C_K}5^u.                                 \tag{10}
\]

Since the nonempty closure has \(A_K>1\), equations (9)--(10) give

\[
 W\le\log_2I_K
   =C_K+u\log_2 5-\log_2A_K
   <C_K+u\log_2 5,
\]

which proves (3).

The complete odd-row dyadic cost is \(a+1\). The closure omits the rows
\(3^2\) and \(5^e\), each of which costs one in this phase, so
\(C_K\le a-1\). Also \(3^2+1=2\cdot5\) already supplies one of the
\(e\) copies received at base 5. Joint column capacity therefore gives
\(u\le e-1\). This proves (4), and (5)--(6) follow immediately from
(2)--(4).

Finally suppose \(u>0\). Some row in \(K\) has an edge to base 5. By
construction that row is reachable from at least one seed \(q_j\).
Conversely \(5^e\) has the direct edge \(5\to q_j\). Hence

\[
 5\longrightarrow q_j\longrightarrow\cdots
   \longrightarrow5
\]

is a directed cycle, proving the SCC assertion.

## A finite arithmetic illustration

For \(e=25\), one has \(r=5\) and \(h=2\). The two layers admit the
choices

\[
 q_1=521,\qquad q_2=1901.
\]

Both are prime, they are \(2\bmod3\), their orders for the base 5 are
10 and 50 respectively, and

\[
 v_{521}(5^{25}+1)=v_{1901}(5^{25}+1)=1.
\]

Thus any embedding in the saturated phase would make both physical rows
even and place their complete forward closure under (3). This is only
an illustration of the necessary arithmetic; no unitary perfect number
with \(e=25\) is asserted.

## Scope

The theorem does not exclude the SCC alternative. A large closure may
spend nearly all available dyadic cost, and a returning descendant may
send many copies to base 5. The bound \(u\le e-1\) is too large to
contradict (6) in general because \(e\) can be much larger than
\(h^2\log r\). The result is therefore a rigorous localisation of the
escape: beyond the square-root range in (5), recurrence through the
specific row at 5 is compulsory. It is not a bound on \(a\) and not a
solution of the repeated-five singleton.
