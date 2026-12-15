# Exterior width forced by bounded-height receiver supply

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be unitary perfect, let \(S=2^a+1\), and let \(F\) be the actual simple
binary forest, stopped at repeated odd bases. Write \(D_1\) for the odd
transfer to repeated bases supplied by rows of \(F\), excluding direct
transfer from \(S\). Let \(D_0\) be that direct transfer, so the complete
binary transfer is \(D=D_0D_1\).

Fix any repeated odd prime \(q\). The prime \(q\) is allowed to vary with
the unitary perfect number. For every simple row \(x\in F\) which supplies
\(q\), put

\[
 h_x=v_q(x+1),
 \qquad
 T_q=v_q(D_1)=\sum_{x:\,h_x>0}h_x.                  \tag{1}
\]

If \(T_q>0\), define

\[
 H_q=\max_{x:\,h_x>0}h_x.                           \tag{2}
\]

The case \(T_q=0\) is vacuous. Let \(t_{\rm ext}^{(1)}\) denote the number
of exterior simple odd bases of \(N\), namely the primes \(r\nmid S\) with
\(e_r=1\). Finally set

\[
 L_q(a)=\max\{n\ge0:q^n n!\le2^a+1\}.              \tag{3}
\]

Then the following pointwise bound holds without any restriction on the
depth, width, or topology of the binary forest:

\[
 \boxed{
 T_q\le H_q\bigl(t_{\rm ext}^{(1)}+L_q(a)\bigr).
 }                                                     \tag{4}
\]

Equivalently,

\[
 \boxed{
 t_{\rm ext}^{(1)}\ge \frac{T_q}{H_q}-L_q(a).
 }                                                     \tag{5}
\]

This is the exterior-width specialisation of the terminal-support bound in
[`erdos1052-q-terminal-hybrid-new.md`](erdos1052-q-terminal-hybrid-new.md).
The point added here is that its simple-support parameter is automatically
bounded by the **global physical exterior width**.

## Proof

For each \(q\)-supplier row, write

\[
 x+1=2^{c_x}q^{h_x}u_x,
 \qquad c_x\ge1,\quad q\nmid u_x.                    \tag{6}
\]

Let \(K_q\) be the union of the simple prime divisors of the cofactors
\(u_x\), and put \(s_q=|K_q|\). Thus \(K_q\) is precisely the set of
simple children emitted by the \(q\)-supplier rows.

Every prime \(r\in K_q\) is exterior. Indeed, its parent row already
supplies one copy of \(r\). If \(r\mid S\) as well, the binary group would
supply another copy. Exact odd-prime valuation balance in
\(\sigma^*(N)=2N\) would then give \(e_r\ge2\), contrary to \(r\) being a
simple base. Consequently

\[
 s_q\le t_{\rm ext}^{(1)}.                           \tag{7}
\]

Split the \(q\)-supplier rows into nonterminal and terminal rows of \(F\).
Choose one simple child from each nonterminal supplier. Simple columns
have unique physical suppliers, so the chosen children are distinct.
Hence there are at most \(s_q\) nonterminal suppliers.

The terminal suppliers form an antichain. If there are \(n\) of them,
the binary-antichain spacing argument gives

\[
 q^n n!\le\prod_{x\text{ terminal supplier}}x\le S. \tag{8}
\]

Thus \(n\le L_q(a)\). There are at most
\(s_q+L_q(a)\) supplier sites in total, and every site contributes at most
\(H_q\) copies. Therefore

\[
 T_q\le H_q\bigl(s_q+L_q(a)\bigr)
     \le H_q\bigl(t_{\rm ext}^{(1)}+L_q(a)\bigr),
\]

which proves (4)--(5).

## Uniform size of the terminal allowance

The definition immediately gives

\[
 L_q(a)\le\frac{a+1}{\log_2q},                       \tag{9}
\]

because \(q^n\le2^a+1<2^{a+1}\). More importantly for bounded-height
applications, every odd \(q\) satisfies

\[
 L_q(a)\le L_3(a)=O\!\left(\frac a{\log a}\right)=o(a), \tag{10}
\]

by monotonicity in \(q\) and Stirling's bound for \(n!\). The estimate is
therefore uniform even when the receiver prime moves.

Suppose along an unbounded sequence there are receiver primes \(q=q(a)\)
such that, for fixed \(\delta>0\),

\[
 T_q\ge\delta a.                                     \tag{11}
\]

If \(H_q\le H\) for a fixed constant \(H\), then (5) and (10) give

\[
 \boxed{
 t_{\rm ext}^{(1)}
 \ge\left(\frac\delta H-o(1)\right)a.
 }                                                     \tag{12}
\]

