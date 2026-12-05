# A cyclotomic divisor gap in a capped downstream closure

Use the [compressed supplier decomposition](erdos1052-compressed-suppliers.md)
of a unitary perfect number. Let \(\mathcal Q\) be a nonempty
closed set of repeated origin groups, for example the downstream
closure of a repeated base paid by the binary forest. Thus every
repeated prime supplied by any row of any group in \(\mathcal Q\)
is an origin in \(\mathcal Q\). Put
\[
 P=\max_{q\in\mathcal Q}q,\qquad
 X=\min\{x:x\text{ is a physical row in those groups}\},
 \qquad g=\log X .
\]
There is no cap on repeated bases outside \(\mathcal Q\).
Write the source exponent at \(q\in\mathcal Q\) as
\(e_q=2^s m\), \(m\) odd. Set \(U=(P-1)/2\) and
\(V_q=(g-1)/\log q\).

If \(d\mid e_q\) and \(e_q/d\) is odd, then
\[
 d>U\quad\Longrightarrow\quad
 \varphi(2d)\log q+
       \frac1{q^{2^s}-1}\ge g .
 \tag{1}
\]
In particular there is no such divisor \(d\) in
\((U,V_q)\). Every allowed divisor \(d>U\) requires a
distinct simple child at the first generation, and these
children are distinct also between different origins.

Under the stronger hypothesis
\[
 g>1+P^2\log P ,
 \tag{2}
\]
there is an exact dichotomy at every \(q\in\mathcal Q\).

- If \(2^s>U\), then \(2^s\ge V_q\), and every odd factor
  of \(q^{e_q}+1\) is a distinct simple prime. At least
  \(\tau(m)\) such children occur.
- If \(2^s\le U\), factor \(m=m_0m_1\) as follows.
  Put in \(m_0\) the full powers of primes \(\ell\) for which
  \(2^s\ell\le U\), and in \(m_1\) the other full powers.
  Then
  \[
   h=2^s m_0\le U,\qquad m_1>1,\qquad
   \ell\mid m_1\Rightarrow
        2^s(\ell-1)\ge V_q,\ \ell>P .
  \]
  The entire direct repeated output of \(q^{e_q}\) is
  exactly the odd part of \(q^h+1\).
  The remaining factor
  \[
   \frac{q^{e_q}+1}{q^h+1}
  \]
  is squarefree and consists entirely of distinct simple
  first-generation children. Every prime in that factor is
  primitive in its raw layer. At least
  \(\tau(m_0)(\tau(m_1)-1)\) such children occur.

Summing the latter lower counts and the high-phase counts over
\(\mathcal Q\) costs at least that many dyadic units in addition
to one for each repeated origin. The total log weight paid
directly from repeated rows in \(\mathcal Q\) to repeated bases
in its closure is \(O(P^2)\), with an absolute constant and
with no dependence on the sizes of their full exponents.

In particular, if the full residual abundance is \(1+G_*/D\)
and \(G_*/D\le e^{-\gamma a}\), then (2) holds for a downstream
closure satisfying \(P\le a^\theta\) at any fixed
\(0<\theta<1/2\), for large \(a\). This only caps the repeated
bases reachable from the chosen origin, not the global support.

## Raw appearances and the gap

