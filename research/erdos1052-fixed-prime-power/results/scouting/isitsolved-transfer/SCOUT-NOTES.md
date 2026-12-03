# Transfers from the codex-listed-math review

I read the live profile and the arithmetic and finite-certificate
papers that appeared closest to the fixed-core Erdős 1052 target.
None of the 25 papers on that profile states or proves that target.

## Prefix compactness for prime forests

The Hohn chains paper extracts a limiting word over a finite alphabet
with every finite prefix eventually realized. Its Lean implementation
uses CompactSpace.tendsto_subseq and eventual agreement on each finite
coordinate set. PrimeForestCompact.lean adapts this to finite prime
supports. The theorem extracts a strictly increasing subsequence whose
membership eventually stabilizes simultaneously below every cutoff.
It was checked on the current formal-conjectures toolchain.

Hohn's final contradiction additionally relies on a fixed-dimensional
linear span condition that clears denominators. A varying-length prime
cascade has no established counterpart to that hypothesis.

[Hohn primary paper](https://isitsolved.com/journal/2611.00404/a-uniform-bound-on-chains-of-primitive-sphere-radius) · [Lean source, HohnCompact.lean](https://files.isitsolved.com/files/7a7bf7f4dcd4b5d92fd343f1db32e1319fe90ec1bb7df1e2c44dd8264a08edd1/IIS-L-18760-lean.zip) · [Receipt](https://isitsolved.com/lean/receipts/ef75ade396f2)

## A finite-search certificate format

The triangular Ramsey proof separates a Boolean checker from a soundness
theorem and uses a static proof tree rather than trusting its generator.
The generator interns repeated leaf witnesses and emits bounded-size
subtree definitions. The root check is by reflexivity. Re-running the
attached Python generator produced byte-identical Lean from 8,384 branches
and 16,769 leaves, with 624 distinct leaf witnesses.

This is a concrete implementation pattern for finite prime-cascade
certificates. Composite witnesses can be interned, and branches can be
split into small verified chunks. It applies after an arithmetic argument
bounds the candidate domain.

[Primary paper](https://isitsolved.com/journal/2611.00401/every-three-coloring-of-the-nine-row-triangular-grid-has) · [Checker and generator source](https://files.isitsolved.com/files/11941f922491785cefc2e01230d439f00ecd0023756744d3ceec8baaa4518d80/posed-1884-lean.zip) · [Receipt](https://isitsolved.com/lean/receipts/ecfb74e0c3b1)

## Same-subject cross-check and exact reduction

The Blankenship research packet includes ProductSizeBound.lean, whose
tail-loss induction credits the pre-existing Left to Solve helper by
Pixelstorm44. I recompiled the original source. Its product_bound_aux
lemma gives a bound for an exact rational abundance target at fixed
component count. The 19423 classification bounds in that packet need
additional hypotheses, including every repeated odd prime being at
least 25000 and exactly four or five extra simple primes.

BoundedForestTransfer.lean checks an explicit exponent bound for the
normalized fixed-core equation at bounded witness cardinality and a
normalization for the one-prime-factor form used in H2.
OfficialCardinalityImplication.lean checks both directions of the
equivalence between the existing R2.H1 cardinality task and the requested
H2. Its forward proof consumes the same witness S as the cardinality
hypothesis via UnitaryBalance.officialCoreIdentity in the sibling
lean-finite source. Its reverse proof uses the existing witness range
S ⊆ Icc 3 u. All locally checked declarations reported just propext,
Classical.choice and Quot.sound. The uniform cardinality assertion
remains to be established.

[Blankenship primary notes and exact claims](https://rossblankenship.com/research/#number-theory) · [Source packet](https://rossblankenship.com/research/downloads/research-publication-v2.zip) · [Existing cardinality task](https://lefttosolve.com/p/Erdos1052.erdos_1052.R2.H2.R1.H2.R2.H1)
