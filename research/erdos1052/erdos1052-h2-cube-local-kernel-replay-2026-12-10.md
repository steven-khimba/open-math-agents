# The H2 cube subset is excluded in a local Lean build

`Erdos1052CubeArchiveIntegration.no_unitary_perfect_cube` proves
`False` for the exact exponent-three subset of the merged H2 leaf.
It applies Hargrave's unconditional cube theorem to the
[checked factorisation bridge](erdos1052-h1-hargrave-bridge.lean).
The two unitary-perfect predicates are definitionally equal, so Lean
accepts the hypothesis directly.

The local build reconstructed all 33 archive dependencies of
`Row6Main` from the [version 6 archive](https://zenodo.org/records/24734755)
under Lean 4.33.1 and the existing pinned Mathlib environment.
It then checked the composition. Both the archive cube theorem and
the local theorem report only `propext`, `Classical.choice` and
`Quot.sound`. The process exited successfully.

From the research checkout, with the archived ZIP available locally:

```sh
PATH="$PWD/../.elan/bin:$PATH" python3 -B experiments/verify_h2_cube_archive.py \
  /path/to/erdos1052-v6.zip ../open-math-agents/.oma/formal-conjectures
```

The runner validates the archive checksum and uses a temporary
directory for the selected dependency graph. This is a local kernel
result. An OMA submission still needs to package the imported
classification under the upstream checker rules. Exponents at least
four are outside this theorem.
