# A negative answer to the universal question in Erdős 939

The Lean theorem [`Erdos939.erdos_939_negative`](Negative939.lean) refutes
the assertion that every integer r ≥ 4 admits the required sum. For r = 4,
there is **no** pair of positive coprime 4-full integers whose sum is 4-full.
This leaves the other individual values of r separate. In particular it is
consistent with the known examples for larger r.

## Mathematical credit

[OpenAI, *Beal's conjecture and primes of order three*, Corollary 7.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L3014-L3018)
already gives the mathematical obstruction. The work here connects OpenAI's
formal bounds to the Erdős statement and supplies a separate Lean enumeration,
soundness proof and finite computation. This is a downstream formalisation.

[BealHeight.lean](BealHeight.lean) assembles the existing OpenAI
[Lean height theorem](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/RationalBounds.lean).
The formal field `c4_lt` bounds all three entries by **strictly less than 2^74**.
The sharper bound in the manuscript is unnecessary here. The proof does not
assume abc or the paper corollary as an axiom.

## Proof structure

1. [Target939](Target939.lean) rewrites a two-element finset with gcd one
   as a coprime pair. The target uses exactly the positive summands, prime
   factors, coprimality and cardinality from [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/939.lean).
   The separate [comparison](CompareNegative.lean) proves both definitional
   equalities by reflexivity on Lean 4.33.1. No upstream open theorem is used.
2. [FullEnumeration](FullEnumeration.lean) proves that each candidate has
   the form b₄⁴ b₅⁵ b₆⁶ b₇⁷ with positive integer bases. For each prime,
   split its exponent into a multiple of four and at most one of 5, 6, 7.
   The proof includes all loop bounds of the [actual generator](RunData.lean).
3. [OddPair](OddPair.lean) proves exactly two of the three entries are odd.
   The even entry is divisible by 16, so the odd entries have equal
   residues for a difference or complementary residues for a sum.
4. [FastPairs](FastPairs.lean) builds two modular bitsets and an exact set
   of even candidates. All insertions used for exclusion are checked for
   coverage. [FastSound](FastSound.lean) proves that any valid odd pair
   contradicts a successful run. [ParallelPairs](ParallelPairs.lean) proves
   that the task slices cover each row.
5. [Verified74](Verified74.lean) evaluates that finite check with
   `native_decide`. [Negative939](Negative939.lean) then proves emptiness
   at four and applies the universal claim to four.

## Trust and reproduction

**The finite part trusts Lean's native compiler.** The axiom report for the
final theorem includes the generated native decision axiom. This is not a
kernel-only proof. The mathematical reduction, the search soundness and the
height theorem are checked separately. No external program supplies the value
of the native decision. No placeholder theorem from Formal Conjectures is used.

Run `bash replay.sh --939-only` from this directory on macOS or Linux with
elan, Git, Python 3 and a C compiler. It fetches pinned OpenAI and Mathlib
sources, uses Lean 4.34.1 and rebuilds the proof. Allow substantial memory,
disk space and time for the 809 OpenAI modules and the finite check. Inspect
the printed axiom reports in the local build logs. Run `python3 audit_dec15.py`
to check the saved reports against the expected axiom lists. For the independent
comparison, build the pinned Formal Conjectures module with its Lean 4.33.1
toolchain and run `bash compare-pinned.sh /path/to/formal-conjectures`.
The two versions are checked separately.

## Independent arithmetic cross-check

The optional C++17 program includes the endpoint 2^74. It enumerates
3,144,683 values, including 2,361,829 even values, and tests 83,809,794,470
residue-compatible unordered pairs. Its 2,040,859 exact matches all fail
coprimality. These are counts from the independent program, which uses
different iteration conventions from the Lean proof.

```sh
c++ -O3 -std=c++17 -pthread check74.cpp -o check74
./check74 22 4 > check74.log
python3 audit74.py
python3 controls74.py
```

The legacy argument 22 selects the fixed 2^74 computation. The second
argument specifies thread count. Python checks the expected counts by an
independent support decomposition and exercises synthetic positive controls.
These programs are unnecessary for Lean.
