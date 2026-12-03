# R1 root mass and disjoint Mersenne leaves

Fix an R1 core \(q^e\). Take an allowed prime \(\ell\mid m=a/2\),
set \(E=2\ell\), and take the ordinary roots in the two
first [Aurifeuillean packets](r1-aurifeuillean-charge.md),
after removing the fixed prime 5. Their product is
\((2^E+1)/5\). They are distinct in a witness, and each
has order \(4\ell\) for base 2. Thus their combined
base-2 logarithmic mass is \(E-O(1)\).

Fix \(Y\ge5\). Count a fork as high when it has two ordinary
children greater than \(Y\). For any threshold \(R>Y\), let
\(N_R\) count the roots at most \(R\), \(H_R\) count those
whose subtrees contain a high fork, and
\(K=\log_2(R+1)\). The elementary distinct-leaf bounds
and the short-polynomial estimate give

\[
 \begin{aligned}
 N_R+H_R &\le \pi(K)+e,\\
 N_R-H_R &\le
   \pi(K;4,1)+O_{q,e,Y}(\sqrt E/\log E).
 \end{aligned}
\]

In the first inequality each root has its own leaf,
and each counted fork component has at least one
additional leaf. At most \(e\) leaves are charged,
and the rest are distinct Mersenne primes with prime
exponents at most \(K\).

