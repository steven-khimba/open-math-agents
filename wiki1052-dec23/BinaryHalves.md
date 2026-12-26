# Two factors of the binary row and a matching of prime powers

**Update.** [Replacement](Replacement.md) now excludes the entire 5 or 7 divisibility case under these hypotheses.

Let n be unitary perfect, a=v₂(n)=2m with m odd, e=v₃(n), and
Y=2^a+1. A prime splits if it divides two different rows X_q+1,
where X_q=q^v_q(n). Let D consist of **all prime powers** d=p^i
dividing m, i≥1, with p≡5 or 7 modulo 8. Define

    B = |D|,    t = v₅(m),
    C = e + #{split r>5 dividing Y with r≡2 mod 3 and v_r(Y) odd}.

**General result.** At least B−C members d of D can be assigned
distinct primes r|m with r≡17 mod 24 and r≥4d+1. More precisely,
if U and W count the distinct prime divisors of m congruent to
17 and 5 modulo 24 respectively, excluding 5 itself, then

    2B−t ≤ U+W+C,       B ≤ U+C.

**Special case.** If e=6 and only 3 and 5 may split, [SixBudget](SixBudget.md)
gives a=2m with m odd and coprime to 3. Here **every d in D** can
be matched, so in particular

    m ≥ (∏_{p|m, p≡5,7 mod 8} p^v_p(m)) ∏_{d∈D} (4d+1).

The largest prime divisor of m is 1 or 3 modulo 8 and is at least
443. Hence a≥886. If 5 divides m then m>10^32. No conclusion of
finiteness follows. The matching can be empty, for example if m
is prime and 1 modulo 8.

## Two witnesses at an index

For g odd and s=±1 put

    H_s(g) = 2^g + 1 + s·2^((g+1)/2).

These positive odd integers are coprime since their difference is a
power of two. Their product is 4^g+1. For d=p^i, g=d/p, take c=1
for p≡1,7 mod 8 and c=−1 for p≡3,5 mod 8. Then

    L_s(d) = H_s(d)/H_(cs)(g)

is integral. Indeed, modulo the denominator put x=2^g, y=2^((g+1)/2).
Then x²=−1 and y=−cs(1+x). In the numerator replace the final
power of 2 by y x^((p−1)/2). Since x⁴=1, checking the four odd
classes gives (1+x)x^((p−1)/2)=c(1+x^p), proving divisibility.
Modulo 3 the quotient is c(−1)^((p−1)/2) since g is odd.
This is −1 for both signs precisely when p≡5,7 mod 8.

Each quotient therefore has a prime r≡2 mod 3 to odd valuation.
The two primes are different by coprimality. Any odd prime in the
product of the quotients has order 4p^j at base 2 for 0≤j≤i,
since it divides 4^d+1. If j<i it divides 4^g+1 and lifting shows
that only r=p can survive division, to valuation one. The order
would then divide p−1, forcing j=0 and r=5. For p=5 discard the
witness 5 and retain the other one, whose order is 4d. For all
other p retain both. This gives 2B−t distinct primes r>5 of order
4d, since the order determines d. Each is 1 modulo 4 and therefore
5 or 17 modulo 24, and has odd valuation in 4^d+1.

## Matching and counting

If a witness does not divide m, lifting leaves its valuation odd in
Y. A split witness of this kind counts towards C. Otherwise its full
power is 2 modulo 3 and its row pays 3. These payments use different
suppliers, giving at most e such witnesses. This proves the first
inequality, and W≤B−t proves the second.

To keep the size bound, allocate one witness at each d as the start
of a path, leaving the other unused when available. Stop on reaching
a prime outside m or a prime 17 modulo 24. Otherwise the witness r
is 5 modulo 24, greater than 5 and divides m. Continue with the spare
witness at index r. This spare exists and no two paths request it,
since the preceding witnesses are all distinct. Values strictly
increase and there are finitely many witnesses. Discard paths ending
outside m, losing at most C. All remaining endpoints are distinct and
at least 4d+1 for their starting index d.

## When the six copies of 3 are accounted for

