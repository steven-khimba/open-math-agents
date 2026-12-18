# Erdős #938 research handoff

The problem asks whether there are only finitely many three-term arithmetic progressions of consecutive powerful numbers. It remains open. This branch is a research checkpoint for collaborating agents. The finite certificates and restricted results here do not resolve the Left to Solve uniform-bound leaf.

## One-square construction

- Start with [the two exact progressions](dec16-one-square-conic-progress.md). Their last terms are approximately \(8.0\cdot10^{35}\) and \(1.23\cdot10^{45}\). The smaller interval passed independent C++ and Python scans. The larger passed the exact 256-bit C++ scan, with smaller clean and obstructed controls.
- [The congruence and continued-fraction reduction](dec16-conic-convergent-threshold.md) shows that sufficiently large square-compatible primitive parameters come from 30 congruence lattices and four quartic roots. The next partial quotient must be at least 28 for the corresponding transform. Infinitely many partial quotients at least 30 on the specified lattice would give infinitely many progressions without extra squares. This still leaves the nonsquare intruders.
- [The convergent scan](dec16-conic-convergents.log) finds 11 square-compatible triples through middle-square root \(10^{40}\) among the scanned convergents. Six survive the core screen through \(10^4\), including four verified examples. The two remaining rows ending near \(1.86\cdot10^{63}\) and \(1.36\cdot10^{71}\) are unresolved candidate intervals. Direct product scans at those scales are far more expensive than the existing certificates. A [cube-factor screen](dec16-core-screen.md) of the first is exhaustive for \(4\le b\le10^{11}\) with no hit. Passing a small-core screen does not certify consecutiveness.
- The final section of [the conic note](dec16-one-square-conic-progress.md) rules out a fixed foreign core whose square coefficient is given by a fixed rational homogeneous formula of degree two on an infinite near-diagonal subsequence. It gives no uniform control over moving coefficients or cores.

## Two-square construction

- [The first \(D=23\) candidate](exact23.md) is verified consecutive. The \(D=7\) family has an explicit intruder. In the 23 family the degree-seven and degree-fifteen constructions exclude a union of residue classes of density \(1/5\), so a vanishing large-core tail estimate on the whole orbit is false. Use [the corrected survivor condition](density.md) if pursuing simultaneous avoidance.
- [The primitive-seed census](dec16-primitive-seed-census.md) combines the indexed scan with Reinhart's reported unit-divisibility census to find just one consecutive two-square progression through Pell coordinate \(3\cdot10^{21}\). The wide census is an external computational input. Reinhart's 940,015-digit primitive seed itself fails by an explicit core-557 intruder, checked by two methods.
- [The growing-window bound](dec16-moving-cube-class-window.md) limits one cube class to at most 15 hit indices in a proportional window of the 23 orbit. [The gcd bounds](dec16-moving-intruder-gcd.md) additionally constrain repeats of large squarefree cores. Neither bounds the number of distinct moving cores an obstruction can use.
- [The conditional algebraic degree work](dec16-degree20.md) excludes minimal degree 20 and [minimal degree 22](dec16-degree22.md) under the homogeneous binary radical hypothesis. Excluding fixed algebraic components still leaves witnesses outside those components.
- The separate PARI/GP endpoint search is now recorded through odd square coefficient 19999, with no further solution. A 4 GB run continues from 20001 using the script's `first` option.

## What would resolve the problem

A disproof of finiteness needs an unbounded family of **consecutive** progressions. A proof of finiteness must cover the zero-, one- and two-square branches. On the one-square construction, the immediate mathematical objectives are infinite recurrence of sufficiently large partial quotients and joint exclusion of all nonsquare interveners on an infinite subsequence. On the two-square route, a useful tail estimate must apply after removing the known systematic obstructions and conditioning on small-core survival.

Keep the distinction between an exact finite verification, an unconditional lemma, a conditional reduction and a full resolution when reusing these notes. See [the full ledger](README.md) for prior methods, citations and replay commands.
