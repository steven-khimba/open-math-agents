# Required-leaf core cuts at binary charges 18, 20, 23 and 24

A witness with repeated part \(5^{556}\) cannot have binary
charge 18, 20, 23 or 24. The previous global exclusions through
17, the Aurifeuillean exclusions at 19, 22 and 25, and the
unrestricted positive-core exclusion at 21 then give
\(w\ge26\) at every binary height.
[Exact verifier](check_q5_e556_anchor_core.py) · [Output at charges 18 and 20](q5-e556-anchor-core.out)

The [subsequent full charge-26 exclusion](q5-e556-w26-ownership.md) raises the bound to \(w\ge27\).

## Leaf ownership

The exact core gain is \(2/[R_w(1+5^{-556})]\), with
\(R_w=5^w/2^{\lfloor\log_2(5^w)\rfloor}\). Pay the
mandatory core subtree \(313\to157\to79\), which uses
six dyadic bits, supplies one 5, and has gain \(320/313\).
All other core components avoid its leaf 79. If the
core lacks ordinary 3, its ordinary vertices are positive
modulo 3. Cover each such forest by upward paths from
ordinary leaves, with the finite refined path caps and
the sieved omitted-leaf tail at cutoff \(2^{14}\).
[Positive-residue path bound](q5-e556-positive-low-lanes.md)

At charge 18 the core gain is below \(4/3\), so ordinary
3 is absent there. Leaf 7 alone would overshoot after
paying the fixed subtree. With 7 forbidden, omitting
either 19 or 31 makes the positive path cap smaller
than the required gain. Thus 19 and 31 belong to
the core. This argument applies also to the previously
unresolved height-one case.
[Prior height-one restriction](q5-e556-height-one-charge18.md)

At charge 20, a positive core must contain 7, 19, and 31,
because forbidding any one of them makes the path cap
too small. The other possibility has ordinary 3 in the
core. This can only arise at binary height one: for
odd \(a\) the binary seed supplies 3, and for \(4\mid a\)
the binary seed is \(2\bmod3\) and 5-free, so an
ordinary binary root supplies 3.

At binary height one the two inherited Aurifeuillean
packets from a prime index \(\ell\ge1523\) have positive
adjusted charges and contain no ordinary 3 in this
case. The exact two-packet comparison leaves unordered
pairs \((1,19),(4,16),(7,13),(10,10)\). For each unequal
pair, its first entry requires leaf 7 because the
positive path cap without 7 or 79 is too small.
The second then requires 19 by the cap excluding
7, 19, and 79. For \((10,10)\), if neither packet had
7, both would need 19, contradicting distinct
ordinary suppliers. Once one packet owns 7, the
other again requires 19. Thus in the mixed-residue
core case, 7 and 19 are both unavailable to the core.
[Aurifeuillean adjusted gains](q5-e556-aurifeuillean-lanes.md)

## Exact core cut and continuation

The primitive odd seed factor \(P=(5^{556}+1)/626\)
is composite. Its prime divisors are \(1\bmod1112\),
and an exact progression sweep shows all exceed
\(2^{20}\). Thus at least two terminal vertices remain
above the cut \(Y=2^{14}\). They reserve two dyadic bits
and their gains are at most \((1+2^{-20})^2\).
[Primitive root order](q5-e556-primitive-components.md)

Enumerate every eligible complete ordinary subtree
rooted below \(Y\), allowing ordinary 3 and negative
residues in the mixed case. Two subtrees share a vertex
exactly when they share an ordinary leaf, since their
complete descendants are forced. Record their leaf
masks, dyadic costs, charge, and exact gain.
At each step branch on the least remaining leaf:
skip it if optional, or insert one eligible subtree
containing it with a mask disjoint from those already
used. Required leaves cannot be skipped.