By SixBudget the only possible odd-valuation factor of Y above 5
that is 2 modulo 3 is 29. Its order at base 2 is 28. At d=7 take
113 as the starting witness using 4^7+1=5·29·113. No path ever
needs a spare at index 7 since 7 is not 5 modulo 24. Thus 29 can
be avoided and every path ends inside m. Endpoints are disjoint
from the primes defining D, giving the product bound. No largest
prime can be 5 or 7 modulo 8.

For the finite cutoff take p the largest prime divisor of m, which
exists since a≥42. It is not 3. For each of the 38 remaining candidate
primes below 443 the [certificate](binary_halves.txt) lists one or
two paths. The first prime q divides 4^p+1, is greater than p and
has unchanged valuation by lifting since q∤m. Thereafter every edge
gives the exact power of its recipient by unique supply above 5.
A single path contradicts either a known simple base or the complete
list of suppliers of 3. A pair ends at the same prime with distinct
suppliers. An empty second path denotes the known supplier in the
checker. For example p=19 forces both 457 and 229 from the binary
row, but 457+1 also pays 229.

Finally if 5|m then 41|m by SixBudget. Both 10169 and P=43249589
occur once in 4^41+1 and are 2 mod 3. Neither may pay 3, hence each
must divide m. Since P≡5 mod 8 both witnesses at P divide m and
are of the form 4hP+1. As P≡2 mod 3, h≡2 mod 3, so the two distinct
multipliers are at least 2 and 5 in increasing order. In addition
either 25|m or 5·7|m by the parity of v₅(m) in SixBudget. Hence

    m ≥ 25·41·10169·P·(8P+1)·(20P+1) > 10^32.

## Verification

Run the [SixBudget checker](check_six_budget.py) followed by
`python3 check_binary_halves.py` with PARI/GP installed and assertions
enabled. The [checker](check_binary_halves.py) uses PARI isprime,
recomputes every path and tests sample half quotients. [Arithmetic log](binary_halves.log).
[Lean](BinaryHalves.lean) checks only the local product, sign identities,
count comparison and multiplier restriction. [Axiom output](BinaryHalves.log).
The general argument and certificate interpretation are written proofs.

## Restricting the two possible last suppliers

Still take e=6 with only 3 and 5 allowed to split. **199 occurs
exactly once**. If the last supplier is 59, these additional primes
also occur exactly once.

    229, 313, 397, 457, 463, 487, 499, 823, 859, 997, 1249, 1279, 1999

In this case 7∤m, v₅(m) is even and 16|f where f=v₅(n).
If v₂(f)=4 then 2593·29423041 divides f.

For the proof use the [second checker](check_six_remainder.py)
and its [output](six_remainder.log). Set aside 729 and all forced
simple rows from SixBudget including the chosen last supplier. Also
set aside the row at 5, bounding its abundance by 1+5^(−12) since
4|f, f≥6 and f is not 8 modulo 16. The set called free consists of
the fixed simple powers not yet supplied by a fixed simple row or
729. Ignore any use of these by 2 or 5 unless explicitly specified.

All unassigned rows have full power 1 modulo 3 since the six copies
of 3 have been spent. Apply the same smallest-child chains as in
SixBudget to these rows, treating the free powers as possible chain
minima too. For a free power already included in the initial abundance
multiply only by the continuation above it. Other minima have the
form 2^t 5^j−1. When trying a parent, any additional child must exceed
the selected one and be either free or an admissible unassigned row.
The bound uses H=30000000 and the same reciprocal tail. In particular
it allows distinct chains to request incompatible additional children,
which only enlarges the bound. Compare to 2/(1+2^(−42)).

Omission tests give the stated simple powers. In the 59 case, forbidding
any further parent of 313 gives an upper bound below 1.999942.
But f≡4 modulo 8 would make 5 supply 313 since 5^4+1=2·313.
As 313 is simple, no other row could supply it. This rules out that
class, leaving 16|f. Similarly 7|m would make 2 supply 29, preventing
the required continuation from 29. The parity condition on v₅(m)
now follows from SixBudget.

Finally if f/16 is odd then 5^16+1=2·2593·29423041 divides 5^f+1.
Neither odd prime can be simple. The first would supply 1297, which
would supply 11. The second would directly supply 11. Both conflict
with 43 supplying 11. Lifting therefore puts both primes in f.
