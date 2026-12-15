# Low multiplicities throughout the Erdős 1052 successor graph

[Graph112.lean](Graph112.lean) proves that for **every prime p and every
exponent e ≥ 4**, some prime q ≠ p divides 1 + p^e with multiplicity one
or two. The proof uses OpenAI's Lean height bounds and explicit finite
certificates. It does not take the paper's order-three corollary as an
extra hypothesis.

For a unitary perfect n, write s(p) = 1 + p^vₚ(n). The theorem
`Erdos939.graph_row` applies to every p dividing n with vₚ(n) ≥ 4.
Either v₂(s(p)) is one or two, or there is an odd prime q dividing n,
distinct from p, with the following properties.

* v_q(s(p)) is one or two.
* Either v_q(n) is one or two or another row supplies q.
* More precisely, the other rows must jointly supply at least
  v_q(n) − 2 copies, by `residual_lower_bound`.

For the binary row, `graph_binary` forces the odd alternative. The theorem
`graph_eight` forces the same alternative whenever 8 divides s(p). Allowing the binary witness for other rows
is essential. In a quotient s(p) = b d with b 3-full, `low_layer` places
the witness in d and proves that its valuation there equals the valuation
in s(p). This applies to b = p + 1 for odd exponents and Mersenne primes
p ≥ 7. A low valuation found in an arbitrary layer need not survive in
the entire successor.

## How the proof works

[OpenAI's Corollary 7.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L3014-L3018)
already implies the full-successor result on paper, even for composite
bases. The formal argument below uses the [Lean bounds](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Cyclic/RationalBounds.lean)
and only needs prime bases.

* **e ≥ 7.** If the successor is 3-full, `c3_lt` applied to p^e + 1
  gives p^e + 1 < 2^112. Hence p < 65536 and e < 112.
  [Successor112](Successor112.lean) checks divisibility and failure of
  cube divisibility for a prime witness throughout this rectangle. There
  are 10,347 in-bound prime-base cases. The numerical count is descriptive.
* **e = 4, 5, 6.** [FifthSound](FifthSound.lean) handles p = 2 directly.
  For odd p, a 3-full successor must be divisible by 8. The only possible
  case is e = 5 and p ≡ 7 modulo 8.
* **e = 5.** [FifthBound](FifthBound.lean) applies `c6` to
  (p^5 + 1, p^5, 1). For p ≥ 2^27 the lower bound on log(p^5+1) and
  the upper bound on log(p^(5/3)+1) contradict that inequality.
  [FifthData](FifthData.lean) and [FifthVerified](FifthVerified.lean)
  check p = 8i+7 for 0 ≤ i < 2^24. The test scans prime factors of i+1,
  discards composite bases, then tries a finite list of further witnesses.
  A failed search would block the theorem. [FifthSound](FifthSound.lean)
  proves soundness, including equivalence of trial division to Mathlib's
  least factor. The [first six](WitnessPrimes.lean) and
  [sixteen further](FifthPrimes.lean) large witness primes have Lucas
  certificates.
* **Graph.** [Multiplicity](Multiplicity.lean) proves exact valuation
  conservation and the consequences of a low edge. [The standalone
  identity](Erdos1052UnitaryGlobalIdentity.lean) uses a verbatim local copy of the Formal Conjectures
  definition of unitary perfection and the product formula of Subbarao and
  Warren, following [@adammcarter's R1 reduction](https://github.com/lefttosolve2/open-math-agents/blob/fb7ca25c2f1561f5f3e49b4a816b192ec280513f/reductions/Erdos1052.erdos_1052.R1.lean).
  The conditional wrappers in Multiplicity can also be used independently.
  Graph112 invokes the versions that require only the local obstruction
  just proved.

Run `bash replay.sh` for the combined Lean replay. The exhaustive tests
use Lean's `native_decide` and trust native evaluation. See the final
axiom reports in [Graph112.log](Graph112.log). There is no assumption of
the signed repunit extension in these Lean results.

The argument cannot bound the number of simple receivers or the exponent
of 2. **The finiteness problem remains open.**

## Upstream comparison and independent replay

The exact same [graph layer](../../../experiments/Multiplicity.lean) separately
compiled on Lean 4.33.1 against the genuine pinned [1052 definition](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1052.lean)
and the R1 reduction. [The log](../../../experiments/Multiplicity.log) audits
15 declarations. That run verifies the graph implications. The full
successor obstruction and the graph applications together are checked on
Lean 4.34.1 in this directory.

For the 4.33.1 comparison, use a built Formal Conjectures checkout at the
revision above. Place a copy of the fork's `reductions/Erdos1052.erdos_1052.R1.lean`
at `OMAReductions/R_Erdos1052_erdos_1052_R1.lean` inside that checkout.
Set `FORMAL_CONJECTURES_ROOT` to the checkout and `LEAN_TOOLCHAIN_BIN` to
the Lean 4.33.1 bin directory, then run
`sh experiments/check-multiplicity-upstream.sh` from the fork root.
The script checks both SHA-256 digests and builds an isolated import tree.

The optional [certificate generator](generate_prime_certificates.py) uses
Python and SymPy to write the Lucas proof sources from the prime list and
[fifth-power hints](fifth.log). These hints are checked inside the Lean
development. Regeneration is unnecessary for the proof.

[Companion proof of the negative answer to Erdős 939](dec15-proof.md).
