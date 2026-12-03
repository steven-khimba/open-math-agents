# Charge deadlines for ninth leaf 524287

Take the late \(3^{11}\) Fermat prefix \((23,31,47,127,383)\), eighth
leaf 8191 and ninth leaf 524287. Suppose every later leaf is neutral
and the two charged nonleaves \(p<q\) have charge one and are
incomparable. Then \(q<2^{65}\). The argument allows arbitrary
later neutral leaves.

Delete the upward path from \(q\). Incomparability ensures that the
charged nonleaf \(p\) survives. A leaf cannot be an ancestor of \(q\),
so all prescribed leaves survive. The resulting forest has at most
four unreserved units of charge and has exactly one positive
nonleaf. The charged-path loss bound is \(6/(2q-1)\) in normalized
gain. For \(q\ge2^{65}\), this loss plus the inherited deficit below
\(2^{-117}\) is less than \(2^{-63}\). The projected forest must
therefore lie in the bit-63 window.
[Charge deletion and inherited bounds](leaf-prefix-383-q0-charge-deletion.md)

The [menu replay](leaf-prefix-383-q0-ninth524287-high-charge-menu63.out)
covers that four-charge window. When a projected prefix enters the
window, the checker records its unique charged nonleaf label and
skips later branches with that same label already selected. It
keeps searching all other labels. Thus closure of the replay proves
that every forest in the window uses a label from the recorded
menu, even if a recorded label has further possible continuations.
The menu contains only 6291437 and 383778743.

Their exact ordinary descendants follow from
\[
\begin{array}{c|l}
p & \text{successive child labels}\\ \hline
6291437 & 1048573,\ 524287\\
383778743 & 15990781,\ 7995391,\ 61,\ 31 .
\end{array}
\]
The factorizations of the shifts are \(6291438=6\cdot1048573\),
\(1048574=2\cdot524287\), \(383778744=24\cdot15990781\),
\(15990782=2\cdot7995391\), \(7995392=2^{17}\cdot61\), and
\(62=2\cdot31\). The leaves 31 and 524287 are already prescribed.

The [fixed-label replay](leaf-prefix-383-q0-ninth524287-high-charge-fixed65.out)
requires the extra descendants and first charged label explicitly.
It requires the second charged label in \([2^{65},2^{69})\).
The upper bound follows from the bit-67 charge deletion proof.
Both cases close in the original bit-117 window.

The [menu patch](leaf-prefix-383-q0-ninth524287-high-charge-menu.patch)
relaxes the continuation to a four-charge projection and records
possible charge labels. The
[fixed-label patch](leaf-prefix-383-q0-ninth524287-high-charge-fixed.patch)
adds required internal labels and a floor for the second
charged nonleaf. At each cut, any required label still missing
must occur no earlier than the current cutoff. The first
unseen label also cannot exceed the earliest outstanding required
label. Multiplying the lower bound by the known positive gain
factors of these labels tests eventual overshoot. These are lower
bounds only, so the existing upper estimates may still overcount.

From this directory, compile and replay.

~~~sh
scratch=$(mktemp -d)
cp hard-prefix-383/eight-residue.cpp "$scratch/project-cap4-menu.cpp"
patch "$scratch/project-cap4-menu.cpp" < leaf-prefix-383-q0-ninth524287-high-charge-menu.patch
c++ -O3 -std=c++20 "$scratch/project-cap4-menu.cpp" -lgmpxx -lgmp -o "$scratch/menu"
cp hard-prefix-383/eight-charge-deletion-capped.cpp "$scratch/eight-fixed-charge.cpp"
patch "$scratch/eight-fixed-charge.cpp" < leaf-prefix-383-q0-ninth524287-high-charge-fixed.patch
c++ -O3 -std=c++20 "$scratch/eight-fixed-charge.cpp" -lgmpxx -lgmp -o "$scratch/fixed"
export E11_OPTIONAL_LEAF_CHARGE=0
export E11_NONLEAF_POSITIVE_KIND=1
export E11_CHARGE_SCREEN_PARENTS=1
"$scratch/menu" e11-fermat 63 2000000 0 1 0 23 31 47 127 383 8191 524287
export E11_CHARGE_SHAPE=2
export E11_CHARGE_DELETION_BITS=57
export E11_CHARGED_NONLEAF_MAX_BITS=69
export E11_SECOND_CHARGED_MIN_BITS=65
for labels in 1048573,6291437 61,7995391,15990781,383778743; do
  E11_REQUIRED_CHARGED_SUBTREE="$labels" \
    "$scratch/fixed" e11-fermat 117 2400000 0 1 0 23 31 47 127 383 8191 524287
