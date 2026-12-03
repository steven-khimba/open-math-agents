# An ancestor cost for every folded label

Let \(p\) be a proper prime factor of a pure Fermat
seed \(2^E+1\), where \(E=2^t\) and \(t\ge2\).
In its ordinary supplier tree take any prime \(v\)
and write
\[
 v=2^kK+s,\qquad K\text{ positive and odd},\quad
 s\text{ nonzero and odd},\quad 1\le k\le E.
\]
Transport along the actual path to \(p\), writing
\(p=Cv-D\) with \(0\le D<C\). Every factor in \(C\)
is the full shift multiplier, so ordinary side
children and any charge are included. Put
\[
 \begin{split}
 L&=\log_2 C,\quad \beta=\log_2 K,\quad
 \sigma=\log_2(|s|+1),\\
 j&=\left\lfloor E/k\right\rfloor,\quad x=E-jk .
 \end{split}
\]
When \(|s|+1\le K2^{k-1}\), the two ancestral
cost bounds are
\[
\begin{aligned}
 (j-1)L&\ \ge\
 k+\beta-2-\max(j\beta,x+j\sigma),\\
 jL&\ \ge\
 k+\beta-2-\max((j+1)\sigma,k-x+(j+1)\beta).
\end{aligned}
\tag{1}
\]
In particular with \(W=\max(\beta,\sigma)\) they imply
\[
           L\ \ge\ {k-(2j+1)W-4 \over 2j-1}.
\tag{2}
\]
These bounds are local to the root containing \(v\).
The other seed roots may be arbitrarily numerous,
and no estimate on their product is needed.

## Exact reduction modulo the containing root

Write \(A=CK\) and \(U=D-Cs\), so
\(p=A2^k-U\). Since every ascending multiplier is
even, \(D\) is odd on a nonempty path. On the empty
path \(D=0,C=1\), and \(s\) is odd. Thus \(U\) is
always an odd nonzero integer. The prime \(p\)
is coprime to \(A\), since the size assumption
gives \(p>C(v-1)\) on a nonempty path and
\(v-1\ge K2^{k-1}\); on the empty path \(K<p\)
also holds. The congruence \(A2^k\equiv U\bmod p\)
and \(2^E\equiv-1\bmod p\) give
\[
 p\mid 2^xU^j+A^j,\qquad
 p\mid U^{j+1}+2^{k-x}A^{j+1}.
\tag{3}
\]

The second integer is nonzero: if it vanished,
its two terms would have equal 2-valuation, but
the first term is odd and the second is even.
The first integer could vanish only if \(j\) is
odd, \(U<0\), and \(x=jv_2(A)\). Cancelling the
common power of 2 would give \(-U=A/2^{v_2(A)}\),
so \(p\) is an odd positive multiple of
\(2^{k+v_2(A)}+1\). Primality forces equality.
The order of 2 modulo \(2^b+1\) is exactly
\(2b\): an exponent below \(b\) is too small
to yield 1, and for exponents \(b+i<2b\)
the residue is \(-2^i\), different from 1.
Every prime divisor of \(2^E+1\) has order
\(2E\) because \(E\) is a power of two.
Thus \(p=2^E+1\), contrary to properness.

Both integers in (3) therefore have magnitude
at least \(p\). Use \(|U|\le C(|s|+1)\) and
\(\log_2 p\ge k+\beta+L-1\); the latter bound
also holds on the empty path. Applying the
triangle inequality in (3) gives (1).
Bounding each maximum by respectively \(x+jW\)
and \(k-x+(j+1)W\), then adding, proves (2).

## Consequences for an individual leaf

Every ordinary leaf has \(v=2^kq^h-1\) with
\(0\le h\le e\). For \(k\ge2\), (1) gives
\[
\begin{aligned}
 (j-1)\log_2 C &\ge k-x-O_{q,e}(j),\\
 j\log_2 C &\ge x-O_{q,e}(j).
\end{aligned}
\]
Hence
\[
   \log_2\frac{p}{v-1}\ \ge\ \log_2 C
                   \ge \frac{k}{2j-1}-O_{q,e}(1).
\]
In particular, when \(k=o(E)\), a single leaf
with exponent \(k\gg\sqrt E\) already forces
\((1/2-o(1))k^2/E\) additional bits between its
label and its containing root. This remains true
if the root has many other leaves of much smaller
size. The factor \(1/2\) is a uniform rounding
bound. If \(j\ge2\) is fixed and \(E-jk=o(E)\),
the first line yields
\[
           \log_2 p \ge
                   \frac{E}{j-1}-o(E).
\]
For example a leaf with \(k=E/3-o(E)\), approached
from below with \(j=3\), belongs to a root of
logarithmic size at least \(E/2-o(E)\).

The same bounds hold for any folded label with
\(\log_2 K\) and \(\log_2(|s|+1)\) bounded.
This uses both ways of rounding the ambient
exponent by the descendant's dyadic precision,
rather than a deficit estimated using the
smallest leaf in the component.

## Separate charges for dyadic and odd ancestry

For an ordinary leaf put \(a=v_2(C)\).
The containing root has the exact deficit form
\[
        p=Q2^{k+a}-\Delta,\qquad
        Q=(C/2^a)q^h,\qquad \Delta=C+D<2C .
\]
Here \(Q\) and \(\Delta\) are odd and coprime,
since \(p\) is prime and \(Q<p\).
Also \(k+a<E\) for \(k\ge2\), since
\(p\ge2^{k+a-1}\) and a proper factor of the seed
is at most \((2^E+1)/3\).
The [two-sided deficit rounding bound](fermat-deficit-lattice.md#rounding-in-both-directions)
therefore gives
\[
          2L-a+h\log_2q+5
                \ \ge\ { (k+a)^2\over E+k+a}.
\tag{4}
\]
For a pure unary path \(L=a\), so this gives
\[
       a\ \ge\
       \frac{k^2-2E(h\log_2q+5)}{E-k}.
\]
In particular the bound is \(a\ge(1-o(1))k^2/E\)
when \(k=o(E)\) and \(k/\sqrt E\to\infty\), even
when the individual pure shifts vary arbitrarily.
If the path has side siblings, (4) retains the
separate contributions of their odd product and
of the shifts along the path itself.

## Packing one large leaf per root component

Suppose the Fermat seed has at least two roots.
Choose any ordinary leaf in each of \(N\) distinct
root components, with dyadic exponents \(k_i\).
Summing (2) and the root-size lower bounds gives
\[
               \sum_i k_i+\frac{\sum_i k_i^2}{2E}
                       \ \le\ E+O_{q,e}(N).
\]
Indeed \(k_i/(2\lfloor E/k_i\rfloor-1)\ge k_i^2/(2E)\),
and the product of those roots divides the seed.
Every seed root is at least \(2^{t+1}+1\), by the
order of 2 modulo it, so \(N=O(E/t)=o(E)\).
In particular, when the chosen leaves carry
\(E-o(E)\) dyadic bits, their largest exponent
is \(o(E)\), irrespective of the smaller leaves
and branches in the same components.

The [exact replay](check_fermat_each_leaf_ancestor_cost.py)
checks 635 signed congruence pairs in five
proper Fermat root trees.
