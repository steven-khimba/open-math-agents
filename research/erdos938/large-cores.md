# What the radical estimates give for the 23 family

## A direct corollary of Theorem 4

Use [Radicals, gaps and consecutive products](../output/abc-six/research/ABCSix/Radicals.pdf),
Theorem 4, with B the powerful part. Let H≥3 be fixed and take
n=x²−H, k=H+1 along the Pell family, so both x² and x²−2 are powerful.
They alone contribute x²(x²−2)≥n² to P_k(n). Consequently for every ε>0,
eventually

    ∏_{0≤h≤H, h≠0,2} B(x²−h) < n^ε.

In particular no additional powerful integer occurs in [x²−H,x²] for
sufficiently large x. This is uniform in the whole fixed window, with a
threshold depending on H. Theorem 4 already contains the needed estimate;
Lemma 5 explains why three specified shifts alone suffice. The full interval
extends to (x−2)², a distance 4x−4 below x². The fixed-window estimate
does not allow H to be replaced by 4x−4. Theorem 3's small-radical
hypothesis fails here: Lemma 1 on x² and x²−2 forces rad(x²)≥x^(1−o(1))
since rad(x²−2)≤x. This is the square-root scale in x².

## A separate four-term input for moving offsets

This section assumes [sharp higher abc](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Unbounded/SharpHigherAbc.lean).
It goes beyond the three-term inequality in the PDF. The source statement
was inspected, not rebuilt in the local #938 project.

Use U from [recurrence.md](recurrence.md), x=U+U′ and UU′=1/2.
Write Q=a²b³ for an intruder with b squarefree and R=x²−1−Q.
Then 1≤R<4x and the nonzero four terms

    U², (U′)², −Q, −R

sum to zero. The normalised logarithmic projective height is at least
2 log x−O(1) from the two real places and the product formula (the first
two coordinates are units away from 2). The radical is at most

    log rad(Q) + log rad(R) + O(1)
      ≤ log(x/√b) + log R + O(1),

since rad(Q)≤ab, and for each rational prime the total residue degree
divided by the field degree is at most one. Take the base and extension
both equal to K=ℚ(√23), so the relative charge is zero and the field cost
is fixed. For any fixed δ>0, either b≥x^δ or R≤x^(1−δ) therefore forces
the tuple into a fixed exceptional hypersurface for all sufficiently large
x, by taking ε small enough that (1+ε)(2−δ/2)<2 (take 0<δ<1).

The homogeneous exceptional polynomial P in the first three terms gives
a genuine nonzero relation in t,s,Q. Indeed after dividing by (U′)² the
first two variable ratios are 4U⁴ and −4QU², algebraically independent
as functions of the free orbit coordinate u and the indeterminate Q.
Here U=u²³/4096. Clearing denominators and multiplying by the conjugate
gives a nonzero polynomial on the Pell conic over ℚ.

## What this implies about the large-core tail

By [the cover reduction](covers.md), apart from finitely many indices all
these hits are contained in finitely many Laurent branches of degree m in
the sense u=cη^(k₀+ml). On each infinite branch restrict l=2h+j and form
the homogeneous polynomial L(a,b) there, now writing V=a+b√23=η^h.
Use B₀ to denote the canonical squarefree cube factor of Q in this paragraph,
to avoid confusing it with the coordinate b. Let J be the product of the
distinct primitive irreducible factors of L with odd multiplicity, of total
degree d. Away from a fixed finite set of primes the squarefree kernel of
Q agrees with that of J(a,b), and equals B₀ since Q is powerful.
When d>0, apply the homogeneous radical estimate to J times a²−23b².
At height H=max(|a|,|b|) this gives rad(J(a,b))≥H^(d−o(1)).
The squarefree kernel is at least rad(J(a,b))²/|J(a,b)| and at most
|J(a,b)|. Hence B₀=H^(d+o(1)); for d=0 it is bounded.
Since x grows as H^(46m), the limiting exponent is d/(46m).
Likewise the positive Laurent polynomial R on the branch has a rational
growth exponent relative to x, by its leading power.

Thus for each fixed irrational 0<δ<1 the set of indices admitting some
intruder with B₀≥x^δ is eventually periodic. Apply the finite-branch
reduction, retain the periodic hit sets of branches whose limiting exponent
exceeds δ, and discard finitely many exceptions. Similarly for R≤x^(1−δ).
At rational thresholds equality may require further analysis. This does
not prove a common period as δ decreases to zero, or control intruders
with B₀=x^o(1) and R=x^(1−o(1)). Those are a genuine remaining case.
