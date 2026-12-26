# How soon a factor of the binary seed must branch

Let Y(d)=2^d+1 and let r≥3 be odd. Put F=Y(dr)/Y(d).
A path of cost S has steps y ↦ 2^u y−1, u≥1, with S=∑u.
Consider a factorisation F=∏P_i into at most three endpoints.
Allow either of the following settings, separately for each path.

* The endpoint and all values after the anchor are primes.
* The values after the anchor are odd prime powers with distinct
  bases along the path and all these bases exceed 61.

The anchors are arbitrary positive odd integers. For an empty path
require the endpoint itself to qualify. Paths need not be disjoint.
Use natural logarithms except in binary powers.

**Result.** With the base-2 Artin density input and standard estimates
for primes in progressions,

    min(d, min_i S_i) ≪ (log(dr))^(1/0.558).                      (1)

The exponent is less than 1.793. There is also a finite test below
that uses no prime distribution theorem. A second result concerns
the size of the anchors. If a positive odd B divides every P_i−1,
then for d sufficiently large and r≤d^C with any fixed C,

    max_i x_i ≥ B / 2^242,                                        (2)

where x_i are the anchors. This permits r to grow. No limit is placed
on the step size or on the number of paths outside this factor.

## From three paths to a common multiple

Set N=min(d,min_i(S_i−6)). We only need N≥236. All P_i avoid
7 modulo 8 because every base divides 2^(dr)+1, and F≡1 modulo 2^d.
The [triple lemma](RawTriple.md) gives 2^(N−11) dividing each P_i−1.
Its proof also applies to the mixed case since each individual word
passes exactly the same tests. Thus all paths have N−12 consecutive
steps of size one at the top.

For X=⌊(N−12)/2⌋ let

    M(X) = lcm {q−1 : q≤X prime, ord_q(2)=q−1}.

Each endpoint is 1 modulo every such q. Otherwise the top N−11
vertices, congruent to 1+2^(−j)(P_i−1) at distances 0≤j≤N−12,
would include at least two multiples of q. Their bases are distinct,
since a prime path is strictly increasing above its anchor, and the
second setting assumes distinct bases. Therefore F≡1 modulo q.
Multiplying by 2^d+1 gives 2^d (2^(d(r−1))−1)≡0 modulo q even
when q divides 2^d+1. Consequently

    M(X) divides d(r−1).                                          (3)

For (2), suppose every anchor is smaller than B / 2^242. Since
P_i≤x_i 2^S_i and P_i>B, every S_i exceeds 242. If N=S_i−6
then P_i≥1+B 2^(S_i−17) by oddness of B, impossible. Thus N=d.
Equation (3) and the growth estimate below contradict r≤d^C for
large d. The same proof gives a finite form of (2) whenever d≥236
and M(⌊(d−12)/2⌋) fails to divide d(r−1).

## Growth of the common multiple

