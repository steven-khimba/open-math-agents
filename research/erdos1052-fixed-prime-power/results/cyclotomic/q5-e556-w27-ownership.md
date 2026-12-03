# Necessary ownership at binary charge 27 and e = 556

At binary charge \(w=27\), a witness with repeated part
\(5^{556}\) must have \(a=2\ell\) for a prime \(\ell\ge1523\).
Its core contains 7 and 31 and omits 19. Its binary
forest contains ordinary 3 with supplier 11. Its
regular packet contains 19 and 37. In the first pair below,
the packet containing 3 has exactly one of 43 and 109. The possible pairs of
adjusted charges, with the packet containing 3 last,
are \((19,8),(16,11)\).
[Verifier](check_q5_e556_w27_ownership.py) · [Output](q5-e556-w27-ownership.out)

The full core gain is below \(4/3\), so the core is
positive modulo 3. Without 7 the positive path cap is
too small. Ordinary 3 must occur somewhere, since
otherwise the positive path cap for the entire forest
is too small. It therefore belongs to the binary forest.
Use the previously verified lower bound \(a\ge613\),
which follows from the odd, height-one, and Fermat
factor screens at the respective heights.
[Odd-exponent screen](q5-odd-binary-prime-screen.md) · [Height-one screen](q5-t1-prime-factors.md) · [Fermat height screen](q5-binary-fermat-heights.out)

Suppose 19 were also in the core. It and 7 would be
unavailable to the binary side, as is 79 from the
fixed core subtree. The cap for the whole binary
gain when 3 is isolated is below the required gain.
If 3 has an ordinary supplier \(s\), the cap using
the path from 3 and the remaining positive paths
is also too small for \(s\ge17\) in this case.
The only smaller possible supplier is 11.
Its first possible positive parent is 43 or a
label at least 109. The refined cap starting at
43 and the doubling bound at 109 exclude this
last case as well. Thus 19 is outside the core.

If the core also omitted 31, use the path from 7
and the positive paths from other permitted leaves.
The first possible parent of 7 is at least 139:
13 would overshoot the full gain together with 7
and the fixed component, 55 is composite, and
97 has \(7^2\) in its shift. The resulting gain cap
is below the target, so 31 belongs to the core.

With 7 and 31 outside the binary forest, the gain
cap is too small if 3 is isolated or its supplier
is at least 23. The supplier cannot be 17 because
its shift contains \(3^2\); thus it is 11. At binary
height at least two the supplier would be the
large terminal of the Fermat seed, which excludes
that case. An odd binary exponent would give an
isolated 3. Hence the binary height is one.

