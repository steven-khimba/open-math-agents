# Five simple odd primes: a finite exceptional reduction

Let `a = v_2(n) >= 10`, let `S` be the set of odd primes occurring
to exponent one, and suppose `|S| = 5`.  Write

    R(p) = p(p+1)/(p^2+1).

The exponent-one abundance inequality, with `pi > 333/106`, is

    product_(p in S) R(p)
      > (333/106)^2 / (6(1+2^(-a))).                       (1)

The right side is increasing in `a`, so all monotonicity comparisons
below can be made at `a=10`.

## Classification of the simple core

The following exact rational comparisons are checked in
`check_five_simple.py`.

* Omitting 3 gives at most the product at `5,7,11,13,17`, which is
  below (1).
* Omitting 5 gives at most the product at `3,7,11,13,17`, which is
  also below (1).
* The row at 5 already supplies the unique copy of 3.  Hence all later
  simple primes are `1 mod 3`.
* If 7 is absent, the best possible set is `3,5,13,19,31`, and its
  product is below (1).
* If 13 is absent and the fourth simple prime is not 19, the best
  possible set is `3,5,7,31,37`, again below (1).

Consequently either

    S = {3,5,7,13,q}                                      (A)

or

    S = {3,5,7,19,q}.                                     (B)

In (A), uniqueness of the suppliers of 3 and 7 gives

    q != -1 mod 3,    q != -1 mod 7.

After cancelling the five simple rows, the repeated rows have exact
abundance and dyadic budget

    B_res = 65 q 2^a / (64(q+1)(2^a+1)),
    sum_res v_2(X+1) = a-6-v_2(q+1).                       (2)

Since `B_res >= 1`,

    q >= 64(2^a+1)/(2^a-64).

In particular `q >= 67` uniformly for `a >= 10` (and `q >= 73` at
`a=10`, after the congruence restrictions).  This is the precise
five-prime form of the four-prime tight core plus one escaping prime.

## Eliminating the exceptional core

In (B), the row at 19 supplies the unique copy of 5.  Thus

    q = 1 mod 3,    q != -1 mod 5.

Monotonicity in (1) gives `q <= 104` at `a=10`.  The prime candidates
are exactly

    q in {31,37,43,61,67,73,97,103}.                       (3)

The candidate 97 already pays 7 twice and can be dropped.
The residual equations are

    B_res = 133 q 2^a / (128(q+1)(2^a+1)),
    sum_res v_2(X+1) = a-7-v_2(q+1).                       (4)

Every repeated row `r^e` must avoid paying either occupied prime 3 or
5.  For every prime `r >= 11`, including 13, other than the two simple bases 19 and
q, let `k_r` be the least member of `{2,3,4}` satisfying

    gcd(r^k_r+1, 15) = 1.

Such a member always exists.  Therefore every possible residual
abundance is bounded above by

    product_r (1+r^(-k_r)).                                (5)

The checker evaluates (5) with upward rounding through 100000.  The
omitted prime tail is bounded by the larger integer product

    product_(j>N) (1-j^(-2))^(-1) = (N+1)/N.

Comparison of this rigorous upper bound with (4), at the weakest
value `a=10`, excludes

    q in {43,61,67,73,97,103}.

Thus (B) reduces to

    S = {3,5,7,19,31} or {3,5,7,19,37}.                    (6)

For either candidate in (6), replacing the factor
1+1/11² in (5) by 1+1/11³ makes the upper bound less
than (4), forcing 11². This gives a contradiction for
q=31 immediately, since

    1+1/11² > 133·31/(128·32) > B_res.

For q=37, the two squares at 11 and 17 would give

    (1+1/11²)(1+1/17²) > 133·37/(128·38) > B_res.

The base 17 cannot have exponent three either, because
17³+1 is divisible by 3. Thus its exponent is at least
four if present. In (5) replace its square factor by
1+1/17⁴. The resulting upper bound is below 1.0101,
whereas (4) is above 1.0112 even at a=10.

Consequently **only (A) remains for a≥10**. The fifth
simple prime is at least 67 and must obey the two
residue restrictions in (A). All comparisons are checked
by [check_five_simple.py](check_five_simple.py).

## Excluding small binary exponents

The row at 5 already pays 3, so a is even. If a≡10 mod 20,
the binary row pays 5 at least twice, which is impossible.
In particular a=10 is excluded.

The [small-exponent check](check_five_small.py) excludes
a=12,14,16,18. For q≥2000, every prime in the binary output
except 5 and 13 must be repeated at these three exponents.
The bound uses these compulsory rows and the largest remaining
factors, with at most a−7 rows and with the occupied targets
forbidden. At a=14 and 18 this is below T(a)·2000/2001,
where T(a)=65·2^a/(64(2^a+1)). At a=12, both 11² and
17² are necessary by the same comparison. They force 61
and 29, and the binary row supplies 17 and 241. The five
resulting bases have insufficient abundance even as squares.

For q<2000 at a=12,14,18 and q<10000 at a=16 the checker starts from the odd factors of
2^a+1 and q+1. It enumerates residual powers through 10⁷,
rejects excess payments and charges each new required base
against the dyadic budget. At a prefix with m places left,
the h required bases not yet chosen each receive their
smallest eligible power above the cutoff for the upper
bound. The remaining m−h factors are bounded by 1+10⁻⁷.
The product bounds use outward rounding at scale 10³⁶.

No prefix survives at a=12. At a=14 the sole survivor has
q=157 and powers 11²,41²,61², with four places left for
29,113,79,1861. The unique supplier of 157 must be among
those four. The order of 113 modulo 157 is odd. Each
other base has order 52, so the supplier's exponent
must be 26 times an odd number. Its square plus one
therefore divides its output, requiring respectively
421,3121 or 1229. Each is outside the available support.

