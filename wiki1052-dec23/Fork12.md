# A large prime of small exponent 2-part or radical outside every fixed list

Use the conditional field and height inputs of [Tower12](Tower12.md).
There is an absolute integer H (not effectively evaluated here).
Fix positive odd M and nonnegative k. Let a=ν₂(n)→∞ in unitary
perfect numbers, M|a, and let the least odd prime divisor of a/M
tend to infinity, taking the empty minimum as infinity. Write
e_q=ν_q(n) and h_q=2^ν₂(e_q). Then for every fixed ε>0, eventually
at least one of the following holds:

* some odd prime q dividing n has log₂ q ≥ (1/(2M)−ε)a
  and h_q≤H;
* after deleting the k largest prime bases of n the sum of
  log₂ p over the remaining bases is at least (1/M−ε)a.

If ν₂(a)≠1 the first threshold improves to (1/M−ε)a.
No bound on n, on the number of split primes or on the total
radical is assumed. The first prime can be taken from a path
from 2 of at most k+2 edges. In particular with M=1 and a odd
prime or power of two tending to infinity the two thresholds
can both be taken as (1−ε)a.

## Proof

Use H at least two and at least every exceptional h in the
finite abc list of Tower12. Suppose both conclusions fail,
passing to a witnessing ultrafilter. By the global tail estimate
of [Escape8](Escape8.md#a-local-cut-and-a-global-tail), failure
of the second conclusion implies that the largest full log
power is O_k(a). Hence the total radical rate is bounded.
Write Δ for its diffuse part in [Mixed9](Mixed9.md). It is
at most 1/M−ε because removing k individual primes cannot
remove any diffuse rate.

Use the initial factors of 2^(a/M)+1 in the last section of
Tower12. Their combined rate is 1/M, and each separately has
rate at least 1/(2M). If none has a positive-rate factor in
the initial field K=k₀(U), with k₀ the small field, the
simultaneous charge of [Diffuse10](Diffuse10.md#paying-once-for-all-shifts)
forces Δ≥1/M. Indeed the shift has full radical rate by the
marked binary line, belongs to K, and all its positive-rate
prime divisors are detected at the first new level. This is
impossible. Thus at least one starting factor has a prime
divisor q₀ in K taking its full rate by the persistent
irreducibility there. This uses the same factorisation as
Tower12 and does not need both halves in the split case.

Continue the chain of Tower12. At any reached prime with
b_i=lim log₂ q_i/a≥1/(2M), failure of the first conclusion
gives h_i>H. Thus neither stopping test holds. The shift
q_i^h_i+1 belongs to K, divides q_i^e_i+1, and its distinct
radical rate is h_i b_i≥2/M by the moving marks in Tower12.
If it has no positive-rate prime divisor in K, the same
simultaneous charge applied just to this shift gives
Δ≥h_i b_i, impossible. Otherwise irreducibility on every
subdivision gives a prime q_{i+1} in K of the full rate h_i b_i.
This proves continuation **without tightness**.

The first k+2 prime bases q₀,…,q_{k+1} are distinct since
their rates increase at least fourfold. Deleting any k leaves
at least the combined rate of the two smallest, at least
5/(2M), contradicting the tail assumption. To see the asserted
path bound one need only require failure of the small-2-part
test at q₀,…,q_k. Each step is an actual payment, beginning
with 2→q₀. When the initial factor is linear the entire path
has rate at least 1/M, giving the improved threshold.

The proof can also retain the more precise stopping tests.
For instance if no starting factor in the chain can have bounded
cofactor along any subsequence, then B₀ tends to infinity,
B_i≥B₀ and the finite exceptional list is avoided. In that case
one may take H=2. This does not exclude an initial simple prime
or a large diffuse radical, and does not establish finiteness.
