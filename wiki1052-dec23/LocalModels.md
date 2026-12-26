# A tight limiting product with one missing prime base

Write σ*(n)=∏_(p^e || n)(p^e+1). There is a sequence of integers
n_j with a_j=ν₂(n_j) tending to infinity and primes P_j tending
to infinity with these properties.

* The simple odd primes are exactly 3, 5, 7, 13, 67. The moving
  prime P_j has exponent three. All other odd exponents are
  powers of two at least two.
* Every prime divisor of 2^a_j+1 occurs in n_j. Every prime
  dividing n_j except P_j satisfies the exact valuation equation
  for σ*(n_j)=2n_j, including 2. So does every prime ≤j, including
  absent primes.
* In lowest terms σ*(n_j)/(2n_j)=A_j/P_j³ < 1 and this ratio
  tends to one. All prime factors of A_j exceed j and are absent
  from n_j. The fixed odd powers alone have limiting abundance two.

Thus there is exactly one deficient base. There can be many excess
primes outside the number. These are **not unitary perfect numbers**.
The construction shows why even exact balance at every small prime
and all but one present prime, with the binary output entirely
accounted for, does not exclude tight abundance. It strengthens
the arithmetic model in [OpenBoundary](OpenBoundary.md), which
did not enforce compatibility among all fixed rows.

## A compatible set of fixed squares

Use primes r≥39 in the classes 11,19 modulo 20, excluding 5,8
modulo 13. They are 3 modulo 4. Every odd prime dividing r²+1
is 1 modulo 4, so it cannot be another selected base or any of
3,7,67. The residue restrictions also exclude 5 and 13 as targets.
The fixed simple rows supply exactly one 3 and one 7, and their
only other odd output is one 17. Their abundance is (128/65)(68/67).
We need an infinite selection with

    ∏ (1+1/r²) = 4355/4352.

Every eligible r≥131 has at least five further eligible primes
in (r,2r]. The [exact sieve](check_local_models.py) checks this
through 10^6. Above that use [Ramaré and Rumely, Theorems 1 and 2,
p. 398](https://ramare-olivier.github.io/Maths/rumely.pdf#page=2).
For reduced classes modulo 20 and 13 and x≥10^6, θ(x;k,l)
differs from x/φ(k) by at most 0.025 x/φ(k). Indeed below 10^10
use 2.072√x and φ(k)≤12, and above use 0.023269. In (x,2x]
the two classes modulo 20 less the two exclusions modulo 13
give total log weight at least

    x ((1−3·0.025)/4 − (1+3·0.025)/6) > 0.05 x,

which exceeds 5 log(2x). Here logs are natural.

Consequently the next five factors have product greater than
1+1/r² by the linear terms alone. The primes 59,71,79 all fit
strictly under the target together. The residual ratio is below
the factor at 131, as can be checked by integer comparison.
Thereafter scan in increasing order and take a factor precisely
when it leaves the partial product strictly below the target.
At each step the log of the remaining ratio is positive and
bounded by the whole remaining log tail. This persists after
a skip because the next five factors suffice, and after a take
by subtraction. Since the tail tends to zero, the infinite
product is exact. Strict inequalities prevent finite termination.

## Completing any prescribed prefix locally

Fix j and the first j selected squares, together with the five
simple rows. Write H<2 for their abundance. Choose a sufficiently
large power of two a. Every prime of Y=2^a+1 has order 2a for
2 and is at least 2a+1. Thus such primes avoid the fixed bases
and the cutoff j. There are at most (a+1)/log₂(2a+1) of them.
Also require H(1+2^(−a))<2.

Form an auxiliary list of all odd primes in the fixed successors
outside the fixed bases and all primes of Y. Pad this list with
fresh primes to exactly a+1−9−j−1 entries. This is possible for
large a by the preceding count. The five simple rows cost nine
binary copies, the fixed squares cost j, and we reserve one copy
for a final cubic row. All auxiliary exponents are the same power
of two E. Take E greater than j, all listed primes and fixed
bases, and every incoming valuation from the fixed and binary
rows. An odd prime dividing an auxiliary output has order 2E
for the corresponding base, so none of these outputs has a prime
in the list, among the fixed bases, or below the cutoff. Each
pays exactly one binary copy. Increase E so the auxiliary
abundance keeps the product below two and tends to one as j grows.

Let N be the integer so far. For each odd prime r dividing N
or at most j, set d_r=ν_r(2N)−ν_r(σ*(N)). These are nonnegative:
the fixed 3 and 7 are exactly filled, the other fixed bases have
no incoming copies, every external factor from the fixed and
binary rows is listed, and the auxiliary rows avoid all tested
primes. In particular d_3=0. Impose

    P ≡ 1 mod 4,
    P ≡ 1 mod r                         if d_r=0,
    P ≡ r^d_r−1 mod r^(d_r+1)           if d_r>0.

These reduced classes admit arbitrarily large prime solutions
by CRT and Dirichlet's theorem. For d_r>0 the factor P²−P+1
is 3 modulo r, a unit because r≠3. Thus ν_r(P³+1)=d_r in
all cases. The binary valuation of P³+1 is one. Choose P larger
than σ*(N), j and all previous moving primes, and large enough
that multiplying by 1+1/P³ still leaves abundance below two.
With n_j=NP³ this proves all the claims, since P cannot divide
σ*(N)(P³+1). The fixed powers give a lower bound tending to
two. Each fixed base eventually retains its prescribed exponent
and all auxiliary exponents tend to infinity.

## Exact example and limitation

Run `python3 check_local_models.py`. The [recorded run](local_models.log)
checks the prime intervals and the first nine greedy choices. It
also constructs a 6805-bit example at a=16 using the square of 59,
six auxiliary sixteenth powers and a 1982-bit prime P. For speed
the auxiliary avoidance conditions are checked directly. The
prime certificate uses P=1+2^999 u, u odd below 2^999, and
59^((P−1)/2)≡−1 modulo P. Every prime divisor must therefore be
1 modulo 2^999, excluding a composite P. Exact integer arithmetic
checks the reduced denominator P³, all tested valuations and
999/1000 < σ*(n)/(2n) < 1.

The missing input is inherently large here. Because P>σ*(N)
there is no supplier for P. In a genuine solution some other
row must supply it, and every factor currently outside n must
also be absorbed. This model leaves both requirements open.

The [low-exponent return classification](LowPowerReturns.md)
now rules out the same exponent pattern in an actual solution for
4|a with all auxiliary exponents divisible by four. This also
applies after relaxing the size requirement on P.
