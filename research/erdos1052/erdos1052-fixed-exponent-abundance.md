# Exact search at fixed binary exponent using the residual denominator

The [exact replay](erdos1052-fixed-exponent-abundance.py)
finds only $6,90,60,87360$ for $1\le a\le15$,
and excludes $a=17,19,21$. None of these
conclusions requires a bound on the integer $N$, its
largest component, or its supplier overlap.
Together with the existing repeated-$65537$ exclusion
and the substitution below, it also excludes $a=16$.

The same replay proves that $3$ is simple whenever
$a=18,20,22$, and that $5$ is present at $a=20$.
When $a=18$ and $5$ is repeated, it gives exactly
Wall's number, $146361946186458562560000$.
Since $5$ divides the binary seed at $a=18$, any
further solution there must have $5$ simple. The replay
then forces $7$ and $13$ simple as well, so the four
smallest odd rows are $3,5,7,13$. Indeed $11$ cannot
be simple because $11+1$ would give 3 a second supplier
after $5+1$. The seed $2^{18}+1=5\cdot13\cdot37\cdot109$
also forces the base $109$. Its exponent is even
because $109\equiv-1\pmod5$, and an exponent $2\bmod4$
would pay 13 again since $109^2\equiv-1\pmod{13}$.
Consequently the remaining branch has a positive
exponent divisible by four at $109$.

The `--a18-fifths` replay narrows this branch further.
For the prefix $(3,5,7,13)$ the remaining abundance
is $4096/4033$ and the remaining dyadic budget is 12.
The compulsory base $109$ has minimum exponent four.
The upper bound puts the fifth row at most 421.
Testing its own abundance, successor restrictions,
and the upper bound after it leaves 18 candidates.
The exact search closes 13 of these. Only
$$
                 67,\ 73,\ 121,\ 157,\ 163
$$
remain possible as fifth rows.

The `--a18-sixths` replay applies the same conditional
bound after each of those rows. It retains 211, 113,
30, 22 and 15 sixth-row candidates respectively.
For fifth row 157, exhaustive continuation of 19
of its 22 candidates leaves $193,241,277$. For
fifth row 163, exhaustive continuation of 14 of
its 15 candidates leaves only $193$. The other
three lists have not been exhausted.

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

If a chosen or absent base $p$ also does not divide
the residual numerator, no future successor may be
divisible by $p$. For any proposed lower endpoint
$L$, take for each required base the smallest
eligible power of each exponent parity at least
$L$. Eligibility includes avoidance of the saturated
primes at most 13, a condition periodic modulo the
least common multiple of 2 and their decremented
values. Within a parity class the dyadic cost is
constant. It is one for even exponents or for
$q\equiv1\pmod4$, and $v_2(q+1)$ otherwise.

Retain the largest compulsory abundance at each total
cost. For optional rows, exclude all chosen, absent
and required bases, discard successors divisible by
any saturated base, and discard integers that fail a
small prime-power sieve. Group the remaining integers
by their residue modulo four. Charge one unit to
rows $1\bmod4$ and at least two to rows $3\bmod4$.
For each allocation of the spare budget, the smallest
remaining integers in the two classes give an upper
bound. This bound permits some composite rows and
multiple powers of the same base, which only enlarge
it.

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

Run the smaller range with the default command. Use
`--stratified` for the additional cases at exponents
18, 20 and 22. In these cases an absent base is
excluded from the outset, the fixed row 3 is charged
at its actual cost when simple, and a required repeated
base is assigned its minimum exponent two until chosen.

## Exact closure with at most two remaining rows

The least total compulsory cost also bounds the
number of remaining rows. When at most two can fit,
write $\rho=A/B$ in lowest terms and $d=A-B$.
A single row must be $B/d$. For two rows $x<y$,
the abundance equation is equivalent to
$$
 (dx-B)(dy-B)=AB .
$$
If $b$ is the remaining dyadic budget, $v_2(A)=b$.
For a valid pair, putting $c=v_2(x+1)$ gives
$v_2(dx-B)=c$ since $dx-B=Ax-B(x+1)$ and $c<b$.
The second factor then has valuation $b-c$. Thus
we need only split the odd number $(A/2^b)B$ into
two divisors, allocate $c$ and $b-c$ for
$1\le c<b$, and recover $x,y$. The odd factors of
$A$ are all bases from the chosen rows, so no
additional factorisation of $A$ is needed. The
final pairs still have to be distinct prime powers
and meet all compulsory exponents.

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
