# All two-square candidates and the limits of composition exclusions

Consider positive consecutive powerful triples in arithmetic progression
with at least two square terms. This note classifies the candidates
before the final test for intervening powerful numbers.

**Result.** Each such triple comes from a unique least seed t and a
unique positive odd index m. For every fixed finite list of odd degrees
greater than one, infinitely many distinct seeds give powerful triples
which evade every composition exclusion on that list. This concerns
candidates, not actual consecutive triples.

## Shape

Adjacent square terms must be consecutive squares. Two square endpoints
with no square between them have different parity and cannot have an
integer midpoint. If a middle square lies between square endpoints,
three successive squares would have equal gaps, which is impossible.
If the last two terms were (x+1)² and (x+2)², the first would be x²−2,
with the extra square x² strictly inside the first gap (positivity
forces x≥2). Thus the only possible shape is

    (x−2)², (x−1)², x²−2,       x≥3.

Here x is odd, since otherwise x²−2 is 2 modulo 4. In particular the
squarefree part D of x²−2 is 7 modulo 8, since odd squares are 1 modulo 8.
Write x²−2=Dy² with y positive.

## Unique least seed

Fix any such D with a solution. Let t be the smallest positive first
coordinate of t²−Ds²=2 with s positive. Both coordinates of every
positive solution are odd by reduction modulo 4. Write

    β=(t+s√D)/√2,      α=(x+y√D)/√2.

These real numbers exceed one, and replacing √D by −√D gives their
reciprocals. The first coordinate is (α+α⁻¹)/√2, strictly increasing
for α>1. Since β²=(t²−1)+ts√D and its inverse both have integer
coefficients and norm one, dividing α by any power of β² preserves
the integral coordinate condition and norm equation. Divide until
1≤γ<β². Equality γ=1 would require first coordinate √2. Thus γ≥β
by minimality. If γ>β, then 1<β²/γ<β is another such solution,
a contradiction. Hence α=β^m for a unique positive odd m.
Conversely all odd powers give integral coordinates by the same
multiplication formula.

Write P_m(t)=x and R_m(t)=y/s. Starting with (t,1), advance by

    (P,R) ↦ ((t²−1)P+t(t²−2)R, tP+(t²−1)R).

This proves integrality, and directly gives

    P_m(t)²−2 = (t²−2)R_m(t)²,
    P_m(t) ≡ t,   R_m(t) ≡ m     (mod t²−2).

[OddPell.lean](OddPell.lean) checks the identity, both congruences and
the divisibility equivalence for every divisor of t²−2.
[Lean audit](OddPell.log). The classification is a written argument.

## Exact index condition

Let T(t) be the product of primes occurring exactly once in t²−2.
Then P_m(t)²−2 is powerful **if and only if T(t) divides m**.
Indeed a prime outside t²−2 contributes an even exponent. An exponent
at least two in t²−2 needs no correction. An exponent one is repaired
precisely when that prime divides R_m(t), equivalently when it divides m.

For example, the least seed 5 gives D=23 and T=23, so the complete
candidate orbit has indices 23,69,115,… . Its first member gives the
[verified example](exact23.md). For t=3, T=7, and all candidates are
excluded by the [degree-seven identity](density.md).

The odd power formula gives P_i(P_j(t))=P_ij(t) for positive odd i,j.
Conversely if x=P_i(w) for any integer w≥2 and positive odd i,
w²−2 has the same squarefree part by the norm identity. Thus w is
odd and belongs to the same orbit, and i divides m by uniqueness.
This excludes hidden reparametrisations by another integral seed.
In particular 7∤m and 15∤m are necessary by the [two intruder
identities](density.md). These exclusions apply to every orbit.

## How many seeds escape a finite list?

Fix an odd positive integer M divisible by every listed degree.
Among odd t≤H divisible by M, at least H/(2M)−O(1) choices have t≥3.
Only O(H^(1/3) log H) integers in [3,H] can be nonminimal seeds.
Indeed each nonminimal t equals P_j(w) for an odd j≥3 and w≥3.
The power formula gives P_j(w)≥(w/√2)^j/√2, so j=O(log H)
and w=O(H^(1/3)). This bound counts all such pairs, even with repetitions.

For each remaining t, gcd(t²−2,M)=1. Choose m=T(t), allowing m=1.
This produces a powerful triple with no listed degree dividing m.
Different minimal seeds give different D. Moreover x≤(2H)^(H²)
by the power formula and m≤H². Taking H=floor(√(log X / log log X)/2)
for sufficiently large X gives at least a constant depending on M
times √(log X / log log X) distinct squarefree parts among these
candidates with last term at most X. Thus even a finite catalogue of
perfect exclusions at specified nontrivial odd composition degrees
would leave unboundedly many candidate orbits.

## Remaining test

For each retained (t,m), put x=P_m(t). It remains to decide whether
the only powerful integer strictly between (x−2)² and x²−2 is (x−1)².
The argument gives no guarantee that even one of the constructed
candidates for an arbitrary M passes this test. A negative answer
for the entire two-square class would still leave the zero- and
one-square classes of [van Doorn, §5](https://arxiv.org/pdf/2605.06697#page=8).

Run `bash check.sh OddPell` and `python3 odd_pell.py` from this
directory. The [finite checks](odd_pell.log) group all odd x from 3
through 100,000 by squarefree part, test reconstruction from their
least seeds and separately check 5,000 recurrence cases.
