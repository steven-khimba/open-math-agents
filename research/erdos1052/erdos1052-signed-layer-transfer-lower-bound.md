# Transfer bounds from signed cyclotomic layers

Let $a=v_2(n)=2m$ for a unitary perfect number $n$ and odd $m$. Let $D$ be its binary transfer to repeated odd bases. Take any set $L$ of $r\ge1$ distinct prime divisors of $m$, each at least 73. Count in $s$ the primes $\ell\in L\setminus\{\max L\}$ that are $1$ or $11\pmod{12}$ and have $2^{b_\ell}-1$ prime, where $b_\ell$ is the odd integer among $(\ell-1)/2$ and $(\ell+1)/2$. For the residue $11\pmod{12}$, count $\ell$ only if there is another $q\in L$ with $\ell<q\le2\ell+1$ and $\chi_8(q)=\chi_8(\ell)$, where $\chi_8$ is the quadratic character defined below. Then

$$
\Omega(D)\ge 2(2^r-1)-s-1\ge 2(2^r-1)-r.
$$

Drop the final subtraction of one if 3 is repeated, absent, or already supplied as a simple prime by the initial seed layer. The primes in $L$ may be adjacent among the prime divisors of $m$. The estimate allows arbitrary transfer support, residual width and simple forest topology. Independently, every prime-index layer $\ell\mid m$ with $\ell\ge7$ spends at least one unit in **each** of its signed halves.

## Signed factors and their input budgets

