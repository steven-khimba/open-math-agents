# Exact search at fixed binary exponent using the residual denominator

The [exact replay](erdos1052-fixed-exponent-abundance.py)
finds only $6,90,60,87360$ for $1\le a\le15$,
and excludes $a=17,19,21$. None of these
conclusions requires a bound on the integer $N$, its
largest component, or its supplier overlap.
Together with the existing repeated-$65537$ exclusion
and the substitution below, it also excludes $a=16$.

The historical baseline is Subbarao's classification
for $a\le10$ as reported in
[Wall's fifth-number paper](https://doi.org/10.4153/CMB-1975-021-9).
Wall's subsequent search in that paper uses a bound on
$N$. The recurrence here uses only the dyadic cost for
the chosen $a$.

## Search invariant

Choose the full odd prime powers in strictly increasing
order. After a prefix $x_1,\ldots,x_j$, the remaining
dyadic budget is
$$
 b=a+1-\sum_{i=1}^j v_2(x_i+1)
$$
and the remaining factors must multiply to
$$
 \rho=\frac{2^{a+1}}{2^a+1}
       \prod_{i=1}^j\frac{x_i}{x_i+1}.
$$
If $\rho=1$, this is a solution exactly when $b=0$.
Otherwise the reduced denominator of $\rho$ divides
the product of the remaining rows. Thus a prime that
has already appeared in the prefix cannot occur in
that denominator. Each prime $q$ still in the
denominator requires a remaining row of base $q$ and
exponent at least $v_q(\operatorname{den}\rho)$.

For any proposed lower endpoint $L$ for the remaining
rows, take for each required base its first eligible
power $q^e\ge L$. The best abundance at each possible
cost is attained either by this power or by the next
one, $q^{e+1}$. In fact, for even exponents or
$q\equiv1\pmod4$ the cost is one. For odd exponents
at $q\equiv3\pmod4$ it is $v_2(q+1)$.
Retain the largest compulsory abundance at each total
cost. If this leaves $k$ spare units, allow the
additional rows to be $L,L+2,\ldots,L+2(k-1)$
regardless of primality or compulsory bases. Their
product therefore bounds the contributions of all
possible additional rows.

The resulting upper bound is nonincreasing with $L$:
each compulsory parity class can only lose eligible
powers, and each optional factor decreases. It tends
to one or below, so exponential search and binary
search give a finite upper endpoint when $\rho>1$.
The next row must also exceed the last chosen row,
and its own abundance is at most $\rho$. The exact
search checks every odd prime power between these
endpoints, retaining distinct bases and the exact
cost. If the number of compulsory bases equals the
remaining budget, only their powers can be next.
All comparisons are rational. Each factorisation
is checked by recomposition and by SymPy's
[deterministic primality test below $2^{64}$](https://docs.sympy.org/latest/modules/ntheory.html#sympy.ntheory.primetest.isprime).

## The simple row at exponent 16

When $a=16$, $65537$ divides the binary successor
and therefore occurs as an odd base. If it is simple,
$$
 A(2^{16})A(65537)=\frac{65538}{65536}
                 =A(2^{15}),\qquad A(x)=1+1/x
$$
for a prime-power row $x$. Replacing $2^{16}$ and
$65537$ by $2^{15}$ would therefore give a unitary
perfect number with binary exponent $15$, which the
replay excludes. If $65537$ is repeated, it is the
direct binary transfer, which is already excluded by
the [complete residual certificate](erdos1052-residual-65537-complete.py).
