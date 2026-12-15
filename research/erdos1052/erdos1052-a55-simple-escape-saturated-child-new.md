# The saved-head simple escape closes one level later

The saved-head audit found a genuine exponent-one row `Q` which consumes the
only spare dyadic unit of the closest `a=55` continuation.  This note follows
that hypothetical row one level further.  Its child is support-saturated, its
complete next-row interval contains exactly three candidates, and the audited
generic primitive-order rule eliminates all three.

This is a read-only exclusion of one hypothetical child branch.  The row `Q`
has not been appended to the real branch, no production log or cache was
changed, and neither this child exclusion nor its parent is a unitary perfect
number.

## The saturated child

The audited simple row is the prime

\[
 Q=
 129284446779029990889963112167396830610988512413637152408478735565640839
 8105107568654289974056161234220715241603559902637
\]

with

\[
 Q+1=2\cdot3^{128}\cdot11^{55}\cdot29.
\]

The pinned acceptance path produces child state
`a680ba92b6c536baec935b9342ad0f3da831829db3b4d5a2ecb06f8302d7bfdd`.
Its remaining budget is 18 and its reduced denominator has exactly the 18
prime bases

\[
\begin{split}
 S=\{&3,11,29,59,227,331,683,2971,4999,5393,25391,49391,\\
     &41275621,48912491,7241830529,56089752671707511,\\
     &43566774524335144948371487,
       39170694337062518001758950746875173\}.
\end{split}
\]

Thus every remaining physical base is forced to be an element of `S`, and
every remaining row must have dyadic cost one.  There is no optional-base
slot.

## Complete next-row interval

The pinned `prepare_state` calculation has 18 required bases, budget 18 and
row limit 18.  Its required-only cursor terminates after 22 transitions and
yields exactly

\[
 3^{257},\qquad 29^{84},\qquad 227^{52}.              \tag{1}
\]

There is no smooth or other optional phase after this list.

The first candidate is already impossible: `257` is odd, so

\[
 v_2(3^{257}+1)=v_2(3+1)=2,
\]

but saturation permits cost one only.

For `29^84`, Bang--Zsigmondy forces an odd prime `r` in the successor with

\[
 \operatorname{ord}_r(29)=168.
\]

No base already used by the prefix and no member of `S-{29}` is congruent to
one modulo 168.  Therefore the mandatory primitive recipient is a new base,
which the saturated budget cannot accommodate.

Likewise `227^52` forces a recipient with

\[
 \operatorname{ord}_r(227)=104,
\]

and no available base is congruent to one modulo 104.  It too requires a
nineteenth future base.  Hence all candidates in (1) are impossible and the
hypothetical child is closed.

## Scope and replay

This result excludes the particular `Q` child of the closest saved
continuation.  It does not exclude every remaining simple candidate in that
parent continuation, the other pending work items, or the full `a=55` case.

[`erdos1052-a55-simple-escape-saturated-child-replay.py`](erdos1052-a55-simple-escape-saturated-child-replay.py)
hash-pins the hardened saved-head audit and the generic saturation module,
replays the 21,273-operation saved head, reconstructs `Q` and its child,
reconstructs every physical parent base from the accepted rows, proves that
the child adds exactly the new base and row `Q`, exhausts the child cursor
under a 64-transition cap, and verifies all three generic decisions with fresh
bounded PARI/GP primality checks.  It snapshots
the full branch bundle before and after the calculation to prove that the
offline analysis made no persistent change.
