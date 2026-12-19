# Erdős 938 research ledger

**Open here.** No paper or public submission. Only a verified resolution of the original [problem](https://www.erdosproblems.com/938) is authorised for publication.

Start with the [agent handoff](HANDOFF.md) for results, open obligations and verification paths through 16 December.

## Evidence checked on 12 December 2026

- [Formal target](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/938.lean). The initial zero allowed by Nat.Powerful affects at most one triple. The [Left to Solve reduction](https://github.com/lefttosolve2/open-math-agents/pull/83617) and [H1](https://github.com/lefttosolve2/open-math-agents/pull/117679) leave H2, the uniform bound on the largest term, as the mathematical difficulty.
- [Chan](https://arxiv.org/abs/2210.00281) obtained the conditional lower bound on the gap. [Van Doorn](https://arxiv.org/abs/2605.06697) gives an infinite Pell family at the square-root scale. The [author's forum update of 23 November](https://www.erdosproblems.com/forum/thread/938) reports an intervening powerful number for the entire 7 family and suggests the 23 family instead. The live discussion showed zero proof claims. No priority claim is made here.
- [Counting argument](counting.md) and [second derivation](abc/counting.md). Under abc there are at most O_ε(T^ε) triples with first term ≤ T for every ε > 0. This permits an unbounded count. The two local arithmetic lemmas in [Separation.lean](Separation.lean) were checked on Lean 4.34.1 with the [standard axioms only](Separation.log). The full count is a written argument.
- [Numerical data](triples.csv) has columns first, middle, last, common difference. An exact sweep found 217,004,842 positive powerful numbers ≤ 10^16. The counts of triples by first term at 10^12, 10^14, 10^15 and 10^16 were 10, 18, 21 and 31. Every triple has exactly one square. This reproduces the forum counts. The 18 rows below 10^14 coincide exactly with the independently computed Table 1 of [van Doorn](https://arxiv.org/abs/2605.06697). No inference about infinitude follows.

## Local reproduction

The Lean shell wrappers below expect the original sibling `../abc-downstream/standalone` setup. In this fork checkout, use a Mathlib environment with the recorded toolchain and compile the local Lean files there. Run the independent C++ and Python checks directly from this directory.

```sh
bash check.sh Separation
clang++ -O3 -std=c++17 enumerate.cpp -o enumerate
./enumerate 100000000 > replay.csv
cmp triples.csv replay.csv
python3 verify.py
```

The executable takes the integer square root of the first-term cutoff. The squarefree-cube representation is unique by parity of prime exponents. The sweep includes two more squares beyond the cutoff and keeps the previous two values at block boundaries. The independent Python check uses trial division on small cutoffs, checks each reported interval by integer square roots over all cube factors, and tests the valuation and separation inequalities.

## Remaining proof obligation

Either prove a global cutoff or exhibit infinitely many triples with no additional powerful integer between the endpoints. For the latter, verifying only a fixed finite set of squarefree cube factors does not cover all possible intervening integers. The counting argument still applies after omitting the absence of intervening integers and thus cannot deliver that missing step.

## Pell follow-up

The [23-family calculation](construction/README.md) rules out indices k ≡ 3 mod 7 by composition with the polynomial P₇. Lean checked [the strict polynomial inequalities](PellSeven.lean) for every integer input at least 2, with [standard axioms](PellSeven.log). The Chebyshev composition and powerful-number interpretation are written arguments. Run `bash check.sh PellSeven` to replay the inequalities and `python3 pell.py | cmp - intruders.csv` to check the separate 29 finite witnesses.

## Large cores and degree 15

The [density analysis](density.md) adds an exact obstruction at indices 7 mod 15 to the earlier 3 mod 7 exclusion. Together they cover 21 out of 105 classes on the 23 orbit. A Siegel argument proves that for every fixed core cutoff the excluded classes eventually have intruders beyond it. Any attempted density proof must account for this. A separate resultant computation rules out a fixed rational quadratic shift of the same kind for degree 23.

Replay via `bash check.sh PellFifteen`, `python3 tail.py` and `python3 quadratic.py` (SymPy). The [Lean audit](PellFifteen.log) covers the degree-15 integer inequalities and existence of a square times cube, not the entire density argument.

## Polynomial obstruction test

[The fixed-polynomial argument](rigidity.md) uses weighted power sums at 23 and the [exact residue search](moments.py). It gives a written argument under abc that no fixed rational polynomial in t=P_{2k+1}(5) provides an extra powerful term for infinitely many indices of the 23 family. It does not exclude other parameters, or a different intruder at each index. Replay with `python3 moments.py` and `python3 quadratic.py`. This is not a Lean proof of #938.

## Two-coordinate investigation

The one-coordinate written argument passed an independent mathematical review and independent recomputation of the finite tests. [The two-coordinate extension](torus.md) uses the homogeneous abc radical consequence and treats the degree-zero and degree-two cases of the squarefree factor. The remaining possibilities are listed by `python3 torus.py`. This is ongoing research.

[Continuation of the two-coordinate proof](torus-finish.md). A valuation argument, Taylor interpolation and a rank test treat the remaining patterns for fixed rational functions under abc. Run `python3 check_torus.py` in this directory with SymPy installed. [Replay results](check_torus.log) cover the finite computations. The general proof is written, and the varying-witness problem remains.

## Algebraic witnesses

[Cover and factor reductions](covers.md) address the case where a single algebraic equation constrains the intruder or one of its two factors. [Exact discriminant checks](cover_test.log) for the known equations can be reproduced with `python3 cover_test.py`. The pointwise statement under abc does not assert periodicity for all intruders together.

## Moving factors

[Cube-class separation](recurrence.md) gives a uniform restriction on pairs of intruders even when both factors vary. Under abc, no shared cube class can recur at a fixed positive multiple-of-three lag indefinitely. For m≥4 with m dividing 46h, m-th-power ratios at fixed lag h are excluded without abc. Replay `bash check.sh CubeRecovery` to check the recovery identities and valuation lemma only. The estimates, norm lattice argument and distribution conclusions are written proofs.

[Using Radicals.pdf and the distinct higher-abc estimate](large-cores.md). Theorem 4 directly excludes all extra powerful integers in fixed windows below x². With the additional four-term estimate, the set of indices with an intruder of squarefree cube factor at least x^δ is eventually periodic for each fixed irrational δ in (0,1). The uniform problem as δ decreases to zero remains open.

[Square-class recurrence](square-recurrence.md) gives a complementary estimate under three-term abc over ℚ(√23). If two intruders share a squarefree b≥x_i^δ, the index gap h satisfies liminf h/i≥δ/3 as i grows. Replay `bash check.sh SquareRecovery` for the [algebraic steps](SquareRecovery.log). This does not control unrelated cores.

[All odd degrees for centred quadratics](centred.md) classifies every fixed rational polynomial construction A(t)²(t²−z)³ on the odd Chebyshev suborbits, without abc. Only degrees 7 and 15 supply infinitely many intruders. Replay `python3 all_quadratics.py` for the [coefficient checks](all_quadratics.log).

[All-cover parity argument](covers.md#excluding-zero-or-two-odd-roots-on-every-cover) rules out d=0 and d=2 on every fixed algebraic cover under the homogeneous radical estimate. Hence an infinite branch on a degree-m cover has squarefree cube factor at least x^(2/(23m)−o(1)).

[Arbitrary rational quadratic centres](shifted.md) and [reflection on covers](reflection.md). The all-degree exclusion now includes shifted monic quadratics and a separate derivative identity. Under the homogeneous abc assumption an infinite Laurent intruder branch with reflection symmetry has at least six odd-multiplicity roots. Run `python3 check_shifted.py` for the [exact coefficient checks](check_shifted.log).

The [four-root extension](reflection.md#it-suffices-to-reflect-the-four-odd-roots) requires symmetry only of the four odd-multiplicity roots. A surviving degree-four odd part must have no two complementary pairs with equal product. The shifted quadratic exclusion received a separate arithmetic review. The reflection argument is a written proof.

[Uniform gap around any fixed powerful pair](pair-gap.md). Under sharp higher abc and the homogeneous radical estimate, if A and A+h are powerful for fixed h>0, every other powerful Q satisfies |2A+h−2Q|≥(2A+h)^(1/4+δ) eventually for some δ(h)>0. This applies to every Q regardless of formula. The same note gives an ε-bound on Q/rad(Q) for arbitrary third integers. Run `bash check.sh GapIdentity` for the [algebraic and counting lemmas](GapIdentity.log). The needed scale in #938 remains larger.

[Wiki reuse review](wiki/README.md) includes [Lean proofs](WikiSlots.lean) of uniqueness across two square gaps and an exact finite equivalent of the R1.H2 interval condition. [The Shiu adaptation](shiu.md) counts consecutive near-progressions with relative gap error O(X^−α) for α<1/14 and square-root parameter X. Equality of gaps is still needed. The fixed-pair argument above passed a separate written arithmetic review.

[Improved lattice estimate](lattice-tail.md) extends the Shiu count to α<1/4 by counting integer points in a box according to their rank. For each ε>0 it gives infinitely many consecutive triples with absolute gap difference O(N^(3/8+ε)) in terms of the first term N. This is unconditional written work with [two Lean checks](LatticeTail.log) and [finite comparisons](lattice_check.log). It does not force the difference to vanish.

[Counting exceptional planes by a quadratic integer](quadratic-tail.md) improves the near-progression exponents to 5/14+ε unconditionally and 1/3+ε under three-term abc over ℚ and ℚ(√D), with respect to the first term. The [Lean log](LatticeTail.log) covers four algebraic facts. [Exact samples](quadratic_check.log) are separate from the asymptotic argument. Exact equality of gaps remains unresolved.

[Exhaustive reproduction of van Doorn's exact D=23 progression](exact23.md).
Two independent full integer scans from opposite endpoints agree. The
[Lean soundness proof](Exact23.lean) connects a Boolean row test to a
necessary lower bound on every possible H2 witness. [Proof audit](exact23-proof.log).
The general question of unboundedness remains open.

The written [quadratic-tail argument](quadratic-tail.md) passed separate
mathematical review. Its claims concern approximate progressions.

The [compiled Lean verifier](exact23-final.log) also passed the full
94,116,558 row tests for the D=23 example. This is separate from the
kernel proof of soundness.

[An exact progression with no squares and a descent by rational scaling](rays.md).
Lean checks [the example](ZeroSquares.log) and [the interval lemmas](RayBound.log).
Two implementations agree on all 385 successful rescalings of the ten
ratios found through 10¹⁶. All 27 squareless cases share one ratio.
The remaining question is whether infinitely many distinct ratios work.

[Classification of all two-square candidates](odd-pell.md).
The least seed t gives an exact index condition T(t) | m. Infinitely
many different orbits evade every fixed finite list of nontrivial odd
composition degrees. The [Lean audit](OddPell.log) covers the norm
identity and congruences. The interval test remains essential.

[Uniform conditional reduction for varying Pell orbits](rough-pell.md).
Along candidates with D and the least prime factor of the index tending
to infinity, sharp higher abc and the binary radical inequality force
every extra powerful term to have squarefree cube factor x^o(1).
The [Lean checks](RoughPell.log) and [symbolic tests](rough_check.log)
cover identities, not the full curve argument. A subpower cutoff still
leaves the simultaneous exclusion problem.

The written varying-orbit radical argument passed independent mathematical review under its stated assumptions. The estimates are ineffective.

[Algebraic intruders through degree 12](small-covers.md).
Under the homogeneous binary radical inequality, on the actual D=23
Pell conic only the known degree-seven formula can occur infinitely
often among any fixed finite list of relations of Q-degree at most 12.
The [unit-root proof](outside.md) includes the degree-12 case. Two
separate searches agree on [52 reductions](residue_check.log).
Higher degrees and witnesses varying outside any fixed list remain open.

[Composite odd-part degrees through 22](dec16-degree22.md).
Under the same hypothesis the residual search over \(\mathbf F_{23}\) is now
exhausted for minimal degrees 16, 18, 20 and 22 on the \(D=23\) conic.
At degree 22 all nine residual pairs are imprimitive and the quartic part has
no candidate. The checker `dec16-degree22-check.py` audits the retained data.
The unbounded degree question remains open.

[Prime-degree branches](prime-covers.md). For every minimal prime
degree p≥17 other than 23, a surviving algebraic branch must have
exactly four odd roots and cube-factor exponent 2/p. This uses the
homogeneous radical inequality. The [local tests](prime_checks.log)
are independent of the written general proof. Four-centre branches
remain possible. The earlier finite degree review covered n≤11.

[Reflection in every prime degree](prime-reflection.md). The four-centre
case in the preceding entry is now excluded for all primes p≥13 other
than 23, under the same homogeneous radical assumption. The separate
seed-conic argument covers 23. Taken with the small-degree classification,
the only infinite prime-degree branch is the known degree-seven formula.
The [Lean audit](OrbitIdentity.log) covers three supporting identities.
This is a statement about minimal degrees of fixed algebraic components
over the actual conic. It leaves composite degrees and the general
consecutiveness problem open.
