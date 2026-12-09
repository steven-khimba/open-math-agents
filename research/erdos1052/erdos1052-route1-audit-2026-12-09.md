# Route-1 monotone-potential audit (2026-12-09)

Scope: `erdos-1052-route1-monotone-potential.md` (in the workspace notes
directory, not this repo).  Method: rebuild the dependency graphs of the five
known unitary perfect numbers exactly and re-evaluate the potential
`Phi_0(p,e) = e/(p-1)` on every edge.

## Verified

- Edge sets match the note's table exactly (odd part only):
  - `6`: none; `60`: `5->3`; `90`: `3^2->5`, `5->3`;
  - `87360`: `5->3`, `13->7`;
  - Wall's fifth: ten edges, containing the 4-cycle
    `5^4 -> 313 -> 157 -> 79 -> 5^4`.
- `90` contains the directed 2-cycle and Wall's number the 4-cycle, so no
  vertex-local potential can be monotone along *some* outgoing edge at every
  non-sink vertex (Theorem 3.1).  Correct.
- The two edges where `Phi_0` fails to increase are exactly
  `3^2 -> 5` (`Phi_0 = 1` vs `1/4`) and `5^4 -> 313` (`1` vs `1/312`),
  matching the note.  Both sources have exponent at least two, consistent
  with the proved claim that every edge whose source has `e = 1` increases.

## Count discrepancy

The note's section 4 says "16 edges in total" and "14 of the 16 edges" are
increasing for `Phi_0`.  Its own section 2 table lists 15 edges
(0+1+2+2+10), and the exact replay gives 15 edges with 13 strictly
increasing and 2 failing.  The single extra edge appears to be double
counted.  The conclusion (the two named failures, and monotonicity on all
`e = 1` sources) is unaffected.

## Verdict

The note's substantive claims hold exactly; its edge count is off by one.
