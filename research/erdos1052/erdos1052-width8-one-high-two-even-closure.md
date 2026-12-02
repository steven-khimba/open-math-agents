# Excluding one high repeated row and two even exponents at width eight

The [one-high and two-even reduction](erdos1052-width8-one-high-two-even.md#the-simple-row-has-to-return-to-its-donor) leaves even repeated origins $a^e,b^g$, a high repeated origin $c^f$ and the simple row $s$. In the remaining topology, $a$ sends $h>0$ copies to $b$ and supplies $s$, $b$ sends $j>0$ copies to $a$ as its only odd output, and $s$ sends $u>0$ copies to $a$. The stated reduction gives
\[
 b^g+1=2a^j,\qquad a,b\equiv1\pmod4,\qquad
 g\text{ a power of two},\qquad h<g,\qquad 0<u<j.
\]
It also gives $2b^h\equiv-1\pmod a$ by the equation for the combined rows at $a$ and $s$.

Apply [Cohn's classification](https://doi.org/10.1017/S0017089500031207) of $X^2+1=2Y^j$ with $X=b^{g/2}$ and $Y=a$. The exception at $X=239$ would force $b=239\equiv3\pmod4$. Thus $j\le2$. Since $0<u<j$, we get $j=2$ and $u=1$. If $g\ge4$, the equation would be $X^4+1=2a^2$ with $X=b^{g/4}>1$, contrary to the [quartic classification](https://publikacio.uni-eszterhazy.hu/3296/1/AMI_47_from211to218.pdf#page=5). Therefore $g=2$ and $h=1$.

Now $b^2\equiv-1\pmod a$ and $2b\equiv-1\pmod a$ together give $a\mid5$. Hence $a=5$ and $b^2=2a^2-1=49$, forcing $b=7$. This contradicts $b\equiv1\pmod4$ and excludes the final topology with one high repeated row and two even exponents.