We show log M(X) ≫ X^0.558. This is the analytic part of the proof.
Use [the base-2 Artin density theorem](https://github.com/markprizmic1-source/artin-lean/blob/2d3fe54851211576235cba6c82e85b45a2ba8dda/Solution.lean#L34-L39)
as in [ArtinForest](ArtinForest.md#inputs-and-provenance), with
constant 𝔄. The sum of log(q−1) over the defining primes is
(𝔄+o(1))X by partial summation. Such primes are 3 or 5 modulo 8 by
the quadratic supplement. Thus factors of 2 contribute o(X).

For odd primes ℓ count the log contribution of ℓ dividing q−1 once.
All further copies together contribute o(X). Indeed for any fixed
ℓ and j≥2 the count of primes q≤X in the class 1 modulo ℓ^j is
o(X), and it is always at most X/ℓ^j. The series of log ℓ/ℓ^j
summed over these pairs converges.

Let η=0.4999 and α=0.558. For ℓ≤X^η use
[Bombieri–Vinogradov in prime-counting form](https://kskedlaya.org/18.785/bombieri.pdf)
on the two classes modulo 8ℓ obtained by requiring q≡1 modulo ℓ
and q≡3 or 5 modulo 8. This upper bounds the contribution by

    Li(X) ∑_{odd ℓ≤X^η} 2 log ℓ / φ(8ℓ) + o(X)
        = (η/2 + o(1)) X.

Indeed 8X^η is eventually below X^(1/2) divided by every fixed
power of log X. The maximum log weight costs just one log in the
summed errors. For X^η<ℓ≤X^α use [Brun–Titchmarsh](https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem)
on those same two classes. This contributes at most

    X ∑ log ℓ / ((ℓ−1) log(X/(8ℓ)))
      = X (log((1−η)/(1−α)) + o(1)).

Both prime sums follow by partial summation from the prime number
theorem. The latter integral is ∫_η^α dt/(1−t). The sum of the two
leading constants is below 0.37352, whereas 𝔄>0.37394.
Thus primes ℓ>X^α still account for ≫X in log weight, counting
each at most once per q. Each occurs in at most X^(1−α) integers
q−1. Every such ℓ divides M(X), giving the asserted growth.
Taking logs in (3) proves (1).

## Application to unitary perfect numbers with arbitrary branching

Let a=v₂(n)=bm with b a power of two and m odd. For each odd prime
p and j≥2 with p^j dividing m and p not dividing Y(b), take

    d=b p^(j−1),     r=p,     F=Y(b p^j)/Y(b p^(j−1)).

Every prime s of F has order 2bp^j for 2. Indeed the only lower
orders come from Y(d), and a common prime of Y(d) and F must be p
by the alternating sum. But Y(d)≡Y(b) modulo p. In particular
p^j divides s−1. This conclusion also holds for s^e−1.

Consider the full seed payment from 2 to each of the bases in F.
Call the group intact if each such base is supplied only by 2 and
its power in F is its entire power in n. If it is not intact,
some seed prime of size at least 2bp^j+1 either has multiple suppliers
or has more copies elsewhere in the seed. Otherwise, when there are
at most three different bases in F, follow each one downwards while
the current base exceeds 61 and X+1=2^u Y with Y one entire odd prime
power in n. Stop before taking a step out of a base at most 61.
The last value reached, possibly the root itself, is the anchor.
The values strictly decrease and bases cannot repeat. Reading upwards
gives precisely the paths of (2).

For sufficiently large d, since p≤d, **one stop has size at least
p^j / 2^242**. A stop at a small base may itself be a high power.
Otherwise it is a leaf, a branching vertex or a row making an
incomplete payment. This is a restriction on each such group in the
full problem. It leaves large stops and groups of four or more open.

## Counting paths when anchors are bounded

In the [pure prime path setting](RawTriple.md), suppose

    Y(bm)=D ∏_{i=1}^k P_i

with b fixed, D and every anchor at most a fixed T, and endpoints
pairwise distinct. Here k can grow. With Ω counting multiplicity
and τ counting divisors, the bound is

    k ≥ τ(m)−1 + 3 Ω(m) − O_{b,T}(1).                            (4)

For each divisor f>1 of m the factor Φ_(2bf)(2) contains a prime
of exact order 2bf by [Zsigmondy’s theorem](https://mathworld.wolfram.com/ZsigmondyTheorem.html), with only 2bf=6 exceptional.
Distinct orders require distinct primes. Only boundedly many
can be absorbed by D. This gives the first term.

For every p^j dividing m with j≥2 and p not dividing Y(b), the
group above is exactly the factor Φ_(2bp^j)(2). For p^j sufficiently
large none of it divides D nontrivially. If it uses at most three
endpoints, (2) gives an anchor larger than T. Thus it requires at
least four endpoints of its own order. The orders p^j with p dividing
Y(b) cost only O_{b,T}(1) exceptions since v_p(Y(bm))=v_p(Y(b))+v_p(m)
by lifting, and distinct endpoints give v_p(Y(bm))≤v_p(D)+1.

For j=1 and p sufficiently large the same four-copy conclusion is
the [earlier fixed Fermat multiplier result](../erdos1052-research/research/erdos1052/erdos1052-three-root-uniform.md#four-roots-are-necessary-for-each-first-growing-prime-layer).
Indeed all primes in Y(bp)/Y(b) have order 2bp and exceed T.
An infinite sequence using at most three endpoints would give,
on a subsequence, a fixed list of at most three anchors and fixed
multiplier Y(b), contradicting the earlier one-, two- and three-path
finiteness results. These arguments use only the selected endpoints,
so they are uniform in k. Each prime power index adds three to the
baseline apart from boundedly many exceptions, proving (4).
The earlier higher-layer bound counted two per growing higher power.

[Exact controls](check_quotient_paths.py) check the numerical margin,
the signed factors used in RawTriple, both enumeration counts and
finite order implications. [Results](quotient_paths.log). The
distributional inputs are external and the deductions are written.
