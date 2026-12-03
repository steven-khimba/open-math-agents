# Eighth-leaf continuation in the \(3^{11}\) Fermat branch

The [seventh-leaf split](leaf-prefix-seventh.md) starts from exact
projections. The same projection works after prescribing the seventh
leaf. Delete the paths starting at every later leaf. A gain gap for
the remaining forest gives an upper bound for the eighth leaf by the
same reciprocal-mass inequality. All the prescribed leaves are kept,
unused charge is permitted, and early branching is optional in the
projection.

The eighth-leaf ledger tests each available option as a prescribed
label while allowing an arbitrary number of later leaves. To prove
that a first-seven prefix is impossible, the audit requires both a
completed projection and an exclusion for every resulting eighth
label. It leaves capped and untested options open.

The saved audit bounds 19 eighth-leaf menus and excludes 181 individual
options. Eight menus close in full. They are distinct from the first
112 direct seventh-leaf exclusions and from the 23 options in the
separately closed \((31,47,127,191)\) prefix. Thus 25 of the original
168 first-seven prefixes remained at this stage. Further audits close
\((23,31,47,191,383)\), \((23,31,127,383,131071)\), and
\((23,31,47,71,127)\). The first and third exclusions finish their
entire first-six prefixes. This leaves 22 first-seven prefixes across
six first-six prefixes.
[First closure](leaf-prefix-focused.md) · [Second closure](hard-prefix-383/README.md) ·
[Third closure](leaf-prefix-shards-47-71-127.out)

For the third closure, the corrected neutral-parent checker completes
all twelve depth-fifteen shards in 17,868,445 nodes. Its census is
57,121 calls at depth fifteen. Replay the saved partition with the
checker from the [focused replay](leaf-prefix-focused.md).

~~~sh
python3 leaf-prefix-event-shard-audit.py leaf-prefix-shards-47-71-127.out \
  --prefix 23 31 47 71 127 --checker ./deep-second-parent
~~~

A later [combined audit](leaf-prefix-residual-audit.py) incorporates the
completed partitions for seventh labels 6143 and 8191 of
\((31,47,127,383)\), the [exact-charge replays](leaf-prefix-optional-charge.md),
and the nested exclusion of seventh label 1151 for
\((23,31,127,383)\). The [remaining list](leaf-prefix-residual.out)
records the current result of those audits.

[Exact-seven projections](leaf-prefix-exact-seven.out) ·
[Eighth-leaf menu](leaf-prefix-eighth-menu.out) ·
[Continuation output](leaf-prefix-eighth-continuations.out) ·
[Retries](leaf-prefix-eighth-retry.out)

Apply each of the [projection patch](leaf-prefix-exact-seven.patch) and
[continuation patch](leaf-prefix-deep.patch) to a fresh copy of the
seventh-leaf checker source. Compile those copies as `projection` and
`deep`. The audit can optionally replay the successful entries in
addition to recomputing the menus and checking the recorded coverage.

~~~sh
python3 leaf-prefix-eighth-audit.py --projection ./projection --checker ./deep
~~~
