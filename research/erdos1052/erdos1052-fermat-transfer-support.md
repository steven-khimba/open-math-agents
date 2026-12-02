# Fermat-stage constraints on binary transfer primes

Let \(a=v_2(n)=2^s m\), with \(m\) odd, and let \(D\) be the odd transfer from the binary group to the repeated odd primes. The [exact replay](erdos1052-fermat-transfer-support.gp) gives 198 successor collisions at 126 values of \(s\). The results hold for every odd \(m\) and place no bound on the number, exponent or branching of the odd components.

| Prime support of \(D\) is contained in | Excluded stages |
| --- | ---: |
| \(\{5\}\) | 116 |
| \(\{3,5\}\) | 53 |
| \(\{3,5,7\}\) | 32 |

The certified values reach \(s=2587\). At \(s=5,6,10,11,12,13,15,17,18,19,25,30,36,39,52,284,287\), every binary transfer needs at least two distinct prime divisors, even without restricting the support. At \(s=11\), the smallest integer satisfying all the certified support constraints is \(1785\), giving the necessary condition \(D\ge1785\).

## The collision rule

All prime divisors of \(F_s=2^{2^s}+1\) divide \(2^a+1\). Consider two verified successor paths from those prime divisors to one common prime. At each step \(x\to y\), \(y\) divides \(x+1\). Distinct paths give two occurrences in the prime successor expansion. If the paths have identical labels, some edge must have \(y^2\mid x+1\), which gives the same multiplicity. Common prefixes represent one occurrence until the paths diverge or traverse an edge with multiplicity two.

Let \(P\) be the set of all primes on the two paths. If no prime of \(P\) divides \(D\), every occurrence must be simple, since any repeated prime that receives from the binary group divides \(D\). The paths then force two supplies to a simple prime, contradicting its capacity of one. Therefore the prime support of \(D\) intersects \(P\). Disjoint sets \(P\) require distinct transfer primes. The smallest product of distinct primes meeting every certified set at one stage is a lower bound for \(D\). To compute it, choose one prime from the first set, remove the sets it meets, and minimize recursively over the resulting products.

For instance, \(s=10\) has an occurrence of \(3^2\) in the successor of \(45592577\). Separately, \(6487031809\) supplies 7 directly and along the path through \(92671883\) and \(858073\). The two sets are disjoint, so a transfer supported on a single prime is impossible for every exponent with \(v_2(a)=10\). At \(s=11\), the four verified sets require a transfer divisible by at least one member of each of
\[
\{974849,67,17,167988556341760475137\},\quad
\{974849,97,7\},\quad
\{3560841906445833920513,3\},\quad
\{974849,5\}.
\]
Taking \(974849\) is more expensive than meeting the first, second and fourth sets separately with \(17,7,5\). In either case the third set costs at least a factor of three. This gives \(D\ge3\cdot5\cdot7\cdot17=1785\).

## Replay

The search used candidate seed factors from the [Fermat Search factor catalogue](https://www.fermatsearch.org/factors/faclist.php) and partial factorisation of successors. The checked paths are embedded in the replay. It verifies all seed congruences, proves primality along every path, and checks divisibility and repeated-edge multiplicities. Proth's criterion handles large primes in the appropriate form, and PARI/GP's `isprime` covers the others. The verification is offline and does not require full successor factorizations. Stages without a certified path pair are outside the result.

```sh
gp -fq research/erdos1052/erdos1052-fermat-transfer-support.gp
```
