# At most one near-power terminal at a small-defect cut

Let \(D=aP-C2^\beta>0\), where \(a,C\) are positive odd
integers, \(\beta\ge1\), and \(P\) is the product of the distinct
ordinary terminal primes of a supplier cut. Thus \(D\) is odd.
For any terminal of the form
\(p=Q2^k\pm\delta\), with \(Q,\delta\) positive odd and \(k\ge3\),
write \(\beta=mk+r\), \(0\le r<k\), and put \(W=C\delta^m\).
Then **at most one distinct terminal prime** can satisfy
\[
                         8W\delta\le Q2^k,
           \qquad        4WQ^mD<Q2^k .
\tag{1}
\]
The odd coefficient \(Q\) can differ between terminals. The
argument uses no restrictions on the number, depth or charges
of other cut components.

## The congruence fixes the defect exactly

Set \(N=Q2^k\). Apply the [charged-center block bounds](near-power-terminal-residues.md#charged-centers)
to \(Q^mD\), which is congruent to \(-C\delta^m2^r\) on the
lower side and to \((-1)^{m+1}C\delta^m2^r\) on the upper side.
By (1), the lower side and even upper side are impossible.
In the odd upper case, if \(W2^r>N/2\), the least positive
residue exceeds \(2^{r-1}>N/(4W)>Q^mD\), also impossible.
In the remaining case that residue is exactly \(W2^r\).
Both sides are below \(p=N+\delta\), so equality and oddness give
\[
       p=Q2^k+\delta,\qquad m\text{ odd},\qquad r=0,\qquad
                         D/C=(\delta/Q)^m .
\tag{2}
\]

## Why two marked primes must be the same

For a finite nonempty collection of qualifying terminal primes,
let \(L\) be the least common multiple of their odd integers
\(m_i\). By (2), \(L\mid\beta\), and there are coprime positive
integers \(U,V\) with \(D/C=(U/V)^L\): every prime valuation
of the positive rational \(D/C\) is divisible by all \(m_i\).
Set \(X=2^{\beta/L}\), and \(t_i=L/m_i\), an odd integer.
Then \(k_i=(\beta/L)t_i\), and (2) forces
\(\delta_i=Q_i (U/V)^{t_i}\). Since \(\delta_i\) is an integer,
\(V^{t_i}\mid Q_i\). Thus
\[
              p_i=\frac{Q_i}{V^{t_i}}
                         \bigl((VX)^{t_i}+U^{t_i}\bigr).
\]
The parenthesis is greater than one. If \(t_i>1\), it factors
as a sum of odd powers and is composite. Primality therefore
gives \(t_i=1\) and \(Q_i=V\). Every marked prime equals
\(VX+U\), proving the claim.

## Consequences for large terminals

Suppose along a sequence of cuts that \(C\) and the permitted odd
centers \(Q\) are bounded, \(\log_2D=o(\beta)\), and the terminal
exponent satisfies \(k\ge\eta\beta\) for a fixed \(\eta>0\).
Any such terminal with \(\log_2\delta=o(\beta)\) satisfies (1)
eventually. Thus two substantial terminals cannot both lie
within a subexponential additive distance of odd multiples of
powers of two, even when the multipliers differ.

If the qualifying terminal has \(k>\beta/3\), then (2) gives
\(m=1\), so \(\beta=k\) and \(Q D=C\delta\). Substituting
\(D=aP-C2^\beta\) and \(p=Q2^k+\delta\) yields
\[
                               C=Qa(P/p).
\]
In particular, when \(a,C\) are fixed, every other terminal
divides a fixed integer and the spectator product is bounded.
If \(C\) has no ordinary prime divisor, the cut has only the
one terminal. These conclusions concern cuts of small defect;
they do not require a supply of such cuts or bound the number
of terminals at other cuts.

## An excluded prime in the target numerator

If an odd prime \(\lambda\mid a\) does not divide \(C\), then (2)
and the defect identity give
\[
             Q^m aP=C\bigl((Q2^k)^m+\delta^m\bigr).
\]
When \(\gcd(m,\lambda-1)=1\), raising to the power \(m\) is
injective modulo \(\lambda\), including at zero. Since \(m\)
is odd, the identity forces \(Q2^k\equiv-\delta\pmod\lambda\).
Thus \(\lambda\mid p\), which contradicts the qualification if
\(\lambda\) is excluded from the packet. For rational centers
this argument instead forces \(\lambda\mid U_i p_i\).

For example, the [non-Fermat \(3^{19}\) packet](q3-e19-t2-prime-odd-part.md)
has normalized target \(R=17\cdot3^{12}/2^{23}\). At an ordinary
cut with total spent charge \(J\le12\) and span \(S\), use
\(a=17\cdot3^{12-J}\), \(C=1\) and \(\beta=S+23\).
The prime \(17\) is already supplied by the separate Fermat
packet, so is excluded from \(P\). Because \(17-1=16\) and
\(m\) is odd, this rules out every qualifying integer-centered
terminal at any cut, regardless of its exponent fraction
\(k/\beta\). It also rules out rational centers with \(17\nmid U_i\).

## Bounded rational centers

Allow representations \(U_i p_i=Q_i2^{k_i}\pm\delta_i\), with
positive odd \(U_i,Q_i\le M\). The corresponding sufficient
conditions are \(8U_i W_i\delta_i\le Q_i2^{k_i}\) and
\(4U_i^2 W_i Q_i^{m_i}D<Q_i2^{k_i}\). The
[rational-center block argument](near-power-terminal-residues.md#rational-dyadic-centers)
again gives (2), after cancelling the common factor \(U_i\).
Use the same \(L,X,U,V,t_i\) as above, and assume \(X>M^2+2\).
We now have
\[
       U_i p_i=\frac{Q_i}{V^{t_i}}
                         \bigl((VX)^{t_i}+U^{t_i}\bigr).
\]
Here \(p_i>M\), since the right side is at least \(X\).
If \(t_i>1\), the factor \(VX+U\) is greater than \(M\),
and the complementary factor is at least
\(\max(VX,U)^{t_i-1}/2>M\). Two integer factors greater than
\(U_i\) cannot divide \(U_i p_i\) with their product also dividing
it: each would be divisible by the prime \(p_i>U_i\). Thus every
\(t_i=1\). Now \(p_i\mid VX+U\) since \(p_i>Q_i\), and
\(p_i\ge (VX+U)/U_i\). Two distinct such primes would have
product greater than \(VX+U\), since \(VX+U>X>M^2\).
This proves uniqueness with bounded rational centers too.
In the asymptotic regime above, \(L\) is bounded and \(X\)
tends to infinity, so its size condition is automatic.
For a single qualifying rational-centered terminal with
\(k>\beta/3\), the same exact substitution gives
\(CU_i=Q_i a(P/p_i)\), independent of the size condition on \(X\).

## Cuts on the other side of a rational target

For negative signed defect, write \(D_0=C2^\beta-aP>0\).
Use the thresholds (1) with \(D_0\) in place of \(D\), and
restrict to qualifying integer centers with \(k\le\beta\).
On the lower side the required residue now has positive sign:
in the high block it is \(B+A\delta\ge 2^r>N/(2W)\), since
odd \(W\) makes \(B\) a nonzero multiple of \(2^r\). On the
upper side, odd \(m\) gives the large opposite residue, and
even \(m\) gives \(B-A\delta\), again too large in the high
block. Thus the small block gives \(r=0\) and
\(D_0/C=(\delta/Q)^m\), and imposes even \(m\) on the upper side.

Form \(L,X,U,V,t_i\) as above using \(D_0/C\), which is possible
because all \(m_i\ge1\). Each lower-side prime has the form
\((Q_i/V^{t_i})((VX)^{t_i}-U^{t_i})\). If \(VX-U>1\),
factoring differences of powers gives \(t_i=1\) and \(Q_i=V\),
so there is at most one such prime. The size condition holds
in the asymptotic regime of comparable spans and subexponential
offsets, where \(t_i\) is bounded and \(U/(VX)\to0\).
On the upper side, factoring any odd divisor of \(t_i\)
greater than one gives \(t_i=2^j\) and the outside integer
factor must equal one. This leaves at most \(1+v_2(L)\)
upper-side primes of the form \((VX)^{2^j}+U^{2^j}\).

[Exact modular replay](check_unique_near_power_terminal.py) ·
[Output](unique-near-power-terminal.out) ·
[Lean checks of the odd-power factor and modulo 17 steps](UniqueNearPowerTerminal.lean)
