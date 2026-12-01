# Exact errors for two pure prime paths

Consider two infinite pure unary paths
\[
 p_{n+1}=2^{u_n}p_n-1,\qquad
 q_{n+1}=2^{v_n}q_n-1,\qquad u_n,v_n\ge1,
\]
with odd prime vertices. The pairing by \(n\) does not assume equal dyadic costs or even that the vertices are ordered by size across the two paths. Put \(S_0=T_0=0\), \(S_n=\sum_{j<n}u_j\), \(T_n=\sum_{j<n}v_j\), and
\[
 \alpha=\lim_n \frac{p_n}{2^{S_n}},\qquad
 \beta=\lim_n \frac{q_n}{2^{T_n}} .
\]
These limits are positive, since \(p_n/2^{S_n}=p_0-\sum_{j=1}^n2^{-S_j}\) and the subtracted infinite sum is at most \(1\), and similarly for the second path. The path abundance products telescope to \((p_0+1)/\alpha\) and \((q_0+1)/\beta\). Thus rationality of the combined abundance is equivalent to rationality of \(\alpha\beta\).

## The integer error and simultaneous long gaps

Assume \(\alpha\beta=N/D\) in lowest terms, with \(N,D>0\). The errors
\[
 \Delta_n= Dp_nq_n-N2^{S_n+T_n}
\]
are strictly positive integers, because both normalized paths are strictly above their limits. With \(u=u_n\) and \(v=v_n\), the exact update is
\[
 \Delta_{n+1}
  =2^{u+v}\Delta_n-D(2^u p_n+2^v q_n-1),
 \qquad
 \Delta_{n+1}\equiv D\pmod{2^{\min(u,v)}}.
 \tag{1}
\]
Each single path tail is at most twice its first omitted dyadic term. Therefore
\[
 0<\Delta_n\le
  2D\left(q_0\,2^{S_n+T_n-S_{n+1}}+
          p_0\,2^{S_n+T_n-T_{n+1}}\right).
 \tag{2}
\]
In particular \(\min(S_{n+1},T_{n+1})\le S_n+T_n+O_{D,p_0,q_0}(1)\) at every \(n\). The exact congruence in (1) excludes eventual simultaneous lacunarity even around the equality scale.

**Claim.** For no fixed \(K\) can the two inequalities
\[
 S_{n+1}\ge S_n+T_n-K,\qquad
 T_{n+1}\ge S_n+T_n-K
\]
hold for every sufficiently large \(n\) if \(\alpha\beta\) is rational.

Indeed these inequalities bound \(\Delta_n\) uniformly by (2). They also give \(u_n\ge T_n-K\) and \(v_n\ge S_n-K\), so \(\min(u_n,v_n)\) tends to infinity. The bounded positive errors in (1) must then equal \(D\) eventually. If \(\Delta_n=\Delta_{n+1}=D\), their exact update gives
\[
 2^{u+v}=2^u p_n+2^v q_n .
\]
The two primes are odd, so \(u=v\): if \(u<v\), dividing by \(2^u\) would make the left side even and the right side odd, and the other order is symmetric. Then \(p_n+q_n=2^u\). In the next pair,
\[
 p_{n+1}+q_{n+1}=2^{2u}-2
\]
is not a power of two, since \(u\ge2\) and the displayed sum has 2-adic valuation one. Thus \(\Delta_{n+2}\) cannot also equal \(D\). This contradicts eventual equality.

The same argument is a finite-window obstruction. If three consecutive positive errors are bounded by \(M\), and the preceding update and the two intervening updates all have \(2^{\min(u,v)}>M+D\), the three congruences force three consecutive errors equal to \(D\), which is impossible. The claim does not exclude rationality when only sporadic paired gaps are large, or when one of the two gaps stays short at every pairing.

## Exact restrictions on common multipliers

For a single pure step from a prime \(p>3\), reducing \(2^u p-1\) modulo \(3\) shows that the only admissible outcome is \(1\bmod3\). If the current prime is \(1\bmod3\), the cost \(u\) must be odd. If it is \(2\bmod3\), the cost must be even. In particular every sufficiently late cost in an infinite pure prime path is odd.

Two primes greater than \(3\) in different nonzero classes modulo \(3\) cannot be advanced by the same multiplier \(2^u\). It permutes their two residues, so one of the resulting primes would be divisible by \(3\) and larger than \(3\). Thus an entire common multiplier word past that cutoff requires the two paths to start the word with equal residues modulo \(3\).

There is an additional restriction modulo \(5\) once every vertex and its child exceed \(5\). A parent cannot be \(0\bmod5\) by primality, and it cannot be \(-1\bmod5\) because its successor has just the preceding child as odd part. With the eventual odd costs, the allowed states and transitions are
\[
 \begin{array}{c|cc}
     &u=1\bmod4&u=3\bmod4\\ \hline
 1&1&2\\
 2&3&\text{forbidden}\\
 3&\text{forbidden}&3
 \end{array}
\]
Thus an infinite tail either stays at state \(1\) and uses costs \(1\bmod4\), or eventually stays at state \(3\) and uses costs \(3\bmod4\). Two synchronized tails therefore have the same eventual residue modulo \(5\) as well. Since successive common multipliers only multiply the difference by a power of two, synchronized paths must start with difference divisible by \(15\).

