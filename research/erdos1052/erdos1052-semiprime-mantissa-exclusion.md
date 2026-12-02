# Excluding semiprime transfers with two large factors and a restricted mantissa

For a positive odd integer $d$, write $M(d)=d/2^{\lfloor\log_2 d\rfloor}$. No unitary perfect number has binary transfer $D=pq$ with primes $p,q\ge101$, both $3\bmod4$, and

$$
11/8\le M(p)<3/2,\qquad M(pq)\ge37/20.
$$

The roles of the two primes can be interchanged, and the result includes $p=q$. The bound is independent of the sizes of both primes and of the width and depth of the simple binary forest.

The same argument also gives an exponent bound when both mantissas are at least $11/8$ and $M(pq)\ge37/20$, without the upper bound $M(p)<3/2$. In that case any solution has

$$
a=v_2(n)\le4\lfloor\log_2\max(p,q)\rfloor+2.
$$

At the upper end of this range there is another complete exclusion: if both primes are at least 1025 and both mantissas are at least $511/256$, no such transfer occurs.

## Erasing one transfer unit

A repeated prime $r$ supplied by a simple row has a supplier at least $2r-1$. Along its chain of ancestors the successive lower bounds are $2^j(r-1)+1$ for $j\ge1$. Erasing the chain of the supplier and its ancestors therefore loses an abundance factor at most

$$
\prod_{j\ge1}\left(1+\frac1{2^j(r-1)+1}\right)=\frac{r}{r-1}.
$$

The product telescopes since its $j$th factor is $2(2^{j-1}(r-1)+1)/(2^j(r-1)+1)$. The remaining forest still contains every simple child of each retained row. Roots are allowed to lose their suppliers. When there is one copy to erase at each of $p,q$, the product of the two factors, with overlaps allowed, is at most $(101/100)^2$.

## Dyadic part other than two

Write $a=v_2(n)=km$ with $k$ a power of two and $m$ odd. Necessarily $a\ge14$ since $D\le2^a+1$. The simple binary forest has abundance $M(D)/(1+2^{-a})$ by the [binary transfer identity](erdos1052-compressed-suppliers.md).

For $k=1$, the initial seed factor 3 is simple and terminal. For $k=4$, the initial seed factor 17 is simple and supplies two copies of 3, impossible because $3\nmid D$. For $k\ge8$, the initial seed factor $2^k+1$ is $2\bmod3$. Every prime factor has order $2k$ and is $1\bmod4$, so each is simple. At least one such prime $u$ is $2\bmod3$ and supplies simple 3. In fact $u\ge4k+1\ge33$: the order forces $u\equiv1\bmod8$, so 2 is a quadratic residue modulo $u$ and $2k$ divides $(u-1)/2$.

Delete the simple prime 3 from the forest and, if it has an initial seed supplier $u$, delete just that supplier as well. This costs a factor at most $(4/3)(34/33)$, and preserves closure under simple children of the remaining vertices. No other row can supply simple 3. Erase the two charged paths. The remaining pure forest omits 3, hence has abundance below the [pure no-3 cap of 1.319](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer). This bounds the original abundance above by

$$
\frac43\frac{34}{33}\left(\frac{101}{100}\right)^2\frac{1319}{1000}
<\frac{37/20}{1+2^{-14}} .
$$

This contradicts the required abundance. A directly supplied repeat contributes no simple row, so no path is needed for that valuation unit.

## Dyadic part two