At a=16 the binary output is 65537, which cannot be q
since 65537+1 is divisible by 3. For q≥10000 the checker
uses T(16)·10000/10001 as lower bound and T(16) as upper
bound. It allows optional payments to 5 and 13, drops the
requirement to supply q and ignores q+1, counting at most
nine residual rows. No prefix survives this relaxation.

For q<10000 four prefixes survive, two each for q=67 and
73. All five remaining places are required, and 5 has
already been supplied. Hence 65537 must have exponent
divisible by four, since its first and second powers would
pay 3 and 5. The checker tests every known prime r including
q and 13 for divisibility of 65537^(2^k)+1 with k≥2, up to
2^(k+1)≤r−1. The only possible divisor is 17 at k=2, with
valuation one. The odd part exceeds 17, forcing an additional
base beyond the budget.

At a=18 the sole survivor has q=73 and powers
29²,41²,101²,271². The other known bases are
37,109,421,5101,36721, leaving one spare base.
The exponent at 109 must be divisible by four because
its first and second powers would pay 5 and 13 respectively.
The exponent at 36721 must be even because its first
power would pay 7. The [character test](CharacterRank.md)
excludes zero for both rows, so the spare prime must be
1 modulo 4. Thus 421 cannot have odd exponent, as
421+1=2·211. Its square pays 13, so its exponent too
is divisible by four. The three vector sets have no
common member, excluding a single spare prime.

At a=20 the same relaxation proves q<10⁹. For q≥10⁹
the binary output requires 17 and 61681. The only surviving
prefix has squares at 11,17,19,31,331,571, and all seven
remaining places are required. The only powers between 10⁷
and 10⁹ at those bases avoiding 3,5,7,13 are 29⁶,37⁵,61⁴,61⁵.
Each forces another prime outside the known support and smaller
than q. With all remaining powers above 10⁹ even seven factors
1+10⁻⁹ fail to reach the lower bound T(20)·10⁹/(10⁹+1).

At a=24 we obtain q<10¹¹. If q≥10¹¹, the binary output
requires 97,257,673. At most 17 residual rows are available.
In the same relaxation 201 prefixes survive, all having
already supplied 5. For each, the [least-power search](check_twenty.py)
uses T(24)·10¹¹/(10¹¹+1) as the lower target and T(24) as
the upper target. With m remaining units, scaled upper
product H and scaled lower target L, the next power is
at most mL/(L−H). The checker verifies H<L and that this
bound stays below 10¹¹ whenever further enumeration is
needed. Such a power cannot supply q since its output is
even and would have to be at least 2q. When there is no
spare base, the support test is valid up to 10¹¹. Above
that cutoff the checker allows any support in the upper
bound. This exhausts every prefix.

## Bounds for the fifth prime

The [supplier checks](check_five_suppliers.py) use the
[ordinary and reserved products](GlobalObstruction.md).
Write U=1.014618, C=1.0156221, V=1.0156034, W=1.0156157
for upper bounds with no reservation, with 29 reserved,
with 29 and 17 reserved, and with 29 and 37 reserved
respectively. The last three allow 31² as a supplier of 13.
Put D=(1+1/17⁵)/(1+1/17⁴).

If a≡2 mod 4, the binary row pays 5. When 3|a it
also pays 13. Then U is an upper bound and
T(18)·1021/1022>U, so q≤1020.

Otherwise suppose q≥50000. The small exponent checks
give a≥22. The only possible supplier of 13 is 31².
Indeed, all other gains over U are bounded by 1+1/109²,
including the case of no residual supplier. With 31²
allowed, the product test forces 19²,29²,41².
The last square exhausts 29, so C now applies.
The same comparison forces 89² and 149².

If 17⁴ and 251² occur, 89²,149²,251² exhaust 17.
Then V is too small. Otherwise the new upper bound is
CD. This forces 37³,179²,401², whose presence with
31² exhausts 37. Now WD is too small. All comparisons
use T(22)·50000/50001 as the lower bound. Thus
**q<50000 when a≡2 mod 4**.

For 4|a and q≥55000, 5 must come from a square.
Otherwise the only possible gain from a 5 supplier is
at most 1+1/109³. Exponent four cannot pay 5, and
an exponent above four cannot improve the ordinary
product. A cube improving that product requires a base
at least 109. The same tests at a≥20 apply with all
upper bounds multiplied by 1+1/109³, and with
T(20)·55000/55001 as lower bound. The small-exponent check already excludes a=16.

Finally if q≥10⁸, the only possible bases s supplying
5 are the same fourteen as for exactly four simple
primes. For s≥37 the product test forces 31² since
U(1+1/37²)(1+1/109²) falls short. For s≥223,
at a=20 the squares at 11,19,29,31,41,59,61,
71,79,89,101 together with the required bases 37,181,
421,1741,1861 exceed the budget. At a≥24 the two
reservation tests above apply with the extra factor
1+1/223² and lower bound T(24)·10⁸/(10⁸+1).
This excludes s≥223. The congruence restrictions
then give the fourteen bases in GlobalObstruction.

The cases with 4|a, q large and a small square supplying
5 still allow unbounded a. The argument bounds the base
of that square uniformly across those cases.


## Size of the fifth prime

The [one-sided product gap](FiveBound.md) bounds q
effectively for each fixed a. A sequence with unbounded q
would therefore require unbounded a. The [two successor
identities](FiveGrowth.md) give further height restrictions
under rational abc when every odd factor of q+1 belongs
to a repeated base. The latter calculation uses the rational
abc inequality from [OpenAI's manuscript](https://github.com/openai/math/tree/main/preprints/The-abc-conjecture-December-11-2026)
or the [Alpöge–Claude statements](https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/).
