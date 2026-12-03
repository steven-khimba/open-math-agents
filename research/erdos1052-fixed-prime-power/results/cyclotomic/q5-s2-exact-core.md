# Exact core completion excludes q = 5, v₂(e) = 2 at w = 14, 15, 21

These three binary charges are impossible when the binary height is at least two and the core is in the positive-residue case of the [terminal classification](q5-s2-core-terminal-roots.md). The recurrence uses the whole core identity, includes every core exponent, and imposes no bound on the sizes of ordinary labels at the outset.

Write \(D=\lfloor\log_2(5^w)\rfloor\), so the core has dyadic span \(D\) and charge \(e-w\). For each possible subset of core seed terminals at most \(2^{20}\), first pay the whole forced subtrees below those terminals. They are separate components and so have no later ancestors. Discard conflicting subsets and those excluded by the strict gain ceiling or the [descendant-first charge bound](core-descendant-charge-spacing.md). Every remaining core exponent is at least 92 since \(e=4\) would give negative total core charge. The order tests require that exactly the selected low terminals divide \(5^e+1\). At \(w=21\) the default replay also uses the [mandatory binary labels](q5-frontier-paths.md#mandatory-binary-leaves-at-charge-21) \(7,127,199,499\), which are therefore unavailable to the core. The unrestricted replay reaches the same conclusion without that input.

## Exact recurrence

Insert the vertices of the unassigned components in increasing order. The children of the next vertex form a subset of the current open labels and their product is \(V\). If the new label has dyadic span \(b\) and charge \(j\), it is \(p=2^b5^jV-1\). The insertion replaces the chosen children by \(p\) and decreases the unspent span by \(b\). Labels already used in the fixed subtrees are unavailable. Interior core labels are \(1\pmod3\) and ordinary, so they differ from 5. The composite filter uses only necessary primality conditions and may retain pseudoprimes.

Let \(r\) be the remaining span, let \(P\) be the product of all current open and fixed terminal labels, and let \(E=w+J\), where \(J\) is the paid charge. The gain of the prefix is \(2^{D-r}5^{E-w}/P\). Divide the full required gain by this value and put \(S=2^{r+1}P\) and \(Q=5^E\). If \(p\) is the next actual label, then
\[
 \frac{S}{Q}=(1+5^{-e})\prod_{u\text{ omitted}}(1+1/u)
 \le (1+1/p)^{r+1} .
\]
There are at most \(r\) omitted labels, all at least \(p\). Each lies below a seed terminal dividing \((5^e+1)/2\), so \(5^e>p\). In an actual state \(S-Q>0\). For \(p>r+1\), Bernoulli's inequality yields \((1+1/p)^{r+1}\le 1/(1-(r+1)/p)\). Therefore in all cases
\[
 p\le\left\lfloor\frac{(r+1)S}{S-Q}\right\rfloor.
\]
This finite bound enumerates all possible child subsets, spans and charges for a nonfinal insertion. The earlier inserted vertices are downward-closed among the selected components, so the descendant-first charge bound with at most \(r\) additional charged vertices gives a safe upper bound on the final exponent from any state. Prune if no positive odd multiple of four times the product of the selected odd orders lies between the known exponent lower bound and this upper bound.

For a final insertion \(b=r\), the exact seed equation is \(2(P/V)(2^r5^jV-1)=5^{E+j}+1\). Equivalently
\[
 5^j(S-Q)=2(P/V)+1.
\]
The quotient must be an integral nonnegative power of 5. The resulting exponent is required to have two-adic valuation two, obey the forbidden-divisor constraints, and give precisely the selected small terminal orders. The new label and all other variable terminals must exceed \(2^{20}\) and be \(1\pmod{24}\). These conditions are necessary for any completion, and the search rejects every branch on the three stated lanes.

## Replay

Run `python3 results/cyclotomic/check_q5_s2_exact_core.py` from the repository root. No optional numerical tail pruning is needed. The three counts below are exact.

| Binary charge | Compatible low-terminal subsets | States | Completions |
| --- | ---: | ---: | ---: |
| 14 | 9 | 5,152 | 0 |
| 15 | 5 | 16,306 | 0 |
| 21 | 10 | 54,592 | 0 |

The independent `--no-binary 21` replay visits 3,679,212 states and also has no completion. [Source](check_q5_s2_exact_core.py) · [Default output](q5-s2-exact-core.out)

## Projected cut input

The recurrence can also receive a list of necessary core cuts from [the projected-cut computation](check_q5_projected_core_cuts.py). At a projected cutoff, a core forest factor is specified by its ordinary terminal roots below the cutoff and by its open roots. The latter must acquire parents. The replay verifies that all necessary terminal cases have reported their completed counts. For each B20 terminal subset, its roots below the projected cutoff must agree with the reported fixed roots. Each already paid B20 subtree contributes its visible frontier, found by taking the maximal labels of that subtree below the projected cutoff. Any remaining open roots are paid together with their full subtrees, without being designated fixed terminal roots. Their descendants are already known because children decrease strictly. The forward state then starts at the projected cutoff, so no additional low labels can be inserted. The final insertion still checks the exact seed equation. This input mode does not turn a surviving projection into a full core completion.

The optional tail mode strengthens the search bounds. The single next gain must be strictly less than \(S/Q\), so its prime lies strictly above \(Q/(S-Q)\). From each current open root any first future supplier must exceed this lower cutoff and must have the form \(mp-1\) with \(m\equiv2\pmod6\). The tested necessary primality conditions can safely raise that minimum. Every remaining label lies on an upward path from such a supplier or from a new ordinary leaf. The gain along a path starting at \(p\) is at most \(1+2/(p-1)\). All candidate leaf gains are summed through a finite sieve and bounded beyond it by geometric series in the allowed shifts and charges. Summing upper-rounded path excesses yields a reciprocal product bound on the omitted gain. The three closed lanes above use the simpler default recurrence.
