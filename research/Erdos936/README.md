# Erdős 936 · Four Lean proofs

**Lean formalisation by [Steven Kearney](https://github.com/steven-khimba)** · [steven@khimba.ai](mailto:steven@khimba.ai) · 12 December 2026

Steven Kearney used OpenAI Codex to develop and check this unified Lean derivation. The attribution covers the formalisation and verification package. The underlying mathematical results and adapted Lean arguments retain their original credits.

[How to cite this work](CITATION.cff)

For each of 2ⁿ − 1, 2ⁿ + 1, n! − 1 and n! + 1, only finitely many indices give a powerful number. The same exceptional-height argument proves all four statements. The proof uses the finite-list theorem from OpenAI's abc formalisation at a fixed defect of 1/4.

[Lean proof](standalone/D936.lean) · [Argument and reproduction instructions](standalone/D936.md) · [Download the project](Erdos936.zip)

Lean 4.34.1 [checked all four declarations](standalone/D936.log). A separate [statement comparison](standalone/CompareD936.lean) in Lean 4.33.1 [checked the targets](standalone/CompareD936.log) against Formal Conjectures. The project includes the pinned OpenAI sources under standalone/OAI. Run the commands in the standalone directory.

The [Erdős problem page](https://www.erdosproblems.com/936) credits CrowdMath and Cushing and Pascoe for the conditional results. See the Lean file and [NOTICE](NOTICE) for the source credits. This standalone project has not passed the Left to Solve checker.
