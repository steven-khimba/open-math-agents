# A size consequence at unrestricted support

Assume constant-form abc with exponent 101/100. Then the sharpened [two-radical argument](two-radicals.md) also gives, for every unitary perfect n with k distinct prime factors,

    log₂ n ≪ 2^((1−2^(−15))k).

For comparison the [published upper bound](https://portal.mardi4nfdi.de/wiki/Publication%3A2478044) is n<2^(2^k). The new estimate here is a paper consequence with an additional input. No claim of priority or of an effective crossover is made.

Sort all k full prime powers, including the binary power if present, in increasing order. Define U,V,E,δ and H exactly as for the predecessor in the growth note. Now δ_k=0, and all proper prefixes have positive shortfall. Consequently the grouping procedure continues all the way to k. The group-existence inequality remains strict since δ_j>0 before the end. Classify singleton groups at the first two positions, at the binary power, and at the final position as exceptional bad rows. There are at most four such exceptions. The identity using V requires coprimality of x with V at the previous cut only for the remaining good odd additions. The first two positions contain an odd row if k≥2, so 2 is never a new prime at a productive position in the remaining runs. No bound on E_k is needed.

An odd prime dividing any successor belongs to the support of n, with the sum of all successor valuations equal to its exponent in n. Thus the joint capacity argument is unchanged, with no outside recipient. The prime 2 causes no difficulty because the productive step uses an odd prime. Both positive-density estimates and the resulting loss apply unchanged, including if the last group has length greater than one. Since H_k=1+log₂ n, the bound follows.

This does not bound k or a uniformly. It rules out saturation of the full size estimate as k grows.
