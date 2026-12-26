# Excluding every small prime divisor, irrespective of larger factors

Suppose n is unitary perfect, v₃(n)=6 and only 3 and 5 may split.
Write a=v₂(n)=2m. Then **every prime divisor of m exceeds 1500**.
In fact the first candidate in the permitted classes is 1523.
Thus a≥3046, and a≥2·1523² if m is composite.

[SixBudget](SixBudget.md) gives m>1 odd, coprime to 3, and fixes
the five suppliers of 3. By [Replacement](Replacement.md) every
prime dividing m is 1 or 3 modulo 8, and for **every** divisor d of
m no prime above 5 congruent to 2 modulo 3 occurs to odd valuation
in 4^d+1. In particular a prime factor q≡5 modulo 8 of 4^d+1
cannot divide m. Its valuation is unchanged in 4^m+1 by lifting.
This last observation lets the earlier path argument apply even
when d is far below the largest prime divisor.

## The finite test

The [certificate](small_indices.txt) lists 112 indices p followed
by one or two paths. For 106 of them a prime above 29 that is
2 modulo 3 occurs once in 4^p+1. Replacement rules out p|m directly.
In the six other cases the first prime is 5 modulo 8. Its full
power is therefore known, and each next step takes the full power
of the indicated prime in its predecessor's successor. A final odd
valuation at 509 gives an impossible supplier of 3 for p=137.
The five paths with an empty second list end at a prime with a
different, already established supplier.

Two indices require additional arguments.

* If 19|m, both 229 and 457 divide 4^m+1. The certificate already
  excludes 457|m. Thus 457 occurs exactly once in n and 457+1
  pays 229 a second time.
* If 11|m, the exponent at 2113 is 1+v₂₁₁₃(m). A simple 2113
  would pay 7 already paid by 13. Exponent two is impossible since
  2113²+1=10·446477 would make 446477 a supplier of 3. Hence
  2113²|m. But 17859077 is 2 modulo 3 and occurs once in
  4^(2113²)+1, contradicting Replacement.

The search used the [Cunningham Project](https://homes.cerias.purdue.edu/~ssw/cun/)
[main tables](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt)
and [reformatted Table 2LM](https://github.com/postvakje/Reformatted-Cunningham-Project-tables)
for candidate factors. The [checker](check_small_indices.py) needs
no table or network. It verifies all listed primes with PARI/GP
isprime, checks the exact valuations, and independently enumerates
the required indices by trial division. Run `python3 check_small_indices.py`
with GP available. [Output](small_indices.log). There is no exclusion
of arbitrarily large prime divisors here.
