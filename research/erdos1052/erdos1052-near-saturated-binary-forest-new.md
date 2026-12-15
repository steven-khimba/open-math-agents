# Near-saturated binary forests contain long unit-cost runs

Let

\[
 S=2^a+1
\]

be the binary seed of a unitary perfect number, and let `F` be its actual
simple binary forest, stopped at repeated odd bases.  Write

\[
 V=|F|,
 \qquad C=\sum_{p\in F}v_2(p+1),                    \tag{1}
\]

let `D` be the complete odd transfer from the binary group to repeated
odd bases, and put

\[
 b=\lceil\log_2D\rceil,
 \qquad J=\Omega(D).
\]

The exact residual dyadic balance is

\[
 a+1=C+b.                                            \tag{2}
\]

This note first records an unconditional path-cover consequence of the
binary antichain bound.  It then shows that the stronger hypothesis

\[
 \Delta:=a+1-V=o(a)                                  \tag{3}
\]

forces a long run of ordinary rows of dyadic cost one.  The resulting
endpoint congruences are restrictive but do not currently give a uniform
contradiction.

## Width and a long path of controlled average cost

For `n>=0`, define

\[
 L(a)=\max\{n:n!\le2^a+1\}.                          \tag{4}
\]

The [binary antichain bound](erdos1052-binary-antichain-q-spacing-new.md)
gives `prod_{p in A}p<=S` for every antichain `A` of physical rows of
`F`.  The integers `(p+1)/2`, for `p in A`, are distinct, positive, and
at most `p`; hence

\[
 |A|!\le S.
\]

Thus the width `W` of the forest satisfies

\[
 W\le L(a)
   =(1+o(1))\frac{a\log2}{\log a}.                   \tag{5}
\]

The width of a rooted forest under ancestry equals its number of leaves.
It also admits a vertex-disjoint cover by `W` contiguous directed paths:
at each nonleaf retain one chosen child edge, so every unchosen child starts
a new path.

Assume `V>0` and fix `0<theta<1`. In such a path cover, the paths of length less than
`theta V/W` contain fewer than `theta V` rows in total.  The remaining
paths contain more than `(1-theta)V` rows.  Since their total dyadic cost
is at most `C`, at least one of them has length `h` and cost `K` satisfying

\[
 \boxed{
 h\ge\frac{\theta V}{W},
 \qquad
 \frac Kh\le\frac{C}{(1-\theta)V}.
 }                                                     \tag{6}
\]

In particular, if `V>=eta a` for a fixed `eta>0`, there is a contiguous
directed path with

\[
 h\ge(\theta\eta+o(1))\log_2a,
 \qquad
 \frac Kh\le\frac{1+o(1)}{(1-\theta)\eta}.          \tag{7}
\]

This path need not be unary or uncharged when branching or repeated
transfer is linear.

There is a corresponding ordinary-path refinement.  Let `M` be the number
of Mersenne-prime terminal rows, `R` the number of simple seed roots, and

\[
 B=\sum_{p\in F:\,\Omega_o(p+1)>0}
       \bigl(\Omega_o(p+1)-1\bigr)                   \tag{8}
\]

the branching excess.  The exact Pratt identity and the elementary seed
and Mersenne estimates give

\[
 J=\Omega_o(S)-M+B,
 \quad B\le J+M,
 \quad R=O(a/\log a),
 \quad M=O(\sqrt a).                                 \tag{9}
\]

Call a row ordinary when it has exactly one simple child and no repeated
odd output.  At most `J` rows have repeated output, at most `B` uncharged
rows fork, and the uncharged leaves are the `M` Mersenne rows.  Hence the
number `G` of ordinary rows satisfies

\[
 G\ge V-J-B-M\ge V-2J-2M.                            \tag{10}
\]

The total number of simple child edges leaving nonordinary rows is at most
`2B`.  Indeed a charged row with `s` simple children and `j>=1` repeated
prime-factor copies contributes `s+j-1>=s` to `B`; an uncharged fork
contributes `s-1` and has `s<=2(s-1)`; an uncharged leaf emits no edge.
Therefore the ordinary rows form at most

\[
 P\le R+2B=O(a/\log a+J+\sqrt a)                    \tag{11}
\]

maximal directed paths.  Repeating the argument for (6) on these paths
gives, whenever `G>0`, an ordinary run with

\[
 \boxed{
 h\ge\frac{\theta G}{P},
 \qquad
 \frac Kh\le\frac{C}{(1-\theta)G}.
 }                                                     \tag{12}
\]

Thus `V>=eta a` and `J=O(a/log a)` force an ordinary run of length
`Omega_eta(log a)` and bounded average dyadic cost.  This is not a
finite-alphabet conclusion: the individual positive costs may still vary.
Even with an upper bound `K<=Ah`, the number of positive cost words is

\[
 \sum_{k=h}^{\lfloor Ah\rfloor}\binom{k-1}{h-1}
 =\binom{\lfloor Ah\rfloor}{h}=2^{O_A(h)}.            \tag{13}
\]

