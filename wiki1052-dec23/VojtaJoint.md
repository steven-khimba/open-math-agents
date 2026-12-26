# The combined radical after two rows

Use the [truncated Vojta input and sequence convention](VojtaTwoSteps.md).
The following form has **no sparsity or supplier-count assumption**.
It controls the combined effect of a fixed number of large factors,
including several from a single row.

Take a fixed finite set of powers P_i=p_i^d_i of distinct primes,
where each d_i is a power of two tending to infinity. Write
H_i=log₂ P_i and H=max H_i. For each i choose a bounded number
of integers M_ij>1 whose product divides P_i+1. Choose bounded
positive integers b_ij. Then

    log rad(∏_i (P_i+1) ∏_{i,j} (M_ij^b_ij+1))
        = ∑ H_i + ∑ b_ij log M_ij + o(H).                           (1)

Thus repeated factors and overlaps together account for only o(H)
bits. We count prime support without multiplicity even between
different rows. An unbounded list of children is allowed when
for every ε>0 all but εH bits of their log sizes are captured by
a bounded number depending on ε. Indeed apply the fixed-list
statement to these factors and use the trivial upper bound on
the rest, with log(M^b+1)≤(b+1)log M for M≥2.

## Proof

Pass to an ultrafilter witnessing failure, fixing all counts and
exponents and taking limits of the log sizes divided by H. Discard
terms of limit zero, whose total log size is o(H). In what follows
all remaining log sizes are comparable to H. It suffices to show
the full radical estimate for every single term and a log common
radical o(H) for every pair. Indeed each extra incidence of a
prime is charged to at least one pair.

