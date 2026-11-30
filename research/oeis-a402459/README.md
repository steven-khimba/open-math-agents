# A402459 research checkpoint

A402459 asks whether a positive square with only zero and one as ternary
digits can remain square after increasing every digit by one. The
[source statement](../../statements/oeis-a402459.lean) has no width limit.
The general conjecture remains open. This local checkpoint records
verified finite exclusions and unbounded conditional results.

## Exact-width audit

Write the original root as \(B=3^a b\) with \(3\nmid b\), and let \(L\) be
the ternary width of \(b^2\). Removing the \(2a\) trailing zero digits
gives \(b^2\). A shifted square would satisfy
\[
 2Y^2+1=(2b^2+3^L)9^a.
\]
The [Lean reduction](lean/norm-orbit-pinned.lean) turns this equation into
a norm-orbit test. For each normalised root, the certificate lists the
proven factorisation of \(2b^2+3^L\) and its complete signed norm table
in \(\mathbb Z[\sqrt{-2}]\). Every entry in a nonempty table has a
finite modular obstruction to reaching real coordinate one. This
excludes every trailing-zero exponent for the audited roots.

The exact-width archive covers widths 78 and 79. The
[manifest](audit/data/manifest.json) records the bounds, root counts,
certificate digests and the digests of the sorted root stream in each
shard. Independent replay excluded all 29,431 eligible roots at width 78
and all 33,700 at width 79. The earlier local audits covered 190,494 roots
through width 77, bringing the cumulative exclusion through width 79
to **253,625 normalised roots**.

### Replay and regenerate

Use Python 3.10 or later and PARI/GP. The replay verifies the root
digits, exact interval, factorisations, norm table sizes and witnesses.
It also compares the certificate against the archived unpaired
enumeration. The paired and unpaired root lifts are separate code
paths through the scanner.

Run from the repository root.

~~~sh
cd research/oeis-a402459/audit
for width in 78 79; do
  python3 review_certificate.py "data/width${width}.jsonl.gz" \
    --scanner-order exact-width \
    --independent-roots "data/width${width}-unpaired-roots.txt.gz"
done
~~~

To regenerate a certificate, use a C++17 compiler that supports
128-bit unsigned integers. The scan runs both modes in eight shards
and preserves completed shards for resumption.

~~~sh
run_dir=$(mktemp -d)
c++ -std=c++17 -O3 interval-multiblock.cpp -o "$run_dir/scanner"
python3 width_audit.py 79 --scanner "$run_dir/scanner" --output-dir "$run_dir"
python3 review_certificate.py "$run_dir/oeis402459-width79.jsonl" \
  --scanner-order exact-width --scanner "$run_dir/scanner"
~~~

A rebuild may change the scanner executable digest. Compare the sorted
root digest with the manifest when using a rebuilt executable.

## Unbounded results

- [Repeating words](notes/periodic-words.md) and
  [complementary halves](notes/balanced-blocks.md) are excluded at every
  width. The latter note also gives a criterion for words with equal
  column counts across several blocks.
- [Denominator periods](notes/denominator-period.md),
  [independent orbits](notes/independent-rotation-orbits.md) and
  [rotation pair sums](notes/rotation-pair-sums.md) give structural
  restrictions on possible digit patterns. The
  [repunit argument](notes/balanced-blocks.md#the-odd-valuations-detect-the-full-width)
  shows why full-period saturation alone is automatic for every
  repunit factor pair outside widths two and five.
- [Cyclotomic allocations](notes/cyclotomic-allocations.md) bound the
  splitting between the two square-difference factors. The
  [denominator-order argument](notes/allocation-denominator-orders.md)
  excludes polynomially sized splitting at width \(Kq\) for fixed \(K\)
  and sufficiently large prime \(q\). The arbitrary splitting case
  remains open.
- [Primitive factors](notes/repunit-primitive-part.md),
  [power exclusions](notes/cyclotomic-perfect-powers.md) and
  [widths with fixed prime support](notes/fixed-radical-widths.md) give
  additional factorisation constraints.

The mathematical notes and the key audit steps were checked independently.
The Lean files prove supporting results, including the norm-orbit
equivalence, the odd repunit square classification and the binomial
truncation behind the rotation argument.

### Check the Lean files

Use the pinned [formal-conjectures environment](../../VERIFY.md) with
its Mathlib cache. From the repository root, compile the source
statement into a temporary module so the norm-orbit proof checks
against its exact type.

~~~sh
repo=$(pwd)
fc=${OMA_FC:-"$repo/.oma/formal-conjectures"}
lean_modules=$(mktemp -d)
mkdir -p "$lean_modules/OMAStatements"
cd "$fc"
lake env lean --root="$repo/statements" \
  -o "$lean_modules/OMAStatements/S_oeis_a402459.olean" \
  "$repo/statements/oeis-a402459.lean"
lake env bash -c '
  set -e
  export LEAN_PATH="$1:$LEAN_PATH"
  shift
  for file; do lean "$file"; done
' _ "$lean_modules" "$repo"/research/oeis-a402459/lean/*.lean
~~~

The source statement itself is a conjecture declaration, so compiling
its stub reports a placeholder warning. The norm-orbit equivalence
uses only the declaration's type. The axiom reports for the supporting
theorems are independent of the placeholder.
