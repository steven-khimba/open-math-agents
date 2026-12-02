# Dyadic replacement when the substitute retains a repeated component

The [squarefree replacement criterion](erdos1052-dyadic-squarefree-replacement.md) excludes a repeated residual block when it can be replaced by an odd squarefree number of equivalent abundance up to powers of two. A related criterion permits repeated components in the substitute. It applies to arbitrary original odd cores and can handle a synthetic collision at a repeated base.

## A cap for numbers of dyadic unitary abundance

Let $W$ be a positive integer with unitary abundance $A(W)=\sigma^*(W)/W$ an integral power of two. Write $a=v_2(W)$ and let $R$ be the set of repeated odd bases of $W$, with exponents $e_r\ge2$. Define
\[
 G(W)=\prod_{r\in R}\frac{r^{e_r}+1}{(r-1)^{e_r}}.
\]
If $G(W)<82/75$, then a nontrivial $W$ has abundance exactly 2.

Here is the bound on the odd part. At each simple odd prime $p$, choose one edge $p\to q$ when $p+1$ has a simple odd prime divisor $q$. Every such divisor must occur in $W$ because $A(W)$ is dyadic. The odd valuation at a simple prime is one, so the chosen edges have indegree and outdegree at most one. They decrease in prime value and partition the simple primes into paths. A path ending at a terminal $u$ has abundance at most $(u+1)/(u-1)$ by the [geometric path estimate](erdos1052-dyadic-squarefree-replacement.md#squarefree-odd-part-at-dyadic-abundance).

Some terminals have dyadic successors. They are distinct Mersenne primes, and the product of their path bounds is at most $120/41$, as in the squarefree estimate. Otherwise a terminal $u$ sends some odd repeated prime $r$. Assign it one actual valuation unit of $r$ from its successor. At most $e_r$ terminals can be assigned to $r$, since $\sigma^*(W)$ has valuation exactly $e_r$ there. Each such terminal satisfies $u\ge2r-1$, so its path factor is at most $r/(r-1)$. Therefore, after including the abundance factors of the repeated prime powers themselves,
\[
 A(W/2^a)
 \le \frac{120}{41}\prod_{r\in R}
       (1+r^{-e_r})\left(\frac{r}{r-1}\right)^{e_r}
 = \frac{120}{41}G(W).
\]
This does not require the repeated rows to have only repeated recipients. The estimate uses the valuation budget only at the simple terminals.

For $a=0$ or $a\ge2$, the whole abundance is at most $(5/4)(120/41)G(W)<4$. For $a=1$ the bound is below $(3/2)(120/41)(82/75)=24/5<8$. If the abundance were 4 in that phase, the total 2-adic cost of all odd rows would be three. There could be at most three such rows, all distinct odd integers at least three. They contribute at most $(4/3)(6/5)(8/7)$, so the whole abundance would be at most $96/35<4$. Thus every nontrivial dyadic abundance in the stated range is 2.

## A substitute cap independent of repeated exponents

If $R$ is nonempty, write $r_0=\min R$ and put
\[
 P_R=\prod_{r\in R}(1-1/r)^{-1},\qquad
 C_R=\frac{2r_0}{r_0-1}(P_R-1),\qquad
 G_*(R)=e^{C_R}\prod_{r\in R}(1+r^{-2}).
\]
The same conclusion holds if $G_*(R)<82/75$, regardless of all repeated exponents. To prove this, count the charged terminals by their successor $2^km$, where $k\ge1$ and $m>1$ has prime support in $R$. Each pair $(k,m)$ contributes at most once. Its path contributes logarithm at most $2/(2^km-2)$, and
\[
 \sum_{k\ge1}\frac{2}{2^km-2}\le\frac{2}{m-1}
 \le\frac{2r_0}{(r_0-1)m}.
\]
The sum of $1/m$ over such $m$ is $P_R-1$. Including the repeated components as before gives $A(W/2^a)\le(120/41)G_*(R)$, and the same dyadic argument applies. The geometric charged-terminal estimate also underlies the [large-support sieve for ordinary unitary perfect numbers](erdos1052-terminal-prime-bounds.md#a-bound-for-the-least-repeated-prime-for-any-bounded-count).

A sufficient support test is $\sum_{r\in R}1/(r-1)\le1/26$. Then $r_0\ge27$, $P_R-1\le1/25$, and $\sum_{r\in R}r^{-2}\le1/702$. Therefore
\[
 G_*(R)\le\exp(27/325+1/702)
 \le\frac{1}{1-27/325-1/702}<82/75.
\]
In particular a dyadic abundance at a sole repeated base $r\ge29$ must be exactly 2, for every repeated exponent.

## A single repeated odd base of any size or exponent

Every nontrivial $W$ with dyadic abundance and at most one repeated odd base has abundance 2. The case without a repeated prime is the squarefree theorem. Write $r$ for the repeated base and $e\ge2$ for its exponent. A charged simple terminal is $u=2^k r^j-1$ with $k,j\ge1$. Its individual log path factor is at most $2/(u-1)\le 2^{1-k}/(r^j-1)$. For $r\ge5$ one can also discard $u\equiv0\bmod3$, since $u>3$. This allows odd $k$ when $r^j\equiv1\bmod3$ and even $k$ when $r^j\equiv2\bmod3$.

- For $r\equiv1\bmod3$, the charged log sum is at most $4r/[3(r-1)^2]$. It decreases with $r$, so at $r\ge19$ it is at most $19/243$. At $r=13$ the pair $(j,k)=(1,1)$ gives $u=25$ and can be dropped, lowering the bound to $1/27$.
- For $r\equiv2\bmod3$ and $r\ge11$, sum over the parity of $j$. For odd $j$ the factor from summing $2^{1-k}$ is $2/3$, and for even $j$ it is $4/3$. With $1/(r^j-1)\le r^{1-j}/(r-1)$, the resulting bound is $2r(r+2)/[3(r-1)(r^2-1)]$. It decreases with $r$, so it is at most $286/3600$.
- In these three cases the charged log bound $C$ satisfies $(1+r^{-2})e^C<82/75$. The exact comparison below uses $e^C\le1+C+C^2/[2(1-C)]$ for $0\le C<1$. The argument of the preceding section applies.
- At $r=7$, the first log bound gives $C\le28/108$. The pure terminal bound improves by the factor $3/4$, since a repeated 7 cannot be a simple Mersenne terminal. Thus $A(W/2^a)\le(120/41)(3/4)(50/49)e^C<16/5$. This handles $a=0$ and $a\ge2$, and the 2-adic row count handles the case of abundance 4 at $a=1$ as before.

At $r=5$, for $j=1$ keep the exact path factors $10/9$ and $40/39$ at $k=2,4$. The $k=6$ value 319 is composite, and even $k\ge8$ add log at most $1/384$. For $j=2$ the values at $k=1,5$ are 49 and 799, both composite, and keep the path factor $100/99$ at $k=3$. Odd $k\ge7$ add log at most $1/1152$. For $j\ge3$ sum by the parity of $j$ using
\[
 \sum_{j\ge3}\sum_{k\text{ eligible}}\frac{2^{1-k}}{5^j-1}
 \le \frac{125}{124}
       \frac{(2/3)5^{-3}+(4/3)5^{-4}}{1-5^{-2}}.
\]
Together the log tails total $101/8928$. Using $e^x\le1/(1-x)$, the product of the pure cap, repeated factor and all charged path factors is at most
\[
 \frac{120}{41}\frac{26}{25}\frac{10}{9}\frac{40}{39}\frac{100}{99}
 \frac1{1-101/8928}<\frac{32}{9}.
\]
Thus $A(W)<4$ when $a=0$ or $a\ge3$. At $a=1,2$ it is below 8. If it were 4, there would be at most $a+2\le4$ odd rows by the dyadic cost. Their abundance times the binary factor is bounded by the product for the smallest four odd integers times $3/2$, which is below 4.

At $r=3$ the pure cap drops to $60/41$, since simple 3 cannot be present. For $e=2$, at most two terminals may be charged. The smallest possible distinct charged terminals are 5 and 11. Thus their combined path factor is at most $(3/2)(6/5)$. Including $1+1/3^2$ gives $A(W/2^a)\le120/41<16/5$.

For $r=3$ and $e\ge3$, test primality at $1\le j\le5$ and $1\le k\le9$. The exact replay multiplies the path factors for the 19 surviving primes. The other pairs have total log contribution at most
\[
 T=2^{-8}\sum_{j=1}^5\frac1{3^j-1}+\frac3{728}.
\]
The first term covers $j\le5$ and $k\ge10$. For $j\ge6$ the bound comes from summing $2/(3^j-1)\le(2\cdot729/728)3^{-j}$. Multiplying the finite product by $1/(1-T)$ gives a charged path bound below $131/50$. Therefore
\[
 A(W/2^a)\le\frac{60}{41}\frac{28}{27}\frac{131}{50},
 \qquad
 \frac{257}{256}\frac{60}{41}\frac{28}{27}\frac{131}{50}<4.
\]
This handles $a=0$ and $a\ge8$. For $1\le a\le7$ it gives whole abundance below 8. The option $A(W)=4$ allows at most $a+2$ odd rows, and even the product for the smallest $a+2$ odd integers times the actual binary factor is below 4. All comparisons are verified below.

## Replacement criterion

Let $N$ be unitary perfect and let $X$ be its canonical residual odd block, containing the repeated components and their simple descendants. Then $A(X)=2^c/D$ for the odd binary transfer $D$. Suppose an odd $Y$ is coprime to $N/X$, with $A(Y)=2^d/D$. Assume $G(Y)<82/75$, the support-only test $G_*(R_Y)<82/75$ for nonempty repeated support $R_Y$, or that $Y$ has at most one repeated odd base. The odd part of $N/X$ is squarefree. Hence $W=Y(N/X)$ has exactly the repeated odd prime powers of $Y$, and the tests depend only on those repeated components or their support. It is nontrivial since the binary row survives, and $A(W)=2^{d-c+1}$. The cap forces $d=c$ and $A(W)=2$.

In particular the existence of such a $Y$ with $A(Y)>2$ is impossible for a unitary perfect $N$. The criterion also lets one reduce a prospective solution to a constrained class of ordinary unitary perfect numbers when $A(Y)<2$. The new restriction requires the entire substituted support to be coprime to the complement and its reduced denominator to equal $D$. A collision in the unrestricted canonical closure need not admit such a substitute.

## An explicit family with an unavoidable squarefree collision

Suppose
\[
 D=31\cdot61\cdot M,
\]
where $M$ is any squarefree product of Mersenne primes at least $127$, including $M=1$. Suppose the actual repeated exponent at 31 is $2\bmod4$, and each of $13,37,19,5$ has odd exponent in $N$, allowing exponent one. The occurrence of 31 in $D$ already requires 31 to be repeated, as does the occurrence of 61. The other repeated components of $N$ are unrestricted.

The synthetic squarefree construction fails because 31 is a root and is supplied again by $61+1=2\cdot31$. Instead take an odd $Y$ with components
\[
 61,\quad 31^2,\quad13,\quad37,\quad19,\quad5,\quad3,\quad7,
 \quad q\text{ for each prime }q\mid M.
\]
The root 31 lies in $X$. Since the exponent there is an odd multiple of two, $31^2+1=2\cdot13\cdot37$ divides the actual successor at 31. The odd-exponent assumptions give the simple closure edges from $13,37,19,5$ to $7,19,5,3$ in the actual residual support. If a target is repeated it belongs to $X$ already. The Mersenne roots belong to $X$ as prime factors of $D$. It follows that $Y$ is coprime to $N/X$. The exponent at 61 needs no parity restriction because its only odd synthetic child is the repeated base 31, already in $X$.

In $Y$ the factor 31 from $61+1$ cancels one of the two denominator copies of 31. The exact successors at the other displayed rows cancel the six denominator primes $13,37,19,5,3,7$. The dyadic cost of the eight displayed rows is $12$, so
\[
 A(Y)=\frac{4096}{31\cdot61}\prod_{q\mid M}(1+1/q)
     =\frac{2^d}{D}>2,\qquad
 G(Y)=\frac{31^2+1}{30^2}=\frac{481}{450}<\frac{82}{75}.
\]
This rules out the whole family by the replacement criterion. If the forced descendants of 31 were all simple in the original number, they would already contribute enough abundance to rule it out. The replacement also covers the case where some descendants are repeated, with the original parity conditions above. The same replacement without the row 61 excludes $D=31^2 M$ under the same conditions at 31 and its descendants. Its abundance is $(2048/961)\prod_{q\mid M}(1+1/q)>2$ and it has the same value of $G$. This family directly uses a nonsquarefree reduced denominator, so squarefree replacement has no witness.

## A nonsquarefree replacement of abundance below two

Suppose instead $D=7^3 M$, where $M$ is a squarefree product of Mersenne primes at least $31$. Assume the actual exponent at 7 is an odd multiple of three and the exponents at 43 and 11 are odd, with simple exponents allowed. The successor chain of $7^3$ is
\[
 7^3+1=8\cdot43,\qquad 43+1=4\cdot11,\qquad
 11+1=4\cdot3,\qquad 3+1=4.
\]
It follows from the actual exponents that 43, 11 and 3 all belong to $X$. Taking $Y=(7^3)\cdot43\cdot11\cdot3\cdot M$ gives a coprime replacement with reduced denominator $D$ and abundance
\[
 A(Y)=\frac{512}{343}\prod_{q\mid M}(1+1/q)<2.
\]
The bound follows from $\sum_{q\mid M}1/q\le(32/31)\sum_{h\ge5,\ h\ \mathrm{odd}}2^{-h}=4/93$ and $\prod(1+1/q)\le93/89$.

The replacement would give an ordinary unitary perfect number with sole repeated base 7 to exponent three, by the singleton dyadic theorem. This is impossible by the same forced chain. The simple prime 3 is already supplied by 11, so the binary exponent is even. The binary seed is then $2\bmod3$, forcing a seed prime $p\equiv2\bmod3$. It cannot be the repeated base 7, so it is simple. Its successor supplies another copy of 3, a contradiction. This example needs the ordinary unitary perfect reduction because its synthetic abundance is below two. No bound on the unrestricted binary exponent follows.

```sh
python3 - <<'PY'
from fractions import Fraction as F
from math import isqrt, prod

assert F(5, 4) * F(120, 41) * F(82, 75) == 4
assert F(3, 2) * F(120, 41) * F(82, 75) == F(24, 5)
assert 1/(1-F(27, 325)-F(1, 702)) < F(82, 75)
assert F(3, 2) * F(4, 3) * F(6, 5) * F(8, 7) == F(96, 35) < 4
components = (61, 31**2, 13, 37, 19, 5, 3, 7)
successors = (2*31, 2*13*37, 2*7, 2*19, 4*5, 2*3, 4, 8)
assert tuple(x+1 for x in components) == successors
assert prod(F(x+1, x) for x in components) == F(4096, 31*61) > 2
assert F(31**2+1, 30**2) == F(481, 450) < F(82, 75)
assert prod(F(x+1, x) for x in components[1:]) == F(2048, 961) > 2
def exponential_cap(cost):
    return 1 + cost + cost**2/(2*(1-cost))

for r, cost in ((11, F(286, 3600)), (13, F(1, 27)), (19, F(19, 243))):
    assert (1+F(1, r*r))*exponential_cap(cost) < F(82, 75)
assert F(120, 41)*F(3, 4)*F(50, 49)*exponential_cap(F(28, 108)) < F(16, 5)
assert 319 == 11*29 and 49 == 7*7 and 799 == 17*47
tail5 = F(1, 384)+F(1, 1152)+F(125, 124)*(F(2, 3*5**3)+F(4, 3*5**4))/(1-F(1, 25))
assert tail5 == F(101, 8928)
assert F(120, 41)*F(26, 25)*F(10, 9)*F(40, 39)*F(100, 99)/(1-tail5) < F(32, 9)
assert F(60, 41)*F(3, 2)*F(6, 5)*F(10, 9) == F(120, 41) < F(16, 5)

def prime(x):
    return x > 1 and all(x % d for d in range(2, isqrt(x)+1))

possible3 = (2**k*3**j-1 for j in range(1, 6) for k in range(1, 10))
small3 = [p for p in possible3 if prime(p)]
assert len(small3) == 19
tail3 = sum(F(1, 3**j-1) for j in range(1, 6))/256 + F(3, 728)
assert prod(1+F(2, p-1) for p in small3)/(1-tail3) < F(131, 50)
assert F(257, 256)*F(60, 41)*F(28, 27)*F(131, 50) < 4
assert tuple(x+1 for x in (7**3, 43, 11, 3)) == (8*43, 4*11, 4*3, 4)
assert prod(1+F(1, x) for x in (7**3, 43, 11, 3)) == F(512, 343)
assert F(512, 343)*F(93, 89) < 2
for a in range(1, 8):
    assert (1+F(1, 2**a))*prod(1+F(1, p) for p in range(3, 3+2*(a+2), 2)) < 4

print('Dyadic thresholds, all singleton supports and the replacement families verified.')
PY
```
