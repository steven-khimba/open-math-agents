# Four simple odd components force a binary exponent divisible by four

Any unitary perfect number outside the five known
examples with exactly four simple odd prime components
has $4\mid a$, where $a=v_2(N)$. This sharpens the
restriction to even $a\ge12$ in
[board note 1300456](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1300454).
In particular, an additional solution at $a=18$
must have at least five simple odd components.

## The four simple bases

For four simple primes $H$, the odd abundance is
at most
$$
 U(H)=\frac{12}{\pi^2}
       \prod_{p\in H}\frac{p(p+1)}{p^2+1}.
$$
This assigns every other odd prime its square and
uses the Euler product for $\zeta(2)/\zeta(4)$.
The adjustment factors decrease for odd prime
$p\ge3$. By [Wall's nine-odd-component theorem](https://www.fq.math.ca/Scanned/26-4/wall.pdf),
an unknown example has $a\ge8$, so its required
odd abundance is at least $512/257$. The
[exact replay](erdos1052-four-simple-phase.py) checks
that $U(3,5,11,13)$ and $U(3,5,7,17)$ are below
that target. Thus $H$ is $\{3,5,7,11\}$ or
$\{3,5,7,13\}$. The first set oversupplies 3 via
$5+1$ and $11+1$. The second has total dyadic
cost seven, and at least five other components
bring the cost to at least 12. Since $5+1$ pays
the only 3, the binary successor cannot pay 3,
and therefore $a$ is even. This gives $a\ge12$.

The board note also forces $11$ to occur squared.
Any odd exponent at 11, 17 or 23 would supply
another factor 3. At most one of 17 and 23 is
squared, because their squares both supply 5.
Without $11^2$ the Euler bound therefore gains
the square-to-fourth-power correction at 11
and at either 17 or 23. Using the weaker of
the latter two, the replay verifies the resulting
upper bound is below 2. Hence $11^2$ occurs and
its successor supplies 61, a repeated base since
$61\notin H$.

## Excluding binary exponents two modulo four

Suppose $a\equiv2\pmod4$. The binary successor
then supplies the only 5, while $5+1$ and $13+1$
have already supplied 3 and 7 respectively.
For a prime $q$ outside $H$, if its square would
supply a saturated prime, its minimum possible
exponent is three. If its cube also would supply
a saturated prime, the minimum is four. We apply
the corresponding factor
$$
 \frac{1+q^{-e}}{1+q^{-2}}
$$
to $U(H)$. This also bounds the case where $q$
is absent. The code only applies a finite list
of these corrections, so all other primes retain
their larger square allowance. It uses a rational
lower bound for $\pi$ checked by Machin's identity
and alternating series.

These are the successive strict abundance bounds
verified by the replay:

1. If 31 is missing or fails to occur squared,
   using $\{3,5,7\}$ as saturated gives
   $A(N)<1.999977594$. Thus $31^2$ occurs.
2. Its successor $962=2\cdot13\cdot37$ saturates
   13. Repeating the bound without $29^2$ gives
   $A(N)<1.999988337$, and without $41^2$ gives
   $A(N)<1.999956826$. Thus both squares occur.
3. Since $41^2+1=2\cdot29^2$, 29 is saturated.
   The corrections at the primes through 20,000
   now give $A(N)<1.999999902$ whenever $a\ge22$.

The first two steps use $a\ge14$, the smallest
possible exponent in this residue class. At
$a=14$, the binary successor supplies an extra
29. At $a=18$, it supplies an extra 13. Thus all
cases $a\equiv2\pmod4$ contradict the balance.

## What survives when four divides the binary exponent

For $4\mid a$ and $a\ge16$, at least one of
$17^2,23^2,31^2$ must occur. Suppose all three
are absent as full rows. Apply the saturated-set
bound using $H$, then compensate for the at
most one remaining supplier each to 5 and 13.
The [finite checks](erdos1052-four-simple-phase.py)
show that an odd row paying 5 must be at least
$37^2$, and a row paying 13 but not 5 must be at
least $109^2$. The checks only need prime powers
below those thresholds, since all other rows
already satisfy the bounds. A single supplier
that pays both is covered by the first
allowance.

Release the affected bound factors by at most
$(1+1/37^2)(1+1/109^2)$, since each factor in
the original abundance envelope is at least one.
Corrections through primes at most 500 then
give $A(N)<1.999997476$. This contradicts the
absence of all three squares. The fixed-exponent
replay separately excludes $a=12$.
