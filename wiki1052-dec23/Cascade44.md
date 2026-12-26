# Iterated forced factors and disjoint destinations

Use [Progressions43](Progressions43.md) with its hypotheses and
V=log L=log log T. Take any integer h≥1 with

    h ≤ 0.001 √(V/log V),   w=V/(4h),   H=o(w).

Put K equal to the largest power of two ≤w/(100(1+H)), b=⌊w/100⌋
and N=b^h. With this choice of K the same groups exist, with the
following alternative at each middle prime q, k=2^v₂(e_q).

* If k≥K then all odd divisors of q^e_q+1 are 1 mod 2K.
* If k<K then e_q has N distinct odd prime factors s<T, each
  with s² dividing q^e_q+1. For **each nonempty subset** of
  these N primes with product d there is a further destination
  z>q^(1−1/√Z), Z the lower endpoint of the final layer, dividing q^e_q+1 with ord_z(q)=2kd. All these selected
  destinations are distinct across the entire collection and
  avoid its other vertices and the prescribed exceptions.

At the growing quantile of SplitQuantile, H is bounded. Taking
maximum h gives K of order √(V log V) and
N=exp(Ω(√(V log V))). Alternatively any fixed depth h gives
K of order V and N of order V^h. Lowering K makes the first
alternative easier. We cannot exclude that alternative or force
this quantile to grow.

## Constructing the available progressions

In layer i=1,...,h take primes r congruent to 1 mod 2k with

    (2i−1)w ≤ log log r < 2iw.

Only use k<K. Write μ(r)=k/(r−1). Each layer has mass w+o(1).
Work backwards. In the last layer keep all primes outside R.
In every earlier layer keep those outside R with

    (r−1) Σ_{s kept in next layer, s=1 mod r} μ(s) ≥ w/2.

Each kept layer has mass at least 0.9w. For the set D failing
the test (before removing R) put β=Σ_D 1/(r−1) and
J(s)=Σ_{r in D} 1_{r|s−1}. Over the full next layer,

    Σ μ(s)(J(s)−β)² ≤ wβ+o(1).

The first and cross moments use moduli 2kr and 2krr' for r≠r',
giving main terms w/(r−1) and w/((r−1)(r'−1)). The diagonal
contributes wβ. Apply [Bombieri–Vinogradov](https://kskedlaya.org/18.785/bombieri.pdf)
in prime-counting form on dyadic blocks [x,2x], with partial
summation. Moduli are ≤x^0.1 by the gaps between layers, with
multiplicity at most two per moment. Summed errors are
O(k Σ_{j≥exp(w)/2} j^(−6)) even before multiplying by
O((1+β)²)=O(V²). The integral with weight 1/(s−1) differs
from that with 1/s by negligible relative error. The same
calculation for 2k alone gives the mass assertion.

On the kept part the sum of μ(s)J(s) is ≤wβ/2 by definition.
Cauchy gives (0.4wβ)² ≤ (w+o(1))(wβ+o(1)), so β≤7 eventually.
The discarded mass is at most 7k+2kH≤0.07w, proving induction.

## Forcing a tree in the exponent

Take primes q in [B,2B) in the middle interval of WideGroups,
where log B ≫ exp(t)L/t^(1+ε) and t≥L^(1−o(1)).
Measure exceptional proportions relative to B/log B. Start
at a formal root r=1. From each visited r ask for kept primes
s in the next layer with ord_s(q)=2kr. For r=1 use the first
layer. There are kφ(r) possible residue classes modulo each
eligible s (s=1 mod 2kr), with φ(1)=1. Their total weight
Σ kφ(r)/(s−1) is at least w/2. Restrict to a deterministic
sublist of weight between w/3 and w/2, possible as the largest
summand is o(1). Use just these sublists throughout.

Outside a proportion o(1), every reached node before depth h
has at least b children, simultaneously for all k<K. Fix a
path with successive primes r_1,...,r_j, r_0=1. Its residue
fraction is P = ∏_{i=1}^j kφ(r_{i−1})/(r_i−1).

Condition on each allowed reduced class modulo m=∏ r_i.
Writing q=mu+c, sieve u for primality of q and avoidance of
an independently half-retained sublist of children. The
[upper sieve calculation](Routing.md#why-most-receiving-bases-require-a-large-power-of-two-in-their-exponent)
gives after summing classes and averaging a bound

    ≪ (B/log B) P exp(−w/6).

Indeed m≤T^h=B^o(1). Omit primes dividing m in the primality
sieve, giving factor m/φ(m). At each retained s exclude
kφ(r) extra classes besides zero. The mean log modulus is
at most (0.01+o(1))log(B/m)+O(w log T) using primality
cutoff (B/m)^0.01. The square-root error per class is absorbed.
Each q with fewer than b hits survives with probability at
least 2^(−b). Summing P over paths of length j costs at
most (w/2)^j. Thus total exceptional proportion is

    ≪ K h (1+w)^h exp(−0.15w) = o(1)

by the bound on h. We condition only on the path.

Remove the at most T odd suppliers making a unit payment to
any prime below T outside R. Remove also q with any tested
order 2kr at s and s² | q^(kr)+1. For each k,r,s the roots
lift uniquely. By Brun–Titchmarsh the relative cost per k
and pair of layers is O(kA²/C), summing O(kr/s²) over
r≤A, s≥C, where A is the parent layer upper endpoint
(or 1 at the root), C the next lower endpoint. This is
negligible even summed over k and layers since C=A^exp(w)
after the root.

For present q with the specified k, induction now gives r|e_q
at every node. In fact e_q/(kr) is odd, so each child s divides
q^e_q+1 and must divide it twice or more. Lifting the exponent
forces s|e_q. Different parents have disjoint children by exact
order. Retaining b children each gives N leaves.
The exceptional proportions cost o(log t) reciprocal weight
throughout the middle interval, as in Progressions43.
Reapply the exclusion q≡1 mod 2K with this new K by Brun–Titchmarsh,
at relative cost O(1/K). See [Destinations44](Destinations44.md) for the remaining proof.
