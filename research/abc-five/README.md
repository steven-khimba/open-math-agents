# Five consequences of the classical abc theorem

[AllFive.lean](standalone/AllFive.lean) applies [OpenAI’s constant-form abc theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean) to existing Left to Solve reductions and sibling proofs. The standalone build passed locally on Lean 4.34.1. This is a reproducibility package for maintainer review. Left to Solve has not accepted these as submissions.

| Target | Existing reduction path ending at abc |
|---|---|
| [Weak Hall](https://lefttosolve.com/p/Hall.weak_hall_conjecture) | R2.H1 |
| [Erdős 935 (iii)](https://lefttosolve.com/p/Erdos935.erdos_935.parts.iii) | R1.H2.R1.H2.R1.H1 |
| [Erdős 936, n! + 1](https://lefttosolve.com/p/Erdos936.erdos_936.variants.factorial_add_one) | R1.H3.R1.H1 |
| [Erdős 936, n! − 1](https://lefttosolve.com/p/Erdos936.erdos_936.variants.factorial_sub_one) | R1.H3.R1.H1 |
| [Erdős 936, 2ⁿ + 1](https://lefttosolve.com/p/Erdos936.erdos_936.variants.two_pow_add_one) | R3.H1 |

## Evidence

- [Build log](standalone/build.log) and [axioms](standalone/axioms.log) for the abc input and all five results. Each uses only propext, Classical.choice and Quot.sound.
- [Statement comparison](standalone/Compare.lean) and [output](standalone/compare.log) on the [Formal Conjectures pin](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53) with Lean 4.33.1. This compares the definitions and types by reflexivity. It does not import proof objects between toolchain versions.
- [Compiled dependency measurement](standalone/measurement.json). Lean references 12,844 OpenAI constants across 477 modules. Recorded source ranges cover 2,918,417 bytes. Some constants have no ranges. This is not a minimum proof size.

## Replay

From this directory, with Lean 4.34.1, Git, Python 3 and Bash, run the following in a fresh checkout. The bootstrap script downloads pinned dependencies, checks hashes for the 507 selected OpenAI files and runs the build. Review the scripts before running them.

```sh
cd standalone
bash bootstrap.sh
lake env lean Measure.lean
python3 measure.py
```

For the separate statement comparison, run `python3 compare.py` from standalone and then `lake env lean /absolute/path/to/Compare.lean` inside the reference Formal Conjectures checkout using its own toolchain and prebuilt target modules.

## Attribution

OpenAI supplied the abc proof. [FiveConsequences.lean](FiveConsequences.lean) combines nine reductions and thirteen sibling proofs from [Left to Solve](https://github.com/lefttosolve2/open-math-agents/tree/e123e2b36501ac044cc3c7a538c70b62c26bad82). The source comments preserve credits and links. The contribution here is integration, porting and verification. No change to the checker or credit system is included.