Thus bounded-height linear transfer to either a fixed or a moving receiver
forces linear exterior simple width. Conversely, if
\(t_{\rm ext}^{(1)}=o(a)\), then every receiver carrying a fixed positive
fraction of the indirect valuation copies must satisfy

\[
 H_q\ge
 \frac{\delta a}{t_{\rm ext}^{(1)}+L_q(a)}
 \longrightarrow\infty.                              \tag{13}
\]

For the fixed-small-receiver branch of
[`erdos1052-seed-linear-scale-frontier-new.md`](erdos1052-seed-linear-scale-frontier-new.md),
(12)--(13) reduce the escape to linear exterior width or an increasingly
concentrated \(q\)-adic payment at one physical site.

There is also a global multiplicity consequence. Consider a sequence with
\(a\to\infty\), and define \(H_q=0\) whenever \(q\) is not a repeated
base or no simple binary-forest row supplies it. Assume

\[
 t_{\rm ext}^{(1)}=o\!\left(\frac a{\log a}\right)   \tag{14}
\]

and, for every **fixed** odd prime \(q\),

\[
 H_q=o(\log a).                                      \tag{15}
\]

Then

\[
 \boxed{\Omega(D)=o(a).}                             \tag{16}
\]

Indeed, otherwise pass to a subsequence on which
\(\Omega(D)\ge\delta a\) for some fixed \(\delta>0\). The direct seed
transfer has multiplicity \(o(a)\) by the unconditional seed-multiplicity
bound, so \(\Omega(D_1)\ge\delta a/2\) eventually. Choose a fixed cutoff
\(Q\) so large that

\[
 \frac{\log2}{\log Q}<\frac\delta8.
\]

Since \(D_1<2^{a+1}\), primes above \(Q\) account for fewer than
\(\delta a/4\) valuation copies for all sufficiently large terms. The
fixed finite set of odd primes at most \(Q\) therefore receives at least
\(\delta a/4\) indirect copies. Passing to a further subsequence fixes one
prime \(q\le Q\) for which \(T_q\ge c_\delta a\). But for this fixed
\(q\), equations (4), (10), (14), and (15) give

\[
 T_q
 \le H_q\bigl(t_{\rm ext}^{(1)}+L_q(a)\bigr)
 =o(\log a)\,O\!\left(\frac a{\log a}\right)
 =o(a),
\]

a contradiction. The quantifier in (15) is pointwise over fixed primes;
no uniform height bound over all moving receiver primes is assumed.
Conclusion (16) controls only transfer multiplicity. It does not imply
\(\log D=o(a)\), because a sublinear number of moving prime factors can
still have macroscopic logarithmic mass.

## The charged seed layer behind a high site

Choose a supplier \(x\) at height \(H_q\), and let \(z\) be the simple
seed-root ancestor of its tree. Put

\[
 d=\frac{\operatorname{ord}_z(2)}2.
\]

Then \(d\mid a\), \(a/d\) is odd, and \(z\mid2^d+1\). Along a simple
tree every parent is larger than its child, while (6) at \(x\) gives
\(x\ge2q^{H_q}-1\). Hence

\[
 2q^{H_q}-1\le x\le z\le2^d+1,
\]

so \(2^d\ge2(q^{H_q}-1)>q^{H_q}\) and therefore

\[
 d>H_q\log_2q.                                       \tag{17}
\]

Combining (4) and (17) yields the co-index estimate

\[
 \boxed{
 \frac ad
 <\frac{a\bigl(t_{\rm ext}^{(1)}+L_q(a)\bigr)}
          {T_q\log_2q}.
 }                                                     \tag{18}
\]

Thus linear receiver funding together with sublinear exterior simple width
forces the seed half-order \(d\) to tend to infinity, equivalently
\(a/d=o(a)\). This does not force \(d\) to be comparable with \(a\):
even logarithmic growth of \(d\) gives a sublinear co-index. Bounded odd
co-index, including \(a/d=1\), also remains arithmetically permitted.

## Limitation

The comparison is unconditional, but it does not close
`Erdos1052.erdos_1052.R3.H2`. Neither linear exterior simple width nor an
unbounded site height is presently excluded. In particular one terminal
row with \(q^{H_q}\mid x+1\) can carry a macroscopic part of the transfer
while using only one physical supplier. The antichain factorial term then
has no leverage.

The sublinear multiplicity of the binary seed also does not bound
\(t_{\rm ext}^{(1)}\): one seed root can have a large descendant tree with
many exterior simple children. Therefore (4) is a global receiver-width
cut, not a uniform bound for \(a\). Closing the remaining alternatives
requires either a bound on exterior width, further control of charged
seed layers after residual completion, or new arithmetic control of
high-power terminal payments.
