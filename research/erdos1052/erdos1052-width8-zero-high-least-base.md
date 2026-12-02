# The least repeated base when the sole simple row is high

Let a fixed closed part at width eight contain three low-cost repeated rows and one simple row $s$, as in the [three-repeat reduction](erdos1052-width8-three-repeats.md). The least repeated base has even exponent. The simple row is high and its donor is a different repeated row with odd exponent.

More generally, suppose a fixed closed part consists of $r$ repeated rows of cost one and one simple row $s$. Write $A_R$ for the repeated rows' abundance product and $D$ for the fixed input. If $s+1=2^d U$, where $U$ is the product of its odd successor factors, cancellation gives
\[
 DU A_R=2^r s.
\]
Indeed $D A_R(1+1/s)=2^{r+d}$, so multiply by $U$ and cancel $s+1$. The positive integer $2^r s-DU$ therefore gives
\[
 1\le 2^r s-DU
     < 2^r s\sum_{x\text{ repeated row}} \frac1x .
\]
The strict bound follows from $1-\prod_x(1+1/x)^{-1}\le\sum_x1/(x+1)$. In particular at least one of the repeated prime-power rows is strictly below $r2^r s$. This bound applies whether or not $s$ sends to a repeated base.

At width eight with $r=3$, the [finite transfer screen](erdos1052-width8-three-repeats.md#extending-the-transfer-range) gives total fixed cost at least 16, so $d\ge13$ and $s\ge8191$. If the least repeated base $a$ had odd exponent, cost one would give $a\equiv1\pmod4$. The integer $(a+1)/2>1$ would have an odd prime factor smaller than $a$. It divides the successor of $a$ because the repeated exponent is odd. Closure forces this prime to be the simple row $s$, hence $s<a$. Then each repeated prime-power row is at least $(s+2)^2$. The upper bound above becomes $24s/(s+2)^2<1$, a contradiction. Thus the least repeated exponent is even.

The high simple row cannot be supplied by an even exponent, since every odd prime divisor of an even power plus one is $1\bmod4$. Therefore its donor is a different repeated row of odd exponent. This leaves one or two even exponents in the zero-high repeated case.