For active mask \(M\) and dyadic budget \(b\), compute
the largest possible additional cut gain by the same
recurrence on \((M,b)\), retaining the required leaves,
reserving the two terminal bits, and relaxing charge.
A branch with paid gain \(g\) and this maximal gain
\(K\) may be rejected if
\[
 gK(1+2^{-20})^2(1+1/Y)^{b-2}<U,
\]
where \(U\) is the exact target after the fixed subtree.
The bound counts the full current span for paths above
the cutoff, so spending some span inside the cut only
improves it. The exact continuation for each relaxed
cut is the same finite next-label recurrence used at
lower binary charges. It permits arbitrary remaining
vertices and checks the exact gain, terminal roots,
remaining span and total 5-charge.
[Exact continuation](q5-e556-minimum-binary-charge.md)

| Binary charge | Core case | Cut states | Relaxed cuts | Exact continuation states |
|---:|:---|---:|---:|---:|
| 18 | Positive residues | 32,309 | 2,091 | 131,296 |
| 20 | Positive residues | 24,165 | 861 | 45,628 |
| 20 | Contains ordinary 3 | 76,835 | 7,153 | 750,672 |

All rows have zero completions. At charge 21 the full
core gain is below \(4/3\), so the unrestricted exact
positive-core replay applies with no assumptions about
which labels occur on the binary side.
[Unrestricted positive-core exclusion at w = 21](q5-s2-exact-core.md)

## Charge 23

At charge 23 the positive core gain is too small, so every
surviving witness has ordinary 3 in the core. The binary
packet analysis forces leaves 7, 19 and 31 on the binary
side, forces supplier 11 for core 3, and rules out 43 in the
core. At the cut, require leaf 3 and allow ordinary vertices
with positive residue modulo 3, together with 3 and 11.
Since 11 is below the cutoff and must be present in the
same subtree as 3, a singleton subtree with root 3 is
excluded. As in the preceding cases, the fixed component
and its three labels have already been paid.
[Binary and core ownership at charge 23](q5-e556-w23-ownership.md)

The exact continuation adds two necessary tests. First,
the known supplier of 3 has already been paid, so every
omitted ordinary label is positive modulo 3. Cover omitted
vertices by upward paths from fresh leaves above the
minimum next label and from open cut roots. Use the
sieved positive-leaf reciprocal sum for fresh paths.
For an open root \(p\), the first future parent has the
form \(Mp-1\). Its even multiplier satisfies
\(M\equiv2\pmod6\) if \(p\equiv1\pmod3\) and
\(M\equiv4\pmod6\) if \(p\equiv2\pmod3\).
Skip up to eight candidates proved composite by a
small-prime division or Fermat witness. If the first
permitted label is at least \(v\), the reciprocal sum
along the path is at most \(2/(v-1)\). Sum the rounded
bounds upward, allowing overlaps. If the exact required
gain is \(G\) then the sum of omitted reciprocals must
be at least \(1-1/G\). Second, the descendant-first
bound starting at the paid exponent gives an upper
bound on the final exponent by allowing one charged
vertex per remaining span bit. Reject if this upper
bound is below 556.
[Positive-leaf tail](q5-s2-exact-core.md) · [Descendant-first charge bound](core-descendant-charge-spacing.md)

The exact replay visits 41,018 cut states and 6,765
relaxed cuts. The continuation visits 6,472,273 states
with zero completions. Run the verifier with `--charge23`
to replay this row.
[Exact output at charge 23](q5-e556-anchor-core-charge23.out)

## Charge 24

The same exact cut excludes \(w=24\). The core gain is below
\(4/3\), so all core labels are positive modulo 3. Increasing
the refined path bound to depth four gives a cap without 7
which is smaller than the required gain. Thus 7 is in the
core. Its gain together with 19 and the fixed core subtree
would exceed the target, so 19 is outside the core.

The longer check with 7 required and 19 and 79 forbidden
visits 19,639 cut states, of which 4,744 relaxed cuts enter
the finite continuation. It visits 8,735,192 continuation
states and finds no completion. Run the same verifier with
`--charge24` to replay it.
[Exact output at charge 24](q5-e556-anchor-core-charge24.out)