The two-root product is saturated by [the independence argument](VojtaTwoSteps.md#comparing-logarithmic-forms).
For a child let P=P_i, M=M_ij and X=M^b. If M is transcendental
over k(P), so is X. The two-coordinate product with P,X and
shifts has count at most the sum of the two heights plus o(H),
since M divides P+1. Thus both shifts have full log radical and
their overlap costs o(H).

Otherwise [the curve argument](VojtaChildren.md#a-curve-over-the-small-field)
gives M=λ(P+1) with λ∈k positive. The polynomial

    f(T)=λ^b(T+1)^b+1

has degree b, is squarefree in characteristic zero and vanishes
at neither 0 nor −1. Apply the argument for the horizontal
divisor in [VojtaTwoSteps](VojtaTwoSteps.md#two-consequences-of-saturation-on-a-product-of-projective-lines)
to this whole divisor over the small coefficient field. More
explicitly, use a smooth projective model of Q(λ) as parameter
base and its product with the P-line. If λ is algebraic over Q
it is rational since the sequence consists of rationals. Otherwise
the base is a projective line with coordinate λ and height o(H).
The divisor is smooth over an open set of that base, disjoint
from the three sections there. Resolution over its complement
costs o(H), yielding log rad(X+1)≥bH−o(H). The overlap with P+1
costs o(H) also, as f(−1)=1 and clearing λ costs o(H).

For two children of different roots the proof of (4) in
[VojtaTwoSteps](VojtaTwoSteps.md#strengthening-to-a-full-gcd)
applies to X_i=M_i^b_i. The same proof covers a child and the
opposite root. Here are the necessary changes. Raising to a bounded
power preserves the support condition, which is all the count
and differential comparisons require. The log gcd of the two X_i
is o(H) because the root shifts have this property. Thus a fixed
nontrivial monomial involving both children has height comparable
to H, even with opposite signs. The log valuation of X_i at the
opposite base prime is o(H) by the repeated-part estimate on P_i+1
and bounded b_i. This gives the same derivative exclusion. At the
blowup with an independent child, a prime dividing its shift
cannot divide the child itself. These observations suffice even
for composite M_i.

It remains to compare X=M^b and Y=N^c above **one** root P.
Both M,N have log comparable to H and MN divides P+1. Neither can
equal a small multiple of P+1, so X and Y are individually
transcendental over k(P). Also log gcd(X,Y)=o(H) by the repeated
part bound for P+1. If X,Y are jointly independent over k(P),
use the three-coordinate product. Otherwise compare the wedges

    dlog P ∧ dlog X,       dlog P ∧ dlog Y,

with the usual small-coordinate wedge and J={P}. Both supports
are covered by P+1. Hence Y^m X^n is algebraic over k(P) for
fixed m>0 and integral n. It has height comparable to H. At the
common primes of X+1,Y+1 this monomial is (−1)^(m+n) modulo
the prime. Specialising its irreducible relation gives a nonzero
polynomial condition on P, independent of the condition X=−1.
Apply the summed blowup argument to the saturated pair P,X.
Primes at P=−1 in the reduction cost o(H) by the previously
proved overlap for P+1 and X+1. This proves (1).

## Independence of factors when a large cofactor remains

There is a stronger statement for one root P=p^d, H=log P. Suppose
M_1,…,M_r are positive integers with product dividing P+1, for
fixed r. Assume each M_j and the remaining cofactor
L₀=(P+1)/∏ M_j have log at least δH for fixed δ>0. Then **P and
all M_j are algebraically independent over the small field k** in
the sequence convention. Equivalently for every fixed total
degree bound D there is c(D,r,δ)>0 such that any nonzero integral
polynomial of degree at most D vanishing at these numbers has a
coefficient of absolute value at least 2^(cH), for sufficiently
large H and d. The quantifiers here follow by taking a sequence of
counterexamples with d,H→∞ and maximum log coefficient o(H).
Conversely there are only finitely many monomials at fixed D, so
denominators of small coefficients can be cleared at cost o(H).

Assume dependence and relabel a minimal dependent family over
k(P) as M_1,…,M_l, with M_l algebraic over the preceding coordinates.
For each i<l compare top wedges with common coordinates P and
all M_j for j<l other than i. The remaining differential is
dlog M_i or dlog M_l. Use the small-coordinate wedge as usual
and allow independent replacements on every common coordinate.
The shifts of these common coordinates cover all needed prime
support up to o(H), since P+1 covers all M_j. The comparison
in VojtaTwoSteps therefore gives

    ∂ log M_l / ∂ log M_i ∈ k

where the notation means the logarithmic derivative, fixing P and
the other independent coordinates. Each derivative is rational
by the norm argument there. With one common positive denominator
we thus get a nontrivial monomial A=∏ M_j^a_j, a_l>0,
algebraic over k(P). Indeed all the independent partial derivatives
of A over k(P) vanish. Differentiating the monic minimal polynomial
shows that its coefficients are in the common constant field k(P).
When l=1 take A=M_1 directly.

The log gcd of any two different factors in the list including L₀
is o(H), by the repeated-part estimate on P+1. Therefore h(A) is
comparable to H even with signed exponents. Apply the curve
classification (2)–(3) of [VojtaChildren](VojtaChildren.md) to
k(P,A). The classification of P used no integrality of the second
coordinate. Write

    P=c t^m,      A=f(t)/g(t)

with f,g coprime. Both the numerator and denominator of A divide
(P+1)^B for a fixed B≥max |a_j|. Every irreducible factor of f or
g must divide cT^m+1. To see this, a factor u coprime to cT^m+1
has evaluated numerator of log comparable to H and log gcd o(H)
with P+1. If u divides f then its numerator also has log gcd o(H)
with the evaluated numerator of g by Bézout. All denominators cost
o(H), so the remaining log size comparable to H must survive in
the numerator of A, impossible. Apply the same reasoning to 1/A
for g.

Irreducibility of cT^m+1 now gives A=λ(P+1)^z with λ∈k and
integer z≠0. After inversion if necessary take z>0. Then the
numerator of A contains all but o(H) bits of L₀, since only the
small denominator of λ can remove copies. Yet this numerator
divides a fixed power of the product of the selected M_j, whose
log gcd with L₀ is o(H). This contradiction proves independence.

If instead log L₀=o(H), all proper subsets are independent with
P, and the full tuple has just the product relation over k,
L₀∏ M_j=P+1. In fact one factor is then determined rationally by
the others, and the polynomial relation is linear and primitive in
that last variable.

## Application to unitary perfect numbers

For n unitary perfect take d_i to be the exact power of two in
the exponent e_{p_i} of each chosen prime. Then P_i+1 divides
p_i^e_{p_i}+1. Take the M_ij to be distinct prime factors q
of P_i+1 with bounded exponents e_q in n, and b_ij=e_q. The
product identity ensures all primes counted in (1) divide n,
including 2. In particular

    log rad(n) ≥ ∑ H_i + ∑ e_q log q − o(H).                         (2)

The second sum is over the chosen incidences. With a fixed list
of roots, a prime appearing at two roots has log o(H) by their
overlap estimate. One can equivalently choose each prime once.

For example, if one root is the binary power 2^a with a a growing
power of two, and a bounded number of seed primes of bounded
exponent cover all but o(a) bits of 2^a+1, then log rad(n)≥2a−o(a).
This example concerns a case with **no odd factors in a**, outside
the earlier path theorem. If the selected seeds all have exponent
at least two the lower bound is 3a−o(a). More precisely almost
all the indicated successor radical is on primes outside the entire
binary row, even when those primes have additional unrelated suppliers.
An upper bound contradicting (2) is still missing.

## Verification

The [six local identities](VojtaTwoSteps.lean) and [five more
checks](VojtaJoint.lean) cover the logarithmic form ratio, affine
steps, specialisation of monomials, the integer divisibilities in
the irreducibility argument, evaluated cancellation and elementary
counting. See the [first](VojtaTwoSteps.log) and [second](VojtaJoint.log)
axiom reports. The [finite controls](check_vojta_two_steps.py)
check polynomial irreducibility in 612 instances, 4,000 paths with
one unrestricted edge, 4,000 homogeneous specialisations, 874
increasing trees and 400 products of two groups of shifts
([results](vojta_two_steps.log)). These are local controls only.
The geometric arguments, ultrafilter passage, asymptotics and
applications are written arguments relying on the external theorem.
