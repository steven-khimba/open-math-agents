# Uniform-bound stream: exact boundary/depth gap audit (2026-12-10)

This is Stream 5 of the repaired five-stream programme.  It starts from the
checked composition in `erdos1052-actual-boundary-depth-composition.lean`:
if

\[
 K=|R|+|T|,\qquad d=\text{maximum simple ancestry depth},
\]

then, with `D=max(1,d)`,

\[
 v_2(n)\le \left(2^{1+KD}\right)^{2^{1+KD}}.
\]

The audit identifies exactly what can and cannot supply the missing uniform
bound.  Replay:

```text
python3 research/erdos1052/erdos1052-uniform-bound-gap-replay.py
```

## Checked controls: the five known unitary perfect numbers

The replay factors each known number, verifies
`prod(p^e+1)=2n`, reconstructs every unique supplier of a simple odd prime,
and calculates the canonical simple forest.

| `n` | `K=|R|+|T|` | maximum depth `d` | off-one-path count `j` |
|---:|---:|---:|---:|
| 6 | 1 | 1 | 0 |
| 60 | 1 | 2 | 0 |
| 90 | 2 | 1 | 0 |
| 87360 | 2 | 2 | 2 |
| 146361946186458562560000 | 5 | 3 | 7 |

Here `j=|P|-L`, where `L` is the greatest number of vertices on one
root-to-terminal ancestry path.  These are controls for the definitions,
not evidence that the parameters are uniformly bounded.

## A concrete implication that survives

For a finite simple forest with `T` terminals, choose a longest
root-to-terminal path `Q` and put `j=|P\Q|`.  If `T>1`, some other terminal
path has an off-`Q` segment of length at least

\[
 \left\lceil\frac{j}{T-1}\right\rceil.                 \tag{1}
\]

To see this, assign each vertex outside `Q` to a terminal path containing it.
There are at most `T-1` such paths, so one receives at least the displayed
number of vertices; all assigned vertices lie on its off-`Q` segment.  If the
path shares a component with `Q`, maximality of `Q` makes the remaining arm
of `Q` at least as long.  Otherwise the paths are disjoint.  Thus bounded
`K` and unbounded `j` force either two disjoint deep components or a fork
with two deep arms.

The replay exhausts every increasing-labelled rooted forest through eight
vertices (46,233 forests) and checks (1), including the `T=1 => j=0` edge
case.  This independently confirms the combinatorial reduction in
`erdos1052-bounded-boundary-transverse-depth-new.md`.

Together with the existing one-spine finiteness theorem, this gives the
usable implication:

> For fixed `B,J`, only finitely many unitary perfect numbers can have
> `K<=B` and `j<=J`.  Therefore a bounded-`K`, unbounded-`v_2(n)` family must
> contain two simple arms whose lengths tend to infinity.

Any proposed proof which bounds all but `J` simple vertices on one ancestry
path now closes that branch without separately bounding the path's length.

## Exact counterexample to a local depth bound

Boundary cardinality, unique supply, successor closure inside the displayed
simple forest, and compatibility of its root with the binary seed still do
not produce a small depth bound.  The replay verifies the prime chain

```text
3, 383, 1531, 3061, 6121, 12241, 391711,
51342344191, 1642955014111, 3285910028221
```

listed from terminal to root.  Consecutive entries satisfy

\[
 p_{i+1}+1=2^{c_i}p_i,
 \quad(c_i)=(7,2,1,1,1,5,17,5,1),                    \tag{2}
\]

so each displayed successor has exactly one odd factor and the simple forest
is closed.  All ten entries are prime.  Its root also satisfies

\[
 2^{328591002822}\equiv-1
 \pmod {3285910028221},                               \tag{3}
\]

so it can occur as a divisor of a binary seed.  The fragment has one simple
terminal, no displayed repeated vertex, `K=1`, and depth ten.  The replay
also checks that the root occurs to valuation exactly one in the displayed
binary seed, as required for a simple root.

More generally, unique supply and divisibility alone admit arbitrary depth.
After choosing `q_0,...,q_i`, use the Chinese remainder theorem to choose a
class which is `-1 (mod q_i)` and `1 (mod q_j)` for every `j<i`.  The class
is coprime to the product of the existing primes, so Dirichlet's theorem
supplies an arbitrarily large prime `q_{i+1}` in it.  The new prime supplies
`q_i` and no earlier vertex.  Repeating gives a unique-supplier prime ancestry
chain of any prescribed length with one graph terminal.  That abstract
construction does not ensure that the other odd factors of each
`q_{i+1}+1` are closed or that the top prime divides a binary seed.
Equations (2)--(3) show those two extra conditions concretely through depth
ten, but do not prove an unbounded family.

The chain is a selected ledger fragment, not a unitary perfect number.  In
particular, the other factors of `2^a+1` are not supplied with descendant
forests, and the global abundance equation is not imposed.  It is therefore
a counterexample only to a *local* inference of a small depth bound from the
listed boundary/forest conditions.

## Remaining proof obligation

The checked boundary-depth composition and the one-spine theorem leave two
genuine escapes:

1. `K` itself is unbounded; or
2. `K` is bounded and two simple arms grow without bound.

The exact chain above shows why another local doubling or seed-root argument
cannot simply be assumed to bound a single arm.  Closing the second escape
requires a simultaneous two-arm input, such as a joint abundance gap or an
exact transfer/collision theorem coupling both arms to their common binary
and repeated boundary.  Closing the first requires a new uniform boundary
bound.  Neither follows from the present composition.
