# Separated leaf costs in the even stem

Suppose that the four growing rows form the [even stem with no returns](erdos1052-even-growing-stem-fixed-exterior.md), with fixed exterior factors $F,G,H,J$ and growing costs $c\le d$, $d/c\to\infty$. Write $A=4FG$, $L=1+2F$, $s=H2^c-1$, $t=J2^d-1$, $y=p^{e/2}$. The square identity is

$$ y^2=A(H2^c-1)(J2^d-1)-L.$$

We prove that $FGHJ\,2^{(c+d)\bmod 2}$ must be nonsquare along any such family. This adds a leading-coefficient obstruction to the earlier trailing-coefficient obstruction at $K=A-L$. We also obtain an upper bound $d\ll 2^c(1+c)^3$ for all separated families, with constants depending on the exterior.

## Rational leading square root

Fix $b=(c+d)\bmod2$ and assume $\beta=\sqrt{AHJ2^b}$ is rational, hence an integer. Put $n=(c+d-b)/2$ and $Z=1/(H2^c)$. The exact identity and positivity of $1-Z$ show that

$$y/(\beta 2^n)=\sqrt{1-Z}+O(2^{-d}).$$

Choose $h=\lfloor 3d/(10c)\rfloor$, $j=\lfloor 7d/(10c)\rfloor$. Use the integral polynomial approximants $U,V$ of degrees $j,h$ to $(1-Z)^{1/2}$ from [Corvaja and Zannier, Lemmas 2.4 and 2.5](https://doi.org/10.5802/aif.2774). We may instead take degrees $j+1,h+1$, subsequently denoting the chosen degrees again by $j,h$. The determinant of the adjacent pair is a nonzero constant times $Z^{j+h+1}$ for the starting degrees, so one choice satisfies $yV(Z)-\beta2^n U(Z)\ne0$. All coefficients have absolute value $\le4^{4(h+j)}$, and $U-(1-Z)^{1/2}V$ vanishes to order $h+j+1$ at zero. In the Taylor coefficients of that difference beyond degree $h+j$, the binomial coefficients of the square root have magnitude at most one. For $0<Z<1/2$, summing the geometric tail gives

$$|yV(Z)-\beta2^n U(Z)|\le 2^{n+O(h+j)}\bigl(2^{-d}+Z^{h+j+1}\bigr).$$

Multiply the nonzero expression by $M=H^j2^{hc}$. The first term is integral since $j\ge h$. The second is integral since $n\ge(j-h)c$ eventually; indeed $n/d\to1/2$ and $(j-h)c/d\to 2/5$. But $\log_2 M=hc+O(j)$, $(j+h+1)c/d\to1$, and $h+j=o(d)$. Consequently the resulting nonzero integer has absolute value at most $2^{(-1/5+o(1))d}$. This excludes the rational leading square root even if $K$ is nonsquare.

## An upper bound for the larger cost

Write $d=2m+r$, $r\in\{0,1\}$, $D=AJ2^r s$, $N=As+L$, $Q=2^m$. Then

$$y^2-DQ^2=-N,\qquad D,N\asymp 2^c.$$

For large $c$, the growing prime $s$ occurs to exponent one in $D$, so $E=\mathbb Q(\sqrt D)$ is a real quadratic field. Its positive discriminant $\Delta$ is at most $4D$. Let $\varepsilon>1$ be the square of a fundamental unit, with norm one, and $R=\log\varepsilon$. Then $R\ll\sqrt\Delta\log(2\Delta)\ll 2^{c/2}(1+c)$ by the [real quadratic class-number formula](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0281428A50D346C43649541C8232ADC3/S000497270002030Xa.pdf/on_a_class_number_formula_for_real_quadratic_number_fields.pdf). The elementary estimate $|L(1,\chi_\Delta)|\ll\log(2\Delta)$ follows by summing to $\Delta$, then bounding the tail by partial summation using periodicity and zero mean. Also $R$ has a uniform positive lower bound by the integral trace of the totally positive unit $\varepsilon$.

Put $z=y+Q\sqrt D$. It is a positive algebraic integer of norm $-N$. Choose $u\in\mathbb Z$ so that $\sqrt N\le\gamma=z\varepsilon^{-u}<\sqrt N\varepsilon$. The integer $u$ is $O(c+d)$; the norm and both real embeddings show that the logarithmic height of $\gamma$ is $O(c+R+1)$. Now

$$\frac{\varepsilon^u}{2^m}\frac{\gamma}{2\sqrt D}=\frac{y+Q\sqrt D}{2Q\sqrt D}=1-\frac{N}{2Q\sqrt D\,(y+Q\sqrt D)}.$$

This positive quantity differs from one by $O(2^{-d})$ and never equals one. The logarithmic height of $\gamma/(2\sqrt D)$ is $O(c+R+1)$; all three positive numbers $\varepsilon,2,\gamma/(2\sqrt D)$ lie in the same field of degree two. Applying [Matveev's estimate for a nonzero logarithmic form](https://www.mathnet.ru/eng/im314) gives

$$d\ll (1+R)(c+R+1)\log(2+c+d)\ll 2^c(1+c)^2\log(2+c+d).$$

Here the constants are uniform in the quadratic field, since Matveev depends on its degree and the displayed logarithmic heights. The standard inversion of $x\ll B\log(2+x)$ gives $d\ll 2^c(1+c)^3$ for $d\ge c$. Thus no separated family can have $d$ growing faster than this bound. A nonsquare at each end and $c\ll d\ll 2^c(1+c)^3$ remain compatible with these arguments.

## Consequence for the abc conjecture

An unbounded separated family with fixed $e\ge2$ would produce primitive abc triples of quality tending to **$e$**. In fact set

$$a=p^e,\qquad b=As+L,\qquad c_0=AJ s2^d.$$

Then $a+b=c_0$. For large $p$ it is coprime to $AJ$ and distinct from the growing prime $s$. Thus $\gcd(a,c_0)=1$. Since $d/c\to\infty$, the row identity gives $\log p\sim d\log2/e$, and $\log s=O(c)=o(\log p)$. With $\operatorname{rad}$ denoting the product of distinct prime factors,

$$p\le\operatorname{rad}(abc_0)\le 2AJ\,p\,s(As+L)=p^{1+o(1)}.$$

As $\log c_0\sim e\log p$, the stated quality $\log c_0/\log\operatorname{rad}(abc_0)$ tends to $e$. In particular the usual abc conjecture rules out this branch, even in the two nonsquare classes. This implication supplies no unconditional exclusion.
