# The eighth is excluded in the entropy-equality draft

Combining Return93, Odd114 and the argument below gives

    1/8 < x < 1/2.

This is a strict endpoint exclusion. It gives no uniform
numerical margin and is not a finiteness proof.

## Use the full core before estimating the error

Assume x=1/8. Odd114 gives w=0. Use sixteenth units throughout.
By Zero115 the return below four supplies P, the exceptional
departure is impossible, the merge extra has negligible height,
and the common input sequence has no first positive jump.

Fix a sufficiently small dyadic t. Make it strictly smaller
than any first positive reverse jump on either leg when such
a first jump exists. Also take t<δ/3 for the fixed ordinary
long tail bound δ of Zero115 and t<1/2. Stop each leg before
its first reverse jump of size at least t, retaining everything
if absent. Denote the retained products by A,m of heights p,j,
the short offset by S, and the next jump sizes by f,z with
infinity for absence. A crucial strict inequality is

    p+f>t,        j+z>t.                                    (1)

Indeed a next jump exactly t cannot be the first positive
one in that order. At least one earlier positive jump then
contributes to the corresponding prefix. No uniformity as
t tends to zero is needed.

Write β=A E_t in the notation of Zero115, so β has small
denominator. The approximations β/A and S/m to E/T' and B
have errors of upper heights max(−δ,−p−f) and −j−z.
Both approximants have upper height zero. Stop the common
series just before its first extra of size u≥t, giving F/Q
with denominator product of height q. Here q>0 since the
common list has no first positive jump. The tail has upper
height max(−q−u,d−6), where d≤2. Thus by Quarter77,

    Δ = F/Q − (β/A)(S/m)

has upper height strictly below −t. This uses (1) on the
two legs and q>0 for the common tail. The error of the
original comparison has upper height −6.

Let U be the physical output of the core just below t and
W its input. By Layers64, U=W+T with T positive small and
ht U=t. The quotients U/(A m) and W/Q have small denominators:
every positive constituent in those prefixes has weight below
t and fills its exterior endpoint. The leg products use
disjoint labelled outputs. Individually vanishing exceptions
have negligible aggregate by the small-cut and small-input
estimates of Distance66. Thus the rational number

    C = [U/(A m)] β S − (W/Q) F

has small denominator. Direct substitution yields

    T F/Q − C = U Δ.                                        (2)

The right side has strictly negative upper height. Since
F/Q has upper height zero, C is small (possibly zero). Hence
F/Q agrees with the small rational C/T up to an error of
upper height −ε for some fixed ε>0.

## An early common jump contradicts (2)

Within this retained common prefix choose a positive jump
of size v with preceding extra mass l satisfying l+v<ε.
This is possible since the prefix has positive mass and
no first positive jump. For example, take a finite sublist
leaving less than ε in its complement and choose a jump
earlier than every member of that finite sublist.

Truncate just before v. The resulting rational has denominator
height at most l. The omitted part of F/Q is positive of
height exactly −l−v, since all retained common multipliers
before the peak are small in aggregate and the number of
terms is subexponential. Therefore this rational differs
from C/T by a nonzero amount of height −l−v. Separation gives
a lower bound of −l, a contradiction.

This last argument does not require either output list to
accumulate. It needs only the common accumulation proved in
Zero115 and the reduced long truncations there.
