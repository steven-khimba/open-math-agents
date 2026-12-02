# Two growing simple rows with an even repeated exponent

In the [width-five limit configuration](erdos1052-bounded-denominator-finiteness.md#an-obligatory-bounded-group-at-every-fixed-residual-width), suppose the three growing rows are a repeated row $p^e$, with $e$ even, and two simple rows. Every simple row has one growing supplier, since a fixed row cannot supply a growing prime and no simple residual row is supplied by the binary forest. A simple-to-simple arrow strictly decreases the prime. The two simple rows therefore form either a fork from $p^e$ or a chain $p^e\to q\to r$. Write $F,G,H$ for the odd products sent from the three rows to fixed bases, passing to a subsequence on which these products are constant.

A prime dividing $p^e+1$ is $1\bmod4$ when it is odd, since $e$ is even. In the fork both simple rows consequently have dyadic cost one, as does $p^e$. All other costs are fixed, so the binary transfer is bounded by the residual product identity. This excludes the fork.

For the chain the row equations are
$$
p^e+1=2Fq,\qquad q+1=2G r p^u,\qquad r+1=2^f H p^v
$$
for $u,v\ge0$, with $v=0$ allowed and $f\ge1$. If $u>0$, substitution gives $p\mid 1+2F$, impossible for growing $p$. With $u=0$, if $v>0$ the same substitution gives $p\mid 1+2F+4FG$, again impossible. Thus $u=v=0$, and substituting gives
$$
p^e+K=C2^f,\qquad K=1+2F+4FG>0,\qquad C=4FGH>0.
$$

Put $x=p^{e/2}$. In the fixed imaginary quadratic field $L=\mathbf Q(\sqrt{-K})$,
$$
(x+\sqrt{-K})(x-\sqrt{-K})=C2^f.
$$
Each factor is an algebraic integer and its principal ideal is supported only at the prime ideals above $2C$. Let $S$ contain these places and all infinite places of $L$. The two factors are $S$-units and solve the fixed equation
$$
(x+\sqrt{-K})-(x-\sqrt{-K})=2\sqrt{-K}.
$$
The [two-variable unit equation theorem](https://arxiv.org/abs/1107.5756) gives finitely many such pairs, for example after enlarging $S$ by the places above $K$ and dividing by $2\sqrt{-K}$. Thus $x$ is bounded, which bounds $p^e=x^2$ and both simple rows by the chain equations. This contradicts the three growing rows. The argument allows arbitrary bounded odd output to the fixed rows and does not use a bound on the binary exponent.
