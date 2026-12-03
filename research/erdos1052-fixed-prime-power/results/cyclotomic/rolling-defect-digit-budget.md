# A rolling digit budget from persistent terminal factors

Consider a finite interval of downward-closed cuts in an ordinary
supplier forest with rational total gain, adjoining one vertex
at a time. Consecutive numerical cuts are one example. All charge
has been spent before the interval. Use the normalization
\[
 R=a2^\kappa/c_0,\qquad
 B_i=B_{F_i}-\kappa,\qquad
 D_i=aP_i-c2^{B_i}>0,\qquad c=c_0q^W ,
\]
where \(F_i\) is the cut, \(P_i\) its terminal product, and \(W\)
its fixed total charge. Start sufficiently late that \(B_i>0\).
The same ledger below applies to any fixed positive \(a,c\)
and a positive exact defect of this form. In the rational
normalization \(a\) is odd. In particular it applies
on a finite binomial packet with its exact normalization.
Write \(b_i=B_i-B_{i-1}\), \(s_i=B_i-B_0\), and \(s_0=0\).

Fix a product \(X>1\) of ordinary terminals present throughout
the interval. They need not be all the permanent terminals.
Let \(Y_i\) be the product of those terminals of \(F_{i-1}\)
that are not consumed by insertion \(i\), and set
\(A_i=aY_i/X\). Define the integer and fractional parts
\[
 t_i=\left\lfloor D_i/X\right\rfloor,\qquad
 f_i=D_i/X-t_i .
\]
This theorem imposes no upper bound on the \(D_i\), the size of
the terminal set, or the number of mergers in the interval.

Let \(\omega_j\) be the periodic binary word of \(f_0\), using
the terminating all-zero word when \(f_0=0\).
Its reduced odd denominator is \(M=X/\gcd(D_0,X)\).
Suppose \(M>1\), put \(L=\operatorname{ord}_M(2)\), and
suppose \(L\) is even. Define the signed digit sum
\[
 J(N)=\sum_{j\ge0}(-1)^j\operatorname{bit}_j(N),
 \qquad I=\sum_{j=1}^L(-1)^j\omega_j .
\]
Let \(V=\sum_{i=1}^{n-1}|J(A_{i+1})-J(A_i)|\),
\(J_*=\max_i|J(A_i)|\), and let \(v\) count the even shifts
among \(b_2,\ldots,b_n\). Then
\[
 \left\lfloor\frac{s_n}{L}\right\rfloor |I|
 \ \le\
 L+(1+v)J_*+V
 +2\operatorname{wt}_2(t_0)+2\operatorname{wt}_2(t_n)
 +4\sum_{i=1}^{n-1}\operatorname{wt}_2(t_i).
 \tag{1}
\]
If \(s_n\) is a multiple of \(L\), the \(L\) term can be
omitted.

The left side is nonzero for complete periods whenever
\(L=2H\), \(H\) is odd, and \(2^H\equiv-1\pmod M\).
In that case a long rolling interval must spend precision
in large normalized defects, even shifts, or a changing
set of survivors. The budget measures the binary weights
of the integer parts \(D_i/X\), rather than merely the
maximum defect anywhere in the interval.

## Exact binary blocks and their carries

The next prime \(p\) obeys \(p+1=2^{b_i}\prod_{u}u\),
where the ordinary children \(u\) are the terminals consumed
by this insertion. Consequently
\[
 P_i=2^{b_i}P_{i-1}-Y_i,\qquad
 D_i=2^{b_i}D_{i-1}-aY_i .
\]
This is the terminal-product ledger with the persistent
divisor \(X\) retained throughout. In particular \(f_i\)
is the fractional part of \(2^{b_i}f_{i-1}\).
The integer read from the binary block in positions
\(s_{i-1}+1,\ldots,s_i\) of the word of \(f_0\) is
\[
 E_i=\lfloor2^{b_i}f_{i-1}\rfloor
     =A_i+t_i-2^{b_i}t_{i-1}.
 \tag{2}
\]
This evaluates the carries even if earlier or later
cut defects exceed \(X\).

