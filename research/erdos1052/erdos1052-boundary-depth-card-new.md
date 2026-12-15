# Kernel-checked boundary-depth cardinality bridge

## Result

`erdos1052-boundary-depth-card.lean` formalises the finite counting step in
`erdos1052-wiki-boundary-depth-synthesis-new.md` and composes it with the
accepted, independently validated bounded-prime-support theorem.

For a finite set of forest vertices `P` and terminals `T`, suppose every
vertex `v` has:

* a selected terminal descendant `terminal v` in `T`;
* an ancestry level `level v < d`; and
* an exact recovery identity

  ```lean
  (parent^[level v]) (terminal v) = v
  ```

Then the map

```lean
v ↦ (terminal v, level v)
```

is injective into `T × range d`, so Lean proves

\[
  |P|\le |T|d.
\]

The recovery identity is the useful forest interface: it says that the
unique-parent chain from the selected terminal reaches the vertex after the
recorded number of steps. It exposes rather than assumes the remaining
graph-specific construction.

## Composition with the unitary-perfect bound

The same file proves two composition theorems. If `R` is the finite set of
repeated bases and

\[
  |n.\mathrm{primeFactors}|\le 1+|R|+|P|,
\]

then, with `H = 1 + |R| + |T|d`, it proves

\[
 v_2(n)\le(2^H)^{2^H}.
\]

If additionally `|R|+|T|≤K` and `D=max(1,d)`, it proves the exact form used
in the synthesis note:

\[
 v_2(n)\le\left(2^{1+KD}\right)^{2^{1+KD}}.
\]

This composes directly with
`OMA.BoundedPrimeComponents.valuation_bound` from the attributed local
validation file. It does not assert a uniform bound on `K` or `d`.

## Verification and scope

Run:

```text
research/erdos1052/check-boundary-depth-card-lean.sh
```

The checker builds the pinned bounded-prime-support validation in a fresh
temporary module directory, then checks the bridge. All three new theorems
report exactly `propext`, `Classical.choice`, and `Quot.sound`; there is no
`sorryAx` or use of the open Erdős conjecture.

The file does not yet instantiate `terminal`, `level`, and `recover` for the
canonical `simpleVertices` graph in `erdos1052-actual-simple-forest.lean`.
Doing that requires a separately checked terminal-descendant choice and an
iteration theorem for the canonical supplier chain. The present result is
therefore a verified reusable bridge and the exact arithmetic composition,
not a completed formalisation of the full concrete forest or a proof of the
uniform exponent bound.
