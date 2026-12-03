# Binary charge 34 needs at least nine charged core vertices

In the \(q=5,\ v_2(e)=2,\ w=34\) branch, the [eight-charge lower bound](q5-w34-charge-count.md) reduces the next case to exactly eight charged core vertices. Its low cut through \(2^{20}\) contains 79 and 199, with total charge three, and every low charge is at most eight. If the low cut contains \(k\ge5\) charged vertices, the [descendant-first estimate](core-descendant-charge-spacing.md) gives
\[
 e\le2^{8-k}(37+8(k-2))\le488.
\]
The [inherited-factor certificates](q5-s2-extra-core-orders.md) imply \(e\ge556\), so only \(k=3\) and \(k=4\) remain. The exact low-cut packing with a cap of four charged vertices yields 11 cuts with three low charges and 306 with four.

## Four low charges

The four remaining charges have an initial paid exponent at most \(37+2\cdot8=53\), hence \(e\le16\cdot53=848\). The inherited-factor congruence list in this interval allows only \(e=556,764,796\). If the least omitted charged vertex in label order had charge at most 16, a descendant-minimal charge of size at most 16 could be processed first. The remaining three charges could then at most double the paid exponent three times, giving \(e\le8(53+16)=552\). Thus every omitted charged vertex has label at least \(2\cdot5^{17}-1\). Enumerate only neutral vertices up to \(2^{32}\) and bound the higher paths by the same reciprocal inequalities as in the eight-charge proof.

## Three low charges

Five charged vertices remain and the initial paid exponent is at most 45. There is at most one omitted charged label below \(P=2\cdot5^{13}-1\). If there were two, take the first two in increasing order and prepay them. Each is of charge at most 12 and every charged descendant of either is paid before that vertex. Deleting the upward closures of the other three charges therefore leaves these two paid. The final exponent would be at most \(8(45+12+12)=552\), a contradiction.

Enumerate vertices below \(P\) with at most one positive charge. If that optional charge is inserted, four charges remain. With current paid exponent \(A\), any next descendant-minimal charge \(j\le\lceil556/8\rceil-A-1\) would imply \(e\le8(A+j)<556\). Increase the minimum possible charged label to \(2\cdot5^J-1\) with \(J=\max(13,\lceil556/8\rceil-A)\). The replay then searches only for neutral vertices up to the smaller of \(2^{36}\) and the new minimum charged label minus one. This cutoff can depend on the paid charge because the same lower bound holds after inserting any number of neutral vertices.

## Exact gain and tail bounds

The normalization is \(U=2^{r+1}P_F/[5^A(1+5^{-e})]\), with \(P_F\) the current terminal product. In the case with three low charges, use the exact rational interval obtained from \(1\le 1+5^{-e}\le1+5^{-556}\). In the case with four low charges, use the exact exponent in each of the three allowed cases. A candidate vertex must have individual gain less than the upper endpoint. All the remaining gain requires reciprocal sum at least one minus the reciprocal of the lower endpoint. As before, each path from an existing open label gives a geometric reciprocal cap. The smallest admissible parent is bounded using the ordinary multiplier congruence \(2\pmod6\), the charge threshold, and the primality filter. New neutral leaves use their sieved geometric tail. New leaves of charge at least \(J\) are bounded by \(5^{-(J-1)}\). When an optional smaller charged leaf can still occur above a cutoff \(L\), its single possible path adds at most \(2/L\). These bounds only enlarge the set of allowable continuations. Independently, the remaining span bounds the number of neutral vertices after reserving the remaining charged vertices and the parity cost.

There are no surviving continuations. With three low charges the replay visits 331 states. With four low charges it visits 1,153 states for each exponent. These cases exhaust exactly eight charged vertices. The lane with nine or more charged vertices remains open.

Run `python3 results/cyclotomic/check_q5_w34_nine_charges.py` from the repository root. [Source](check_q5_w34_nine_charges.py) · [Output](q5-w34-nine-charges.out)
