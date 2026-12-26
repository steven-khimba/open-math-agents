# Six paths force the binary exponent to be a power of two

For each unitary perfect n let a=ν₂(n). **Only finitely many**
unitary perfect numbers covered by at most six canonical pure paths
have a other than a power of two.

The reduction uses the computer-assisted arguments in
[MovingIndex](MovingIndex.md) and [SixShared](SixShared.md).
The final step below uses two classical theorems, with no abc or
Vojta hypothesis. The conclusion is ineffective and the remaining
power-of-two case is open.

## A signed power equation

For either sign and positive integers k, there are only finitely
many solutions with integers r>1 and u≥3 to

    5 r^u = 2^(2k+1) ± 2^(k+1) + 1.

Suppose k grows. Put ℓ=2k+1. Then u log r=ℓ log 2+O(1) with
natural logs, and

    0 < |5 r^u 2^(−ℓ) − 1| ≪ 2^(−ℓ/2).

Use the weighted version of Matveev's estimate in
[Bugeaud, Theorem 2.2, p. 318](https://ocu-omu.repo.nii.ac.jp/record/2010686/files/00306126-55-2-315.pdf#page=6).
Take the rational inputs 2,5,r **in that order**, with exponents
−ℓ,1,u and log height parameters 1,log 5,max(1,log r).
The coefficient parameter is at most

    max(1, ℓ/max(1,log r), log 5/max(1,log r), u) ≪ u.

The theorem therefore gives ℓ ≪ (log r) log(2u), so u ≪ log(2u).
This bounds u absolutely. Using an unweighted maximum of the
exponents would lose the uniform bound here.

Fix u on a subsequence and write ℓ=uj+d with 0≤d<u fixed.
Put M=2^j and α=(2^d/5)^(1/u). This positive algebraic number
is irrational by its valuation at 5. Dividing by 5·2^ℓ and
rescaling by 2^d gives

    0 < |(r/M)^u − α^u| ≪_u M^(−u/2).

Since α>0, the same bound holds for |r/M−α| by factoring the
difference. The rational r/M is reduced because r is odd.
[Ridout's theorem](https://mathworld.wolfram.com/RidoutsTheorem.html)
with denominator primes {2} and error exponent 1+1/4 forbids
infinitely many such approximations, as u/2≥3/2. This proves
the signed equation assertion.

## Application

If infinitely many exceptions to the title existed,
MovingIndex would give a subsequence with a twice an odd integer.
SixShared then gives a=2ℓ with ℓ=2k+1 a growing odd prime. Of
the coprime factors 2^ℓ±2^(k+1)+1 of 4^ℓ+1, the one divisible
by 5 must equal 5r^u with u odd and at least three. This is
precisely the excluded equation.

Consequently any infinite six-path sequence eventually has a=2^j
and the Fermat number 2^a+1 has two or three distinct prime bases
by MovingIndex. This concerns the exponent a, not the number n.