Adding a single power of two changes \(J\) by at most two
in absolute value. A binary carry flips a run of ones
followed by one zero, and the signs along that run alternate.
Adding an integer \(m\) therefore changes \(J\) by at most
\(2\operatorname{wt}_2(m)\); the same is true for subtraction
when the result is nonnegative. Apply the addition bound
first to \(A_i+t_i\), then the subtraction bound in (2), to get
\[
 |J(E_i)-J(A_i)|\le
       2\bigl(\operatorname{wt}_2(t_i)+\operatorname{wt}_2(t_{i-1})\bigr).
\]
The alternating sum of the bits in block \(i\) is
\((-1)^{s_i}J(E_i)\). The signs \((-1)^{s_i}\) alternate
except at even shifts. On each uninterrupted alternating
segment, summation by parts bounds the absolute contribution
from \(J(A_i)\) by its final absolute value plus the
variation within the segment. There are \(1+v\) segments.
The total period contribution to the signed digit sum is
\(\lfloor s_n/L\rfloor I\), with at most \(L\) bits left over.
Combining these estimates gives (1).

If \(2^H\equiv-1\pmod M\), the \(H\)-place shift in the
binary expansion complements every digit. There is no dyadic
ambiguity because \(M>1\) is odd and the fraction is reduced.
The period has exactly \(H\) ones, so odd \(H\) makes \(I\)
odd and hence nonzero. If additionally \(3\nmid M\), then
\(|I|\ge3\): the integer represented by the period is
\(\bigl((2^L-1)/M\bigr)(Mf_0)\), which is divisible by 3
because \(L\) is even and \(3\nmid M\). Its residue modulo
3 is \(I\) since \(2\equiv-1\pmod3\) and \(L\) is even.
In particular the stronger bound applies when \(q=3\)
and \(X\) is a product of ordinary terminals. A sufficient
condition for the complement property is that the
orders of 2 at all prime-power factors of \(M\) have
2-adic valuation one. The order modulo \(M\) is then the
least common multiple of the component orders, and its half
is an odd multiple of each component half-order. For
example the ordinary factors \(11,19,43\) have orders
\(10,18,14\), respectively. Any nonempty product of these
factors has this complement property with \(L\le630\).

The weighting is genuinely one over a rolling interval.
For example, if both \(v\) and \(V\) vanish and \(J_*\)
is bounded, then
\[
 \sum_{i=0}^n\log_2(1+D_i/X)
 \ \ge\ \frac{1}{4}
        \left(\left\lfloor\frac{s_n}{L}\right\rfloor |I|-L-J_*\right).
\]
Here \(\operatorname{wt}_2(t_i)\le\log_2(1+t_i)\) and
the endpoint weight can be included at coefficient four.
For a rational gain the normalized tail at \(F_i\) is
exactly \(D_i/(c2^{B_i})\). Thus the left side measures
how often or by how much the remaining gain exceeds
its scale \(X2^{-B_i}/c\).

## Low-defect windows with bounded shifts

Suppose \(0<D_i<X\) at every boundary of a window. Then
(2) has no carries: every binary block is the positive
integer \(A_i\), odd in the rational normalization. If the shifts are at most \(g\), this gives
\[
                 1\le Y_i/X\le (2^g-1)/a .
\]
For an infinite forest, start a cofinal numerical exhaustion
after the suppliers of all nonpermanent ordinary primes
up to \((2^g-1)/a\) have been included. There are finitely many.
Then every survivor not in \(X\) belongs to this finite list
of permanent primes. Any larger unmarked terminal must attach
at the first step, since it cannot persist through that step.
Once the window has started, each new vertex must consume its
predecessor, since a previously inserted prime would otherwise
survive and exceed the same fixed bound. In particular, if
\(X\) contains all permanent terminals that are present,
there are no unmarked survivors at any step in a low-defect
window and every block is the same integer \(a\).
No assumption on the structure or the number of leaves below
the window is needed.

In the repeated-3 setting, at sufficiently late cuts all
new vertices and all their ordinary children are neutral:
include every charged vertex and every first supplier of a
charged vertex that exists. Thus \(p\equiv1\pmod3\) for the
new prime and for its children, so every \(b_i\) is odd.
If \(A_i\) is fixed in a low-defect window and \(M\) has the
odd half-order above, (1) gives
\[
            s_n<L\bigl(L+|J(A_1)|+1\bigr).
\]
This excludes a long low-defect window, with no requirement
that the defects at two cuts be the same.