Write \(d=2^s t\). The raw factor at divisor \(t\mid m\) is
\(F_t=\Phi_{2t}(q^{2^s})=\Phi_{2d}(q)\).
Möbius inversion gives
\[
 \left|\log F_t-\varphi(2d)\log q\right|
 \le\sum_{u\ge1}q^{-2^s u}=\frac1{q^{2^s}-1}.
\]
For \(d>U\) one has \(d\ge2\) since \(P\ge3\). The
[Bang–Zsigmondy theorem](https://doi.org/10.1007/BF01692444)
applied to \(q^{2d}-1\) gives a prime \(r\) of order \(2d\).
Its relevant exceptional cases cannot occur because \(q\)
is odd and \(2d\ge4\). Then \(r\ge2d+1>P\) and it divides
\(F_t\), hence \(q^{e_q}+1\). If it were repeated it would
be in \(\mathcal Q\) by closure, contradicting its size.
Therefore \(r\) is simple and already has row value \(r\ge X\).
This gives (1). For the simpler interval use
\(\varphi(2d)\le d\), since \(2d\) is even. Distinct indices
for one origin give distinct orders. A simple prime cannot
be supplied by two different origins, since its total
valuation is one.

For the exact split, record the appearances of any odd
prime \(r\mid q^{e_q}+1\). Its order has the form
\(2^{s+1}t_0\), \(t_0\mid m\), \(r\nmid t_0\). Its only raw
occurrences are at \(t_0\) with the full initial valuation,
and at \(t_0r^j\), \(1\le j\le v_r(m)\), with valuation
one. Indeed for \(t_0\mid t\) lifting adds \(v_r(t/t_0)\)
to the valuation at \(t_0\), and for other \(t\) the valuation
is zero. Möbius inversion proves the claim. In particular
any imprimitive occurrence makes \(r\) repeated, because
the primitive occurrence is also present in the same successor.

## Exact allocation

Assume (2), so \(V_q>P^2\) and \(V_q>U\).
If \(2^s>U\) the gap gives \(2^s\ge V_q\).
Every immediate odd receiver has order with dyadic part
\(2^{s+1}\), hence exceeds \(P\). Thus every receiver is
simple. All \(\tau(m)\) indices now satisfy \(d>U\),
giving the count for the high phase.

Suppose \(2^s\le U\). Any prime \(\ell\mid m_1\) gives
\(2^s\ell>U\). Its prime-index raw factor has degree
\(2^s(\ell-1)\). Inequality (1) gives
\(2^s(\ell-1)\ge V_q\), and \(2^s\le U\) then gives
\(\ell>P\). Multiply the prime factors of \(m_0\) one
at a time, with multiplicity, starting at \(2^s\).
Each factor is at most \(U/2^s\). If the product ever
exceeded \(U\), its first value above \(U\) would be
at most \(U^2/2^s<V_q\), which is forbidden. Thus
\(h=2^s m_0\le U\). If \(m_1=1\), the entire physical
row would have log height \(h\log q<g\), a contradiction.

The layers with indices dividing \(m_0\) have product
\(q^h+1\), which is below \(X\) by (2). Every odd prime
factor of this product is a recipient of the source and,
if simple, would be a row below \(X\). These factors
are therefore all repeated and are at most \(P\) by closure.
Every other layer index contains a prime \(\ell>P\).
A primitive factor there exceeds \(P\) by its order.
An imprimitive factor \(r>P\) is impossible by repeat
capacity and closure. An imprimitive factor \(r\le P\)
has layer index \(t_0r^j\), with \(t_0\mid r-1\) by the
order formula, and hence cannot lie at an index containing
\(\ell>P\). Thus every prime in the other layers is simple.
These layers have no factor of 2 because their indices exceed
one: every \(q^{2^s u}+1\) with odd \(u\) has the same
2-adic valuation, and the Möbius coefficients of a layer
beyond 1 sum to zero. This proves the claimed exact
quotient and its squarefreeness. Each of the
\(\tau(m_0)(\tau(m_1)-1)\) indices requires a primitive
prime, with no sharing.

Use the dyadic cost at each distinct simple child for the
summed cost assertion. The exact direct repeated log transfer
in the low phase is at most \(h\log q+\log2\), and it is zero
in the high phase. Thus the sum is at most
\[
 U\sum_{q\le P,\ q\ {\rm prime}}\log q+\pi(P)\log2=O(P^2),
\]
by the Chebyshev bound. This estimate improves a cutoff
on the degree of small-recipient layers by removing their
imprimitive lifts from all high layers exactly.

## What distinctness alone leaves open

One high layer can have just one primitive prime, and different
sources can exhibit this at the same large exact order without
sharing that prime. For example, at the common odd index 23,
\[
 \frac{3^{23}+1}{4}=23535794707,\qquad
 \frac{7^{23}+1}{8}=3421093417510114543
\]
are distinct primes and have order 46 for their respective
bases. Their baselines 4 and 8 pay no repeated base.
The PARI/GP checks are
\[
\texttt{isprime(r)}=1,\qquad
\texttt{znorder(Mod(q,r))}=46
\]
for the corresponding \((q,r)\).
This is a local pair of successors, with no claim that it
completes to a unitary perfect number. It illustrates the
remaining low-phase prime-exponent branch: a single large
root per source can satisfy all the immediate layer and
no-sharing conditions. Additional restrictions on paths
after the first generation are necessary to exclude that branch.

The same obstruction occurs with parameters satisfying the
strong numerical gap hypothesis. Take \(P=7\), \(g=100\), and
the two source rows \(3^{281}\), \(7^{61}\). Both baselines
have odd part 1, and each quotient
\(r=(q^\ell+1)/(q+1)\) is a single prime of exact order
\(2\ell\), with \(\log r>100\). Here \(100>1+49\log7\).
The checks can be replayed as follows.

~~~gp
for(i=1,2,q=[3,7][i];ell=[281,61][i];r=(q^ell+1)/(q+1);print(q," ",ell," prime=",isprime(r)," order=",znorder(Mod(q,r))," logroot=",log(r)));
~~~

This tests the first-generation arithmetic and the gap only.
It supplies neither incoming valuation balance nor a closed
descendant configuration.

## Exact common factors and the singleton's next payment

For each origin \(q\) define the odd baseline \(B_q\) to be
the odd part of \(q^h+1\) in the low phase and 1 in the high
phase. The two sides of the split have disjoint support, with
baseline primes at most \(P\) and simple quotient primes above
\(P\). Thus for distinct \(q,r\in\mathcal Q\) there is the
exact identity
\[
 \gcd\big((q^{e_q}+1)_{\rm odd},(r^{e_r}+1)_{\rm odd}\big)
 =\gcd(B_q,B_r).
\]
There are no shared high prime factors, including across unequal
exponent indices, by valuation capacity. The entire direct
repeat-to-repeat graph inside the closure consequently has at
most \(O(P^2)\) arcs: each arc spends at least \(\log3\) in the
direct log budget. In the exponentially near-ceiling regime
with \(P\le a^\theta\), \(\theta<1/2\), this is
\(o(a/(\log\log a)^2)\). Any downstream arc demand of that
latter size must therefore be carried almost entirely by
simple-mediated payments.

If the low-phase simple quotient is a single prime \(r\),
then the exact divisor counts force \(m_0=1\) and \(m_1\) to
be an odd prime. More directly, with \(e_q/h=m_1\) odd,
the alternating quotient has constant term 1 as a polynomial
in \(q^h\). Thus \(r\equiv1\bmod q^h\), so \(r+1\) cannot
return even one copy of \(q\) directly. If \(r\) has any odd
output, it must pay a simple child or a different repeated
base. This last assertion is about the next physical row
only; a longer simple path can still return to \(q\).

In the high phase, a single simple child implies \(m=1\).
Then \(s\ge1\) and its value is \(r=(q^{2^s}+1)/2\).
Consequently \(2(r+1)=q^{2^s}+3\), so the child returns
no copy of \(q\) immediately unless \(q=3\), in which
case it returns exactly one. This follows by reduction
modulo \(q\), and modulo 9 when \(q=3\).

## The local cut budget with no exterior cap

For a downstream-closed collection \(\mathcal Q\), let
\(I_{\mathcal Q}\) be the odd product of all payments entering it
from outside, including binary receipts, and \(C_{\mathcal Q}\)
its total dyadic cost. Cancelling internal valuations gives
\[
 A_{\mathcal Q}=\frac{2^{C_{\mathcal Q}}}{I_{\mathcal Q}}.
 \tag{3}
\]
Also \(I_{\mathcal Q}\le D\), where \(D\) is the binary transfer
into all repeated bases. To verify this without bounding the
outside sources, let \(\mathcal H\) be the complementary repeated
groups. There are no payments from \(\mathcal Q\) into
\(\mathcal H\). Cancelling the internal valuations of
\(\mathcal H\) gives
\[
 D_{\mathrm{bin}\to\mathcal H} A_{\mathcal H}
   = 2^{C_{\mathcal H}} D_{\mathcal H\to\mathcal Q}.
\]
Multiplying by the direct binary input to \(\mathcal Q\) gives
\(I_{\mathcal Q}=D A_{\mathcal H}/2^{C_{\mathcal H}}\).
Each nonempty outside group has abundance below two and cost
at least one, proving the bound. The empty complement gives
equality.

Write \(g_*=\log(D/G_*)\) for the residual log gap, so
\(1<A_{\mathcal Q}\le1+e^{-g_*}\). The numerator in
\(A_{\mathcal Q}-1=(2^{C_{\mathcal Q}}-I_{\mathcal Q})/
 I_{\mathcal Q}\)
is a positive integer. Hence
\[
 I_{\mathcal Q}\ge e^{g_*},\qquad
 C_{\mathcal Q}>g_*/\log2 .
 \tag{4}
\]
In particular at \(g_*\ge\gamma a\) there are only \(O_\gamma(1)\)
terminal strongly connected components, because each is
downstream closed and their physical costs are disjoint.
More generally any pairwise disjoint nonempty downstream
closures have this bound on their number.

The input \(I_{\mathcal Q}\) has prime support in \(\mathcal Q\).
Consequently the
[rational logarithmic-form bound](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)
applied to \(2^{C_{\mathcal Q}}/I_{\mathcal Q}-1\) requires,
at \(g_*\ge\gamma a\),
\[
 \log a\le r_I\log 30+\sum_{p\mid I_{\mathcal Q}}\log(1+\log p)
       +O_\gamma(\log(r_I+2)+\log\log(a+3)),
\]
where \(r_I\) is the number of distinct primes in \(I_{\mathcal Q}\).
The coefficient bound is \(O(a+1)\), since \(I_{\mathcal Q}\le D
\le2^a+1\) and \(C_{\mathcal Q}\le a+1\).
If \(P\le a^\theta\), this forces
\[
 |\mathcal Q|\ge r_I\ge(1-o(1))\frac{\log a}{\log\log a}.
\]
Using the prime number theorem for the primes through \(P\)
also gives \(P\ge(1-o(1))\log a\).
Both restrictions are local and allow arbitrary repeated bases
in the exterior. In particular a terminal component of bounded
rank cannot have all its repeated bases polynomially bounded in
\(a\) at the exponential gap scale.

## The small-receiver height bound localises

Let the chosen origin be an indirect binary receiver
\(p_0\le(\log(a+3))^{O(1)}\) and let \(\mathcal Q\) be its
downstream closure. Such a receiver is supplied by the
[local receiver sieve](erdos1052-local-receiver-sieve.md)
when the binary simple abundance is sufficiently close to two;
\(g_*\ge\gamma a\) ensures that proximity for large \(a\).
Let \(J_{\mathcal Q}\) be the total log weight paid by simple
rows in these groups to repeated bases, and \(E=\max_{q\in\mathcal Q}
e_q\log q\). For any internal direct repeated payment from one
source \(q^e\) to \(r\ne q\), put \(d=\operatorname{ord}_r(q)/2\).
Odd lifting gives
\[
 v_r(q^e+1)\log r
 \le (r-1)\log q/2+\log2+\log e .
\]
Here \(d\le(r-1)/2\) and \(r\nmid d\) because the order
divides \(r-1\); the lift part at that receiver is at most
\(\log e\). The source never pays its own base directly.
With \(r_0=|\mathcal Q|\), the largest incoming column obeys
\[
 E\ll (a+1)+J_{\mathcal Q}+r_0 P\log(3P)+r_0\log(2+E).
\]
The term \(a+1\) bounds all exterior input by (3), irrespective
of exterior prime heights. Absorb the last term as in the
[height budget](erdos1052-small-receiver-height-budget.md);
\(E\ll 3+a+J_{\mathcal Q}+r_0P\log(3P)\).
In the range of (2) above, the entire internal direct term
can instead be bounded by \(O(P^2)\), with no dependence on \(E\).

The
[downstream two-logarithm bound](erdos1052-terminal-component-determinant.md#extending-the-bound-across-several-components)
now gives \(g_*\ll\log p_0(1+r_0\log(2+E))\).
If \(g_*\ge\gamma a\) and this **local** \(P\le a^\theta\)
for fixed \(0<\theta<1\), using \(r_0\ll_\theta
a^\theta/\log a\) yields
\[
 \log(3+J_{\mathcal Q})\gg_{\gamma,\theta}
      \frac{a^{1-\theta}\log a}{\log\log(a+3)} .
\]
The other terms of the bound on \(E\) are polynomial in \(a\).
Thus the large simple-mediated paths occur in the capped closure
itself and cannot be explained by exterior repeated heights.
The same input and support localization applies to the
packet-band estimates for this closure: its groups spend at
most \(C_{\mathcal Q}\) dyadic units and their receiving supports
all lie in \(\mathcal Q\).
