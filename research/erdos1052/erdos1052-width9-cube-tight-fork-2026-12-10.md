# The width-nine tight fork cannot have exponent three

This closes the cube and fifth-power subcases above the `(9,5)` anchor at every dyadic cost.
Use the [nonreturning fork equations](erdos1052-width9-anchor-nonreturning-fork.md)
and write `q³+1 = 2^c 3^u s t`, `s+1 = 2^d 3^v` and
`t+1 = 2^m 3^w`, with `u+v+w ≤ 1`. The three primes
`q,s,t` are distinct from each other and from 3 and 5.

If 3 divides `q+1`, LTE gives at least two copies of 3 in `q³+1`,
exceeding the budget. Thus `q ≡ 1 mod 3` and `u=0`. Set
`H=q²−q+1`. Any common divisor of `q+1` and `H` divides 3,
and `3 ∤ q+1` here. Also `H>1`, so at most one daughter can divide
`q+1`.

## Both daughters divide H

Then `q+1=2^c` with `c≥3`, and `st=H≡3 mod 8`.
A daughter with no 3-adic cost is a Mersenne prime greater than 3,
hence is 7 modulo 8. If both costs are zero, the product is 1 modulo 8.
Otherwise exactly one daughter is `3·2^d−1`, which is 5, 3 or 7
modulo 8 for `d=1`, `d=2` or `d≥3`, respectively.
Multiplication by the other daughter's residue 7 gives 3 only for
`d=1`, which makes the daughter 5. That prime is already in the anchor.

## One baseline daughter

Take `q+1=2^c s`, `t=H`. If `c=1`, then `q≡1 mod 4`
gives `v₂(t+1)=1`, so `t=1` or 5, both forbidden.
If `c≥3`, then `q≡−1 mod 8` gives `v₂(t+1)=2`,
so `t=3` or 11. Both are below `H≥43` for `q≥7`.

If `c=2`, then `H≡1 mod 3`, so `w=0`. If `v=0`,
the Mersenne daughter `s>3` has odd prime index and `s≡1 mod 3`.
That makes `q=4s−1` divisible by 3. Thus `v=1` and
`s=3x−1`, `q=12x−5`, where `x=2^d` and `d≥1`.
Now `t+1=4(36x²−33x+8)` must be a power of two.
For `d≥4` the inner factor is 8 modulo 16 and greater than 8.
For `d=1,2,3` it is 86, 452 or 2048, respectively.
The sole power of two gives `q=91=7·13`.

The larger budget above `(27,7)` and the larger exponents permitted by the congruences below remain open.

Exact residue and endpoint controls:

```python
assert [(3 * 2**d - 1) * 7 % 8 for d in (1, 2, 3)] == [3, 5, 1]
assert [36 * 2**(2*d) - 33 * 2**d + 8 for d in (1, 2, 3)] == [86, 452, 2048]
assert 12 * 8 - 5 == 7 * 13
assert 7**2 - 7 + 1 == 43
```

## Restrictions for every odd prime exponent

The same anchor gives more than the cube exclusion. Let
`H_f=(q^f+1)/(q+1)` and `i=v₃(q+1)`. The budget forces
`i≤1`. When `i=0`, `q≡1 mod 3) and `H_f≡1 mod 3`.
Any daughter with a positive 3-adic cost is 2 modulo 3,
while a daughter with zero cost is a Mersenne prime greater
than 3 and is 1 modulo 3.

If **both daughters are outside the baseline**, the budget forces
`v=w=0`. For `i=1` this follows from the budget alone.
For `i=0`, exactly one positive cost would give
`H_f=st≡2 mod 3`, a contradiction. Both daughters are therefore
Mersenne primes and `st≡1 mod 8`. Also `q+1=2^c3^i).
The case `c=1` gives `q=1` or 5, and `c=2` gives
`q=3` or 11. If `q=11`, then `i=1` and
`H_f≡f mod 4`, so `f≡1 mod 4).
In fact for `q=11≡3 mod 8` one has
`H_f≡(f+1)/2−3(f−1)/2=2−f mod 8`,
also forcing `f≡1 mod 8`. If `c≥3), then `q≡−1 mod 8)
and `H_f≡f mod 8`, with the same conclusion.
When `i=1), reduction modulo 3 also gives `f≡1 mod 3`.
The factors in `H_f) have no 3 contribution here because both
daughter costs are zero and both daughters are 1 modulo 3.

If **exactly one daughter is outside the baseline**, call it `t`.
For `i=0`, `H_f=t≡1 mod 3` forces zero 3-adic cost at `t).
For `i=1`, the budget forces both daughter costs zero and excludes
`f=3` by LTE, so again `H_f=t`.
Consequently `t≡7 mod 8`. The alternating sum modulo 4 rules out
`q≡1 mod 4`, and for `q≡−1 mod 4` yields `f≡3 mod 4`.

In particular, **the tight anchor also excludes exponent five at every
cost**. Exponent seven is further excluded when both daughters are
outside the baseline.
