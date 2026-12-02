# Mixed binary supply and the first order of a returning prime

Take the [one-return growing even fork](erdos1052-even-fork-return-height.md), with sole growing repeated base $p$, exponent $e=2^a$, and fixed exterior. Put $D_p=e-v$ for the outside demand at $p$ and $K=GHJ$ for the fixed odd product in the fork abundance. Write $\alpha=v_2(n)=k m$ with $k$ a power of two and $m$ odd, and $P=\log_2p$. All bounds below allow arbitrary width, depth and branching in the binary forest.

## A gap at the transfer from layers supplying $p$

Take all cyclotomic binary layers which spend at least one copy of $p$. Their combined transfer is $M p^{D_p}$, where $M$ is a bounded odd product of fixed-prime copies received from these same layers. There are at most $D_p$ selected layers. If $B$ denotes their combined simple abundance and $R$ the sum of their seed log corrections, the [layer identity](erdos1052-compressed-suppliers.md#the-budget-of-a-layer) and the local identity $\delta=C+\log_2K-D_pP$, for $\delta=\log_2\mathcal A$, give

$$\log_2 B=N+\log_2(KM)-\delta-R,\qquad |R|\le 3e\,2^{-k}\tag{1}$$

with $N$ integral. Pruning all simple suppliers of $p$ and their simple ancestors loses $O(e/p)$ in log-abundance and leaves a closed simple forest sending only fixed repeated factors, with output product dividing $M$.

Assume $k\ge4\log_2(2e)$. If $KM>1$, pass to a subsequence with $M$ fixed. The resulting pruned forest tends to

$$\frac{KM}{2^{\lfloor\log_2(KM)\rfloor}},\tag{2}$$

since $0\le\log_2 B<1$, $KM$ is odd, and $\delta+R=o(1)$. It tends to (2) strictly from below if $3e\,2^{-k}<\delta$, or if $M$ is the entire fixed transfer of the binary forest. In the latter case the unselected layers are pure. Every pure layer is negative for this large $k$: the initial pure layer violates the [pure forest gap below two](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests), and noninitial positive layers are [charged](erdos1052-pure-prime-square.md#consequences-for-transfer-and-the-k2-branch). The sum of *all* seed corrections is $\log_2(1+2^{-\alpha})>0$, so $R>0$ after deleting the complementary corrections. In either situation (1) lies below its target before pruning.

When $K=M=1$, the integer $N$ in (1) is 0 or 1. In this case $G=H=J=1$, and the nonreturning leaf $2^d-1$ is a growing Mersenne prime. Thus $d$ is odd, and $p\mid2^{d+2}-1$ makes the order of 2 modulo $p$ odd. In particular there is no direct binary supply to $p$. The selected forest then has positive abundance logarithm. The choice $N=1$ places the pruned pure forest arbitrarily close to two from below, again impossible. Consequently $N=0$ and

$$0<\log_2 B=-\delta-R=O(e2^{-k}).\tag{3}$$

For each selected layer with charge $p^L$, (3) and $k\ge4\log_2(2e)$ make $D_p\log_2 B_d$, $L\delta$ and $D_pR_d$ all $o(1)$. Thus their integer form in the [odd-index multiplicity argument](erdos1052-even-fork-return-odd-index-multiplicity.md#prime-power-layers-with-a-nonzero-form) must be zero. Every selected layer is negative and its charge $L$ is a multiple of $D_p/\gcd(D_p,C)$. In particular no positive layer supplies $p$. Also $k\ge c+vP+\log_2 e+O(1)$ makes $3e2^{-k}<\delta$ by the returning leaf alone. At that higher scale (3) is impossible, so at least one layer supplying $p$ must also supply a fixed repeated prime.

## Excluding small fixed transfer for every $k\ge4$

Suppose $K=1$ and the entire fixed part $D_\mathrm{fix}$ of the binary transfer is in

$$\{1,9,15,169\}\ \cup\ \{q:q\text{ prime and }3\le q\le61\}.$$

Then the returning fork is impossible for every $k\ge4$ along an unbounded family. First consider $k\ge4\log_2(2e)$. The [one-return gap replay](erdos1052-semiprime-three-intervals.py) gives a two-sided gap at the dyadic mantissa of every listed prime with the corresponding one-copy budget. The two-copy checks below give two-sided gaps at $9/8$ and $169/128$. For 15 the [seed-free left gap](erdos1052-transfer15-exclusion.md) suffices because $M=15$ uses all fixed transfer. These gaps rule out every nontrivial $M\mid D_\mathrm{fix}$ in (2), after pruning the $p$ suppliers. Therefore $M=1$ and all $p$ layers are negative by (3). The initial layer is positive and cannot be pure, so it must spend a nontrivial divisor $M_0\mid D_\mathrm{fix}$ and no $p$. Its exact abundance is the mantissa of $M_0$ divided by $1+2^{-k}$ for large $k$. The same left-side gaps rule out this initial layer. This proves the claimed finite-support exclusion without restricting the number of binary trees.

The extra two-sided checks use the existing interval verifier with no omitted simple primes besides the repeated receiving base. Run from this directory.

```sh
python3 - <<'PY'
from fractions import Fraction
from runpy import run_path

helpers = run_path('erdos1052-pure-forest-gap.py')
verify = run_path('erdos1052-semiprime-three-intervals.py')['verify_gap']
for base, centre, expected in (
    (3, Fraction(9,8), (268,21001801)),
    (13, Fraction(169,128), (19,252)),
):
    radius = Fraction(1,1<<40)
    observed = verify(centre-radius, centre+radius, helpers['next_vertices'],
                      helpers['could_be_prime'], base=base, budget=2)
    assert observed == expected, (base, observed)
PY
```

### The smaller dyadic part

Now suppose $4\le k<4\log_2(2e)$. The initial seed factor $2^k+1$ and all its simple descendants are smaller than $p$ for large members, because $e\le(\log p)^{O(1)}$. Thus this layer is $p$-free. It always spends fixed transfer for $k\ge4$. For $k=4,8,16,32$ the Fermat seed witnesses below force repeated output. For $k\ge64$, a pure initial layer would have abundance $2/(1+2^{-k})$ in the [pure gap immediately below two](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests).

If $D_\mathrm{fix}$ is a single prime, the initial layer exhausts it. If $D_\mathrm{fix}=1$ this layer is already impossible. For $D_\mathrm{fix}\in\{9,15,169\}$ the initial layer's fixed transfer is a nontrivial divisor $M_0\mid D_\mathrm{fix}$. At $k\ge128$, its abundance is the mantissa of $M_0$ divided by $1+2^{-k}$, which lies in the preceding left gaps. At the remaining dyadic parts $k=4,8,16,32,64$ the following Fermat witnesses force the indicated copies of 3. Every intermediate row in the table has a prime base outside the three proposed supports, so its supply is compulsory.

| $k$ | Forced seed root and descendants used | Copies of 3 forced |
| --- | --- | --- |
| 4 | 17 | 2 |
| 8 | $257\to43\to11$ | 2 |
| 16 | $65537\to11$ | at least 3 |
| 32 | $641\to107$ | at least 4 |
| 64 | $67280421310721\to18401$ | at least 3 |

Thus $15$ and $169$ fail, and $9$ survives only at $k=4,8$, where the initial layer uses both copies of 3. In every surviving case the initial layer exhausts the fixed transfer. Also $m>1$, since the initial layer cannot supply $p$.

All noninitial charged layers now belong to the selected union in (1). Unselected noninitial pure layers are negative. By the [pure negative profile](erdos1052-pure-prime-square.md#replay-and-consequences), their reduced odd indices $d/\operatorname{rad}(d)$ are divisible by 315. At most one pure layer can have each reduced index, since the [compulsory Mersenne terminal](erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index) is determined by its reduced dyadic scale. The sum of the absolute corrections of these residual pure layers is consequently $O(2^{-315k})$. Put $x=2^k$. Summing the corrections from the whole seed, the initial layer and the unselected pure layers gives

$$-R=\log_2(1+1/x)-\log_2(1+2^{-\alpha})-O(2^{-315k}),$$

where the error subtracted on the right is nonnegative. Since $\delta=O(1/p)$, $m\ge3$ and $x^2e/p=o(1)$ in this range, the right side of (1) without its integer $N$ lies in $(0,1)$ for large members. Thus $N=0$. Prune the moving-$p$ ancestry as before and denote the pure remainder by $A^*$. Then

$$A^*<1+1/x,\qquad 1-1/x\le x\log A^*<1.$$

Indeed $x\log(1+1/x)\ge1-1/(2x)$, the initial-versus-whole-seed correction costs at most $x^{-2}$ in this scale, the pure remainder correction is bounded by the geometric series starting at reduced index 315, and the total pruning and fork errors contribute $O(xe/p)=o(1/x)$.

This is exactly the log window used for the pure negative profile, at reduced dyadic scale $k$. The arguments for its compulsory terminal, compulsory parent, and the finite initial profiles use only that window and closure under simple children, so apply to the pruned union even though its seed has changed. At $k=4$ the window is excluded by the [pure no-3 gap](erdos1052-pure-prime-square.md#replay-and-consequences), since every retained row exceeds 16. At $k=8$ the compulsory terminal $2^9-1$ is composite. At $k\ge16$ the same finite profile replay forces $k$ to be divisible by 1260, which no power of two satisfies. This finishes the smaller dyadic part and the exclusion for every $k\ge4$ in the stated support cases.

### Exact replay for the additional witnesses

Run from this directory. The large Fermat factor is certified by an order witness of full order $n-1$, with the factorisation of $n-1$ checked by trial division.

```sh
python3 - <<'PY'
from fractions import Fraction
from math import gcd, isqrt, prod
from runpy import run_path

n = 67280421310721
factors = (2, 5, 47, 373, 2998279)
assert prod(x**(8 if x == 2 else 1) for x in factors) == n-1
for x in (*factors,17,257,43,11,65537,641,107,18401):
    assert all(x % d for d in range(2,isqrt(x)+1))
assert pow(3,n-1,n) == 1
assert all(gcd(pow(3,(n-1)//q,n)-1,n) == 1 for q in factors)
assert 2**4+1 == 17 and 17+1 == 2*3**2
assert 2**8+1 == 257 and 257+1 == 2*3*43 and 43+1 == 4*11 and 11+1 == 4*3
assert 2**16+1 == 65537 and (65537+1) % (3**2*11) == 0 and (11+1) % 3 == 0
assert (2**32+1) % 641 == 0 and 641+1 == 2*3*107 and (107+1) % 3**3 == 0
assert pow(2,64,n) == n-1 and (n+1) % (3**2*18401) == 0 and (18401+1) % 3 == 0
profile = run_path('erdos1052-pure-prime-square.py')
assert all(pow(2,1260,q) == 1 for q in profile['VERTEX_MODULI'])
assert 2**14 % 1260 == 4
assert not any(profile['viable_profiles'](2**j % 1260) for j in range(2,14))
gap = run_path('erdos1052-pure-prime-layer-gap.py')['verify_gap']
gap(Fraction(1060,1000),Fraction(1142,1000),omit_three=True)
assert (2**9-1) % 7 == 0
PY
```

## Lower bound on the first order when $G=J=1$

The direct-supply exclusion in this case is unconditional in the binary phase. There is also a lower bound for $h=\operatorname{ord}_p(2)$, the first exponent at which the local nonreturning leaf can support the return. With $b=(d+2)/h$ we have

$$h\gg \frac{v^2 P^2}{a+c+1},\qquad b\ll\frac{e(a+c+1)}{v^2P}.\tag{4}$$

Here $h$ and $b$ are odd. The exact return valuation is $v=\nu_p(2^{d+2}-1)$. Since $d+2<p$ eventually, lifting gives $p^v\mid2^h-1$ and hence $h>vP$. If $b=1$, the [return descent](erdos1052-even-fork-return-free-exterior-phase.md#the-quantitative-phase-bound) gives $e\ge v^2P/\log_2(H2^c)-O(v)$, so $h=d+2\sim eP$ proves (4). In the rest take $b\ge3$.

Put $z=H2^c p^v$, $Y=2^h$ and $N=\lceil h/(vP)\rceil$. From $p^e+3=4(z-1)(2^d-1)$ we get

$$Y^b=\frac{1-4z-p^e}{1-z}.$$

Both $Y$ and the $p$-adically convergent branch $F(z)=(1-4z)^{1/b}(1-z)^{-1/b}$ are $1$ modulo $p$. Since $p\nmid b$, the last identity gives $\nu_p(Y-F(z))=e$. Truncating $F$ at degree $N$ gives $U_N(z)$ with error valuation at least $(N+1)v$. All coefficients of $F$ are $p$-integral, since the binomial series exponents $\pm1/b$ lie in $\mathbf Z_p$. Also $(N+1)v\le e$ eventually because $h=(d+2)/b\sim eP/b$ and $b\ge3$.

The integer $b^N N!$ clears the denominators of $U_N$. Each coefficient in degree $j$ has absolute value at most $2\cdot4^j$ by multiplying the two binomial series. Every coefficient in positive degree is negative: write $F(z)=(1-3z/(1-z))^{1/b}$ and expand first in $3z/(1-z)$. The contribution from its linear term alone is $-3/b$ to every positive degree. As $z/b\to\infty$, we have $U_N(z)<0$ and $Y-U_N(z)>0$. Now $N,b=O(e)$ by $h>vP$ and $d=O(eP)$. The resulting nonzero integer satisfies

$$\log_2\bigl|b^N N!(Y-U_N(z))\bigr|\le NvP+O_H(N(a+c+1)).$$

Its valuation is at least $(N+1)v$, so $vP\ll N(a+c+1)$. As $a+c=o(P)$ by the [phase estimate](erdos1052-even-fork-return-free-exterior-phase.md), and $N\le h/(vP)+1$, this proves the first inequality of (4). The second follows from $d=O(eP)$.
