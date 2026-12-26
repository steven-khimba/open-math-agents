# A single possible exception at 7

Let n be unitary perfect with a=v₂(n), e=v₃(n), f=v₅(n).
Assume e≡6 mod 12 and that every prime above 5 divides at most
one row X_p+1, where X_p=p^v_p(n). Both 3 and 5 may have arbitrarily
many suppliers. There is no parity assumption on a.

**If 73 divides e**, then e has at least 1245 distinct prime factors
above 73. Consequently

    a ≥ 2^1245 − 2492,     min(e,a+f) > 2^(2^350).

If 73 does not divide e, then 73, 37 and 19 each occur exactly once
in n and 9 cannot divide a when a is odd. This last case remains open.
The new condition on e covers the earlier [binary progression](Nineteen.md)
because an odd multiple of 9 for a forces 19 to receive from 2.

## The two cases

Put e=2u. Since 3 divides u, the exact power at 73 is 73^k with
k=1+v₇₃(u). The even k below 32 are impossible by the collisions in
[the earlier checker](check_nineteen.py), none of which uses the binary
row in these even cases. For odd k below 32, lifting gives exactly one
copy of 37 in 73^k+1 since k<37. Thus the row 37 supplies exactly one
19. This proves the assertion for k=1.

For 3≤k<32 odd, begin with 3·73² dividing u. The known suppliers
of 19, 37, 73 are respectively 37, 73, 3. For k≥32 begin instead
with 3·73^31 dividing u and use no preassigned supplier in the initial
paths. The [first list](occupied_paths.txt) forces 20 primes and the
[second list](large_paths.txt) forces five, as follows.

Each line gives d,h and paths from p=4dh+1. The checker verifies d|u
from the divisibility known so far and v_p(3^(2d)+1)=1. Consequently
if p does not divide u then X_p=p by lifting. Each intermediate edge
on a path has valuation one and forces the next simple row. The final
edge has positive valuation. Two paths have different last suppliers
of the same prime. A single path ends at a prime whose known supplier
differs from the last supplier. Both contradictions force p|u.

## Losing a deduction and all steps that use it

The [first continuation](occupied_seven.txt) and [second continuation](large_seven.txt)
use t,j,h and distinct zero-based indices into the list built so far.
Set d=t·73^j times the product of those indexed primes, with t=1 or 3
and j bounded by 2 or 31 respectively. Again p=4dh+1 has valuation one
in 3^(2d)+1. Every such p is 6 modulo 7. Whenever d|u, failure of
p|u forces X_p=p and hence supplies 7. Across the entire list at most
one such failure with d|u is possible, since the p are distinct.

In the second continuation the very first candidate, at index 5,
cannot fail. Its simple row would supply 7 directly and also force
1621, then 811, which supplies 7 again.

For each possible failing index delete that index and every later
entry using a deleted index. Induction proves that all surviving
entries divide u. In particular there is no assumption that a deleted
entry's descendants still satisfy d|u. The [checker](check_seven.py)
propagates sets of possible deletions as bit masks and minimises the
surviving count over all choices. It also checks the modular powers
and primality witnesses as in Nineteen. Run `python3 check_seven.py`
with SymPy and assertions enabled. The first two lines of the
[log](seven_checks.log) come from running the earlier checker on import.
The minima are 1245 of 1720 and 1415 of 2195.

## Bounds

Use the squarefree grouping in [Nineteen](Nineteen.md) with c the
product of 1245 forced primes, b=e/c≥6. Of 2^1245 groups at most
1+2490 are discarded. Every surviving group contains an odd child
since its cyclotomic factor exceeds one and is coprime to 30. The
children are distinct and each contributes at least one factor of 2
to the product 2n. This gives the stated bound on a.

For the second bound take c the product of the smallest 1200 of
those 1245 primes. The remaining 45 each exceed 1200, hence b>2^450.
Under the hypothesised failure of the bound, S≤2^396 in Nineteen,
so b≥2S as required there. Its three-base counting proof applies
unchanged. Neither bound excludes all large exponents.