The elementary modulo-15 restrictions alone still permit exponentially
many words: from state 1, either cost 1 or cost 5 returns to state 1.
This observation concerns residue-admissible words, not actual prime paths.

## Near saturation forces a unit-cost ordinary run

Put

\[
 E=C-V=\sum_{p\in F}\bigl(v_2(p+1)-1\bigr)\ge0.
\]

Equations (2)--(3) give the exact identity

\[
 \boxed{\Delta=E+b.}                                 \tag{14}
\]

Consequently at most `E<=Delta` rows have dyadic cost greater than one.
Also

\[
 J\log_2 3\le\log_2D\le b\le\Delta,                \tag{15}
\]

with the left side zero when `D=1`.  Thus

\[
 J\le\frac{\Delta}{\log_2 3},
 \qquad B\le\frac{\Delta}{\log_2 3}+M.              \tag{16}
\]

Delete every nonordinary row and every ordinary row whose dyadic cost is
greater than one.  By (10), at least

\[
 G_1\ge V-2J-2M-E
 \ge a+1-\left(2+\frac{2}{\log_2 3}\right)\Delta-2M \tag{17}
\]

unit-cost ordinary rows remain.  They form directed paths.  Such a path
can start only at a seed root, at a simple child of a nonordinary row, or
at the simple child of a deleted high-cost ordinary row.  The preceding
edge count and `E<=Delta` therefore give

\[
 P_1\le R+2B+E
 =O\!\left(\frac a{\log a}+\Delta+\sqrt a\right).    \tag{18}
\]

The elementary bound `M<=sqrt(2a+2)` has been used here.  If
`Delta=o(a)`, equation (17) says `G_1=(1-o(1))a`, while (18) is `o(a)`.
One of the paths consequently has length

\[
 \boxed{
 \ell\gg
 \frac{a}{a/\log a+\Delta+\sqrt a}
 \longrightarrow\infty.
 }                                                     \tag{19}
\]

The implied constant is absolute for all sufficiently large `a`.  The
hypothesis `Delta=o(a)` is essential to this deduction; a merely fixed
positive lower density `V>=eta a` permits both `E` and `b` to be linear.

A sharper defect-only count is proved in
`erdos1052-defect-leaf-bound-new.md`: there are at most `2Delta`
exceptional rows and the same number of maximal unit runs, giving
`ell >= (a+1-3Delta)/(2Delta)` when the numerator is positive. The
subsequent elementary tower argument in
`erdos1052-defect-explicit-tower-new.md` shows that bounded `Delta`
already bounds `a`, but it does not bound `a` when `Delta` can grow.

## The endpoint of a unit-cost run

Let `q` be the simple child immediately below a run of `ell` unit-cost
ordinary rows.  Number upwards from `q` by putting

\[
 p_0=q,
 \qquad p_j=2p_{j-1}-1=2^j(q-1)+1
 \quad(1\le j\le\ell).                               \tag{20}
\]

Every `p_j` is a distinct prime in the physical forest.  For
`1<=j<=ell`,

\[
 p_j\equiv1-2^j\pmod q.
\]

If `ord_q(2)<=ell`, the corresponding `p_j>q` would be divisible by `q`
and could not be prime.  Hence

\[
 \boxed{\operatorname{ord}_q(2)>\ell,
 \qquad q>\ell+1.}                                   \tag{21}
\]

Every simple descendant is smaller than its seed root, so `p_ell<=S`.
Equation (20) gives the complementary size bound

\[
 \boxed{q-1\le2^{a-\ell}.}                           \tag{22}
\]

For `ell>=2`, reduction modulo three also gives `q=1 mod 3`: the other
nonzero residue makes `p_1` divisible by three, while `q=3` makes
`p_2=9`.

There is a further exact restriction involving auxiliary primes.  Let `r`
be an odd prime such that

\[
 r\le\ell+1,
 \qquad \operatorname{ord}_r(2)=r-1.                \tag{23}
\]

The inequality `q>ell+1` in (21) is needed here: it ensures `q>r`, so
`q` is not itself the auxiliary prime.  If `r` did not divide `q-1`, the
primitive-root condition would give some `0<=j<=r-2` for which

\[
 2^j(q-1)\equiv-1\pmod r.
\]

Then `r|p_j`.  For `j=0` this contradicts the primality and inequality
`q>r`; for `j>=1`, it contradicts `p_j>q>r` and the primality of `p_j`.
Therefore

\[
 \boxed{
 \prod_{\substack{r\le\ell+1\ {\rm odd\ prime}\\
                   \operatorname{ord}_r(2)=r-1}}r
 \ \bigm|\ q-1
 \ \le\ 2^{a-\ell}.
 }                                                     \tag{24}
\]

Equation (24) is an unconditional finite congruence restriction for every
such run.  It does not presently yield a uniform contradiction.  A lower
bound strong enough for the product over all `ell` would require effective
information on primes for which two is a primitive root; the expected
positive density is the base-two case of Artin's primitive-root conjecture,
which is not known unconditionally.  The endpoint `q` may also grow with
`a`.  Thus (19)--(24) isolate a rigid near-saturated escape rather than
exclude it.

