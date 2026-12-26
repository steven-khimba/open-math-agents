# The second unitary divisor sum at a prime-square exponent

For positive integers A put

    P(A) = oddpart(σ*(oddpart(A))) = ∏_{q^f || A, q odd prime} oddpart(q^f+1).

Take an odd integer x>1, an odd prime s not dividing x+1, and set

    D₁=ord_s(2),    D₂=ord_(s²)(2),    b=max(ν₂(x−1),ν₂(x+1)).

For fixed x as s tends to infinity,

    P(x^(s²)+1) ≥ s^(1−o(1)) D₁ D₂.                             (1)

More generally for fixed C>0 and δ≥0, uniformly for log x≤C(log s)^δ,

    2^b P(x^(s²)+1) ≥ s^(1−o(1)) (D₁ D₂)^(1/(1+δ)).              (2)

Logs are binary. For a fixed x a failure of P≥(s²)^(1−ε)
therefore requires, for sufficiently large s,

* s is base-2 Wieferich and D₁≤s^(1/2−ε+o(1)),
* x≡s≡3 modulo four, ν₂(x+1)=ν₂(s+1),
* 2^ν₂(F_s(x^s)+1)>2^(1−b) s^(1+2ε), with F_s(X)=(X^s+1)/(X+1).

The exceptional s≤A number O_{x,ε}(log log A). Indeed D₂=sD₁
unless s is Wieferich, when D₂=D₁, by lifting. The other claims
follow from [the square separation result](LinearCost.md#the-remaining-squares-are-separated)
since P(x^e+1)≥U(x,e). The fixed x excludes finitely many
s dividing x+1. No assumption on the distribution of Wieferich
primes is used.

The argument adapts the order cutoff in [the unitary sums draft,
section 5](../output/pdf/UnitarySums.tex) to shifted odd factors
and to both scales s and s². The new estimate uses the full D₂,
including when D₂>s. It uses [Matveev's real product bound,
Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7).

## Counting repeated copies

P(AB)≥P(A)P(B) without a coprimality assumption. For odd q
and f,g positive the inequality

    2(q^(f+g)+1) ≥ (q^f+1)(q^g+1)

follows from (q^f−1)(q^g−1)≥0. The valuation at two of q^h+1
is 1 for even h and ν₂(q+1) for odd h. Thus the sum of the
two valuations on the right is at least the valuation on the
left, proving the assertion after taking odd parts. Iteration
also yields P(A)≥∏ oddpart(q+1)^ν_q(A) over odd primes q.

For a unitary perfect n, use a=ν₂(n) and the [sets T,R and
integers Z,W](DiffuseBranches.md#the-exact-accounting). For any
selection of odd nonseed bases x, with actual exponents e_x,

    ∏_x P(x^e_x+1) ≤ ZW.

Indeed the product of their odd outputs divides Z times the
product of the full powers at R, by the ledger. Apply the preceding
inequality, P(Z)≤Z and the definition of W. Thus (2) can be
multiplied across bases even with shared prime factors. One can
also select x^(s²)+1 when s² divides e_x with odd quotient,
using one such choice per base.

## Two order groups

Put A₁=F_s(x), A₂=F_s(x^s). For i=1,2 let d=s^i and D=D_i.
Each prime q|A_i has order 2d for x since s∤x+1. In particular
q≥2d+1. We prove

    P(A_i) ≥ D^(1/(1+δ)) s^(−o(1)),                              (3)

with an extra multiplier d/2^b if A_i has a prime q satisfying
oddpart(q+1)≥d/2^b. For a repeated q of multiplicity f≥2,
oddpart(q^f+1)≥q²/2 by parity and the bound q^f/(q+1) for
odd f≥3. This suffices even with the extra multiplier as D≤d.
Hence take A_i squarefree and assume P(A_i)≤s^4 throughout.

At least one group has the extra multiplier. For x≡1 mod 4 or
s≡1 mod 4 this is the direct estimate in [AllExponent](AllExponent.md),
with both groups eligible. Otherwise A₁,A₂ are both 3 modulo
four and their difference has valuation b+1 by the odd divided
difference of F_s on odd inputs and lifting. Thus at least one
has a q with ν₂(q+1)≤b+1, giving the multiplier claimed.
Multiplying (3) and including at least s/2^b proves (2).

## A second scale in the logarithmic estimate

List q₁<...<q_m in A_i. Set M=s for i=1, M=s²−s for i=2.
At a prefix containing the first j primes use the ratio

    R_j = c ∏_{k≤j} q_k ∏_{k>j}(q_k+1) / x^M,

where c=x+1 for i=1 and c=1 for i=2. Process the events log q_k
in order. In group two insert one additional event at s log x.
Upon processing that event multiply the ratio by 1+x^(−s) for
all subsequent prefixes. Append a final cutoff d log x.

If the next event or cutoff has height Z, the current ratio R
satisfies

    0 < |R−1| ≪ (m+1) 2^(−Z).                                    (4)

Indeed the complete ratio before the additional multiplier in
group two is (1+x^(−s²))/(1+x^(−s)). After it the ratio is
1+x^(−s²). In group one it is 1+x^(−s). Earlier prefixes include
the additional factors 1+1/q_k for unprocessed primes. Their
product is bounded since m≤d log x/log(2d) and distinct
q_k≥1+2dk give reciprocal sum O(log(m+1)/d). A remaining factor q_k+1 makes
the unadjusted numerator even and denominator odd. Without such
a factor the displayed complete ratios differ from one. The
adjusted ratio always exceeds one. This proves (4).

Write L=log s, H=log x. Take A=L+H plus the sum of processed
event heights. In R extract the powers of 2 and x, leaving a
positive rational coefficient of log height O(A), since the
unprocessed odd parts multiply to at most s^4. The exponent of
2 is at most 2dH, and that of x is bounded by d in absolute
value. Matveev applied to 2, x and the coefficient (omitting
unit factors) gives log |R−1| ≥ −O(HLA). Comparison with (4)
gives Z≤C₁ HLA with a uniform constant for the stated range.

Let k count log q_l<D. The final cutoff exceeds D, and there is
at most one extra event before D. Iterating the last inequality
to the first event of height at least D gives

    D ≤ (L+H)(1+C₁ HL)^(k+2).

Thus k≥(log D−O(log L))/((1+δ)log L+O(1))−2.
Write q_l+1=2^t_l u_l for these k primes. Then 1≤t_l≤D
since q_l<2^D and u_l≥1. Also 2^(t_l−1)u_l≡1 modulo d.
Equal u_l would force equal t_l by the definition of D and hence
equal primes. Removing one designated prime for the extra
multiplier leaves at least max(k−1,0) distinct positive integers.
Their product is at least max(k−1,0)!. Stirling's bound gives
log P(A_i)≥(log D)/(1+δ)−o(L) plus the designated contribution.
For log D=o(L) the factorial estimate is automatic, and otherwise
one may take log D≥cL on a subsequence and use the displayed
lower bound on k. This establishes the uniform asymptotic (3).

## Checks and limitations

[PARI/GP checks](check_square_order.gp) cover supermultiplicativity,
the two ratio estimates, distinct odd parts below the cutoff and
a selection of low witnesses ([log](square_order.log)).
These are finite controls. The general proof has not been independently
reviewed or formalised. The remaining exceptional prime squares,
unrestricted growing bases and the global growth gap remain open.
