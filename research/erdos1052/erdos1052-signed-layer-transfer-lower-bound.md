# Two transfer units per signed layer, up to terminal exceptions

Let $a=v_2(n)=2m$ for a unitary perfect number $n$ and odd $m$. Let $D$ be its binary transfer to repeated odd bases. Let $L$ be a set of $r\ge1$ distinct prime divisors of $m$, each at least 79, with gaps of at least eight between consecutive elements. Define $s$ as the number of $\ell\in L$ for which $2^{b_\ell}-1$ is prime, with $b_\ell$ the odd integer among $(\ell-1)/2$ and $(\ell+1)/2$. Then

$$
\Omega(D)\ge 2(2^r-1)-s-1\ge 2(2^r-1)-r-1.
$$

Drop the final subtraction of one if 3 is repeated, absent, or already supplied as a simple prime by the initial seed layer. No restriction on the support of $D$, the number of residual rows, or the topology of the simple forest is used. Independently, every prime-index layer $\ell\mid m$ with $\ell\ge7$ spends at least one unit in **each** of its signed halves.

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

Indeed the derivative of the difference is $-ht^2/[2(1+ht+t^2/2)]$, with denominator at least $3/2$. Integrate from zero. The first term of $R$ has linear part $\mu(d/\ell)\sigma\chi_8(d/\ell)/x$. In the dyadic-centred half this is $\eta\chi_8(\ell)/x$. Every other divisor $c>1$ is an odd integer at least $\ell+8$, so

$$
\left|R-\frac{\mu(d/\ell)\sigma\chi_8(d/\ell)}{x}\right|
\le \frac1{x^2}+\frac{1+x^{-1}}{x}\sum_{j\ge4}2^{-j}
<\frac1{4x}.
$$

In particular $|R|<5/(4x)<1/1000$ in either half. In the half centred at $(5/2)^\eta$, the unique possible pure abundance between one and two is $We^{-R}$, where $W=5/4$ if $\eta=-1$ and $W=8/5$ if $\eta=1$. The first lies strictly in $[1.245,1.252)$, using $1-|R|\le e^{-R}\le1/(1-|R|)$. It cannot include simple 3 because its abundance is below $4/3$, so the [pure no-3 gap](erdos1052-pure-prime-square.md#pure-negative-squarefree-layers-at-k2) excludes it. The second exceeds [the pure no-3 cap of 1.319](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer), so it must contain simple 3. This exception can occur in at most one half across all layers.

## The dyadic-centred half must charge or contain a prescribed terminal

If $R>0$, its possible pure abundance is $2e^{-R}$. Since $0<2-2e^{-R}\le2R<5/(2x)<1/20000000000$, the [global pure gap below two](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests) excludes it.

If $R<0$, its possible pure abundance is $A=e^{-R}$ with $3/4<x\log A<5/4$. For an included terminal $p$, the inequality $\log(1+1/p)\ge1/(p+1)$ excludes $p+1\le x/2$. Every terminal of a pure forest is a Mersenne prime. Its exponent is therefore at least $B$ and odd, since $B\ge39$. Suppose the first eligible terminal $2^{b_\ell}-1$ is absent. Partition the forest into upward paths starting at terminals by choosing one child below each parent to continue a path. Consecutive prime values satisfy $p'\ge2p-1$, so a path starting at $p$ contributes at most $2/(p-1)$ to log abundance. Distinct terminals have distinct exponents. If $B$ is odd, the remaining possible exponents are $B+2,B+4,\ldots$. If $B$ is even, they are $B+3,B+5,\ldots$. For $j\ge1$ we have $2^j x-2\ge2^j(x-1)$. Thus the upper bound for $x\log A$ is at most

$$
\frac{2x}{x-1}\sum_{j\ge2,\,j\text{ even}}2^{-j}=\frac{2x}{3(x-1)}
\quad\text{or}\quad
\frac{2x}{x-1}\sum_{j\ge3,\,j\text{ odd}}2^{-j}=\frac{x}{3(x-1)},
$$

respectively. Both contradict $x\log A>3/4$. This proves that a pure dyadic-centred half must contain $2^{b_\ell}-1$. At most one half per least prime $\ell$ can contain it. When $\ell\equiv5,7,17,19\pmod{24}$, the exponent $b_\ell$ is a multiple of three greater than three, removing that exception. The two separate exception counts applied to all $2^r-1$ nonempty subsets give the claimed bound.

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