For odd $c$ set $S_c^\sigma=2^c+\sigma2^{(c+1)/2}+1$, where $\sigma\in\{+1,-1\}$. Write $\chi_8(j)=1$ at $j\equiv1,7\pmod8$ and $-1$ otherwise for odd $j$. The [signed cyclotomic factorisation](erdos1052-pure-prime-square.md#the-split-seed-excludes-all-other-pure-negative-layers-at-k2) gives coprime positive integers

$$
G_d^\sigma=\prod_{c\mid d}(S_c^{\sigma\chi_8(d/c)})^{\mu(d/c)},\qquad
G_d^+G_d^-=\Phi_{4d}(2).
$$

Assign each simple prime dividing a signed factor and all its simple descendants to that half. Each simple seed prime occurs once in $2^a+1$, so it occurs in only one half among all layers. Each simple descendant has a unique supplier, so the assigned forests are pairwise disjoint. A repeated seed valuation is charged directly to the factor containing that occurrence. The other charges count the repeated output of each half's assigned simple vertices. Distinct halves use disjoint valuation units of $D$, including when they supply the same repeated base. If a half is pure, meaning it spends no units, cancellation gives its simple abundance as $2^C/G_d^\sigma$ for a nonnegative integer $C$. This abundance is at least one and strictly below two, the latter because the binary row itself contributes $1+2^{-a}>1$.

## The logarithmic estimates

Take a nonempty squarefree product $d$ of primes in $L$, write $\eta=\mu(d)$, and let $\ell$ be its least prime. Put $B=(\ell-1)/2$, $x=2^B$ and $\alpha_c=2^{(1-c)/2}$. The normalized logarithm is

$$
\log\frac{G_d^\sigma}{2^{\varphi(d)}}=
\sum_{c\mid d}\mu(d/c)\log\big(1+\sigma\chi_8(d/c)\alpha_c+\alpha_c^2/2\big).
$$

The $c=1$ multiplier is $(1/2)^\eta$ at $\sigma=-\chi_8(d)$ and $(5/2)^\eta$ at the opposite sign. Denote by $R$ the log sum over $c>1$ for either half. For $t\le1/4$ and $h\in\{-1,1\}$,

$$
\left|\log(1+ht+t^2/2)-ht\right|\le t^2.
$$

Indeed the derivative of the difference is $-ht^2/[2(1+ht+t^2/2)]$, with denominator at least $3/2$. Integrate from zero. The first term of $R$ has linear part $\mu(d/\ell)\sigma\chi_8(d/\ell)/x$. In the dyadic-centred half this is $\eta\chi_8(\ell)/x$. Write every other divisor $c>1$ as $\ell+2j$, so that $\alpha_c=2^{-j}/x$. These divisors are coprime to 3. Depending on the residue of $\ell\pmod3$, either $j\equiv1$ or $j\equiv2\pmod3$ is excluded. Thus their total linear weight in units of $1/x$ is bounded by $5/7$. The total error of all terms, including at $c=\ell$, is at most

$$
\frac{1}{x^2}\sum_{j\ge0}4^{-j}=\frac{4}{3x^2}.
$$

Consequently $|R|\le12/(7x)+4/(3x^2)<1/40000000000$ at $x\ge2^{36}$, and the leading term determines its sign. In the half centred at $(5/2)^\eta$, the unique possible pure abundance between one and two is $We^{-R}$, where $W=5/4$ if $\eta=-1$ and $W=8/5$ if $\eta=1$. The first lies strictly in $[1.245,1.252)$, using $1-|R|\le e^{-R}\le1/(1-|R|)$. It cannot include simple 3 because its abundance is below $4/3$, so the [pure no-3 gap](erdos1052-pure-prime-square.md#pure-negative-squarefree-layers-at-k2) excludes it. The second exceeds [the pure no-3 cap of 1.319](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer), so it must contain simple 3. This exception can occur in at most one half across all layers.

## The dyadic-centred half must charge or contain a prescribed terminal

If $R>0$, its possible pure abundance is $2e^{-R}$. Since $0<2-2e^{-R}\le2R<1/20000000000$, the [global pure gap below two](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests) excludes it.

If $R<0$, its possible pure abundance is $A=e^{-R}$ with $x\log A<2$. For an included terminal $p$, the inequality $\log(1+1/p)\ge1/(p+1)$ excludes $p+1\le x/2$. Every terminal of a pure forest is a Mersenne prime. Its exponent is therefore at least $B$ and odd, since $B\ge36$. Partition the forest into upward paths starting at terminals by choosing one child below each parent to continue a path. Consecutive prime values satisfy $p'\ge2p-1$, so a path starting at $p$ contributes at most $2/(p-1)$ to log abundance. Distinct terminals have distinct exponents. If the first eligible terminal $2^{b_\ell}-1$ is absent, the remaining exponents are $B+2,B+4,\ldots$ when $B$ is odd and $B+3,B+5,\ldots$ when $B$ is even. For $j\ge1$ we have $2^j x-2\ge2^j(x-1)$. Thus the upper bound for $x\log A$ is at most

$$
\frac{2x}{x-1}\sum_{j\ge2,\,j\text{ even}}2^{-j}=\frac{2x}{3(x-1)}
\quad\text{or}\quad
\frac{2x}{x-1}\sum_{j\ge3,\,j\text{ odd}}2^{-j}=\frac{x}{3(x-1)},
$$

respectively. If $B$ is odd and the first two eligible terminals are absent, the exponent offsets start at four, giving the stronger bound $x/(6(x-1))$.

For squarefree $d$ and $c\mid d$ the linear log sign in the dyadic-centred half is $-\eta\mu(c)\chi_8(c)$. Composite $c>\ell$ could have the opposite sign from the $c=\ell$ term even if $\chi_8(c)=\chi_8(\ell)$. Such a $c$ is at least $\ell^2$, so its offset $j$ is at least 12. The additional weight from all such $c$ is at most $\sum_{j\ge12}2^{-j}=1/2048$. The remaining opposite-sign terms come from primes $c=\ell+2j$ with $3\nmid c$ and $\chi_8(c)\ne\chi_8(\ell)$. Here the weight sum is over a period of 12 in $j$, with factor $1/(1-2^{-12})$ to include later periods. The following table gives this weight and the parity of $B$.

| $\ell\pmod{24}$ | Parity of $B$ | Opposite-sign linear weight |
| --- | --- | ---: |
| 1 or 13 | even | $136/455$ |
| 5 or 17 | even | $236/455$ |
| 7 or 19 | odd | $178/455$ |
| 11 or 23 | odd | $68/455$ |

Subtract the displayed weight, the composite allowance $1/2048$, and the normalized logarithmic error $4/(3x)$ from one to lower-bound $x\log A$. For even $B$ this lower bound exceeds $x/(3(x-1))$. For $\ell\equiv11,23\pmod{24}$ it exceeds $2x/(3(x-1))$. In both cases the first eligible terminal is forced. The residues 5 and 17 make its exponent a multiple of three greater than three, so those two classes cannot be pure.

For $\ell\equiv7,19\pmod{24}$ the first eligible exponent $B$ is also a multiple of three greater than three. Both offsets $j=2,3$ contribute to the table. If either $\ell+4$ or $\ell+6$ is absent from $d$, remove at least $1/8$ from the opposite-sign allowance. The resulting lower bound exceeds $2x/(3(x-1))$, a contradiction. When both primes are present, the lower bound is still greater than $x/(6(x-1))$. Thus the next exponent $B+2$ is forced. This is the first eligible exponent $b_{\ell+4}$ for the companion prime $\ell+4\equiv11,23\pmod{24}$. The companion belongs to $L$ and cannot be its largest prime because $\ell+6\in L$ as well.

For the extra condition in residue $11\pmod{12}$, first take the ordinary case in which the least prime is $\ell$ and the forced terminal is $x-1$. Put $u=1/x$. The leading term of $\log A$ is either $\log(1+u+u^2/2)$ or $-\log(1-u+u^2/2)$. In the first case its shortfall from the terminal contribution $-\log(1-u)$ equals $-\log(1-(u^2+u^3)/2)\ge u^2/2$. In the second it is $\log(1+u^2/[2(1-u)])\ge u^2/[2(1-u)+u^2]>u^2/2$. The prime $c>\ell$ contributes positively to $\log A$ only if $\chi_8(c)=\chi_8(\ell)$. If no prime $q$ with the required character lies in $(\ell,2\ell+1]$, every positive term after the first has $c\ge2\ell+3$, including composite $c$. The first possible $\alpha_c$ is then at most $1/(4x^2)$, and the sum over all odd candidate $c$ coprime to 3 is at most $(12/7)/(4x^2)$. Including logarithmic errors gives the upper bound

$$
\frac{12}{7}\frac{1+1/(4x^2)}{4x^2}<\frac{1}{2x^2},
$$

so these terms cannot supply the terminal shortfall. In the exceptional case the companion index $\ell_0+4$ has the required larger prime $\ell_0+6$ of the same character, since $\ell_0\equiv7,19\pmod{24}$.

Each pure dyadic-centred half is therefore assigned a terminal from an index counted by $s$. In the ordinary cases the index is its least prime, which cannot be the largest element of $L$, by the prime-index result below. In the exceptional cases the index is its companion. The same terminal cannot belong to two signed halves. At most $s$ dyadic-centred halves are pure, and at most one of the opposite halves is pure. Counting the other halves proves the bound.

### Two distinct large prime divisors

If $L=\{\ell,q\}$ with $73\le\ell<q$, the two prime-index layers spend four units. In the mixed layer $d=\ell q$, the half centred at $(5/2)^\eta$ spends a fifth unit unless it contains simple 3. The dyadic-centred half spends a further unit except possibly in these cases:

- $\ell\equiv13\pmod{24}$ and $2^{(\ell+1)/2}-1$ is prime.
- $\ell\equiv11\pmod{24}$, $2^{(\ell-1)/2}-1$ is prime, $q\le2\ell+1$ and $\chi_8(q)=-1$.

Here $\eta=1$, so $\chi_8(\ell)=1$ makes the dyadic correction positive. The residue $5\pmod{24}$ forces a composite terminal, while the residue $19\pmod{24}$ would require two additional prime divisors. These are all the other residues with $\chi_8(\ell)=-1$. In particular, if simple 3 is unavailable to this layer and neither exception holds, the three layers together spend at least six units. Each additional power $\ell^j$ or $q^j$ with $j\ge2$ spends at least one more unit by the [nonsquarefree prime-power obstruction](erdos1052-charged-layer-determination.md#a-uniform-multiplicity-budget-in-the-odd-binary-exponent).

### A primitive source in every layer with two charged halves

The [imprimitive-factor criterion](erdos1052-layer-strata.md#removing-a-possible-imprimitive-factor) leaves at most one imprimitive prime in $\Phi_{4d}(2)$, its largest index prime appearing once. If both halves spend transfer, the half free of imprimitive factors therefore has either a direct repeated seed prime or a simple seed root whose tree supplies transfer. In either case its source prime $p_d$ has order exactly $4d$ for 2, so $p_d\ge4d+1$.

In particular there are at least $2^r-2-s$ selected squarefree layers with primitive transfer sources of distinct orders. For the set $\mathcal C$ of these doubly charged layers, write $D_0$ for the direct seed transfer and $U$ for the simple seed roots whose trees spend transfer. Distinct indices give distinct source primes and hence

$$
D_0\prod_{p\in U}p\ge\prod_{d\in\mathcal C}(4d+1).
$$

In the six-unit case for $L=\{\ell,q\}$ the mixed layer thus supplies either a direct repeated prime or a charged simple root of size at least $4\ell q+1$.

### Arithmetic check of the constants

```python
from fractions import Fraction as Q

def chi8(c):
    return 1 if c % 8 in (1, 7) else -1

x = 2**36
error = Q(1, 2048) + Q(4, 3*x)
odd_bound = Q(2*x, 3*(x-1))
even_bound = Q(x, 3*(x-1))
assert Q(12, 7*x) + Q(4, 3*x*x) < Q(1, 40000000000)

weights = (136, 236, 178, 68, 136, 236, 178, 68)
for l, weight in zip((1, 5, 7, 11, 13, 17, 19, 23), weights):
    terms = [j for j in range(1, 13)
             if (l+2*j) % 3 and chi8(l+2*j) != chi8(l)]
    tail = sum(Q(1, 2**j) for j in terms) / (1-Q(1, 2**12))
    assert tail == Q(weight, 455)
    if l in (7, 19):
        assert 2 in terms and 3 in terms
        assert 1-tail+Q(1, 8)-error > odd_bound
        assert 1-tail-error > odd_bound/4
    elif l in (11, 23):
        assert 1-tail-error > odd_bound
    else:
        assert 1-tail-error > even_bound
```

## Every prime-index layer at least seven spends both units

For a prime $\ell\ne5$, its two signed factors are $S_\ell^\sigma$ and $S_\ell^{-\sigma}/5$, with the sign giving the location of 5. For $\ell\ge73$, the divided half has pure abundance in $[1.245,1.252)$ by the preceding estimate, now with just the one normalized term. If the undivided half has positive sign, a pure abundance lies in the global gap below two, since its deviation from two is smaller than $2/x+1/x^2<1/20000000000$ at $x\ge2^{36}$.

In the undivided minus half, purity would give $A=2x^2/(2x^2-2x+1)<1+1/(x-1)$. Thus every prime in that forest exceeds $x-1$ and every terminal needs cost at least $B+1$. The total cost is $2B+1$, forcing a single unary chain. Starting at the anchor 1, each upward step is $p\mapsto2^t p-1$. The difference of the root from $2^{2B+1}$ equals the sum of powers of two at its distinct reverse costs. Here the difference is $2^{B+1}-1$, so the chain vertices are $(2x-2)2^i+1$ for $0\le i\le B$. The first ten vertices modulo 11, where 2 has order ten, force $2x-2\equiv0\pmod{11}$, else a prime greater than 11 would be a multiple of 11. Hence $10\mid B$, and writing $x=y^5$ makes the penultimate vertex $x^2-x+1$ divisible by $y^2-y+1$. The divisor is proper for $y\ge2$. The [pure-half Lean proof](erdos1052-pure-half-chain.lean) checks the chain obstruction.

For $7\le\ell\le71$, exact factorizations force either a repeated occurrence within the half or a copy of 5 already supplied by the initial factor. A copy of 5 is incompatible with a pure noninitial half whether the initial 5 is repeated or simple. The following PARI/GP replay verifies this finite interval. It checks primality and reconstructs every factorization used, so each closure contradiction is independent of primality heuristics.

```gp
checkedfactor(n) = {
  my(f = factorint(n));
  if(factorback(f) != n, error("factorization product"));
  for(i = 1, matsize(f)[1], if(!isprime(f[i,1]), error("factor primality")));
  f
};

impossiblepure(seed) = {
  my(todo = List([seed]), seen = Set([5]), f, p);
  while(#todo,
    f = checkedfactor(todo[#todo]);
    listpop(todo);
    for(i = 1, matsize(f)[1],
      p = f[i,1];
      if(p > 2,
        if(f[i,2] > 1 || setsearch(seen,p), return(1));
        seen = setunion(seen, Set([p]));
        listput(todo,p+1)
      )
    )
  );
  0
};

{
  my(t, u, v, count = 0);
  forprime(l = 7, 71,
    t = 2^((l+1)/2);
    u = 2^l-t+1; v = 2^l+t+1;
    if(u%5 == 0, u /= 5, v /= 5);
    if(!impossiblepure(u) || !impossiblepure(v), error("pure half survived at ", l));
    count++
  );
  if(count != 17, error("prime count"));
  print("All 17 prime indices checked")
}
```

The lower threshold avoids genuine exceptions in the local test. At index 3 the divided factor is 1 and the other half admits the pure chain $13\to7$. At index 5 there is an extra direct factor of 5 in one half, while the other factor 41 can have the pure closure $41\to\{3,7\}$ in isolation. These statements concern the signed layer test. The uniform bound on the binary exponent is open.
