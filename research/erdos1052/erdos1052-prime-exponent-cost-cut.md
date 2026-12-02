# Prime-exponent layers at a dyadic cost cut

The [bounded high-row cut](erdos1052-terminal-scc-cost.md) discounts cyclotomic layers with a high-cost primitive recipient. At prime exponent the entire noninitial layer could receive this discount. Its signed residue and the exact dyadic cost of a receiving prime give a further restriction on the mass it can retain.

Let $H$ consist of the odd physical rows of cost at least $h\ge2$ in a terminal transfer component, or in the full number. Each row $p^e\in H$ has odd exponent and cost $c_p=v_2(p+1)$. Choose an odd prime power $\ell^j\mid e$, $j\ge1$, with $\ell\nmid p+1$. Write

$$F=\frac{p^{\ell^j}+1}{p^{\ell^{j-1}}+1},\qquad B=\prod_{t\mid F,\ t\ \mathrm{prime},\ t\notin H}t^{v_t(F)}.$$

Suppose $F$ has a recipient in $H$. Choose one, $q$, of least cost among its recipients in $H$. Put $s=v_2(q+1)$, $M=2^s$ and $u=(q+1)/M$. If $s\le c_p$, then

$$ B\ge\frac{M(M-2)}{M(u+1)-4}>\frac{M-2}{u+1}.\tag{1}$$

Thus a small outgoing product requires a large odd cofactor $u$ at the receiving prime, unless all recipients in $H$ have strictly higher cost than the donor. For zero low supply ($B=1$) the sharper bounds are

$$q\ge M(M-1)-1\quad(\ell\equiv1\pmod M),\qquad q\ge M(M+1)-1\quad(\ell\equiv-1\pmod M).\tag{2}$$

### Proof

The alternating quotient for $F$ gives $F\equiv\ell\pmod M$ since $p\equiv-1\pmod M$. Each internal recipient is $-1\bmod M$, so $B\equiv\pm\ell\pmod M$. Also $\ell\nmid F$: reducing the cyclotomic polynomial modulo $\ell$ gives $(p+1)^{\ell^{j-1}(\ell-1)}$. In particular $B\ne\ell$. The congruence now forces $B+\ell\ge M$; for the positive sign, a nonzero difference has magnitude at least $M$.

Every prime divisor $q$ of $F$ has order $2\ell^j$ for base $p$. A smaller order would force $q$ into the denominator of $F$, and lifting the exponent in the quotient would then require $q=\ell$. Write $q=1+2k\ell$ with $k>0$. The exact cost at $q$ gives $k\ell\equiv M/2-1\pmod M$. Thus $kB\equiv\pm(M/2-1)\pmod M$ and $kB\ge M/2-1$. Combining this with $B+\ell\ge M$ yields

$$(q-1)B=2kB\ell\ge (M-2)(M-B),$$

which gives (1). When $B=1$, the positive congruence gives $\ell\ge M+1$ and $k\ge M/2-1$. The negative sign gives $\ell\ge M-1$ and $k\ge M/2+1$. Substitution proves (2).

### Several layers at a row of maximal cost

Suppose the odd cofactors $(q+1)/2^{c_q}$ for $q\in H$ are at most $U$. Choose a repeated $p^e\in H$ of maximal cost among **all** rows of $H$, including simple rows, if there is such a repeated row. Write $m=\sum_{\ell\mid e,\ \ell\nmid p+1}v_\ell(e)$. The outgoing product of its successor then exceeds $((2^h-2)/(U+1))^m$ when $m>0$. Indeed each of the $m$ layers either has an internal recipient and obeys (1), or sends its entire value outside. In the latter case $F\ge p^2-p+1>2^h-2$. The factors of the layers occur with their respective multiplicities in $p^e+1$. This gives an explicit cost-dependent outgoing lower bound even for a single prime exponent coprime to $p+1$.

If a prime exponent $\ell$ divides $p+1$, its initial prime-power layer contains exactly one copy of $\ell$ by lifting the exponent and has value greater than $\ell$. For $B=1$, this forces $\ell$ itself into $H$, so the donor's odd cofactor $(p+1)/2^{c_p}$ is at least $\ell\ge2^h-1$. In particular, if every cofactor in $H$ is less than $2^h-1$, every recipient of a completely internal prime-exponent layer at a repeated donor has strictly higher cost. Indeed, (2) would give $u\ge M-1\ge2^h-1$ at a recipient of minimum cost $s\le c_p$. The maximal-cost argument needs to account for a maximal row that is simple and has no exponent layers.

### Exact local examples

With $p=607$, $\ell=7$, the layer is $71\cdot1778743\cdot395408231$. All three primes are $7\bmod8$. For $q=71$ we have $M=8$ and $q=M(M+1)-1$, attaining the negative-sign bound. A single prime can absorb a whole layer: with $p=719$ and $\ell=7$, the layer is the prime $137965257625808887\equiv7\pmod8$. Both examples concern an individual successor. Their realisation in a unitary perfect number remains unproved. They show why removing the cofactor condition and claiming that every such layer needs a low-cost recipient would fail.

The certificates can be replayed in PARI/GP.

```gp
v=[607,71,1778743,395408231,719,137965257625808887];
print(vector(#v,i,isprime(v[i])))
print((607^7+1)/(607+1)==71*1778743*395408231)
print((719^7+1)/(719+1)==137965257625808887)
```
