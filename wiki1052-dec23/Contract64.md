# A restriction on core boundary payments

Use [Layers64](Layers64.md) with t fixed, including its notation
s for the outgoing weight and u for the incoming weight of the
selected return. Under entropy equality,

    s=t   implies   u≤3t/2.

At the top the stronger conclusion s>t holds by Exclude63.
At a lower level two payments into the core can have unrelated bases.

Suppose s=t and u>3t/2. Use tH as the new unit. The exterior
path starts at a row of height 1+o(1), since z is a downward
payment filling that target. The sum of logs of all exterior
multipliers is o(H) by Layers64. Close the path with the integer
row W+T=V of height 2+o(1), with log T=o(H) and T odd. Its
extra incoming factor W/r has weight strictly below 1/2.

Here are the changes needed to apply [Exclude63](Exclude63.md).

* The single-position and two-position bounds of [Pair62](Pair62.md)
  hold at all exterior positions. The final degree pair at the
  core is (1,1). Its power ratio is just W/r, so it contributes
  exactly its extra weight and requires no common prime. The closing
  evaluation uses −T in place of −1, preserving the parity and
  negligible coefficient cost. Hence each exterior extra has weight
  at most 1/2 and any two together at most 15/16, up to o(1).
* The extras total 1+o(1). Every significant extra fills its source
  in the limit since it comes from below (or would otherwise fill
  its target). Unselected internal payments have negligible total
  by the T' divisibility in Layers64. At a diagonal cut just below
  1/2 at least 1/2−o(1) of the extras must start above the cut.
  The small-input estimate forces a payment of weight tending to
  1/2. It lands outside the core by the strict bound on W/r.
  It is unique by the two-position bound and the bound on W/r.
* Every row above the cut h of Layers64 is already selected.
  For good cuts in (1/2,1) the extras exhaust the entering
  budget. At heights tending to 1 a split outside the selection
  would cross an exhausted cut below 1. Thus the largest-parent
  trace of [Fork63](Fork63.md) works. It starts at the core,
  since every other multiplier on the selected cycle is negligible.
* In the composition sums of Fork63 replace the coefficient
  c_k for the last row by T c_k. The cycle defect called T in
  Fork63 is now T' of Layers64. The parity and subexponential
  bounds are unchanged. The quarter payment lands at an ordinary
  prime power, so the divisibility by that payment in the proof
  of K still holds. The appended output multiplier is even since
  the core output includes the binary factors.
* In Matching63 and Exclude63 all smaller matched input jumps
  need only be factors of the input product, even at the core.
  Their payments may terminate at different core rows.
  No further common prime is used. Physical output and input
  factors divide the unreduced boundary products, and the small
  defects follow by including all core rows in the abundance products.

This yields the same positive-series contradiction. The case
s=t and u≤3t/2 can place the quarter payment at the contracted
core where its actual prime base matters.
