# Counting all direct copies in the three-base branch

Use the [fixed-167772161 hypotheses](erdos1052-six-candidate-three-cuts.md) and write the three repeated odd bases as $r=3967$, $z=167772161$ and $w$. Put $E_p=v_p(n)$. Let $S$ count the copies of these three primes supplied by all simple odd rows, with multiplicity. There is an exact ledger

$$S=E_r+E_z+E_w-1-t,$$

where $t$ is zero unless $E_w/d$ is an odd integer for the $d$ in the table. In that case $t=1+v_z(E_w)$. In particular $E_w\ge d z^{t-1}$ whenever $t>0$. A direct transfer of size $t$ to $z$ therefore forces at least $d z^{t-1}$ copies of $w$ to come from simple suppliers.

| $w$ | $d=\operatorname{ord}_z(w)/2$ | $(w^d+1)/z\bmod z$ |
| ---: | ---: | ---: |
| 15391 | 83886080 | 64940498 |
| 15619 | 20971520 | 102083135 |
| 16651 | 16777216 | 100597458 |
| 17029 | 41943040 | 122749579 |
| 17839 | 8388608 | 136704764 |
| 18121 | 83886080 | 12353400 |

The binary row sends exactly one copy of $z$ into the repeated bases. The [order check at the third base](erdos1052-ascending-supplier-sieve.md) places every copy of $w$ at a simple supplier. At $r$ the order of $z$ is 1322, requiring odd donor exponent. The orders of the six $w$ modulo $r$ in table order are 661, 1983, 3966, 661, 3966 and 1983. They are odd or twice an odd integer, whereas all $E_w$ and $E_z$ are even. The order of $r$ modulo $z$ is 167772160 and $E_r$ is odd, ruling out $r$ as a direct donor to $z$. A base never supplies itself. The only possible direct arrow between repeated rows is consequently $w\to z$.

An odd prime $z$ divides $w^{E_w}+1$ exactly when $E_w$ is an odd multiple of $d$. The final column shows $v_z(w^d+1)=1$. Since $d\mid z-1$, lifting the exponent gives $t=v_z(w^d+1)+v_z(E_w/d)=1+v_z(E_w)$. This proves the ledger. Since $z^{t-1}\ge t$, it also gives $S\ge E_r+E_z+(1-1/d)E_w-1$ without any upper bound on the exponents. The ledger counts copies, so one simple row can contribute many of them. A bound on simple supply is still needed.

Reproduce the order and single-lift checks in PARI/GP.

```gp
r=3967; z=167772161; W=[15391,15619,16651,17029,17839,18121];
print([znorder(Mod(z,r)),znorder(Mod(r,z))]);
foreach(W,w,d=znorder(Mod(w,z))/2;print([w,znorder(Mod(w,r)),d,lift(Mod(w,z^2)^d+1)/z]))
```
