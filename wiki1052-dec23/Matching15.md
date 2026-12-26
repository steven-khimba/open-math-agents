# A single possible overlap suffices for all split starts

Under [Audit15](Audit15.md)'s conditional hypotheses the same bound

    R ≥ 16/3

holds **also when the largest start splits**. Here is the missing
selection argument. Keep both conjugate pairs at start zero in
that case. At every later split keep one pair. Process the starts
in increasing index, i.e. decreasing rate.

At any stage at most one previously retained pair can have a
Gaussian preimage at the next index under cubing, counting the
preimages rather than their ancestors. More precisely transport
all earlier retained pairs to the present index j by taking
3^(j−i)-th roots in ℤ[i] for each earlier index i. The resulting
set of conjugate pairs has size at most one. Taking one more
cube root never increases its size since ℚ(i) has no nontrivial
cube root of unity.

Initially this holds by the non-simultaneous-cubes lemma of
[Audit14](Audit14.md) for α and 1−α. At a nonsplit start there
is no Gaussian pair to add. At a split, if neither pair is in
the transported set, retain a noncube pair. This contributes no
preimage to the next stage. If one pair is in the set, retain
the other. The union is now the two pairs of this split, so
again at most one has a Gaussian cube root. This proves the
invariant and disjointness by induction. Checking Gaussian
preimages suffices because the later split roots themselves
are Gaussian integers. The argument works on every finite
prefix and all choices may be made along the ultrafilter.

All other disjointness and supplier comparisons are unchanged
from Audit15, where the allowance for every smaller start was
already 4w_j in those comparisons. Thus the largest start gives
at least 6w including the supplier adjustment, and every smaller
one at least 4w_j. With w=2/3 the sum is 4+4/3. No new height
input is needed. This still assumes tightness and the restricted
binary exponents of OddChain13.