done
~~~

This first split leaves only the incomparable case with both charged
labels below \(2^{65}\).

## The sharper deadline below \(2^{59}\)

The same argument can use a wider shadow window and a lower floor for
the second charge. The [bit-59 menu](leaf-prefix-383-q0-ninth524287-high-charge-menu59.out)
has seven labels. Its [fixed-label replay](leaf-prefix-383-q0-ninth524287-high-charge-fixed61.out)
closes \([2^{61},2^{65})\). The
[bit-57 menu](leaf-prefix-383-q0-ninth524287-high-charge-menu57.out)
has fourteen labels. Its
[fixed-label replay](leaf-prefix-383-q0-ninth524287-high-charge-fixed59.out)
closes \([2^{59},2^{61})\). In each case the charge-deletion loss at the
lower endpoint plus \(2^{-117}\) is strictly below the relevant shadow
window's width. The upper endpoint comes from the preceding exclusion.
The other settings are unchanged except for the recorded node caps.

The [factor table](leaf-prefix-383-q0-ninth524287-high-charge-factors.json)
records the shifts as a dyadic valuation, a charge, and the ordinary
children. The [audit](leaf-prefix-383-q0-ninth524287-high-charge-audit.py)
checks the factor identities and menu coverage, and can replay all the
cases. This leaves only the incomparable case with both charged labels
below \(2^{59}\).

## The sharper deadline below \(2^{56}\)

At this stage the surviving charge \(p\) must itself be below \(2^{59}\),
by the previous exclusion. For the wider \((2-2^{-54},2)\) window the
[required-charge menu patch](leaf-prefix-383-q0-ninth524287-high-charge-menu-required.patch)
restricts the shadow to that cap and records a near-gap prefix only
after its positive nonleaf has appeared. An uncharged prefix inside
the window is still searched for an eligible charged continuation.
The [bit-54 menu](leaf-prefix-383-q0-ninth524287-high-charge-menu54.out)
has 34 labels. Its [fixed-label replay](leaf-prefix-383-q0-ninth524287-high-charge-fixed56.out)
closes \([2^{56},2^{59})\). Thus the incomparable case requires both
charged nonleaves to be below \(2^{56}\). Arbitrary later neutral
leaves are allowed throughout.

Build the required-charge menu by copying the patched menu source
above, applying the additional patch, and compiling it as
`menu-required`. The audit replays all stages when passed the directory
containing `menu`, `menu-required`, and `fixed`.

## The sharper deadline below \(2^{52}\)

The preceding upper bound on the charges now permits the bit-50
shadow projection to require \(p<2^{56}\). Its
[menu](leaf-prefix-383-q0-ninth524287-high-charge-menu50.out) has
113 labels. Every corresponding
[fixed-label continuation](leaf-prefix-383-q0-ninth524287-high-charge-fixed52.out)
closes \([2^{52},2^{56})\). Thus every remaining incomparable
witness in this lane has both charged labels below \(2^{52}\).

For the bit-50 menu, compile a copy of the required-charge menu with
its sole constant shift-count 59 replaced by 56 in the definition
of the charged-label ceiling, and name it `menu-required56`.
The factor table and audit include this stage.

## The sharper deadline below \(2^{48}\)

The [bit-46 menu](leaf-prefix-383-q0-ninth524287-high-charge-menu46.out)
keeps the surviving charge below \(2^{52}\) and yields 279 labels.
Their [fixed-label replay](leaf-prefix-383-q0-ninth524287-high-charge-fixed48.out)
closes \([2^{48},2^{52})\). Thus every remaining incomparable
witness in the 524287 lane has both charged labels below \(2^{48}\).

For this stage compile the required-charge menu with shift-count 52
as its charged-label ceiling, and name it `menu-required52`. The
same audit verifies the factor and replay ledger.
