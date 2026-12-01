# Propagating forced valuations with exponent domains

In a unitary perfect number with binary exponent \(a\), finding
\(p^b\mid2^a+1\) proves \(e_p=v_p(n)\ge b\). Propagating the factors
of \(p^b+1\) requires further information about \(e_p\). In fact a
lower bound alone guarantees no odd factor of the successor.

## The exact factors forced by a domain

Let \(p\) be odd and \(E\) a nonempty set of possible positive exponents,
possibly infinite. Its forced successor product is
\[
 G_p(E)=\gcd_{e\in E}(p^e+1)
 =\begin{cases}
 p^{\gcd E}+1 &\text{if all }e\in E\text{ have the same }v_2(e),\\
 2 &\text{if there is more than one such phase}.
 \end{cases}
\]

For different phases an odd common prime divisor \(q\) would force
\(v_2(\operatorname{ord}_q(p))=1+v_2(e)\) at both exponents. This is
impossible. At least one exponent is even, so the common 2-adic
valuation is one. For a common phase put \(g=\gcd E\), so all \(e/g\)
are odd and \(p^g+1\) divides every successor. Choose a finite subset
with the same gcd \(g\), and write \(g\) as an integer linear combination
of its exponents. The coefficients sum to an odd integer, by dividing
by \(g\) and reducing modulo two. For any common divisor of the
successors, \(p\) is invertible and this combination gives
\(p^g\equiv-1\) modulo that divisor. This proves equality, including
all prime-power valuations.

In particular, if the only information is \(e_p\ge b\), the gcd is
2 for every floor \(b\). If the phase \(t=v_2(e_p)\) is fixed and
the remaining information is just a floor, the gcd is \(p^{2^t}+1\).
Indeed the odd multipliers in the domain contain consecutive odd
integers beyond the floor, so their gcd is one. Larger guaranteed odd
factors require extra divisibility information, such as a restriction
to odd multiples of a specified exponent. The dyadic cost for a
forced row is at least \(v_2(G_p(E))\), which is the minimum over its
domain.

## A safe update rule

Maintain a set of forced bases and a domain \(E_p\) containing the
actual exponent of each forced base in any putative completion. For
each forced base use \(G_p(E_p)\) as its guaranteed output. For any
odd prime \(q\), the seed and the outputs of the forced bases give
the lower bound
\[
 e_q\ge v_q(2^a+1)+\sum_p v_q(G_p(E_p)).
\]
Add new bases where this is positive and intersect the current
domains with the new floors. An empty domain or a sum of guaranteed
dyadic costs above \(a+1\) certifies an impossibility. Shrinking a
domain increases its gcd by divisibility, so this is a monotone rule.
One may propagate with only some verified factors of the gcd, provided
their multiplicities are justified.

It also works in the other direction. If \(q\) has an upper exponent
bound, subtract the seed and the guaranteed outputs from all sources
other than \(p\). This gives an upper bound \(B\) on how many copies
\(p\) can send to \(q\). If \(p\ne q\) and \(\operatorname{ord}_q(p)=2d\),
the only exponents hitting \(q\) are \(e=d m\) with \(m\) odd. Their
valuation is \(v_q(p^d+1)+v_q(m)\). Thus a residual capacity below
\(v_q(p^d+1)\) forbids that whole class. A larger residual gives an
upper bound on \(v_q(m)\) within the class. If the order is odd,
\(p\) never supplies \(q\); a base also never supplies itself directly.
This is the domain restriction behind the
[saturated seed phase lemma](erdos1052-saturated-seed-phases.md).

## An exact test against the known solution at \(a=18\)

[Maciejewski's preprint](https://arxiv.org/abs/2605.20475), §3.3 and
Lemma 2, describes a budget filter that factors each current target
power plus one and raises targets using the incoming totals. Treating
those targets as lower bounds, the update is unsound. On the actual
unitary perfect number \(146361946186458562560000\), initialise only
from the exact seed \(2^{18}+1=5\cdot13\cdot37\cdot109\). In the
update that includes the seed valuations in each round, the first
false floor is \(e_{13}\ge2\) in round two. It has used
\(5^2+1=2\cdot13\), but the actual row is \(5^4\), whose successor
is \(2\cdot313\). The spurious update then reports a cost of 20 in
round six, above the actual budget 19. Even the variant counting the
seed only in the initial floors gives cost 21 in round eight.

The [exact replay](erdos1052-phase-safe-propagation.py) verifies the
known solution, both false overshoots, and the gcd rule on sample
domains. The replay concerns the update described in the text, from
seed floors alone. A kernel with explicitly fixed exponents is an
additional hypothesis and does not justify using successor factors
from floors at its other bases.

The same preprint's Proposition 1 uses \(p-1\mid p^e+1\) for odd
\(e\). In fact \(p^e+1\equiv2\pmod{p-1}\), so the assertion fails for
every odd prime \(p>3\). The asserted inequality
\(v_2(q^{e_q}+1)\le e_q\) also fails for a simple 3. Consequently the
proposition's proof does not establish a 3-Higgs restriction on the
prime factors of a unitary perfect number. Thinness results for the
separately defined 3-Higgs seed family do not by themselves imply
thinness of the eligible binary exponents here.
