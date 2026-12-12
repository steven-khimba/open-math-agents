# Even binary exponents for the sole repeated component 3¹⁹

Let \(N\) be unitary perfect with \(3^{19}\) its only repeated odd
component. Write \(A=v_2(N)=km\), with \(k=2^t\) and \(m\) odd.
Using the existing prime-power layer obstruction, the possible even
exponents satisfy
\[
k\ge8\ \Longrightarrow\ m=1,\qquad
k=4\ \Longrightarrow\ m\text{ is prime}.
\]
The seed prime 5 excludes \(k=2\), since the repeated core already
supplies 5. The remaining even cases therefore have \(A=2^t\) or
\(A=4\ell\) for an odd prime \(\ell\).
[Pure prime-power layer obstruction](erdos1052-pure-prime-square.md#consequences-for-transfer-and-the-k2-branch)

## Cyclotomic layer abundance

The [fixed closure](erdos1052-h2-3e19-forced-terminal-2026-12-10.md)
leaves total abundance strictly below \(T=3^{14}/2^{22}\) and 14
copies of 3 for the binary forest. It forces terminal 17 and
fills the supplies at 7 and 31. For even \(A\), the binary seed
has no factor 3 and every prime dividing it is simple. Its
cyclotomic factors
\[
F_d=\Phi_{2d}(2^k)=\prod_{c\mid d}(1+2^{kc})^{\mu(d/c)}
\qquad(d\mid m)
\]
therefore have disjoint simple roots and descendant forests.
If \(K_d\) and \(J_d\) count the dyadic cost and copies of 3
supplied by the layer, its abundance is
\[
\rho_d=\frac{2^{K_d}3^{J_d}}{F_d}
       =\frac{2^{K_d-k\phi(d)}3^{J_d}}{R_d},\qquad
R_d=\prod_{c\mid d}(1+2^{-kc})^{\mu(d/c)}.
\]
The charges sum to 14. For \(d>1\) a prime power, the existing
obstruction gives \(J_d>0\) at \(k\ge4\).
[Layer budget identity](erdos1052-compressed-suppliers.md#the-budget-of-a-layer)

## Dyadic part at least eight

For \(k\ge8\), the sum of \(2^{-kc}\) over all positive odd \(c\)
is below \(1/255\). Applying the geometric product bound to
the numerator and denominator separately gives
\(254/255\le R_d\le255/254\). Intersecting the resulting bounds
for \(2^{K_d-k\phi(d)}3^{J_d}\) with \(\rho_d\in[1,T)\) leaves
only charges 0, 2, 7, 12 and 14. The corresponding scaled values
are \(1,9/8,2187/2048,3^{12}/2^{19},T\).

Two layers paying two copies each would have combined abundance
greater than \(T\). The only remaining positive charge
partitions are \(14\), \(7+7\) and \(2+12\).
Terminal 17 is present in a charged layer and is not a seed
root, because \(\operatorname{ord}_{17}(2)=8\) whereas the seed
orders have 2-adic valuation \(t+1\ge4\). Its parent is at least
67, since the first possible parent \(2\cdot17-1=33\) is
composite. The two vertices contribute at least
\((18/17)(68/67)\), exceeding the upper abundance of a
seven-copy layer. The factor \(18/17\) alone exceeds the
upper abundance of a twelve-copy layer.

In a two-copy layer, terminal 17 would spend the entire charge.
Every other terminal in that layer is an uncharged Mersenne
prime with odd index at least seven. The abundance of the
upward path from 17 is at most \((18/17)(68/66)=12/11\) by the
parent lower bound and telescoping. The excess path contributions
from all other terminals sum to at most
\(8/[3(2^7-2)]=4/189\), so the product of their path bounds is
at most \(189/185\). The whole abundance is below
\((9/8)(254/255)\), the lower bound for a two-copy layer.

Thus a single layer supplies all 14 copies. It is the initial
layer, whose factor \(2^k+1\) is 2 modulo 3 and therefore has
a prime root congruent to 2 modulo 3. If \(m>1\), one of its
prime divisors would index a second charged layer. Hence \(m=1\).

## Dyadic part four

The initial layer is exactly terminal 17, leaving 12 copies
of 3 and abundance below \(W=T/(18/17)=9034497/8388608\).
For any prime index \(\ell\mid m\), its normalized seed factor
is \(R_\ell=(1+16^{-\ell})/(17/16)\). Bounding \(R_\ell\) and
intersecting with \(\rho_\ell\in[1,W)\) leaves charge 0, 5 or
12. The prime-power layer obstruction excludes zero.

The verified collision ledgers and terminal-17 ladder exclude
every odd prime index below 353. Seventeen additional certificates
use listed seed or successor factors as discovery inputs. The
ordinary replay proves each used factor prime, checks the modular
seed condition and replays the successor collision. For index
251, a path from the 302-digit root \((2^{1004}+1)/17\) reaches
17, whose supply is already filled by the binary seed.
[Additional certificates](../../experiments/reports/h2_3e19_phase2_factor_collisions.json) ·
[FactorDB successor entry](https://factordb.com/index.php?id=1100000000291991241)

A five-copy layer
would therefore have abundance in
\[
[4131/4096-2^{-128},\,4131/4096).
\]
The exact abundance is \((4131/4096)/(1+16^{-\ell})\). The
exact replay excludes the interval with charge at most five,
omitting the fixed closure and 17. It visits 2,662 states and
its largest horizon is 428,888,961,391. Thus the first layer
for every prime divisor of \(m\) would spend all 12 available
copies. A second prime or higher prime power of the first
would require another charged layer. Finally \(m=1\) gives
\(A=4\), below the fixed closure's dyadic cost. This leaves
\(m=\ell\) with one twelve-copy layer.

~~~sh
python3 -B experiments/h2_3e19_layer_charges.py
~~~

The twelve-copy interval at phase two is still open. The
[cap-13 approach](erdos1052-h2-3e19-charge-replay-2026-12-12.md)
would bound all even exponents with \(k\ge8\) and exclude
all odd exponents, leaving this phase-two prime-index branch.

The native phase-two replay removes the isolated terminal 17
before generating prefixes, and requires abundance in
\([W/(1+2^{-148}),W)\) with a total charge of at most 12.
The verified prime-index exclusions give \(A\ge4\cdot353=1412\).
The running search uses the weaker lower bound 148 from the
indices through 31. The earlier supply bounds apply to
the remaining forest after subtracting the two copies supplied
by 17. This replay is in progress.

~~~sh
python3 -B experiments/h2_3e19_charge_replay.py \
  --native .cache_hargrave/h2-charge/native-wheel --phase-two \
  --cap 12 --minimum-a 148 --tight-tail --known-supply \
  --horizon 4722366482869645213695 \
  --refine-horizon 1496577676626844588240573268701473812127674924007423 \
  --checkpoint-dir .cache_hargrave/h2-charge/checkpoint-phase2 --chunk-size 100
~~~
