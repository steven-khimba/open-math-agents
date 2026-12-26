# Six simple odd primes have a unique escaping core

Let `a=v_2(n)>=10`, and suppose the odd primes occurring to exponent
one are

    p1 < p2 < p3 < p4 < p5 < p6.

Put `R(p)=p(p+1)/(p^2+1)` and

    L = (333/106)^2 / (6(1+2^-10)) = 4731264/2879225.

Then the global exponent-one inequality and monotonicity in `a` give

    product_i R(pi) > L.                                      (1)

For every simple target `q`, the total `q`-valuation supplied by the
other simple rows `p+1` is at most one.  This includes the case where
a single `p+1` is divisible by `q^2`.

The exact prefix enumeration in `check_six_simple.py` uses only (1),
this valuation condition, and the fact that `R` is decreasing.  At a
candidate next prime `p`, a prefix of product `H` with `m` places left
is stopped as soon as

    H R(p)^m <= L,

because every later choice has a still smaller factor.  It proves the
following exhaustive alternatives.

* The first four primes are `3,5,7,13`.
* The first five primes are `3,5,7,19,q`, where

      q in {31,37,43,61,67,73,103}.

* The whole six-tuple belongs to a finite list of 165 tuples, all with
  `p6<=769`.

The value `97` is absent from the second list because `97+1=2*7^2`,
which already oversupplies the simple prime 7.

The second alternative is finite too.  Rows at 5 and 19 occupy the
unique copies of 3 and 5.  After cancelling the five fixed simple rows,
the residual abundance is

    T_q(a) = 133 q 2^a / (128(q+1)(2^a+1)).                   (2)

For every repeated base `r` other than 19 and `q`, let `k_r` be the
least member of `{2,3,4}` for which `r^k_r+1` is coprime to 15.  Such
an exponent always exists.  Exact upward multiplication through
100000, followed by the telescoping integer tail `(N+1)/N`, gives an
upper product `U_q` over all possible repeated bases.  Unlike the
older five-simple checker, this product includes base 13.

The sixth simple base `p6` replaces its factor in `U_q`.  Its gain is
strictly below `1+1/p6`.  Since (2) increases with `a`, comparison at
`a=10` gives the following integer caps.

    q       31    37    43    61   67   73   103
    p6 cap 1580  1525  1129   126  109   96    69

For `q>=43`, this is the direct comparison

    U_q (1+1/p6) >= T_q(10).

For `q=31`, replacing the `11^2` factor in `U_q` by the relaxed
`11^3` factor falls short above the cap.  Hence `11^2` is forced, but

    1+1/11^2 > 133*31/(128*32),

which overshoots (2) for every `a`.  For `q=37`, the same argument
forces `11^2`.  If `17^2` is absent, exponent three is forbidden by
3 and the relaxed factor is `1+1/17^4`.  Above the stated cap this
falls short, while

    (1+1/11^2)(1+1/17^2) > 133*37/(128*38).

Thus `17^2` also produces an overshoot.

The worst cap is 1580.  Applying the simple-target valuation condition
inside that last interval shows that its largest admissible prime is
1543.  We have therefore proved the clean reduction

> If `a>=10` and exactly six odd prime bases have exponent one, then
> either their four smallest members are `3,5,7,13`, or every simple
> prime is at most 1543.

Equivalently, every escaping six-simple family has the form

    {3,5,7,13,p,q}.

All comparisons in the checker use exact fractions.  The only outward
rounding is explicitly upwards at scale `10^18` in the infinite-product
bound.

