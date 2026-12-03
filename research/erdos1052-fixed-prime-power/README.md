# Erdős 1052 fixed prime-power research

This research snapshot concerns [Left to Solve step `Erdos1052.erdos_1052.R2.H2.R1.H2`](https://lefttosolve.com/p/Erdos1052.erdos_1052.R2.H2.R1.H2). The target asks for finiteness of the admissible binary exponents for each fixed repeated odd prime power other than 9. The general target remains open.

## Results and replay files

- The [fixed-core Lean bundle](lean-finite/README.txt) documents finite raw-balance certificates and several Fermat-seed exclusions. The separate [exact-arithmetic bundle](results/erdos1052-fixed-3-power-cases.zip) contains the unbounded-exponent exclusions for the cores \(3^5\) and \(3^7\).
- The [shared-seed reduction](results/cyclotomic/incomparable-private-seed-forests.md) describes the rational-gain limiting forest. The [charge-retention checks](results/cyclotomic/private-three-charge-retention.md) force small charged vertices in specified \(3^{11}\), \(3^{13}\), and \(3^{19}\) cases.
- In the last zero-charged-leaf \(3^{11}\) Fermat configuration, both charged nonleaves must be below \(2^{50}\). The [charge band and audit](results/scouting/e11-fermat/hard-prefix-383/ninth131071/tenth524287/narrower-charge-bands/README.md) include all 1,249 fixed continuations in the last excluded band. The [eleventh-leaf projection](results/scouting/e11-fermat/hard-prefix-383/ninth131071/tenth524287/narrower-charge-bands/eleventh-leaf-projection.md) records the remaining work.
- The [last one-charged-leaf pair](results/scouting/e11-fermat/hard-prefix-383/leaf-charge-47-383/p-6143-n8191/README.md) is \((6143,8191)\). The archived exclusions force the leaf 131071 and eliminate the comparable ancestry cases. The [binary-subtree replay](results/scouting/e11-fermat/hard-prefix-383/leaf-charge-47-383/p-6143-n8191/D1-binary/README.md) covers 368 additional subtrees with both 524287 and 2147483647 present.
- The [charge-27 ownership analysis](results/cyclotomic/q5-e556-w27-ownership.md) records verified exclusions for several \(5^{556}\) cases, including all 4,231 cuts in the core-499 cell.

The `results` tree also contains exploratory approaches, capped searches and references. Individual files describe the scope of each certificate or experiment. The C++ replay programs use GMP. The [Lean bundle](lean-finite/README.txt) gives the Lean and Mathlib version and traces the borrowed checker code to Mason Hargrave's CC BY 4.0 archive. Source links and attribution are preserved in the files.