If the two paths have the same multiplier word from a pair of fixed starting primes, their cumulative costs agree and
\[
 q_n-p_n=(q_0-p_0)2^{S_n},\qquad \beta-\alpha=q_0-p_0.
\]
Together with a rational product this makes \(\alpha,\beta\) algebraic of degree at most two. Each remains irrational by the [one-path periodicity obstruction](erdos1052-one-terminal-chain.md#infinite-unary-prime-chains-have-irrational-abundance), so in this synchronized case they would both be quadratic irrationals.

## A finite forbidden binary word

For a single path write \(\epsilon_t=1\) precisely at positive event times \(S_n\), and put \(z=\sum_{t\ge1}\epsilon_t2^{-t}=p_0-\alpha\). For all times define the partial-value integer
\[
 X_t=2^t p_0-\sum_{1\le j\le t}\epsilon_j2^{t-j}.
\]
This definition uses the specified digit word, without any convention about terminating binary expansions. It gives \(X_t=2X_{t-1}-\epsilon_t\), and \(X_{S_n}=p_n\) at each marked time. Thus divisibility of \(X_t\) by an odd prime is disallowed at sufficiently late times with \(\epsilon_t=1\), but need not be disallowed at zero digits. For instance, the eventual odd-cost restriction implies that \(101\) does not occur in the late digit tail.

For any fixed odd prime \(r\) there is also a finite binary word that forces a selected value divisible by \(r\), independently of the starting residue. Choose \(k\) with \(2^k\ge2r\). From a starting residue \(u\bmod r\), after a length-\(k\) word encoding the integer \(j\) the resulting residue is \(2^ku-j\bmod r\). There is an odd \(j\) in \([0,2^k)\) with \(j\equiv2^ku\bmod r\), since that interval contains at least \(r\) odd integers and \(r\) is odd. The word for that \(j\) ends in a \(1\), and kills the chosen starting residue at a marked time. To make one word work for all residues, enumerate the \(r\) original starting residues. After each already constructed prefix, take the current residue reached by the next original start and append its killing block. The earlier caught starts already had a selected zero. This builds a word of length at most \(rk\) that cannot occur anywhere sufficiently late in a pure prime path, since the prime at a caught time exceeds \(r\).

Consequently a pure prime path does not have a disjunctive binary digit sequence, meaning one in which every finite binary word occurs. Such a sequence would contain arbitrarily long repetitions of the forbidden word and hence contain it arbitrarily late. This applies to either normalization, since the non-dyadic binary digits of \(\alpha\) after its integer part are the complement of the digits of \(p_0-\alpha\). Avoidance of such words is a necessary arithmetic restriction, not a proof that the two irrational limits cannot have rational product.

## Exact roots and more than two paths

Exact matches on fixed paths satisfy stronger
[root spacing bounds](erdos1052-two-root-spacing.md).
[Ridout's theorem applied to exact root products](erdos1052-root-transcendence.md)
also rules out a bounded number of mismatches in the
aligned dyadic marks. For an arbitrary fixed number
of pure paths, the
[merged overlap bounds](erdos1052-many-path-overlap.md)
use the parity of the number of paths and the odd part
of the limiting denominator.

## Finite synchronized roots

A separate conditional conclusion concerns finite synchronized tails from fixed starting vertices. Suppose two distinct root primes \(p,q\) satisfy \(D_0pq=2^a+1\) with a fixed positive integer \(D_0\), and are reached from their fixed anchors using a common multiplier word of total cost \(S\). Put \(C=q_0-p_0\), so that \(q-p=C2^S\). If also \(a-2S=c\) is fixed, then
\[
 (D_0(p+q))^2
  =(D_0^2C^2+4D_0\,2^c)\,2^{2S}+4D_0.
\]
Clearing the fixed denominator by multiplying by the square of a power of two gives \(U^2-K'2^{2S}=A\) with fixed positive integers \(K',A\). If \(K'\) is a square, factoring over the integers bounds \(S\). Otherwise the algebraic integers \(U+\sqrt{K'}\,2^S\) and \(U-\sqrt{K'}\,2^S\) have fixed positive product \(A\). Their difference is \(2^{S+1}\sqrt{K'}\). All three therefore belong to a group of units outside a fixed finite set of prime ideals in \(\mathbb Q(\sqrt{K'})\). Divide by the nonzero difference to obtain a two-term nondegenerate unit equation, whose solutions are finite by the [\(S\)-unit theorem](https://annals.math.princeton.edu/2002/155-3/p04). The ratio of the two factors, together with their fixed product, determines them, so \(S\) is bounded. This argument uses the exact root product and dyadic offset, beyond synchronizing the two infinite words.
