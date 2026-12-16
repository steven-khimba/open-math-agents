# LTS Wiki reuse for Erdős #938

Read-only review on 12 December 2026. The [frontier](https://wiki.lefttosolve.com/api/frontier/Erdos938.erdos_938)
showed one open leaf, R1.H2, with no identical solved statement. The
[problem dossier](https://wiki.lefttosolve.com/api/problem/Erdos938.erdos_938)
includes the completed reduction from H2 to the original problem.

The [search script](scan.py) collected the first 50 proved matches per
query over 18 phrasings, giving [759 distinct results](results.json).
This is a candidate screen, not an exhaustive search. The [A119242
declarations](shiu.json) also came from the problem endpoint. A proved
implication can still depend on an open hypothesis.

- [MO 319299, nat_sq_gap](https://wiki.lefttosolve.com/api/decl/399925)
  by @kent234535 is reused directly in [WikiSlots.lean](../WikiSlots.lean).
- [#364, same_weight_gap](https://wiki.lefttosolve.com/api/decl/932066)
  and [A119242, slot_unique](https://wiki.lefttosolve.com/api/decl/566890)
  inspired the proof that a cube factor t≥2 occurs at most once in the
  entire closed interval of any clean triple. This strengthens the
  one-slot assertion and requires no gcd hypothesis. By contrast
  [repeated_kernel_gap](https://wiki.lefttosolve.com/api/decl/932080)
  assumes coprimality and bounds the first term by the squared gap.
- [A119242, hit_index_bound](https://wiki.lefttosolve.com/api/decl/566894)
  gives a finite range. Our version retains t³<c and checks only the
  largest multiple below c and, if it equals the middle term, its
  predecessor. The Lean equivalence clean_iff uses the literal H2
  interval condition, including nonsquarefree indices.
- [#364, arithmetic_progression_bound](https://wiki.lefttosolve.com/api/decl/932191)
  assumes its H1 abc input and gives a≤C h⁵ for step h. This is compatible
  with h comparable to √a. [all_gap](https://wiki.lefttosolve.com/api/decl/932219)
  assumes an eventual gap estimate. Neither proves H2.
- [A119242, many_box_visits](https://wiki.lefttosolve.com/api/decl/566923)
  and [shiu_gap](https://wiki.lefttosolve.com/api/decl/566925) count visits
  over ordinary integer indices. [The shrinking target adaptation](../shiu.md)
  handles two adjacent gaps and a prescribed endpoint core. This
  is a mathematical argument, not a local replay of the full Shiu proof.

From erdos938 run `bash check.sh WikiSlots` and `python3 wiki/check.py`.
The [Lean log](../WikiSlots.log) records the axiom audit, and the
[integer tests](check.log) compare the finite criterion with direct
enumeration and sample the shrinking target with D=23, α=1/16.
