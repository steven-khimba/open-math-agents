# The repeated part 3¹⁹ and seed collisions

For a unitary perfect number with unique repeated odd prime power 3¹⁹, put
`a = v₂(n)`. The fixed cascade alone passes. Adding selected factors of the
binary seed `2^a+1` excludes entire classes of `a`.

If `t = v₂(a)` and `r` is a prime factor of `2^(2^t)+1`, then `r` divides
`2^a+1` because `a/2^t` is odd. Start a forced cascade from the 3¹⁹
component and the seed prime `r`. Every simple row reached must appear. Two
copies of the same receiving prime other than 3 exceed its capacity and
exclude the exponent class. This reasoning only needs the selected seed
divisor and the successor factors used in the witness.

The [replay](../../experiments/h2_3e19_fermat_replay.py) checks primality,
seed divisibility by modular exponentiation, and the receiving collision
for **42 classes of v₂(a)**. For example, when `v₂(a)=3`, the seed supplies
257, whose closure forces 11 through 43. The fixed cascade already forces
and supplies 11. The Fermat divisor inputs are adapted from the
[earlier transfer sieve](erdos1052-transfer243-pratt-sieve.gp), with demand
computed for the new repeated component.

The five additional seed-prime witnesses for `a = 227, 233, 239, 241, 244`
also exclude all odd multiples of those exponents. The same seed prime
divides `2^a+1` throughout its progression, and the receiving collision
uses only odd valuations.

The same replay with `--finite` verifies every `1 ≤ a ≤ 256`, using
the phase certificates, individual seed-prime witnesses and a complete
seed chase for the remaining exponents. The chase passes positive controls
for 90 and Wall's number. It splits the binary seed into cyclotomic
factors. Given full factorisations, no support can be missing: any simple
odd prime must be supplied by a seed, the repeated row or a strictly
larger simple prime. Following suppliers upwards must reach the seed or
the repeated row in finite support.

Hargrave's archive reports a finite check through 90 for this repeated
part. The exclusions here still leave other phases and large exponents.
In particular, no uniform bound on `a` or exclusion of the whole 3¹⁹
case follows. [Hargrave v6](https://zenodo.org/records/24734755)
