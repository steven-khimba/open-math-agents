# A bound for the product of the exponents

Use the rational abc input of [PrimeLedger](PrimeLedger.md) for arbitrarily
small fixed losses, including η=10⁻⁷. The external proofs have not been
independently rebuilt here. All logarithms are binary.

Let n>1 have integral unitary abundancy σ*(n)/n. In particular this
includes unitary perfect numbers. Order all m=ω(n) full prime powers
X_i=q_i^e_i increasingly, including 2 when present. Put

    H_i=log X_i,    h_i=log q_i,    L=log H_m,    Q=∑ log e_i.

As m grows we obtain

    Q ≤ mL − (1+κ)L² + o(m²) ≤ 0.241114 m² + o(m²),
    κ=7387/200426.                                                (1)

The coefficient in [Follow](Follow.md) was 0.241876, with an error
measured in terms of the binary exponent. Here the error depends on
the number of prime factors alone. In particular the bound controls
the product of the exponents even if almost all payments are dispersed.
The [size bound](SquareLedger.md) remains stronger for L alone.

## Pricing growth with a moving threshold

Use the reduced suffix notation of PrimeLedger (2)–(4) and the
[square identities](SquareLedger.md), with the same C, c, τ=10⁻⁵
and t=1−τ. Write

    W_i=b_i/(m+2)^4,    d_i^*=−log(1−p_i/2).

On rows with b_i≥10⁹ C call a base ordinary if J_i>1 or h_i≤W_i.
Call the row marked if U_i has a prime outside I_i with log greater
than W_i. Take A,Z for ordinary bases with and without a mark,
respectively, B,F for the other bases with and without a mark.
Use Y in alternating A positions and E at the exceptional B steps
as specified below. The weight w is +1 at B,E, −1 at Z and zero
elsewhere. For every contiguous high interval of n₀ transitions,

    ∑ d_i^* + 0.123 ∑ w_i ≥ 0.089 n₀ − O(1).                      (2)

Here high means b_i≥10⁹ C at each step. For a terminal segment
drop the last bounded number of transitions if needed for the
identities. This costs a bounded amount since d_i^*≥0 and |w_i|≤1.

### Changes to the local estimates

