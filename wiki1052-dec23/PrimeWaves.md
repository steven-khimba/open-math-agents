# Two generations from large prime exponents

This is a conditional written deduction for Erdős 1052 using
[OpenAI's truncated Vojta inequality](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249)
through [VojtaJoint](VojtaJoint.md). The external proof and the
geometric applications have not been independently verified here.
All logs are binary.

## Extension of the joint radical estimate

Let P_i=p_i^d_i for a fixed number of distinct odd primes p_i, allowed
to move. Put A_i=log P_i and A=max A_i. Suppose d_i→∞ and the
least odd prime factor of each d_i tends to infinity, with the
empty minimum interpreted as infinity. This includes growing
prime exponents, even with no common divisor.

Choose a bounded number of M_ij>1 per i with product dividing
P_i+1 and bounded positive integers b_ij. Then

    log rad(∏_i (P_i+1) ∏_{i,j} (M_ij^b_ij+1))
        = ∑ A_i + ∑ b_ij log M_ij + o(A).                         (1)

The algebraic independence conclusion of VojtaJoint for factors
with a large remaining cofactor extends under the same hypothesis.

**The change in the proof.** In the curve argument of
[VojtaChildren](VojtaChildren.md#why-a-proper-large-factor-cannot-depend-algebraically-on-p)
the only special input about the exponent is irreducibility of
1+cT^m for P=c t^m, with m fixed and c small. At each index
rescale T by the nonzero rational t to obtain 1+p^d T^m.
For m>1 use the
[Vahlen–Capelli criterion](https://mathoverflow.net/questions/441739/irreducibility-of-polynomials-over-some-number-fields)
on T^m−z with z=−p^(−d). The number z is negative, so it
is no square. For any odd prime l|m, eventually l does not
divide d. Hence ν_p(z)=−d excludes an lth power. Finally
ν₂(z)=0 excludes z=−4w⁴ with w rational, since that form
has 2-order congruent to 2 modulo 4. Thus the degree is m.
The case m=1 is immediate. A factorisation over
the small field would specialise to an impossible rational
factorisation of the same degrees. The remaining arguments of
VojtaJoint use only the growing exponents, this irreducibility,
and bounded powers of factors. In particular the overlap
argument between different roots in
[VojtaTwoSteps](VojtaTwoSteps.md#strengthening-to-a-full-gcd)
needs no common exponent. A child of negligible log size
costs o(A) even after a bounded power. This proves (1).

## Application to an odd cut

Let G be any set of odd rows of a unitary perfect n. Write
e_p=ν_p(n), b_p=e_p log p, E=max b_p in G, L=log E, and H
for the log of the product entering G from outside. Suppose
E→∞, |G|≤CL and H≤E^(1−δ) for fixed C and 0<δ<1.

Choose a family of roots p in G with b_p≥E^(1−δ/2) and
the two exponent conditions above holding uniformly. Fix
K≥1 and 0<τ<1. For each root take **all** q in G dividing
p^e_p+1 with log q≥τ b_p and e_q≤K. Put

    W_p = ∑_{such q} e_q log q.

For any fixed number of roots with comparable heights, the
union of their first and selected second generations inside G
has log prime sum

    ∑_p (b_p + W_p) + o(max b_p).                              (2)

Indeed the list of selected q per root has size at most
2/τ. Apply (1) with M=q and b=e_q. The first generation has
log radical b_p+o(b_p), and the additional radical has log
W_p+o(b_p). The log of all outputs leaving G is at most H+1
by the [cut identity](CutMatching.md#what-changes-in-the-proof).
Thus removing those primes costs o(max b_p). Each selected
q occurs once in the root output, since the total repeated
part there has log o(b_p). The same holds for any prime of
comparable log size in a selected second output. No two of
these rows can share such a prime.

For a peak root with the exponent conditions there is a
particularly simple consequence. If some fixed number of
its recipients carry all but o(E) of the outgoing log weight,
then

    ∑_{r in G} log r ≥ 2E − o(E).

Indeed after passing to limits discard recipients of zero
limiting weight. The remaining ones are single copies by
the radical estimate, and their exponents are bounded by
E/log q. Apply (2) with a fixed cutoff below their limiting
shares. If their exponents are all at least two the bound
becomes 3E−o(E). This applies to an odd peak of prime
exponent without any condition on other exponents.

## Packing over many scales

For each occupied band Z=2^j≤b_p<2Z select up to a fixed
number J of roots. Denote the union of the selections by R.
Then

    ∑_{p in R} (b_p+W_p)/2^floor(log b_p)
        ≤ (4K+o(1)) |G|.                                      (3)

In fact (2) is uniform within each band by contradiction
along a sequence of failing bands. Every prime counted in
that band has log at most 2KZ+1. Divide the union weight by
Z and sum. Each prime contributes at most 4K+o(1) over all
bands by geometric summation beginning at its first appearance.
The errors are o(1) per occupied band, whose number is at
most |G|. This strengthens the first-generation accounting
of [LayerCongestion](LayerCongestion.md) when many large
children have bounded exponents.

There is a separate disjointness consequence. Suppose at
least γL distinct bands contain a root with W_p≥ε b_p,
for fixed γ,ε>0. Then there are order L vertex-disjoint
triples p→q→r in G, with both payments single copies and
both log q and log r comparable to b_p. To see this, choose
one root per band and a selected q with e_q log q≥ετZ/2.
Its successor has log radical at least ετZ/2−o(Z).
For any σ>0 the sum over bands of the log weight of primes
in G below σZ divided by Z is at most 2σ|G|. Choose σ
small enough that on at least half the bands this weight
is below ετZ/4. There is then an r with log r≥σZ,
distinct from q and p, with multiplicity one by (2).
Separate bands by a fixed spacing so that the intervals
[min(σ,τ)Z,2KZ+1] are disjoint. The q,r pairs are now
disjoint and the roots are distinct. Each triple conflicts
with at most three others through a root, so greedy selection
retains at least a quarter.

This still allows the high prime exponents to occupy few
bands or their output to be spread over small recipients.
The result gives no uniform finiteness bound.
