# One placement survives just below seven eighths

This draft concerns the hypothetical entropy-equality sequence only.
In the sixteenth units of [Quarter121](Quarter121.md), suppose an
incoming row has height 7−h with 0<h<1/12. Then the row is long,
the short input has height at least one, and the unique leg multiplier
jump of size at least four is long. In particular the other cases
are excluded throughout an interval, even without the endpoint
arguments of Ladder122 and Strict123.

## Locate the other input

Keep the notation of [Spread117](Spread117.md). Since w≤4 and q≤6
the large row U is long. Write e=p+s+w+q=1+h. Each physical input
in the four remaining groups has height below two and crosses the
cut just below two, by endpoint filling. Their total is greater
than one, so one payment reaches one by the cut below one.
Equivalently the [Layers64](Layers64.md) return below two must
belong to these groups since otherwise it adds at least one to e
at a cut of capacity two. Thus exactly one group reaches one.

If p or s reaches one then w+q≤h. The individual common jump
bound in [Conic118](Conic118.md) gives jumps ≤4h. Taking the
next strictly larger dyadic threshold gives d≤8h and k≤8h.
But the norm bound there requires

    8−e ≤ 3p+4w+q+max(3k,4(s+w+q)).

For p≥1 the right side is at most 3+28h. For s≥1 it is at
most 4h+4e. Both are too small. Here we use only the norm
and common congruence, before any use of 9e<8. The same-prime
ratios still have small denominators since their heights are
4w+q and p+2e, and the norm sign still follows from w+q>0.

## Apply the two truncations

Now w≥1 or q≥1, so p+s≤h. With C=2e+p we have 4+C<8−e.
Thus the product comparison of Quarter121 still gives a unique
leg jump f≥4. Indeed without one the retained mass is ≤4,
and with two the prefixes before the first such jumps on each
leg have zero mass and the error exponent is at least four,
larger than C. Write l,j for retained long and short masses,
so l+j+d+f≤8. The marked-row error now has upper height
s−x≤−(8−e). The omitted tail must reach height −l−j−C.
The parity test for a stopped long sum is unchanged.

If f is short, the full long comparison of [Transfer120](Transfer120.md)
gives f≤l+p+k, hence j≤p+q. A long jump g≥2 with preceding
reverse mass u would give

    j+p+w≤p+e<2,    u+p+w+k≤2+e<4,    u+j+p+w<8−e.

The double truncation would vanish by separation, contradicting
parity. Hence l≤2. The improved form of [Residue119](Residue119.md)
(F) gives 8≤2l+3e−2w−q+k. Its positive difference still dominates
the error since s−x>−16 and k≤4. This yields k>q and d≥k,
so l≥4+j−3e+2w+q. This rules out w≥1 and forces j≤3h when
q≥1. Yet the short cube requires

    4≤2j+3p+2s+6w+3q≤3+12h<4.

If f is long, k−8<−l−j−C by k≤max(q,d) and l+j+d≤4.
Thus f≤j+p+w by the long tail comparison, giving j≥3−h
and l+d≤p+w. Stop the short series before its first jump
g≥2, which exists since j>2. With preceding mass u, the
short error dominates or ties since k−u−g≥−4≥−l−f.
Parity and separation give 2≤g≤l+p+w+k≤2(p+w)+q.
This excludes q≥1. Collecting the inequalities gives

    1≤w≤1+h,     1−h≤l+k,     1−2h≤l+d≤1+h,     k≤1+h,
    3−h≤j≤3+2h,     4≤f≤4+2h,     2≤g≤2+2h.

## Next check

These are row products. To extend [Strict123](Strict123.md),
first bound the height lost on replacing the rows by individual
physical departures. A row can pay several targets. In particular
one must justify the placement of the departure below two before
using either short-series formula.

Run `uv run --with z3-solver python check_near124.py` and compare
with [near124.log](near124.log). The checks cover the linear
implications, assuming the cuts and rational comparisons.
No interval exclusion for the surviving placement is claimed.
