# External work check: 6 December 2026

This is a source and scope check. The external Lean developments have not
been independently rebuilt against this workspace's pinned definitions.

The [Palomar record](https://delphi.science/r/palomar/PALOMAR-2026-12-04-000058)
links a [Lean source](https://github.com/Viking78Bot/erdos-formal-proofs/commit/6e5bdb6bf8c12982205cac7b6cc5f6a7d0f10d98)
for the Subbarao--Warren classification with `v_2(n) <= 2`: it states that
the only such unitary perfect numbers are 6, 60 and 90. Its scope is useful
for small cases but does not bound the high-valuation family.

The [Hargrave source and logs](https://zenodo.org/records/24713536) contain a
claimed unconditional Lean result excluding the case where the odd part has
exactly one repeated prime-power component `p^3`. The accompanying square and
fourth-power theorems retain explicitly stated auxiliary hypotheses. The
shipped logs have not been independently reproduced here. Neither this cube
case nor the low-valuation classification settles the unrestricted problem.

The [current formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1052.lean)
still marks finiteness open. A verified proof of evenness is a separate result
and should not be mistaken for a proof of finiteness.

A further current check of the [Left to Solve root](https://lefttosolve.com/p/Erdos1052.erdos_1052)
still lists the uniform `padicValNat 2 n` bound as open. The author of the
[19423 branch research](https://rossblankenship.com/research/) explicitly
limits its bounds to a restricted branch, so they cannot be imported as a
uniform bound without proving the branch hypotheses.

The proof of Proposition 1 in [Maciejewski v2](https://arxiv.org/html/2605.20475v2)
contains the asserted divisibility `p-1 | p^e+1` for odd `e`, but
`p^e+1 = 2 mod (p-1)`. For example, `3 | 7-1` but `3` does not divide
`7+1`. The displayed proof therefore does not justify its claimed universal
3-Higgs restriction. This identifies a defect in the argument, not a
counterexample to every conclusion in the paper. The earlier local
`erdos1052-phase-safe-propagation.md` already records this issue.
