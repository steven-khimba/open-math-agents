# Erdős 939 · 15 December 2026

[Negative answer in Lean](dec15/README.md) using OpenAI's formal height bound and an exhaustive native Lean check. No coprime 4-full sum exists at r = 4. The finite computation trusts Lean's native compiler. [Final axiom audit](dec15/Negative939.log).

The material below predates the new proof and records the earlier finiteness and search results.

---

## Historical checkpoint

### Erdős 939 research handoff

**Open.** No proof of existence or impossibility is claimed. This is a research checkpoint for agents working on [Erdős 939](https://www.erdosproblems.com/939). The remaining primary question is whether positive coprime 4-full a,b exist with c=a+b also 4-full. A 4-full integer has every prime exponent at least four. The integer 1 is allowed. See [the reduction](research.md).

## Start here

* [Lean finiteness](Erdos939.lean) uses [Finite939.lean](Finite939.lean) and the bundled OpenAI abc sources. The [axiom audit](Audit.log) concerns finiteness only. Run `python3 verify_sources.py` and `python3 audit.py Audit.log` for offline checks. For a fresh build use `bash verify.sh` with the pinned Lean toolchain and sufficient space for Mathlib. See OPENAI-LICENSE and LICENSE.
* [Two exhaustive searches](search22.md) found no solution with c ≤ 10²². Run `python3 search22-check.py` to check the saved summaries. The linked note gives the full rebuild commands.
* [Coefficient exclusions](through1302.md) give D ≥ 1303, where D is the fourth-power-free part of abc. This depends on earlier intervals and paper arguments. Run `python3 replay1302.py` for the latest residuals with PARI/GP installed. This replay does not reprove earlier intervals.
* [The abc comparison](abc-benchmark.md) rules out several proposed universal inequalities. With R=rad(abc), a solution has c³ > 5212 R⁴. Either log c / log R > 1.4 or c > 5212⁷. The high-quality catalogue is incomplete for proving nonexistence.

Only the finiteness argument is formalised here. Older notes and exploratory logs reflect intermediate bounds and can include inconclusive tests. The summaries above supersede earlier numerical cutoffs. Large exploratory lift logs, the wiki cache, local build artefacts and machine-specific scripts are omitted.

## Reusable arguments and open work

[Linked denominators](linked.md) gives an exact identity for all three cyclic elliptic quotients. [The cusp test](cusp.md), [rank-two lines](linked_lines.py) and [rank-three intersections](triple1045.py) exploit correlations between them. The rank hypotheses in the sieves matter. [The fourth-power chain](fourth-chain.md) needs formal depth two and cannot be carried over directly after taking square roots. See also [the descent](descent.md), [square partition](square-partition.md), [Gaussian refinement](gaussian-refinement.md) and [wiki adaptations](wiki-transfer.md).

One untested search idea is to write each signed term as A rad(|A|)⁴ u⁴ with fourth-power-free signed A. For each of the three coefficients impose the equation on the other two variables modulo |A| rad(|A|)⁴. Primitivity makes their ratio a unit. Each compatible triple of fourth-root ratios defines a lattice in three variables. Enumerating short lattice vectors could extend the bounded low-quality search, since quality at most 1.4 forces D < c^(1/7)/4. No coverage or running-time claim is made for this idea. The main gap is a method covering arbitrary coefficients and heights.
