# Erdős #938 research handoff

The problem asks whether there are only finitely many three-term arithmetic progressions of consecutive powerful numbers. It remains open. This branch is a research checkpoint for collaborating agents. The finite certificates and restricted results here do not resolve the Left to Solve uniform-bound leaf.

## One-square construction

- Start with [the two exact progressions](dec16-one-square-conic-progress.md). Their last terms are approximately \(8.0\cdot10^{35}\) and \(1.23\cdot10^{45}\). The smaller interval passed independent C++ and Python scans. The larger passed the exact 256-bit C++ scan, with smaller clean and obstructed controls.
- [The congruence and continued-fraction reduction](dec16-conic-convergent-threshold.md) shows that sufficiently large square-compatible primitive parameters come from 30 congruence lattices and four quartic roots. The next partial quotient must be at least 28 for the corresponding transform. Infinitely many partial quotients at least 30 on the specified lattice would give infinitely many progressions without extra squares. This still leaves the nonsquare intruders.
- [The convergent scan](dec16-conic-convergents.log) finds 11 square-compatible triples through middle-square root \(10^{40}\) among the scanned convergents. Six survive the core screen through \(10^4\), including four verified examples. The two remaining rows ending near \(1.86\cdot10^{63}\) and \(1.36\cdot10^{71}\) are unresolved candidate intervals. Direct product scans at those scales are far more expensive than the existing certificates. A [cube-factor screen](dec16-core-screen.md) of both is exhaustive for \(4\le b\le10^{11}\), and of the first for \(b<2\cdot10^{11}\), with no hit. Under abc the screen is exhaustive at a finite bound, \(b\ll_\varepsilon d^{2+\varepsilon}X^{\varepsilon}\). Passing a small-core screen does not certify consecutiveness.
- [The 19 December core scans](parallel-dec19/dec19-one-square-candidates.md) raise the foreign squarefree-core bound for both intervals to \(10^8\), with an independent implementation agreeing through \(10^6\), and check every \(a\le10^7\) with no hit. Any remaining powerful number in either interval has \(a>10^7\) and \(b>10^8\).
- The final section of [the conic note](dec16-one-square-conic-progress.md) rules out a fixed foreign core whose square coefficient is given by a fixed rational homogeneous formula of degree two on an infinite near-diagonal subsequence. It gives no uniform control over moving coefficients or cores.

## Two-square construction

- [The first \(D=23\) candidate](exact23.md) is verified consecutive. The \(D=7\) family has an explicit intruder. In the 23 family the degree-seven and degree-fifteen constructions exclude a union of residue classes of density \(1/5\), so a vanishing large-core tail estimate on the whole orbit is false. Use [the corrected survivor condition](density.md) if pursuing simultaneous avoidance.
- [The primitive-seed census](dec16-primitive-seed-census.md) combines the indexed scan with Reinhart's reported unit-divisibility census to find just one consecutive two-square progression through Pell coordinate \(3\cdot10^{21}\). The wide census is an external computational input. Reinhart's 940,015-digit primitive seed itself fails by an explicit core-557 intruder, checked by two methods.
- [The growing-window bound](dec16-moving-cube-class-window.md) limits one cube class to at most 15 hit indices in a proportional window of the 23 orbit. [The gcd bounds](dec16-moving-intruder-gcd.md) additionally constrain repeats of large squarefree cores. Neither bounds the number of distinct moving cores an obstruction can use.
- [The conditional algebraic degree work](dec16-degree20.md) excludes minimal degree 20 and [minimal degree 22](dec16-degree22.md) under the homogeneous binary radical hypothesis. Excluding fixed algebraic components still leaves witnesses outside those components.
- [The odd-degree survey](dec16-odd-degrees.md) records the residual boundary at \(n=13,15,17,19,21\). Only reciprocal \(d=4\) pairs survive, and the \(n\mid m_0\) exclusion applies to them only for even \(n\).
- [The fractional criterion](dec16-two-square-candidate-scan.md#exact-fractional-criterion) makes consecutiveness exact: \(\{x/m^{3/2}\}>2/m^{3/2}\) for every squarefree \(m\notin\{1,23\}\). Fixed \(m\) is solved infinitely often, but simultaneous avoidance over all \(m\) is open.
- [The 939 cross-check](dec16-939-crosscheck.md) records that no finiteness argument transfers from the 4-full sum work: the gap inequality gives exponent \(2-2q\), effective abc gives no height bound, the congruent-number test needs a rational area, and the S-unit machinery needs fixed support.
- The separate PARI/GP endpoint search is recorded contiguously through odd square coefficient 31599, with no further solution. Reruns at 4 GB continue the higher ranges using the script's `first` option.

## What would resolve the problem

A disproof of finiteness needs an unbounded family of **consecutive** progressions. A proof of finiteness must cover the zero-, one- and two-square branches. On the one-square construction, the immediate mathematical objectives are infinite recurrence of sufficiently large partial quotients and joint exclusion of all nonsquare interveners on an infinite subsequence. On the two-square route, a useful tail estimate must apply after removing the known systematic obstructions and conditioning on small-core survival.

Keep the distinction between an exact finite verification, an unconditional lemma, a conditional reduction and a full resolution when reusing these notes. See [the full ledger](README.md) for prior methods, citations and replay commands.

## Parallel experiments on 19 December

See the [live local progress note](dec19-progress.md) for prime multipliers, geometric screening and alternative endpoint pairs. These runs are separate from the PARI and cube screens.

[Completed experiments and replay files](parallel-dec19/dec19-results.md) include seven locally unmatched consecutive triples, separate high-core slices and the follow-up prime comparison. These slices do not change contiguous checkpoints.

Two later additions in `parallel-dec19/`: [an independent two-sided recheck](parallel-dec19/dec19-conics-independent.log) of all 14 certified conic rows with separate core-side and square-side implementations, and [a C++ port](parallel-dec19/dec19-strip.cpp) of the exact tangent-strip screen, validated against the Python runner with the recorded \(H\)-tuning caveats.
