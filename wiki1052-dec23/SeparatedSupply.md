# The same paths must pay two different groups of odd primes

Let n be unitary perfect, a=ν₂(n), t=log₂ log₂ a, and v the odd
part of a. Use binary logs. Take any paths from 2 back to 2 with
nonempty disjoint odd interiors, no repeated vertices within the
interiors and full payments along each edge. At an odd prime q
write Q=q^ν_q(n). The payment to r is the entire r-part of Q+1.
Write h for the final binary payment in bits, J for the sum of
logs of full interior powers divided by their incoming payments,
and put

    B=a+1−Σh+2J,     G=Σ_{d|v} (φ(d)/d)√(d/v).

**Result.** Fix 0<ε<3/√5 and assume

    B ≤ (3/√5−ε) G √(a t).                                      (1)

For all sufficiently large a there is a family of ≫_ε G√(a/t)
paths consisting of primes occurring once in n, each with

* at least c t bits paid by internal rows to odd primes ≤t²,
  excluding the links along the path, for some c=c(ε)>0,
* at least 0.4 t bits paid by its last row to primes >t².

All these odd payments go to primes ≤(log a)^10. Moreover, for
**any** list of at most t^(11/4) primes we can require every
one of the same paths to pay at least 0.01 t bits at its end
outside the list. The family may depend on the list.

Consequently one prime ≤t² receives ≫_ε G√(a/t)/t² distinct
simple internal suppliers. More than floor(t^(11/4)) primes
above t² each receive ≥√a/(log a)^12 distinct simple terminal
suppliers. To see the second claim, list the primes above t²
with that many terminal suppliers if there are at most t^(11/4)
of them. The others up to (log a)^10 together cannot account
for the family, once all primes ≤t² are also excluded. For
this last inference we use the proof below with the list enlarged
by all primes ≤t², which does not affect its estimates.

This forces internal payments under (1), sharpening the alternative
in [InternalPairs](InternalPairs.md). The threshold 3/√5 is larger than 2/√3 in
[DoubleLabels](DoubleLabels.md). Condition (1) is a hypothesis.
In particular there is no upper bound of that strength here.

In fact the two disjoint ranges each force ≫_ε G√(at) bits of
**repeated prime powers** in n. For the upper range we can restrict
to primes having ≥√a/(log a)^12 terminal suppliers. Removing every
other such prime touches at most √a/(log a)^2 paths, negligible
even if we drop those paths entirely. In the lower range remove
primes paid by only one internal row in the family, touching at
most t² paths. In both ranges the valuation identity bounds the
product of the remaining payments by the product of the corresponding
full prime powers of n. Moreover some odd r≤t² has

    ν_r(n) ≫_ε G√a / t^(3/2).

Indeed Σ_{r≤t² prime} log r = O(t²), by bounding the product in
each dyadic interval (m,2m] by the central binomial coefficient.
The exponent estimate allows multiple copies from one supplier.

## Limit the words in a single class

For a path of simple odd primes write Q_i+1=o_i Q_(i+1) up to
its final row Q_s+1=u 2^h. Put P=∏o_i, A=P u, and start with
P₀=1, R₀=2. Update P_i=P_(i−1)o_i and R_i=R_(i−1)+P_i.
Thus Q₁−1=A 2^h−R with P<R≤2P, where R is the last R_i.
Fix z=A 2^h/R and h. Suppose A≤2^(10t) and every Q_i>5.

Let I be the log of the part of P on odd primes ≤t².
There is an absolute λ>0 such that uniformly in the class

    Σ_words P^(−1/2) 2^(−λ I) = O(1).                            (2)

The sum counts each possible word once. It includes the empty
word. To prove this, reduce R/A=f/g. By [PathDivisors](PathDivisors.md)
the successive o must divide the current integer M, starting
at 2g and updating to g+M/o. In particular M≤2g≤2^(10t+1).
This direction reads from the first prime towards the terminal.

Break the word at every letter with nontrivial odd part. A block
of powers of two has bounded total weight, summing over **all**
lengths and ignoring M. Indeed, read the block backwards as
x ↦ 2^i x−1. By the [modulo 15 table](InternalPairs.md), after
an arbitrary first letter, all exponents are odd and the states
modulo 5 follow 1 → 2 → 3 with loops only at 1 and 3. Each loop
allows just one exponent class modulo 4. The sum of 2^(−i/2)
on either class is at most 2^(−1/2)/(1−1/4)<1. Sum the geometric
series on each loop, allowing a first step and up to two transition
steps of unrestricted positive exponent. Denote the bound by K≥1.
Reversal preserves weight and requires no knowledge of the start
residue at the time the block is counted.