For a sharper special case, suppose every block is the same
integer \(A=2^m-1\) with \(m\) even, every shift is odd and
at most \(g\), and \(2^H\equiv-1\pmod M\) with \(L=2H\).
Here \(H\) need not be odd. Each block contains exactly \(m\)
ones preceded by an odd, nonzero number of zeros. The first
copy of \(0\,1^m\,0\) ends by position \(g+1\), if the interval
lasts that long. The digit complement at distance \(H\) then
requires a copy of \(1\,0^m\,1\) by position \(H+g+1\).
This is impossible, since every interior zero run is odd.
Therefore every such window satisfies \(s_n\le H+g\).

For example, take missing charge \(a=3\) after normalization,
assume \(X\) contains all present permanent terminals and has
the half-complement property after reduction, and consider a
late rolling interval with shifts at most \(g\). The odd shifts
force each carry-free subwindow to have width at most \(H+g\).
Removing \(m_*\) boundary cuts of defect at least \(X\)
leaves at most \(m_*+1\) carry-free subwindows; at most
\(2m_*\) steps have one of the removed endpoints. Thus the
length \(\Delta\) of the original interval obeys
\[
                 \Delta\le(m_*+1)(H+g)+2m_*g .
\]
The reduced modulus stays the same throughout, since the
defect residue is multiplied by a power of two at each
step. This gives a linear-in-period budget on the number
of cuts that must have defect at least \(X\), even without a
bound on those defects.

The [exact replay](check_rolling_defect_digit_budget.py)
checks the signed-digit budget and carry term on 1,474 rolling
intervals with 74,723 exact cut transitions. [Recorded output](rolling-defect-digit-budget.out)

## The same budget at higher common order heights

Suppose \(L=\nu m\), with \(\nu=2^h\), \(h\ge1\) and
\(m\) odd, and \(2^{L/2}\equiv-1\pmod M\). This holds
when all prime-power orders at \(M\) have the same
positive 2-adic height \(h\).
Let \(\zeta\) be a primitive \(\nu\)-th root of unity and set
\[
 J_\zeta(N)=\sum_{j\ge0}\zeta^{-j}\operatorname{bit}_j(N),
 \qquad
 I_\zeta=\sum_{j=1}^L\zeta^j\omega_j .
\]
Then \(I_\zeta\ne0\). For each residue pair \(r,r+\nu/2\),
the half-period complement makes the two digit counts sum
to \(m\), their common number of positions. Their difference
is odd, so in the basis \(1,\zeta,\ldots,\zeta^{\nu/2-1}\)
every coefficient of \(I_\zeta\) is odd. This is a basis
because the cyclotomic polynomial is \(z^{\nu/2}+1\).
The algebraic norm also gives
\(\lvert I_\zeta\rvert\ge L^{1-\nu/2}\).

Assume the shifts are all nonzero modulo \(\nu\), as in
the late repeated-3 setting, and let \(u\) be the number
of changes between consecutive values of \(b_i\bmod\nu\).
Set \(c_\nu=1/\sin(\pi/\nu)\), and let \(J_{*,\zeta}\)
and \(V_\zeta\) be the maximum and variation of \(J_\zeta(A_i)\).
The same ledger gives
\[
 \left\lfloor\frac{s_n}{L}\right\rfloor |I_\zeta|
 \le L+c_\nu\bigl((1+u)J_{*,\zeta}+V_\zeta\bigr)
 +(1+c_\nu)\sum_{i=1}^n
     \bigl(\operatorname{wt}_2(t_i)+\operatorname{wt}_2(t_{i-1})\bigr).
\]
Indeed, adding one power of two now costs at most \(1+c_\nu\):
the changed lower bits form a geometric sum of modulus at
most \(c_\nu\), followed by one new bit. In a consecutive
segment of fixed nonzero shift residue, the block phases
\(\zeta^{s_i}\) have partial sums of modulus at most \(c_\nu\).
Summation by parts gives the displayed shift-variation term.
Thus the same cost is present at higher common order height,
where an ordinary alternating digit sum can vanish, with
changes in the shift residues counted explicitly.
