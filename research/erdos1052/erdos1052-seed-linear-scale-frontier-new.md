# A linear-scale frontier from sublinear seed multiplicity

This note records an unconditional asymptotic frontier for the actual binary
simple forest of a unitary perfect number.  It combines the sublinear seed
multiplicity bound with the exact binary dyadic balance and elementary forest
incidence.  It does **not** exclude any of the resulting alternatives and does
not prove a uniform bound for the binary exponent.

Let

\[
 N_i=2^{a_i}\prod_{p\text{ odd}}p^{e_{p,i}}
\]

be a sequence of unitary perfect numbers with `a_i -> infinity`.  Suppress the
index `i` below.  Put `S=2^a+1`.  Let `F` be the actual simple binary forest,
stopped at repeated odd bases, and let `D=D_0D_1` be its odd transfer: `D_0`
is supplied directly by `S`, while `D_1` is supplied by rows of `F`.  Write

\[
 J=\Omega(D),\quad J_0=\Omega(D_0),\quad J_1=\Omega(D_1),
\]

and put

\[
 C=\sum_{x\in F}v_2(x+1),\qquad V=|F|.
\]

Let `r` be the number of simple seed roots, `M` the number of Mersenne-prime
rows in `F`, and

\[
 B=\sum_{x\in F:\,\Omega_o(x+1)>0}
       \bigl(\Omega_o(x+1)-1\bigr).
\]

The seed-multiplicity bound in
`erdos1052-seed-sublinear-multiplicity-new.md` and the exact Pratt identity
give, uniformly along the sequence,

\[
 \Omega_o(S)=o(a),\quad J_0=o(a),\quad r=o(a),\quad
 M=o(a),\quad |B-J|=o(a).                              \tag{1}
\]

The exact residual dyadic balance is

\[
 a+1=C+b,\qquad b=\lceil\log_2D\rceil,                \tag{2}
\]

with `b=0` when `D=1`.

## The four alternatives

After passing to a subsequence, at least one of the following holds.

1. **A fixed small receiver absorbs linear transfer.**  There are an odd
   prime `q` and a constant `c>0`, both fixed on the subsequence, such that

   \[
    v_q(D_1)\ge ca.                                    \tag{3}
   \]

2. **The transfer contains a giant moving prime.**  One has
   `J=o(a)` and `C=o(a)`.  In particular `J>=1` eventually.  If `P` is the
   largest prime divisor of `D`, then

   \[
    \log_2P>\frac{a-C}{J}\longrightarrow\infty.       \tag{4}
   \]

3. **One simple row has unbounded dyadic cost.**  One has `J=o(a)`, and

   \[
    \max_{x\in F}v_2(x+1)\longrightarrow\infty.       \tag{5}
   \]

4. **There is a long pure unary uncharged run.**  One has `J=o(a)`, and
   `F` contains a directed path of length tending to infinity on which every
   row `x` has exactly one simple child `y`, no repeated odd output, and hence

   \[
    x+1=2^{v_2(x+1)}y.                                \tag{6}
   \]

The alternatives describe subsequential escape regimes.  They are not
asserted to be logically disjoint without the choices made in the proof.

## Proof

If `J/a` does not tend to zero, pass to a subsequence and choose `delta>0`
such that

\[
 J\ge\delta a.                                        \tag{7}
\]

By (1), `J_1>=delta a/2` eventually.  Choose a fixed `Q>3` such that

\[
 \frac{\log2}{\log Q}<\frac\delta8.
\]

Equation (2) gives `D<2^(a+1)`: if `D>1`, its oddness and
`ceil(log_2 D)<=a+1` even give `D<2^(a+1)`, while `D=1` is immediate.
Therefore

\[
 \Omega((D_1)_{>Q})
 \le\frac{\log D_1}{\log Q}
 <\frac{(a+1)\log2}{\log Q}
 <\frac{\delta a}{4}                                  \tag{8}
\]

for all sufficiently large members.  At least `delta a/4` copies of `D_1`
are consequently supported on the fixed finite set of odd primes at most
`Q`.  In each member, one of those primes receives at least