The [semiprime index classification](erdos1052-semiprime-shapes.md#pointwise-shapes-when-omegad2) restricts $m$ to one, an odd prime $\ell$, or nine with $D=4033$. For the present family $m=1,3,5$ are below $a=14$, and $D=4033$ is too small. The initial factor 5 is simple and supplies simple terminal 3, so both noninitial signed halves omit 3. All seed primes are $1\bmod4$, since their orders for 2 have dyadic part 4. In particular neither repeated base is a direct seed factor.

Let $\ell\ge13$. Each signed half [must spend at least one unit](erdos1052-signed-layer-transfer-lower-bound.md#every-prime-index-layer-at-least-seven-spends-both-units), so the two valuation units are in different halves. The half spending one copy of $p$ has root product

$$
\frac{2^\ell}{j}\left(1\pm x^{-1}+\frac1{2x^2}\right),
\qquad j\in\{1,5\},\quad x=2^{(\ell-1)/2}\ge64.
$$

Its abundance is a power of two times $jp/(1\pm x^{-1}+1/(2x^2))$. For $j=1$ the mantissa of $jp$ is in $[11/8,3/2)$ and for $j=5$ it is in $[55/32,15/8)$. Both therefore give a unique possible abundance in $[1,2)$, bounded as follows:

$$
\frac{1319}{1000}\frac{101}{100}
<
\frac{11/8}{1+1/64+1/(2\cdot64^2)}
\le A_p
<
\frac{15/8}{1-1/64}
<2 .
$$

Erasing the single path supplying $p$ leaves a pure forest omitting 3. Its abundance is below $1319/1000$, and restoring the path gives a factor at most $101/100$. This contradicts the lower bound for $A_p$.

For $\ell=7$, the seed factorization $2^{14}+1=5\cdot29\cdot113$ makes 29 simple, so $29+1$ supplies another copy of initial simple 5. For $\ell=11$, the seed factorization is $2^{22}+1=5\cdot397\cdot2113$. Both 397 and 2113 are simple. They supply 199 and 151, respectively. If 199 were simple, $199+1$ would supply copies of initial simple 5. If 151 were simple, it would supply 19, also simple, whose successor supplies 5. Thus $D=151\cdot199$ in this phase, and $M(D)=30049/16384<37/20$. This excludes the last exponent.

## Both mantissas at least eleven eighths

The phase and small-exponent reductions used only $M(pq)\ge37/20$, so only $a=2\ell$ with $\ell\ge13$ remains here. The undivided signed half spends a single unit at one of the primes, say $r$. Write $j_r=\lfloor\log_2 r\rfloor$, $V=M(r)$ and $\rho=1\pm x^{-1}+1/(2x^2)$. If $V/\rho<2$, its abundance is exactly $V/\rho$, and the same erasure bound contradicts $V\ge11/8$. Thus $V/\rho\ge2$. The undivided sign must be minus, since $V<2$. The inequality then gives

$$
2^{-j_r}\le 2-V\le \frac2x-\frac1{x^2}<\frac2x.
$$

Hence $j_r\ge(\ell-1)/2$, yielding $a=2\ell\le4j_r+2$. In particular this covers the whole range in which $M(p)M(q)\ge2$ and $M(pq)\ge37/20$, since there each of $M(p),M(q)$ exceeds $37/20$. The undivided minus case can arise only for $\ell\equiv1,7\pmod8$, as follows by reducing $2x^2-2x+1$ modulo 5.

## Both mantissas at least 511/256

The assumptions of the preceding section hold automatically. When $\ell\ge23$, we can instead use the divided signed half. If it spends the unit at $r$, its normalized centre is $M(5r)=(5/8)M(r)\in[2555/2048,5/4)$. Here $x\ge2048$, so the signed correction keeps the abundance in $[1,2)$ and fixes it as $M(5r)/(1\pm x^{-1}+1/(2x^2))$. Erasing the one charged path divides this by a factor at most $1025/1024$. The resulting pure forest omits 3 and has abundance in the certified [pure no-3 gap $[1.245,1.252)$](erdos1052-pure-prime-square.md#pure-negative-squarefree-layers-at-k2), since

$$
\frac{249}{200}
<
\frac{2555/2048}{(1+1/2048+1/(2\cdot2048^2))(1025/1024)}
\le A_{\rm pure}
<
\frac{5/4}{1-1/2048}
<
\frac{313}{250}.
$$

For $\ell=13,17,19$, the exact closures below have no eligible transfer prime. These are relaxed closures: they expand the successor of every odd prime encountered and ignore multiplicity and duplicate supplies. Every direct repeat or repeated recipient in a true closure still appears, because a path to its first occurrence uses only binary simple suppliers up to that occurrence. The replay verifies every factorization and primality claim.

~~~gp
{
  for(i=1,3,
    a=[26,34,38][i]; todo=List([2^a+1]); seen=Set([]);
    while(#todo,
      n=todo[#todo]; listpop(todo);
      f=factor(n);
      if(factorback(f)!=n,error("bad factorisation"));
      for(j=1,matsize(f)[1],
        p=f[j,1];
        if(!isprime(p),error("bad prime"));
        if(p>2 && !setsearch(seen,p),
          seen=setunion(seen,Set([p])); listput(todo,p+1)
        )
      )
    );
    if(#select(p->p>=1025 && p%4==3 && p*256>=511*2^logint(p,2),seen),
      error("eligible prime at ",a))
  );
  print("No eligible transfer prime at 26, 34 or 38");
}
~~~

The explicit constants and small factorizations can be checked with exact arithmetic.

~~~python
from fractions import Fraction as F
from math import isqrt

pure_cap = F(1319, 1000)
assert F(4, 3) * F(34, 33) * F(101, 100)**2 * pure_cap < F(37, 20)/(1+F(1, 2**14))
assert 1 < pure_cap * F(101, 100) < F(11, 8)/(1+F(1, 64)+F(1, 8192))
assert F(15, 8)/(1-F(1, 64)) < 2
assert 2**14+1 == 5*29*113 and 2**22+1 == 5*397*2113
assert 397+1 == 2*199 and 2113+1 == 2*7*151 and 151+1 == 8*19
assert F(151*199, 2**14) < F(37, 20)
assert F(511, 256)**2/2 > F(37, 20)
assert F(249, 200) < F(2555, 2048)/((1+F(1, 2048)+F(1, 2*2048**2))*F(1025, 1024))
assert F(5, 4)/(1-F(1, 2048)) < F(313, 250)
for p in (5, 7, 17, 19, 29, 113, 151, 199, 397, 2113):
    assert all(p % d for d in range(2, isqrt(p)+1)), p
~~~