For a prime divisor \(\ell\ge1523\) of the odd part,
the first two adjusted Aurifeuillean packets require
too much gain for 3 to lie outside both of them.
Allowing 3 in one packet and using the other packet's
positive path cap without \(7,31,79\) leaves
\((25,2),(22,5),(19,8),(16,11)\). Each pair saturates
the charge budget and has no dyadic carry, so the
odd part is \(\ell\) by the earlier charge-saturation
argument. The regular packet needs 19 because
its gain exceeds the cap without \(7,19,31,79\).
This leaves no such leaf in the packet containing
3; the gain cap using supplier 11 then excludes
adjusted charge 2. This leaves the three pairs tested below.
[Charge saturation](q5-e556-height-one-charge18.md#the-odd-part-must-be-prime)

## Excluding adjusted charge five in the packet containing 3

The pair \((22,5)\) would require the gain of the
packet containing 3 to lie within its very narrow
normalized interval about \(R_5=5^5/2^{11}\).
Its ancestors above supplier 11 are positive modulo 3.
If 43 is absent, any first parent of 11 is at least 109.
The cap from that path and the other permitted positive
paths falls below the required gain. Thus 43 is in the
packet along with its forced descendants 11 and 3.

At cutoff \(2^{18}\), enumerate complete ordinary
subtrees, forbidding the labels 7, 19, 31, 79, 157
and 313 already assigned to the other packet or the
core. Allow only 3 and 11 as nonpositive residues
modulo 3. Retain a possible subtree only if its
gain together with the missing members of
\(\{3,11,43\}\) does not exceed the allowed gain.
There are 143 such subtrees. In decreasing root
order, bound each upward path by its first local
factor times the largest path cap of an eligible
parent, allowing also the doubling bound at the
first permitted parent beyond the cutoff. The
first parent beyond the cutoff has the usual
multiplier \(2\bmod6\) for any positive root.

Cover the packet by the known component
\(\{3,11,43\}\), its possible upward path, and the
paths from all other permitted leaves. Overlap
can only increase the cap. The exact product
of the caps and the generic fresh-leaf tail
is below the lower endpoint of the demanded
gain interval, excluding adjusted charge 5.
[Exact path-cap verifier](check_q5_e556_w27_charge5.py) · [Output](q5-e556-w27-charge5.out)

## Conditional ownership in the two remaining pairs

For both pairs the regular packet owns 19. Refine the positive
path cap by enumerating the complete gain-admissible subtrees
through \(2^{18}\) for each proposed set of excluded labels.
When a vertex is excluded, discard every subtree containing it.
When a label is required, a subtree containing other labels
must fit within the exact gain together with that required
label. The path cap then takes the best eligible next parent
or the first permissible parent beyond the cutoff. The upper
gain sums the paths from all possible leaves, with the
fresh-leaf tail beyond the cutoff.

For \((16,11)\) the regular packet cannot omit 37, and it
cannot omit both 127 and 199. Thus a core containing both
127 and 199 rules out this pair.

For \((19,8)\), suppose the regular packet lacks 37. The
positive path cap is too small if it also lacks either 127 or
199, so it contains both. The core cap without 127, 199 and
61 is too small, so 61 is in the core. The special packet has
3 and 11 with leaves \(7,19,31,79,127,199\) unavailable.
If 43 is absent, its first parent of 11 is 109 or a label
at least 241. The refined cap for the first case and the
doubling bound for the second give too little gain. Thus
43 is in the special packet.

If instead the core contains both 127 and 199, the same
bounds force \((19,8)\) with 37 in the regular packet and
43 in the special packet. In this pattern, 127 and 199 are
ineligible in either binary packet even without assuming
core ownership: either label would overshoot the regular
gain with 19 and 37, and would overshoot the special gain
with 3, 11 and 43.
[Exact ownership verifier](check_q5_e556_w27_conditional_ownership.py) · [Output](q5-e556-w27-conditional-ownership.out)

## Closed core ownership cells

The complete core cut at \(2^{14}\), with 7 and 31 required and
19 and 79 forbidden, has 775,506 states and 124,665 relaxed
cuts. From this cut, select the states containing each of the
listed required sets. Selection uses the full support of each
complete subtree, so a required label may be below a cut root.
Run the fixed-core continuation on every selected state,
retaining the exact remaining span, charge, frontier and gain.

| Required core labels | Selected cuts | Continuation states | Completions |
|:---|---:|---:|---:|
| 61, 223 | 3,459 | 9,410,951 | 0 |
| 61, 139 | 3,080 | 17,901,982 | 0 |
| 127, 139, 199, 277, 499 | 189 | 2,799,228 | 0 |

Thus none of these required sets can occur in the core, in either
remaining binary pair. Use the catalog mode of the verifier for
the unconditioned inventory of low ownership patterns. The
three sets are the corresponding replay modes.
Other core cells remain open.
[Cut generator and verifier](check_q5_e556_w27_core_cells.py) · [Conditional continuation output](q5-e556-w27-core-cells.out)

## The last forced low binary labels

The core catalogue has 23 possible signatures on the
tracked low labels. Every signature that contains 61
and omits 127, 199, 139 and 223 contains 499. The first
two closed cells above therefore imply that a core
with 61 and without 127 or 199 must contain 499.

Now suppose the regular packet at \((19,8)\) lacked
37. The earlier conditional cap shows it would own
both 127 and 199, so the core would contain 61 and
therefore 499. Use the refined regular path cap again,
this time paying leaves 19, 127 and 199 and forbidding
both 37 and 499. The resulting upper gain is below
the lower endpoint of the regular packet's gain
interval. Thus 37 is mandatory in both remaining pairs.

In \((19,8)\), suppose the packet containing 3 lacked
both 43 and 109. With 37 now unavailable from the
regular packet, the mixed path bound forces all of
127, 199 and 499 into the packet containing 3.
Here the first upward multiplier on 11 is \(4\bmod6\);
above it the positive-residue bound uses \(2\bmod6\).
But with 127 and 199 unavailable to the core the
earlier core cap forces 61, and the closed cells
then force core 499. This contradiction proves
that the packet containing 3 has 43 or 109. It
cannot have both because their shifts would supply
11 twice.
[Final ownership verifier](check_q5_e556_w27_conditional_ownership.py)


If the special packet's parent of 11 is 109, pay 3, 11 and 109
and use the mixed cap on the remaining support. It forces at
least one of 127 and 199. If one of the two is absent, it also
forces 499. If 127 is absent, it forces 1249 as well.

For \((16,11)\), the gain of \(\{3,11\}\) together with any
further label at most 2251 is above the allowed special gain.
Thus no other ordinary label through that cutoff can belong to
the special packet.
[Exact ownership checks](check_q5_e556_w27_conditional_ownership.py)

## The charge pair (16,11)

Pay the regular labels 19 and 37 and exclude 73 from the
cutoff-\(2^{18}\) path cap. The exact upper bound is below
\(R_{16}/(1+2^{-760})\). Thus the regular packet contains
73, and the shifts \(74=2\cdot37\), \(38=2\cdot19\) and
\(20=4\cdot5\) give its compulsory chain.

The same packet must contain at least two of
\(\{127,199,499\}\). It already requires at least one of
127 and 199. If 127 is absent, repeat the path cap with
the chain paid and both 127 and 499 forbidden. This
excludes absence of 499. If 199 is absent, assume 499
is also absent and do the complete regular cut at
\(2^{16}\). Require leaves 19 and 127 and require the
subtree containing 19 to contain 73. Both assignments
of the divided-by-five Aurifeuillean factor give zero
admissible cuts, in 403 and 194 states respectively.
If 127 and 199 are both present, any additional
regular label at most 7245 already overshoots the gain.

Now the core contains at most one of the three marked
labels. Every catalogued core signature with none of
them belongs to one of the two previously excluded
cells containing 61 and either 139 or 223. For core
signatures with exactly one marker, the remaining
catalogue always gives 61 and therefore excludes 139
and 223. The other two markers must belong to the
regular packet. The exact cut counts for the three
core markers 127, 199 and 499 are respectively
6365, 17084 and 4231.

The marker 499 is impossible. Retain the 4231 core
cuts containing both 61 and 499 and excluding
127, 139, 199 and 223. The same fixed-core continuation
uses the certified bound \(p>2^{36}\) for each primitive
terminal to bound the gain on unpaid terminal vertices.
It reports zero completions in 11,347,590 states.
The remaining core has 61 with either 127 or 199
in this charge pair.

[Regular packet verifier](check_q5_e556_w27_charge16.py) · [Output](q5-e556-w27-charge16.out) · [Core continuation verifier, mode charge16-core499](check_q5_e556_w27_core_cells.py) · [Continuation output](q5-e556-w27-charge16-core499.out) · [Primitive terminal cutoff proof and replay](q5-e556-primitive-components.md#small-root-and-component-obstructions)

The core continuation is independent of the binary split.
Consequently every surviving charge-27 core contains 127
or 199. Indeed, when both are missing the catalogue and
the previously closed cells require the now-excluded
61-and-499 core. At \((19,8)\) with special label 109,
that special packet must own at least one of 127 and
199, so it owns exactly one and the core owns the other.
The missing marker forces special ownership of 499.
The core catalogue then requires 61 and excludes 139 and
223. Thus this split with special 109 has the same two
remaining core cells as \((16,11)\). When special 109
owns 199 it also owns 1249, so that label is unavailable
in the core-127 cell for this split.

For the special packet at adjusted charge 11, repeat
the complete cut at \(2^{15}\) with a bit for the
required 3–11 component, the available positive
leaves, and the remaining local 5-charge. The only
nonpositive labels allowed are 3 and 11. Cover the
omitted support by the fresh-leaf tail and a doubling
tail of \(2/2^{15}\) for each cut root. The necessary
cuts give only 2749, 7039 and 17599 as first parents
of 11 below the cutoff. The two local charge budgets
11 and 10 take 495,907 and 330,199 states. None of
these three labels can be a terminal of the packet.
Such a terminal has order \(4\ell\) for 2, whereas
\(2749-1=4\cdot3\cdot229\), \(7039\) and \(17599\) are
both \(3\bmod 4\), and \(\ell\ge1523\).
[Special packet cut verifier](check_q5_e556_w27_charge11.py) · [Output](q5-e556-w27-charge11.out)

For \((19,8)\), project the regular packet at \(2^{16}\),
requiring 19 and requiring its subtree to contain 37.
Both assignments of the divided-by-five factor together
give 669 distinct low-leaf sets, with 25 inclusion-minimal
sets. Every one requires a regular leaf among 499, 1249
and 1279. Compare these sets to the core's support below
\(2^{14}\), after imposing the four closed core cells.
A core cut that intersects every minimal leaf set is
impossible by disjointness. This removes 16,119 of the
113,706 otherwise remaining core cuts for \((19,8)\).
The test deliberately ignores core labels above \(2^{14}\)
and hence is a necessary screen.
[Regular packet and core projection verifier](check_q5_e556_w27_charge19.py) · [Output](q5-e556-w27-charge19.out)