At each break the sum of available letter weights is at most

    (Σ_{i≥1} 2^(−i/2)) [
      ∏_{3≤r≤t² prime}(1−r^(−1/2−λ))^(−1)
      ∏_{r|M prime, r>t²}(1−r^(−1/2))^(−1) − 1 ].

The second product is 1+O(1/log t) uniformly, since at most
(10t+1)/(2 log t) such primes divide M. The first is uniformly
as close to one as desired for λ large by comparison with the
sum over all integers ≥3. Choose λ and then t so the whole
display is ≤1/(2K). Summing over j breaks gives at most
Σ K·2^(−j), by conditioning on each preceding block. This proves
(2). The bound on large primes uses the changing integer M.
Allowing all large primes at each step would give a divergent sum.

## Cheap paths

Apply [DoubleLabels](DoubleLabels.md) with p=2, N=a, and
γ=1/20. In a retained divisor group use Z=a d/v, η=φ(d)/d,
X the shortened first payment, D the log cost after shortening,
and H=h. Put β=3/√5−ε/2. Call a path cheap if D<βH√(t/Z).
Exactly as in the two-rounding argument there,

    H ≫ √(Z/t),    H ≪ √(Zt),    D≤10t.

Indeed H²≤14Z(D+2) first gives D=O(t), then (3) there gives
D²≤β² t(2D+1+o(1)), enough for the asserted cutoff.
Deleting paths with a base ≤8·2^(10t) or a repeated power loses
o(ηZ) in log X per group, using the same square spacing. The
remaining paths have X=Q₁, D=log A. Put x=(log P)/t and y=(log u)/t.
The sharper first inequality of (3) there, using E=R−1≤2P, gives

    (x+y)² ≤ β²(2x+y+o(1)).                                     (3)

There are O(√(Zt)/log a) classes z per group, as proved there.
Within each class h has O(t) options because 1<R/P≤2 and
u≤2^(10t). At fixed z,h each word determines u and hence X.
Any collection of at most 2^((1−ξ)t) paths per class for fixed
ξ>0 therefore costs o(ηZ) in log X, since η≫(1+t)^(-4).
Such collections can be discarded a bounded number of times.

For sufficiently small fixed δ>0, discard x<1−δ or y<1−δ
by the two labels w≤2P and u of DoubleLabels, respectively.
Now (3) forces x≤2−δ' for some δ'>0 depending on ε and
y≤31/20. Indeed (x+y)²/(2x+y) increases in both positive
variables, has value 9/5 at (2,1) and exceeds 9/5 at (1,31/20).
We may take δ' depending on ε. By (2) the words with I<c t
are O(2^((1−δ'/2+λc)t)) per fixed z,h. Take c=δ'/(4λ).
The polynomial factor O(t) from varying h is harmless. This
proves the internal claim after a further negligible discard.

## Terminal factors outside a list

If a set S contains O(t^b) primes for fixed b>1, then uniformly
for 0≤L≤2t the number of integers ≤2^L supported on S is

    ≤ 2^((1−1/b+ζ)L+o(t))

for fixed small ζ>0. Sum inverse powers of exponent 1−1/b+ζ,
bounding the Euler product using the i-th prime ≥i+1, as in
DoubleLabels. If the part of u off S has log ≤r t, split by
the integer floor of its log and allow arbitrary integers for
this part. Since y≤31/20, the number of possible u is at most

    2^(((1−1/b)31/20 + r/b + 2ζ)t + o(t)).

For b=2, r=0.4 this first pair of terms sums to 0.975.
For b=11/4, r=0.01 it sums to 0.99. Take ζ=0.001. Apply the
first estimate to primes ≤t² and the second to their union
with the prescribed list. Since u identifies a path within z,
both exceptional sets can be discarded. All counted primes
are ≤2^(10t) by the cutoff.

## How many paths survive

Write W_d for the sum of log X on surviving cheap paths.
The unused bits pay full cost. On noncheap paths log X≤H+D
gives cost per bit at least (β−o(1))√(t/Z). The two group
inequalities of DoubleLabels therefore give

    B+O(log a) ≥ (β−o(1)) [G√(at)−Σ_d W_d√(t/Z)],

using the negligible omitted groups and errors. By (1) the sum
on the right inside the brackets being subtracted is ≫_ε G√(at).
Each survivor contributes O(t) to that sum. This proves the
claimed family size and completes the written argument.

[Lean](SeparatedSupply.lean) checks four numerical inequalities
([axioms](SeparatedSupply.log)). The counting and asymptotic
arguments are written proofs. [Finite checks](check_separated_supply.py)
test the block description and the divisibility recurrence together
([results](separated_supply.log)).