For an ordinary base we can add W_i when charging the base to I_i
or K_i. On an unmarked step the log of the radical of the new part
of U_i costs at most mW_i. All its other primes divide gcd(I_i,U_i),
which divides D_i+K_i D_{i+1}. These allowances apply to every
occurrence of the corresponding radical, including in the Z test.
They preserve the ordinary and unmarked inequalities in
PrimeLedger (6), the strengthening (2) of SquareLedger, and the
AA, AF, FA, FF rules including the YF subtraction. In detail
g'≥g−log J≥g+d−f still holds for ordinary bases, including J=1.
For unmarked rows g'≥g+b−f−mW, which fits the relaxation of
10⁻⁷ b in the grid recurrence for large m. At Z use
rad(XT)≤2^((m+1)W) K rad I for g≤f+τ b, and
rad(XT)≤2^((m+1)W) K gcd(I,U) for the other Z test.
For an ordinary successor d'+log rad X'≤f'+W'.
For an unmarked successor
log rad T'≤k'+max(d',k'+f'')+1+mW'. These are the substitutions
in the AA, AF and nonzero-square arguments. In the zero-error
ordinary elimination X² divides K D' A' as before since q cannot
divide U'. All new radical allowances in any one inequality are
bounded by 20(m+1) max(W,W',W'')=o(b), since b'≤2b.
The original error margins leave room for these additions.

### Zero square error at B

Use s=0 for an ordinary successor and s=1 for F. When Δ=0 in
SquareLedger (4), label this B as E in **both** cases. The exact
identities (6) there hold with D=K=1, f<C,

    W* = 2I+D'+1,    (W*)² = 4D'(X'+s),
    4K'D''=(1+(1−2s)D')².

Here W* denotes the square identity's integer, distinct from
the threshold. For s=0, log rad X'≤k'+W'. For s=1 every prime
of U' already in I' divides D'+K'D''=(D'+1)²/4, so
log rad T'≤k'+d'+1+mW'. In either case

    log rad W* ≤ 2f'+2+(m+1)W',    g ≤ 3f'+τ b.                 (3)

The second estimate follows by abc on 2I+(D'+1)=W*, charging
D'+1 in full and using d'≤f'. The low p bin at E follows from
f<C. A successor E cannot be Y as the alternating run starts
at A after a B or E.

At the predecessor indexed by 0, the identities (8) of
SquareLedger still hold since D=K=1. The first error cannot
vanish. Indeed coprimality forces D₀=K₀=1 and D'=1. For s=1
this contradicts K'D''>0, and for s=0 it gives X'=X².
Using (3) in place of the old radical charge gives

    t b₀ ≤ 3f₀+2f'   or   t b₀ ≤ 2f₀+3f'.

For an ordinary predecessor use the second line of (8) instead.
If its error vanishes then X₀² divides K₀ W*. The q₀ part of
X'+s divides A' when s=1 and is trivial when s=0, so the log
of the q₀ part of W* is at most 1+(d'+k')/2. Otherwise charge
the error in full as in (10), allowing W₀ for a small base and
using 2f' for the radical term. This gives

    t b₀ ≤ 2f₀+2f'   or   2t b₀ ≤ 3f₀+3f'.

These are the only changes to the pair tests. The
[integer certificate](verify_scale_ledger.cpp) uses the binning
and potential argument of SquareLedger at resolution 128,
allowing E→F and the weaker tests just proved. In predecessor
tests f'/b₀ is bounded using 2(2−P)R as there. The run checked
12,582,912 states, with minimum potential −301000 in millionths
after 13 updates. Telescoping the potential gives (2).

## Counting large bases

Write l(y)=#{i:H_i≤2^y} and R(y)=#{i:h_i>2^y}. For the high
count use abc with an independent fixed loss η₁>0, as small as
desired. The integral abundancy M is at most m+2 by bounding
the product over distinct integers. At step i the reduced ratio
L_i/I_i equals M∏_{j<i} X_j/T_j. Thus its radical is supported
on M and the already exposed primes. Also log I_i≤∑_{j<i}(H_j+1).
Applying abc to I_i+D_i=L_i and using D_i T_i≤2^c I_i gives

    H_i ≤ log rad(I_i L_i) + η₁∑_{j<i}(H_j+1) + O_{η₁}(log(2m)).

Prepay M and all bases with h≤2^y. A potential V_i dominating
H_i starts at O_{η₁}((m+2)2^y) and adds η₁H_i and the logs
of newly exposed primes above the threshold at each step.
For k new primes, V_{i+1}≤(1+η₁)(1+k)V_i since each such prime
is at most X_i+1. For the possible extra bit in log(X_i+1)
use instead V_{i+1}≤(1+η₁)(1+k)V_i+k, or start with a
reserve of m+1 bits so V_i≥H_i+1. Use the latter convention.

At a B or E with W_i≥2^y there are at least two new primes,
apart from primes in M. Indeed J=1 implies the base was not
in any earlier T_j unless it divides M. A new prime of U_i
outside I_i likewise could not occur in an earlier T_j unless
it divides M, since its base belongs to a later row. The
exceptions cost O(log(2m)) steps in total: each base is used
once and each prime outside M can only be newly exposed once.
For primes in M, a prime can disappear from the reduced
denominator through cancellation with M only until the
earlier copies exceed its valuation in M. Thus the number of
exceptional introductions is at most 2Ω(M).

Let N(y) count high B,E steps with W_i≥2^y. Since
k−log(1+k)≥δ=0.415 for k≥2, multiplication gives

    R(y) ≥ L−y+δ N(y)−O_{η₁}(log(2m))−m log(1+η₁).             (4)

## Integrating the two costs

Put ρ=0.089, π=0.123, α=ρ/(1−ρ), β=ρδ/π. For
0≤z≤y≤L apply (2) to the steps with 2^z<H_i≤2^y and i<m.
The initial b is at most O((m+2)2^z+C) by the prefix bound
on I_i. The final b is at least 2^y by H_i≤b_i, including
at the peak. The same comparison covers an empty interval.
Take z above z₀=O(log(2m)) so all these steps are high.
Writing D for the loss sum and N for the number of B,E
steps in the interval, telescoping gives

    D ≥ α(y−z) − (π/(1−ρ)) N − O(log(2m)).

The low count satisfies l(y)≥y+D−O(log(2m)) by telescoping
from the first row and using all earlier nonnegative losses.
Average over z in [z₀,L] with cumulative distribution
min(1,βx/[α(L−x)]) at x≥z₀, including the initial atom.
Use zero loss when y<z. Integrating over y, the gain from
α(y−z) is the area under min(α(L−x),βx), up to an
O(log²(2m)) initial error. Each B,E at x=log H_i costs
at most (π/(1−ρ))(L−x)Pr(z<x)≤δx. Its contribution in
(4) is at least δ(x−4 log(m+2)) since b_i≥H_i.

Now Q=∫₀ᴸ(m−l(y)−R(y))dy. The additional saving is
αβ L²/[2(α+β)] up to O_{η₁}(m log(2m))+mL log(1+η₁).
Here L=O(m) by the elementary doubling bound. If L≤z₀
the result follows directly from Q≤mL. Let m grow and
then η₁ decrease to zero. This proves (1), with the final
coefficient obtained by completing the square.

The finite verification concerns the potential alone.
The local arithmetic and the scale integration are written
arguments. This still permits unbounded m and does not
settle finiteness.
