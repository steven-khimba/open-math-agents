# Proof archives and scope

Each ZIP preserves an independent Lean project with its licences, source notices, build instructions and original verification logs. The common dependency appears in several archives so each project can be built separately. Use the README inside each archive for the full build.

Run `python3 verify_evidence.py` from this directory to check the pinned SHA-256 digests, ZIP integrity, required source files, statement comparisons and recorded axiom reports. The [replay log](replay.log) records a separate Lean run of the final modules against previously compiled dependencies on 12 December 2026.

| Archive | Final source | Formal scope |
|---|---|---|
| [Weak Hall](releases/WeakHall-v1.0.0.zip) | `WeakHall.lean` | Weak Hall for integers and the uniform large-input corollary |
| [936](releases/Erdos936-v1.0.0.zip) | `standalone/D936.lean` | Eventual exclusion of powerful numbers for both neighbours of powers of two and factorials |
| [935](releases/Erdos935-v1.0.0.zip) | `All935.lean` | Upper bound, unbounded ratio and limiting assertion for the powerful part of a block product |
| [367](releases/Erdos367-v1.0.0.zip) | `Erdos367.lean` | Part (i) via divisibility and the upper bound in 935 |
| [137](releases/Erdos137-v1.0.0.zip) | `Result137.lean` | The fixed-count assertion, inclusive variant and finiteness of powerful blocks of length at least three |
| [393](releases/Erdos393-v1.0.0.zip) | `Erdos393.lean` | Divergence of the minimum width and finiteness at width one |

The [combined manuscript](../Radicals.pdf) gives additional paper proofs. The earlier square-root error term in the 393 archive and the sharper logarithmic estimate in the combined manuscript are both outside the archived Lean result.

## Versions and sources

The standalone builds use Lean 4.34.1 with [Mathlib at d13f23b723b8](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612). The common arithmetic input comes from [OpenAI Math at 0a7d702ba75d](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1). The source lists cover 507 OpenAI Lean files.

The type comparisons use Lean 4.33.1 with [Formal Conjectures at 9097e2f90e66](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53). They compare the reference statements by definitional equality. They do not import the reference proofs into the standalone projects.

See the individual notices for the [Left to Solve contributions](https://github.com/lefttosolve2/open-math-agents/tree/e123e2b36501ac044cc3c7a538c70b62c26bad82), the Pell construction, the prime number theorem development and other sources. Each archive retains its original licensing and attribution.
