# Charged starts with compatible descendant trees

This sharpens the [isolated-3 charge cap](isolated-three-charge-cap.md)
for the binary branch at \(a=2^t m\), with \(m\) odd, \(t\ge2\),
and the repeated prime \(q\) absent from the binary seed. It still
allows arbitrary forks, width, depth and odd part \(m\). The algebraic
deletion of the terminal that supplies ordinary \(3\) and the
lower gain bound after deletion are unchanged.

## Bounding paths that start at charged vertices

As in the original cap, cover the forest by paths starting at
neutral leaves or at positively charged vertices. Stop each path
before it reaches a further charged vertex. In the resulting
isolated-3 forest, every label other than \(3\) is \(1\bmod3\).
Consequently, a neutral unary supplier of \(p>3\) has label
\(2^b p-1\) with \(b\) odd. The alternatives with multipliers
below 14 are therefore 2 and 8. A fork has at least one other
ordinary child, whose label is at least 7, so its multiplier is
at least 14. For any continuation starting at a label at least
\(14p-1\), the path factor is at most \(1+2/(14p-2)\).

At a root of the recursion use \((p+1)/p\) for its own factor.
Multiply by the maximum of the two recursively bounded continuations
at \(2p-1,8p-1\) and the generic tail at \(14p-1\). An explicit
candidate can be dropped if it is \(q\), would spend more charge,
or has a certified proper prime divisor. A path that terminates
at its current label also satisfies this bound. Six levels of this
recursion are enough for the replay, with the original telescoping
cap \((p+1)/(p-1)\) at the leaves of the recursion. The same
refinement is applied to neutral starts \(7,31,127\); all other
neutral starts keep the original bounds.

## Compatibility and total charge

For the first 17 eligible charged labels, record each complete
forced descendant subtree including the label itself. When two
selected subtrees intersect, one selected root must be a descendant
of the other: any shared vertex has just one path toward its
suppliers. Further, selection of a charged vertex forces every
charged descendant in the 17-label prefix. Enumerate subsets
subject to these two necessary conditions and charge each chosen
vertex its actual valuation \(v_q(p+1)\). For each spent charge,
retain the largest product of the selected path caps.

With \(w\) possible charges and \(j\le w\) spent in the prefix,
there are at most \(w-j\) charged starts outside the prefix.
Their generic factors \((p+1)/(p-1)\) decrease in the label,
so take the product from the next \(w-j\) least eligible labels.
If the recorded eligible list runs out, use the generic cap at
one more than its largest label for each unrecorded factor.
This can only enlarge the bound. Taking the maximum over \(j\)
and multiplying by the neutral cap yields the full gain bound.

## Verified exclusions

For \(1\le w\le180\), the [exact replay](check_compatible_isolated_three_charge_cap.py)
certifies 163 high-height lanes, adding 54 lanes and lowering
77 existing height thresholds. A row \((q,w,t_0)\) excludes
every height \(t\ge t_0\) for which \(q\) is absent from the
binary seed. The full list is in the [replay output](compatible-isolated-three-charge-cap.out).

| Repeated prime | Excluded height lanes |
| ---: | ---: |
| 11 | 24 |
| 17 | 25 |
| 19 | 25 |
| 23 | 29 |
| 41 | 30 |
| 53 | 30 |

For example, \(q=53\) with \(w=26,37,48\) is excluded already
at \(t=3\). The cap does not cover the separate \(t=1\) branch
or the height at which the repeated prime can divide the seed.
