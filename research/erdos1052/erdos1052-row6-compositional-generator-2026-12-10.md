# Row6 compositional certificate generator (2026-12-10)

## Result

[`generate_row6_cut_lemmas.py`](../../experiments/generate_row6_cut_lemmas.py)
is a deterministic emitter for low-memory Lean checks of Hargrave's archived
Row6 certificates.  It:

1. rejects any archive whose MD5 is not
   `ba167e3a7842dff30c00317a25669a14`;
2. expands the exact archived certificate definitions;
3. propagates the `Row6.check` state to every reached node;
4. numbers the nodes in deterministic postorder;
5. selects a complete reached subtree under a requested node budget; and
6. emits one certificate definition and one check theorem per node.

Each internal theorem evaluates only its local `A` or `K` guards and consumes
the already-checked child equalities.  No theorem asks the kernel to normalise
an already-proved child certificate tree.

The generated 5-squared representative is
[`row6_generated_5_2_cut_1000.lean`](../../experiments/row6_generated_5_2_cut_1000.lean).
It is a complete 1,000-node subtree reached in the exact 265,010-node archive
certificate, not a synthetic unit test.

## Verification

The small checker dependency closure, `ThmAChecker` and `Row6Checker`, builds
from the archive in about two seconds and occupies about 570 KiB of oleans.
No certificate module is imported.

Lean 4.33.1 results:

| Reached nodes | Lean wall time | Maximum RSS | Axiom report |
|---:|---:|---:|---|
| 100 | 4.31 s | 602,734,592 bytes | `propext` |
| 1,000 | 18.16 s | 857,767,936 bytes | `propext` |

The 1,000-node source is 329,121 bytes and 3,045 lines.  Its selected root is
archive postorder node 152561.  Lean reports:

```text
'Row6GeneratedCut.selected_cut_ok' depends on axioms: [propext]
```

This is within the standard accepted axiom set and contains no `sorryAx`.
Regenerating the same subtree produced a byte-identical file; its SHA-256 is
`249994289f7852ff78694383f86445e2bae03c90476fdabee7599914345c3f3b`.

## Reproduction

After building `ThmAChecker.olean` and `Row6Checker.olean` as documented in
[`row6_check_composition_prototype.md`](../../experiments/row6_check_composition_prototype.md):

```sh
python3 experiments/generate_row6_cut_lemmas.py \
  /private/tmp/erdos1052-v6.zip \
  experiments/row6_generated_5_2_cut_1000.lean \
  --max-subtree-nodes 1000

LEAN_PATH=/private/tmp/row6-composition-proto \
  /Users/stevenkearney/dev/lefttosolve-work/.elan/bin/elan \
  run leanprover/lean4:v4.33.1 lean \
  --root=/Users/stevenkearney/dev/lefttosolve-work/erdos1052-research \
  -o /private/tmp/row6-composition-proto/Generated1000.olean \
  -i /private/tmp/row6-composition-proto/Generated1000.ilean \
  /Users/stevenkearney/dev/lefttosolve-work/erdos1052-research/experiments/row6_generated_5_2_cut_1000.lean
```

## Remaining work

The method has crossed from a two-constructor prototype to a substantial real
subtree, but the complete 265,010-node root has not been emitted or compiled.
A full source is expected to be tens of megabytes and needs chunked modules to
avoid making elaboration state, rather than certificate reduction, the next
memory bottleneck.  The 1,000-node olean is 4.3 MB; linear extrapolation puts a
full set of such module artefacts near 1.1 GB before sources and dependency
oleans.  With only about 1.7 GB free on the machine, a full retained build is
not currently safe.  Full certification therefore needs deterministic chunk
boundaries whose exported roots cover the final tree, a small root assembly
module, and either more disk or a lifecycle that compacts intermediate proof
artefacts without breaking imports.

## Full compact assembly in progress

The generator now implements that compact lifecycle through `--compact-dir`.
It contracts the exact postorder tree into complete fragments of at most a
requested number of original nodes.  Each generated module exports only:

- one `Cert` definition containing its internal original nodes and references
  to already-built child cuts; and
- one theorem assembled from local guard decisions and the imported child-cut
  theorems.

For `--compact-nodes 1000`, the exact 265,010-node 5-squared tree becomes 323
modules, each containing at most 1,000 original nodes.  The generated source is
11.7 MB.  Only 646 certificate/theorem declarations are exported, rather than
the roughly 530,000 declarations of the first per-node chunking prototype.
The final module is cut 322 and contains `full_run_ok` at the original `run`
state.

[`build_row6_chunks.py`](../../experiments/build_row6_chunks.py) compiles the
modules in manifest order, resumes completed oleans, records wall time, peak
RSS and free disk per module, and stops before a configurable free-space
floor.  The active full build writes its append-only log to
`research/erdos1052/row6-full-compact-build-2026-12-10.jsonl`; that changing
log is intentionally not committed with the stable generator.

First compact checkpoint:

```text
Row6CompactCut0000: 831 exact reached nodes
Lean exit: 0
wall: 14.79 s
maximum RSS: 1,612,677,120 bytes
free disk after: 15.97 GiB
```

The build is not yet a proved root.  It becomes one only when cut 322 prints an
accepted axiom report for `full_run_ok`.