For the second inequality, discard at most
\(\pi(Y)+e\) components that meet an ordinary prime
at most \(Y\) or any charged vertex. A remaining component
without a high fork is a pure neutral chain. Every prime
in it is 1 modulo 3 since the fixed ordinary 5 already
supplies 3. Thus every pure upward shift gap \(g\) in
\(p'=2^g p-1\) is odd. The root is 1 modulo 4, so
the gap in its shift must be 1 if it has exactly one
child and no charge.

A Mersenne leaf of exponent \(b\equiv3\pmod4\) is
2 modulo 5. Its first pure parent must have shift gap
\(1\bmod4\), moving to 3 modulo 5. From there all gaps
are \(3\bmod4\) and stay in residue 3, since a gap of
\(1\bmod4\) would make the next value divisible by 5,
which is smaller than every vertex in this component.
It follows that the root must be the immediate parent
of this leaf, with gap 1. The leaf itself is 3 modulo 4
and cannot be the root. Hence the only such root is

\[
 p=2^{b+1}-3 .
\]

The [short-polynomial bound](short-polynomial-root-mass.md)
applied to \(P(T)=T-3\) and \(p\mid2^E+1\) gives
\(b=O(\sqrt E)\). There are
\(O(\sqrt E/\log E)\) possible distinct prime exponents
of this size, and their total logarithmic root mass is
\(O(E/\log E)\). Every other remaining pure uncharged
component has leaf exponent \(1\bmod4\).
This proves the second inequality, including the
error for the discarded components.

## Large roots or many separate forks

By the prime number theorem in arithmetic progressions,
at \(K=\alpha\sqrt{E\log E}\) with fixed \(\alpha>0\),
the truncated logarithmic mass of these roots is at most
\((3\alpha^2/2+o(1))E\), using natural logarithms in
the scale \(\sqrt{E\log E}\). Indeed, average the two
bounds to eliminate \(H_R\), then multiply by \(K\);
the exceptional error contributes \(O(E/\sqrt{\log E})\).
In particular, at least one of the two packets contains
a root with

\[
 \log_2(p+1)\ \ge\
       \bigl(\sqrt{2/3}-o(1)\bigr)\sqrt{E\log E}.
\]

If every root of both packets has
\(K\le\alpha\sqrt{E\log E}\) for a fixed \(\alpha<1\),
their total mass also implies \(N_R\ge(E-O(1))/K\).
The second bound then gives

\[
 H_R\ \ge\
 (\alpha^{-1}-\alpha-o(1))\sqrt{E/\log E}.
\]

These are forks in distinct components. This gives
an R1 counterpart to the
[Fermat mass-versus-forks bound](fermat-root-mass-leaves.md).
The inequalities still allow subexponential roots above
the displayed scale, and allow large numbers of forks.

## What that means for the size of the gain deficits

For any ordinary root \(p\) let its subtree have gain
\(1+\Delta_p/p\), where
\(\Delta_p=2^{B_p}q^{J_p}-p>0\).
Every vertex \(v\) in the subtree satisfies
\(1+1/v\le1+\Delta_p/p\), hence \(v\ge p/\Delta_p\).
For any antichain of \(s\) vertices in this subtree the
product of their primes is at most \(p\), by recursively
using that the product of ordinary children of a vertex
is at most that vertex. Thus

\[
 (p/\Delta_p)^s\le p,\qquad
 \Delta_p\ge p^{1-1/s}.
\]

The product inequality is [checked in Lean](RootDeficitWidth.lean).
For example a subtree with \(\Delta_p<\sqrt p\) is
unary, and \(\Delta_p\le p^\theta\) for \(0<\theta<1\)
allows at most \(1/(1-\theta)\) ordinary leaves.

In the small-root regime above, put
\(c=\alpha^{-1}-\alpha>0\). There are at least
\((c-o(1))\sqrt{E/\log E}\) high-fork components.
With \(\beta=c/2\), at most
\((\beta+o(1))\sqrt{E/\log E}\) of those can have
\(\log_2(p+1)\le\beta\sqrt{E\log E}\), since each uses
at least two leaves of exponents bounded by that
cutoff. The remaining high-fork roots therefore carry
at least \((c^2/4-o(1))E\) of logarithmic mass.
For each of those roots \(\Delta_p\ge\sqrt p\), and
all but \(e\) belong to neutral subtrees. Thus the
small-root regime forces a positive fraction of the
seed into neutral components with an absolute
deficit exponentially large on the scale
\(\sqrt{E\log E}\), even though their relative
gain corrections can be very small.

## The total root count without a root-size cutoff

The same two leaf counts bound the total number of roots, even if
some roots are much larger than the preceding scale. Put
\(D_E=\sqrt{E/\log E}\). Then

\[
 N\le\bigl(\sqrt{5/2}+o(1)\bigr)D_E.
\]

If there are \(o(D_E)\) components with a high fork, the bound is
\(N\le(\sqrt 2+o(1))D_E\).

Indeed the two packets have disjoint ordinary support and their
combined gain is less than 2. Multiplying the shifts across the
two packets gives their gain times \((2^E+1)/5\) as \(2^Bq^J\),
where \(B\) is the sum of all shift 2-valuations and \(J\ge0\).
Thus \(B\le E+1\). In particular the sum of all neutral leaf
exponents is at most \(E+1\). Let \(n_1,n_3\) count these
exponents in the two odd classes modulo 4. Each neutral leaf
exponent is prime and the exponents are distinct. The prime
number theorem in progressions consequently gives
\[
  (n_1/D_E)^2+(n_3/D_E)^2\le2+o(1).
\]
For this step, the sum of the first \(n\) primes in either class
is asymptotic to \(n^2\log n\). First apply this to obtain
\(n_1+n_3=O(D_E)\). On every convergent subsequence of their
normalized counts the displayed inequality follows, including
when one limit is zero. A possible exceptional exponent 2
contributes at most one leaf.

The same counting argument used above now yields
\(N+H\le n_1+n_3+O_e(1)\) and
\(N-H\le n_1+O_{q,e,Y}(\sqrt E/\log E)\).
In the second estimate, the class-3 exceptions still have
\(b=O(\sqrt E)\), independently of any root cutoff. Adding the
inequalities gives \(2N\le 2n_1+n_3+o(D_E)\).
The [Lean inequality](TwoClassRootBudget.lean) encodes the exact
algebraic step
\[
 4N^2+(n_1-2n_3)^2\le5(n_1^2+n_3^2)
\]
when the two leaf-count inequalities hold without error. Applying
it to subsequential limits proves the claimed total-root bound.
If \(H=o(D_E)\), then \(N\le n_1+o(D_E)\), giving the stronger
bound. In the case \(N/D_E\to\sqrt{5/2}\), the square term forces
\(n_1/n_3\to2\) and equality in both leaf-count inequalities
forces \(H/N\to1/5\). The minimum-largest-root regime instead
has \(H/N\to1/3\).

## Joint bound on the number and size of roots

On a sequence with \(N/D_E\to x>0\), suppose the largest
\(\log_2(p+1)\), divided by \(\sqrt{E\log E}\), tends to
\(\alpha<\infty\). Then \(x\alpha\ge1\) from the root mass, and
\[
 x\le
 \begin{cases}
  3\alpha/2,&0\le\alpha\le1,\\
  \alpha+\sqrt{2-\alpha^2}/2,&1\le\alpha\le\sqrt{8/5},\\
  \sqrt{5/2},&\alpha\ge\sqrt{8/5}.
 \end{cases}
\]
Every leaf exponent is at most the largest root logarithm, so
the prime number theorem in progressions bounds each of
\(u=\lim n_1/D_E\) and \(v=\lim n_3/D_E\) by \(\alpha\) on
every convergent subsequence. The preceding argument also gives
\(u^2+v^2\le2\) and \(x\le u+v/2\). For \(\alpha\le1\) maximize
over the square at \((\alpha,\alpha)\). For
\(1\le\alpha\le\sqrt{8/5}\), the disk constrains the optimum
to \((\alpha,\sqrt{2-\alpha^2})\), since
\(u+\sqrt{2-u^2}/2\) is increasing up to \(u=\sqrt{8/5}\),
and the uncapped \(v\) at that endpoint is at most \(\alpha\).
The full disk has optimum at
\((u,v)=(\sqrt{8/5},\sqrt{2/5})\), by the square identity in
the previous section. In particular any sequence attaining
the largest root count must have a largest root logarithm
at least \((\sqrt{8/5}-o(1))\sqrt{E\log E}\).
