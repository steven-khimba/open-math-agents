# An upper bound for residual abundance with no restriction on later splits

Let n be unitary perfect with a=v₂(n) odd. Use the first split transfer
D of [DivisorBudget](DivisorBudget.md). Suppose D>1 and 3 does not
divide D. Write v=bitlength(D).

* For v≤400, D > 1.022 · 2^(v−1).
* For v≤1024 and 125 dividing D, D > 1.005 · 2^(v−1).
* Among D=5^j, 1≤j≤441, the test rules out 44 exponents, including
  28, 146, 258, 348, 379 and 438. The [last line of the output](residual_budget.log)
  lists all 44. The other exponents might fail other tests.

These are restrictions on the transfer. No upper bound on v is
assumed for the method. The numerical claims are finite, and the
bounds weaken as v grows. In particular these counts give no density
claim. The only assumption about splitting after the first boundary
is the unitary perfect identity itself.

## Abundance as a function of cost

For X_p=p^v_p(n), row p pays t_p=v₂(X_p+1) copies of 2. Call the rows
outside the binary group residual. All their payments to odd primes
stay outside the binary group, since each odd prime inside has its
unique supplier inside. Cancelling their odd inputs as in
[HiddenSplit](HiddenSplit.md) gives

    ∑ t_p = v,      ∏ (1+1/X_p) = 2^v/D

over residual rows. Here 1<2^v/D<2 determines v since the binary
group and the residual group are nonempty. The seed 2^a+1 supplies
3 and 3 does not divide D, so the seed supplies the entire power of
3. Hence every residual power is 1 modulo 3.

For p≥7 allow one of the following options per prime, or none.

* If p is 1 modulo 3 allow the simple power p at cost v₂(p+1).
* Allow p² at cost 1. This dominates every higher power in abundance
  and costs no more. It is an upper bound even when the exact
  successor of the square could not occur.

There are two useful conflicts. If the full residual powers 7 and 13
both occur, the entire 7 is paid by 13+1, so no further simple row
can pay 7. Likewise 19 and 37 reserve the payment of 19. Split the
possibilities into five overlapping upper bounds.

| Simple power omitted | Payments reserved |
|---|---|
| 7 | none |
| 13 | none |
| 19 | 7 |
| 37 | 7 |
| none | 7 and 19 |

The last three cases cover joint presence of 7 and 13. When a payment
is reserved, reject simple rows other than 13 and 37 that would supply
the occupied prime. Squares are always allowed. The computation can
drop the requirement that the reserving rows actually occur because
this only increases each maximum.

## Exact upper bounds

For each case use a table indexed by capacity c from 0 to 1024.
Start with abundance 1 at each capacity. For each new prime maximise
over doing nothing or multiplying the old value at c−t by 1+1/x for
an option of cost t≤c and power x. Use the old table throughout that
prime. The [calculation](check_residual_budget.py) rounds each new
product **up** to the next multiple of 10^(-18) when necessary, by
integer ceiling division. This preserves an upper bound inductively.

Stop once there are 1024 permitted simple primes of cost 1. In any
choice using a later base at most 1023 of these earlier bases can
already be occupied. Replacing the later row by an unused such prime
strictly increases abundance and never increases cost. This is a
replacement in the relaxed table only. It proves that the finite
cutoff covers primes of all sizes.

Write M(c) for the largest of the five upper bounds at capacity c.
If 5 occurs in the residual, its power is at least 25 since it is
1 modulo 3. Thus

    2^v/D ≤ max(M(v), (26/25) M(v−1)).

At v=400 this upper bound is less than 1.9566. If 125 divides D then
the power of 5 must be present and at least 625 by evenness of its
exponent. At v≤1024 use M(1024)<1.9856, giving an upper bound of
1.9856 · 626/625. The two displayed transfer bounds follow by
monotonicity and multiplication. For D=5^j use instead

    2^v/D ≤ (1+5^(−2 ceil(j/2))) M(v−1).

The [second calculation](verify_residual_budget.py) uses a separate
prime generator, descending primes, an independent array per prime,
omits dominated squares and uses scale 10^22. It checks the same
list of exclusions against the first run. Both share the five cases
and the mathematical argument. This is a computer-assisted proof
without a full Lean formalisation.

    python3 check_residual_budget.py > residual_budget.log
    python3 verify_residual_budget.py