\[
 \frac{\delta a}{4\pi_o(Q)}
\]

copies, where `pi_o(Q)` is their number.  A further infinite subsequence
fixes that prime, proving (3).  Notice that this conclusion concerns the
indirect transfer `D_1`; the sublinear direct multiplicity `J_0` has already
been removed.

It remains to consider a subsequence on which

\[
 J=o(a).                                                \tag{9}
\]

First suppose `C=o(a)`.  By (2), `b=a+1-C` tends to infinity, so `D>1`
and therefore `J>=1` eventually.  From the definition of the ceiling,

\[
 \log_2D>b-1=a-C.
\]

Every one of the `J` prime-factor copies of `D` is at most its largest
prime divisor `P`, so `D<=P^J`.  This proves (4), including the asserted
limit because `(a-C)/J -> infinity`.  The `J=0` edge cannot occur on this
tail: it would give `D=1`, `b=0`, and then (2) would say `C=a+1`, contrary
to `C=o(a)`.

Otherwise pass to a further subsequence on which, for some fixed
`epsilon>0`,

\[
 C\ge\epsilon a.                                      \tag{10}
\]

If `V=o(a)`, then `V>0` by (10), and averaging the `V` positive row costs
gives

\[
 \max_{x\in F}v_2(x+1)\ge C/V\longrightarrow\infty,
\]

which is (5).

The final case has, after another subsequence, `V>=eta a` for some fixed
`eta>0`.  Equation (1) and (9) give

\[
 B=o(a),\qquad r=o(a),\qquad M=o(a).                  \tag{11}
\]

For `x in F`, let `s_x` be its number of simple children and let
`j_x` be the number of repeated-output prime copies in `x+1`.  Call a row
*ordinary* when `s_x=1` and `j_x=0`.  The nonordinary rows are sparse:

* at most `J` rows have `j_x>0`;
* at most `B` uncharged rows have `s_x>=2`, because each contributes at
  least one to `B`;
* an uncharged row with `s_x=0` is a Mersenne row, so there are `M` of
  them.

Thus the number of nonordinary rows is at most `J+B+M=o(a)`.  Moreover,
the total number of simple edges leaving nonordinary rows is at most
`2B`: for a charged row, `s_x<=s_x+j_x-1`, its contribution to `B`, while
for an uncharged fork, `s_x=(s_x-1)+1` and the number of such forks is at
most their total contribution to `B`.

Delete the nonordinary rows.  The remaining components are directed paths
of ordinary rows.  Each maximal path begins either at one of the `r` roots
or at a simple child of a nonordinary row.  Hence there are at most
`r+2B=o(a)` such paths.  They contain

\[
 V-o(a)\ge\eta a-o(a)
\]

rows altogether.  One path therefore has length tending to infinity,
and its row equations have the form (6).  This proves the fourth
alternative and completes the frontier.

More quantitatively, the seed estimate gives `r=O(a/log a)` and
`B<=J+O(a/log a)`; also `M=O(sqrt a)`. Thus, for fixed `eta>0`, the
same counting gives a pure-run length

\[
 L\gg_\eta\frac{a}{J+a/\log a}.                       \tag{12}
\]

For example, `J=O(a/log a)` forces a run of length `Omega(log a)`.
The constant in (12) is independent of the particular number, but the
bound does not rule out such a run.

## Why this is not yet a contradiction

The exact binary-forest abundance equation does not presently exclude any
of the four regimes.  A high-power payment `q^h | x+1` can be carried by a
row whose individual abundance tends to one.  A giant transfer prime and a
high-cost row can likewise be abundance-negligible.  Long pure unary paths
have telescoping abundance, and certified finite Pratt packets show that
large dyadic cost can coexist with very small abundance.

Consequently (3)--(6) identify four concrete escape mechanisms rather than
prove that none occurs.  Closing `Erdos1052.erdos_1052.R3.H2` requires an
additional global theorem excluding at least one surviving mechanism in
every branch: residual export or closure for (3), moving-receiver control
for (4), high-cost order constraints for (5), or a uniform pure-chain
obstruction for (6).
