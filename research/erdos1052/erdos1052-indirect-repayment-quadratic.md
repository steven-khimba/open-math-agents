# Quadratic repayment bound along disjoint simple paths

Fix an odd prime-power row $p^e$ in a unitary perfect number. Choose at most one returning simple row per simple root supplied by $p^e$. For the $i$th chosen path, write $q_i$ for its simple root and $d_i>0$ for the valuation returned by its chosen endpoint. Set $r$ to the number of paths, $b=e-\sum_i d_i$, and let $H$ divide the odd part of $(p^e+1)/\prod_i q_i$. Write $h=\log_p H$.

The distinct roots make the paths disjoint, since every simple row has only one incoming valuation. Their edge multipliers are even. If a parent and retained child satisfy $y+1=m x$, any product of omitted children and other odd outputs is included in $m$. The endpoint has $x+1=U_i p^{d_i}$ with $U_i$ even. Substituting towards the root gives $q_i=A_i p^{d_i}-B_i$, where $A_i=U_i$ times the product of path multipliers and $0<B_i<A_i$. The final inequality follows from the reverse expansion: the product of the multipliers times $1+\sum_{j\ge1}2^{-j}$ is a strict upper bound for $B_i$, and $U_i\ge2$.

By $q_i\mid p^e+1$ and $A_ip^{d_i}\equiv B_i\pmod{q_i}$, if $e=k d_i+s$ and $g=d_i-s$, then

$$q_i\mid B_i^k p^s+A_i^k,\qquad q_i\mid B_i^{k+1}+A_i^{k+1}p^g.$$

At least one of $s,g$ is at most $d_i/2$. Consequently $q_i\le2A_i^{k+1}p^{d_i/2}$. The root also satisfies $q_i>A_i(p^{d_i}-1)\ge (2/3)A_i p^{d_i}$, so $A_i^k>p^{d_i/2}/3$. Since $k\le e/d_i$, this gives

$$d_i^2<2e\log_pA_i+2d_i\log_p3.$$

Each path telescopes: its abundance is exactly $A_i p^{d_i}/q_i$. The disjoint union of the paths and the original $p^e$ row has abundance strictly below 2. Because $2H\prod_i q_i\le p^e+1$, multiplication yields

$$\prod_i A_i<p^b/H.$$

Therefore $\sum_i\log_pA_i<b-h$ and $r<(b-h)/\log_p2$ when $r>0$. Solving the quadratic for each $d_i$ and applying Cauchy--Schwarz gives

$$e-b\le2r\log_p3+\sqrt{2er\sum_i\log_pA_i}<(b-h)\bigl(2\log_2 3+\sqrt{2e/\log_p2}\bigr).$$

Thus arbitrary path depths and side branches still give a quadratic exponent bound from the outstanding valuation after the chosen repayments. The hypothesis is one chosen return per distinct root. Additional returns from the same simple root are included in $b$ unless selected separately under another argument. For direct reciprocal children, the sharper direct estimate in [Left to Solve board note 1318088](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1318087) remains available.
