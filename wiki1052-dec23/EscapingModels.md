# Balanced local equations with all abundance escaping

Complementing [LocalModels](LocalModels.md), for every sufficiently
large integer T and every finite cutoff J≥T there exist an integer n
and a prime P>J with

* all odd full powers exceeding T, and all primes through T present,
* every prime of 2^a+1 present, where a=v₂(n) can be arbitrarily large,
* exact valuations in σ*(n)=2n at every prime through J and every
  prime of n except P,
* σ*(n)/(2n)=A/P in lowest terms, with 1−1/T < A/P < 1,
* simple primes in (T,T^32] alone supplying log abundance
  greater than log 2−1/T.

Every odd exponent other than one can be the same power of two.
These integers are deficient. The proof leaves the prime P without
a supplier and all factors of A outside the support.

## Three intervals suffice

In succession take intervals (X,X²] for X=T,T⁴,T¹⁶. Write S for
the primes selected from earlier intervals and s for their sum
of log(1+1/q). Stop once the gap to log 2 is below 1/T.

Remove all primes p of the current interval with q|p+1 for some
q in S. The remaining log abundance is at least

    (1−s) log 2 − o(1).                                           (1)

Indeed q≤√X. To apply [Bombieri–Vinogradov](https://personal.science.psu.edu/rcv4/Bombieri.pdf)
discard the bottom segment through X(log X)^C for a sufficiently
large fixed C. Its reciprocal cost is o(1) by Mertens. For t above
this segment up to X² the moduli are ≤√t/(log t)^B, where B
corresponds to error t/(log t)^3 in the prime-counting version.
Partial summation of the summed absolute errors costs o(1).
The union bound on the main terms costs at most
(log 2)Σ_{q in S}1/(q−1)=(log 2)s+o(1), uniformly since q>T.
The total before deletion is log 2+o(1).

Join p to each smaller remaining q with q|p+1. There is at most
one such q since two would give p+1≥2q₁q₂>2X². This graph is a
forest, since a cycle's largest vertex would have two smaller
neighbours. Its heavier colour class retains at least half of (1).
Add primes from this class until the stopping condition holds or
the class is exhausted. Each increment is strictly below 1/T,
so no overshoot is needed. There are no payments in the reverse
direction since odd prime divisors of p+1 are smaller than p.

Without stopping, after three intervals we would have

    s ≥ 1−(1−(log 2)/2)³−o(1) > log 2,

a contradiction. This proves the claimed finite range.

## Completing the valuation equations

Write H for the abundance of the selected primes. Take a sufficiently
large power of two a, so H(1+2^(−a))<2. The primes dividing 2^a+1
have order 2a for 2, so they exceed J and T^32 for large a and
number O(a/log a). List them together with every odd prime through
max(J,T^32) outside S. Pad with fresh odd primes to exactly

    a − Σ_{p in S} v₂(p+1)

entries. This is possible for arbitrarily large a. Assign each
listed prime the same exponent E, a power of two exceeding all
bases, J, T^32 and all valuations in the fixed and binary outputs.
Their odd successor primes have order 2E for the corresponding
base and therefore exceed all tested primes. Increase E until
the abundance of this partial integer N, which includes 2^a and S,
is strictly below two.

All odd primes r of N have nonnegative deficits
d_r=v_r(2N)−v_r(σ*(N)). In particular d_r=1 on S. The binary
deficit is one. By CRT and Dirichlet choose an arbitrarily large
prime P≡1 mod 4 with P≡1 mod r for zero deficits and
P≡r^d_r−1 mod r^(d_r+1) for positive deficits. Require
P>max(J,σ*(N)) and abundance of n=NP strictly below two.
Then P+1 fills every prescribed deficit exactly, P is unpaid,
and H/2>exp(−1/T)>1−1/T proves the estimate.

The freedom to let the unpaid prime exceed the whole preceding
output is essential here. Any proof via local valuation equations
needs a global constraint excluding this freedom.

[Finite check](check_escaping_models.py) and [output](escaping_models.log)
use T=3, J=100 and a=16. The construction checks the valuations
directly for E=16, with smaller parameters than the general proof.
The unpaid prime has a Proth certificate. This tests the completion
step only.
