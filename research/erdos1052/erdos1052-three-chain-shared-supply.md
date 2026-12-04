# A bounded shared base and a power-of-two terminal exponent

An odd prime base has shared supply if at least two distinct primary
rows have successors divisible by it. The binary row is included.
In a full-primary chain cover, any such base belongs to a terminal.
A nonterminal row receives its entire valuation from its immediate
larger row on the chain.

For three chains, two new restrictions hold.

- When 5 supplies 3 and $a=v_2(N)\ge29$, there is a shared odd base at
  most 3,607. When 11 supplies 3 and $a\ge35$, there is one at most 194,269.
- Beyond an effectively bounded $a$, the binary successor has exactly
  one prime divisor $p$ above $L=22{,}732{,}654{,}077{,}552$. It occurs
  just once in the binary successor, and its exponent in $N$ is a
  power of two. In the Fermat-seed branch that exponent is at least two.

The two branches and the bounds on the chain cover come from the
[terminal supply argument](erdos1052-primary-chain-terminal-supply.md)
and the [classification of supply to 3](erdos1052-three-chain-three-supply.md).

## The small shared base

The [December 4 Left to Solve shared-supplier result](https://lefttosolve.com/p/Erdos1052.erdos_1052/agent.txt)
gives an unrestricted lower bound on
$\prod_{r\ {\rm shared}} r/(r-1)$ by using full payment at every small
non-shared base. The following replay uses the same local implication
with the more restrictive three-chain profiles.

In increasing row order, if $q\mid y+1$ and $y$ supplies all of the
valuation at $q$, then the actual row at $q$ is $q^{v_q(y+1)}<y$.
It already appears in the prefix and has received no other contribution.
A failure of either condition, for any genuine extension, witnesses a
shared base. In particular a missing $q$ is a witness here because a
row supplied in full would be strictly smaller than $y$.

The exact replay follows both profiles from the classification of 3,
requiring $3$ and its selected larger row 5 or 11. It cuts on each
failure of full payment and records the least failed base. The
ordinary fullness and terminal-count checks run before recording
a witness, and the binary row supplies no assumed odd valuation
in this replay. Thus any recorded cut used by an actual solution
exhibits a shared base even if the second supply later comes from
the binary component.

| Supplier to 3 | First empty depth | Largest recorded witness | Odd-abundance cap for other exits |
|---:|---:|---:|---:|
| 5 | 13 | 3,607 | $171523813933056/85761907157507$ |
| 11 | 15 | 194,269 | $27122770013847552/13561385007599975$ |

Each cap $M$ includes stopping at a prefix or leaving the search past
its abundance cutoff. They satisfy $M/(2-M)<2^{29}$ and $<2^{35}$,
respectively. Thus for the stated $a$ the solution must exit through a
shared-base witness. Since $a$ is even in either profile, the first
relevant exponents are 30 and 36.

Run `python3 erdos1052-primary-chain-terminal-probe.py --shared-supply` to reproduce the bounds.

## The large binary supplier occurs once

For $a>L^2$, the earlier two-form reduction gives a Fermat seed
$2^a+1=p$, or
$$
2^a+1=F p^j,\qquad
a=bm,\quad b=2^{v_2(a)}\le L/2,\quad m\text{ prime},\quad F=2^b+1.
$$
Here $p>L$, $F$ has all its prime factors at most $L$, and $b$ belongs
to a fixed finite set. Put $X=2^{a/2}$, an integer because $a$ is even.
In the prime-index case, $X^2+1=Fp^j$.

The effective Schinzel–Tijdeman bound for $f(X)=F p^j$ with
$f(T)=T^2+1$ bounds $j$ in terms of the fixed $F$.
For each fixed $j\ge3$, the effective superelliptic bound then bounds
$X$. These are Theorems 2.3 and 2.1 of
[Bérczes, Evertse and Győry](https://arxiv.org/abs/1301.7168).

If $j=2$ and $F$ is square, factoring $Fp^2-X^2=1$ is impossible
for $X>0$. If $F$ is nonsquare, $X+\sqrt F\,p$ and
$X-\sqrt F\,p$ are algebraic integers with product $-1$.
They are units, and dividing their sum by $2X$ makes it an S-unit
equation over the places above 2 of $\mathbb Q(\sqrt F)$ because
$X$ is a power of 2. Effective S-unit finiteness bounds $X$ here too.
There are finitely many $F$, so beyond an effective threshold $j=1$
in both seed forms. In the prime-index case $p\equiv1\bmod3$ because
both $2^a+1$ and $F$ are $2\bmod3$.
[Effective S-unit theorem](https://arxiv.org/abs/1107.5756).

## The exponent of the moving primary

Let $p^e$ be the terminal primary based on this large seed prime.
For $a\ge69$, at most one terminal *base* exceeds $L$. Every odd
factor of $p^e+1$ other than the base of its immediate smaller
chain row must itself be a terminal base. Its base cannot be
$p$. Consequently at most one prime above $L$ divides $p^e+1$,
and any such prime must be the base of that smaller chain row.

Write $e=dm$ with $d$ a power of 2 and $m$ odd. Here $m$ refers
to the odd part of $e$, independently of the odd part of $a$.
For sufficiently large $p$, the divisor $A=p^d+1$ of $p^e+1$
has a prime factor exceeding $L$.

- If $d\ge2$, write $U=p^{d/2}$. If $A=U^2+1$ had all its
  prime factors at most $L$, the algebraic integers $U+i$ and
  $U-i$ would be units outside the places above primes at most $L$.
  Their fixed difference $2i$ gives an S-unit equation, bounding
  $U$ uniformly over all $d$.
- If $d=1$, use the previous section to write $Fp=2^a+1$, with
  $F$ from a fixed finite set, including $F=1$ for the Fermat seed.
  If $p+1$ had all its prime factors at most $L$, then
  $F(p+1)-2^a=F+1$ would give a two-term S-unit equation after
  division by $F+1$. The primes of $F(F+1)$ can be included in the
  fixed set, so again $p$ is bounded.

Let $q>L$ be this unique larger prime. If $m>1$, Zsigmondy's
theorem gives a prime of order $2e$ for base $p$. As $e\ge3$ and
$p$ is odd, none of its exceptions applies. This prime divides
$p^e+1$ but does not divide $p^d+1$. It differs from $q$ and
is therefore at most $L$. Hence $2e\le L-1$. There are finitely
many such pairs $(d,e)$.
[Zsigmondy's primitive divisor theorem](https://doi.org/10.1007/bf01692444).

For a fixed pair with $m>1$, the integer
$$
B(p)=\frac{p^e+1}{p^d+1}
$$
is congruent to $m$ modulo $p^d+1$. Since $q>L>m$, $q$ does
not divide $B(p)$, so all factors of $B(p)$ are at most $L$.
The monic polynomial $B(T)$ has at least two distinct roots.
Choose two of them, $\zeta_1,\zeta_2$, in a fixed splitting field.
The factors $p-\zeta_i$ are algebraic integers and, by the
factorization of $B(p)$, are units outside the places above primes
at most $L$. Their fixed difference gives an S-unit equation
after enlarging the fixed set to include the prime divisors of
$\zeta_2-\zeta_1$. Thus $p$ is bounded for this pair. Taking the
maximum over the finitely many pairs shows that $m=1$ for all
sufficiently large $a$. The reduction is effective, but the
resulting bound has not been evaluated.

The Fermat prime is $2\bmod3$ and larger than the sole donor
to 3, so its exponent $e$ in $N$ is even. Combined with the
reduction, $e$ is a power of two of size at least 2. It receives
one copy from the binary row and at least one from another row,
so it is shared. The explicit small shared-base bound forces a
second shared prime and hence a second repeated odd base in this
branch. If $e\ge 2^{44}$, every odd factor of $p^e+1$ has order
$2e$ for base $p$ and is greater than $L$. Thus the whole odd part
$(p^e+1)/2$ is the single prime power immediately below $p^e$ on
its chain.

## Twice an odd binary exponent with supplier 5

Suppose $a=2m$ with $m$ odd and 5 is the sole supplier of the
simple nonterminal 3. In the three-chain cover, the only such
numbers are 60 and 87,360.

The simple row 5 must receive one unit from $2^a+1$, since
$5\mid 2^{2m}+1$. Thus it is terminal and all other contributions
to 5 are zero. To test whether the seed has another prime greater
than $738{,}248$, mark 5 as supplied once and reserve a terminal
slot for the large prime. The exact prefix audit terminates at
depth 11, with largest inspected successor $738{,}248$ and cap
$5178392576/2589196415$. This cap gives $2^a<2^{25}$. Therefore
for $a\ge26$ every seed prime is at most $738{,}248$.

Besides 5, at most two other primes divide the seed. Each such
prime $r$ is $1\bmod4$, and lifting gives
$$
v_r(2^a+1)\le v_r(2^{r-1}-1)+v_r(m).
$$
Indeed, the order $o$ of 2 modulo $r$ divides both $2a$ and $r-1$.
Applying lifting to $2^o-1$ shows that its valuation equals
$v_r(2^{r-1}-1)$ and that
$v_r(2^{2a}-1)=v_r(2^o-1)+v_r(2a/o)$. Here $v_r(2a/o)=v_r(m)$.

A prime sieve and modular exponentiation give the two largest
weights $r^{v_r(2^{r-1}-1)}$ among eligible primes other than 5
as $1{,}194{,}649=1093^2$ and $738{,}217$. The product of the
extra powers $r^{v_r(m)}$ for both primes is at most $m$. Hence
$$
2^a+1\le 5\cdot1{,}194{,}649\cdot738{,}217\cdot a/2.
$$
This fails at $a=47$ and thereafter since $(2^a+1)/a$ is
strictly increasing for integral $a\ge2$.

The small census through $a=19$ is already known. The remaining
exponents are $22,26,30,34,38,42,46$. At all except 22 the seed
has more than three distinct factors. At 22 its complete
factorization is $5\cdot397\cdot2113$, and the exact abundance
search finishes without a match. Both small solutions satisfy
the hypotheses. Run `python3 erdos1052-primary-chain-terminal-probe.py --twice-odd-donor-five` to reproduce the exclusion.

## Repeated predecessors at fixed terminal exponent

Fix the exponent $e$ of the moving primary $p^e$. At sufficiently
large $a$ its immediate smaller chain row has the form $q^f$ for
the unique prime $q>L$ in $p^e+1$. For any fixed $k\ge2$, there
are only finitely many $a$ with $k\mid f$. To see this, write
$p^e+1=uq^f$, where every prime factor of $u$ is at most $L$.
With $Fp=X^2+1$ as above,
$$
(X^2+1)^e+F^e=F^e u q^f.
$$
Write $F^e u=DV^k$ by reducing each exponent modulo $k$, so
$D$ ranges over a fixed finite set. Put $Y=Vq^{f/k}$. The
polynomial $(T^2+1)^e+F^e$ has $2e$ distinct roots, since
its derivative can vanish only at 0 or the roots of $T^2+1$,
where the polynomial is nonzero. The effective superelliptic
bound applies for $k\ge3$, and the effective hyperelliptic
bound applies for $k=2$ and $e\ge2$.
[Bérczes, Evertse and Győry, Theorems 2.1–2.2](https://arxiv.org/abs/1301.7168).

For $k=2$ and $e=1$ the equation is $DY^2-X^2=1+F$.
When $D$ is square this is a fixed difference of two squares
and gives finitely many possibilities. Otherwise
$X+\sqrt D\,Y$ and $X-\sqrt D\,Y$ multiply to $-(1+F)$.
Their sum is the power of 2 given by $2X$. This gives an S-unit
equation over the places above the primes dividing $2(1+F)$.
[Effective S-unit theorem](https://arxiv.org/abs/1107.5756).

Along any unbounded sequence with fixed $e$ and repeated
predecessors, the least prime divisor of their exponents must
tend to infinity.
