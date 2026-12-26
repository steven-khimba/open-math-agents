# The largest chain ends cannot exhaust the radical

Use the notation of [Matching35](Matching35.md). Write b_j for the
jth largest log₂ p among the bases of maximal odd chain ends (zero
if absent), R=Σ b_j and T_j=Σ_{i>j} b_i. Put c=1+1/0.53949.

**Claim under only [rational abc and base-two Artin density](ArtinForest.md#inputs-and-provenance).**
Uniformly as a unitary perfect n tends to infinity,

    T_j ≥ b_j/c − o(R)                  for every j≥1.
    T₁ ≥ b₁/2 − o(R)                   using abc alone,
    T_m ≥ (1+c)^(1−m) R/3 − o_m(R)     for fixed m≥1.

No tightness or geometric field argument is needed. In particular
the largest base contributes at most (2/3+o(1))R.
The last inequality follows by iterating T_{j−1}=b_j+T_j
from the improved first step.
Only bounded j need checking for the first since j b_j≤R.

## A cut by both head and end

Suppose along a subsequence b_j/R tends to β>0 and T_j/R to
θ<β/c. Put Q=2^b_j. Omit the j chains whose ends have base ≥Q.
Also omit any remaining chain with x+1≥Q and the even singleton
if 2^a+1≥Q. All omitted heads have log at least b_j/c−O(1)
by the [chain length bound](Defect30.md). Here the singleton's
head is 2^a. Every individual chain end and 2^a have log O(R)
by [Dispersion34](Dispersion34.md#scale-and-a-cut).

Only boundedly many chains are omitted. If this fails, discard
those whose x+1 contains a base ≥Q. There are boundedly many of
these because the j exponents are bounded and the total payments
are exact. From the remaining omitted chains select one with
smallest base p. Then log p=o(R) since their number tends to
infinity and their base logs sum to at most R. The end y=p^e
has log ≥ b_j−O(1), so e≥2 eventually and h=o(R) by lifting.
Apply abc to

    y+(2^(h+1)−1)=2^h(x+1).

The gcd has log o(R), and all odd primes of x+1 are among the
bases below Q. Hence log y ≤ T_j + o(R) by taking the fixed abc
error down to zero. This contradicts θ<β. This argument also
covers arbitrary concentrations of multiplicities at small primes.

## Deficiency of the retained product

Let N/D in lowest terms be the product of the remaining abundance
ratios. The omitted product lies strictly between 1 and
1+O(2^(−b_j/c)), by the telescoping ratios and their bounded count.
Consequently 0<2D−N≪D·2^(−b_j/c), and log D=O(R) since N/D
is 2 divided by the omitted product. Every odd prime of ND is
below Q and is an end base by the telescoped identity. In particular
log rad(ND)≤T_j+1, counting each prime once.

Apply abc to N+(2D−N)=2D after cancelling a possible 2. Thus

    log D ≤ log rad(ND) + log(2D−N) + o(R)
          ≤ T_j + log D − b_j/c + o(R),

a contradiction. The o(R) statements here use bounded heights
relative to R and arbitrary fixed positive abc errors. This is
an asymptotic restriction and supplies no explicit search cutoff.

## The largest prime needs no density assumption

For fixed j the cut actually proves

    T_j ≥ min(b_j, min_{i≤j} log x_i) − o(R),

where x_i heads the chain ending at the ith largest base.
Indeed if this fails by a positive fraction of R then θ<β, which
suffices for the bounded omission argument, and the displayed
minimum replaces b_j/c in the deficiency estimate. This uses
only abc. For repeated ends log x_i≥b_i−O(log(e_i+1)) by
lifting. The exponents of these top j bases are bounded when
b_j/R has positive limit.

Suppose T₁<b₁/2 by a positive fraction of R along a subsequence.
The refined estimate forces the largest end to be a simple prime
p, with log x≤T₁+o(R). Thus h≥b₁−T₁−o(R) exceeds T₁ by a
positive fraction of R. The binary identity a+1=Σ(h+ν₂(x+1))
gives a≥h. Apply abc to Y=2^a+1, obtaining a≤log rad Y+o(R).
If p does not divide Y this is at most T₁+o(R), impossible.
Otherwise D=Y/p satisfies

    D ≡ 1 mod 2^h,            log D ≤ R−b₁+o(R) < h,

since p and Y are both 1 modulo 2^h. Thus D=1. Then x−1
is a power of two. Four consecutive terms 1+2^k contain two
multiples of three, impossible for exact blocks with distinct
bases. Hence h≤2, a contradiction. This proves the claimed
two-thirds bound using rational abc alone.

[Finite controls](check35.py) verify the retained prime support on
all eleven threshold cuts in the five known examples. They do
not test the asymptotic estimates. [Output](check35.log).
