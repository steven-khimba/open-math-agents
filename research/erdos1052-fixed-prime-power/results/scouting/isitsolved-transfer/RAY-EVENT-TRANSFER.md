# Exact event replay for specified prime-ray templates

Run `python3 replay_ray_events.py` in this directory. The script uses the Python standard library, exact integer and rational arithmetic, and deterministic trial division. It aborts with an incomplete result if a required search deadline exceeds the configured mark limit.

| Template | Mantissa product | States with deadline alone | States with tail refinement |
| --- | ---: | ---: | ---: |
| Wall-core rays starting at 3 and 7, with 5, 79, 157 and 313 forbidden | \(2048/125\) | 4 | 3 |
| Rays starting at 607, 223 and 3967 | \(2^{29}\) | 11 | 5 |
| Stress test with rays starting at 3 and 7 | \(8192/481\) | 18 | 9 |

For each template, exhaustion excludes the specified product for infinite pure continuations of all the listed rays. The remaining H2 work includes proving a covering theorem for the templates, or finding an argument that handles arbitrary parallel rays, further Mersenne starters and merges.

## Integer event deadline

Each ray advances by \(p_i\mapsto 2^g p_i-1\). Its most recent cumulative binary mark is \(s_i\), so \(v_i=p_i/2^{s_i}\) is a strict upper approximation to its limiting mantissa \(\lambda_i\). If the target product is \(U/P\), set

\[
D=P\prod_i p_i-U2^{\sum_i s_i}, \qquad M_i=P\prod_{j\ne i}p_j.
\]

The next event on ray \(i\) changes the deficit to \(2^gD-M_i\), which must remain positive. `RayEventDeficit.lean` verifies this integer identity. If the earliest next mark is \(T\), the unread tail on each ray is at most \(2^{1-T}\). Telescoping the product difference gives

\[
2^T D\le \sum_i M_i,2^{s_i+1}.
\]

This gives a finite range for the next event at every state. The replay visits ties in increasing ray-index order. It retains a branch only when its new endpoint is prime and its new deficit is positive.

## Refining the tail interval

After an endpoint \(p\equiv1\pmod3\) with \(p>5\), every later gap is odd. The classes \(1,3\pmod4\) therefore send a residue \(x\pmod5\) to \(2x-1,3x-1\), respectively. A zero residue is impossible. The total deficit in rescaled units from states \(1,2,3,4\) is bounded by \(1,4/7,1/7,11/14\), respectively. At state 3 all gaps are at least 3. State 2 must go to state 3 with gap at least 1. State 4 can go through state 2 with gap at least 1, or to state 1 with gap at least 3. State 1 has the generic bound 1. The script uses the earliest legal shift for each class and these caps to bound every unread tail. It discards a state if the product of the resulting lower endpoints exceeds the target.

## Sources and scope of transfer

- The equalization-walk result motivates complete bounded search on a monotone quantity. Its published proof and the H2 event recurrence concern different moves. [Paper](https://isitsolved.com/journal/2611.00414/shortest-equalization-walks-can-overshoot-another-attainable) · [Lean receipt](https://isitsolved.com/lean/receipts/b625da274607)
- The harmonic-block result motivates exact threshold bounds from telescoping. The mod-5 tail bounds above follow from the prime-ray recurrence. [Paper](https://isitsolved.com/journal/2611.00406/minimal-harmonic-blocks-have-an-exponential-growth-ratio-and) · [Lean receipt](https://isitsolved.com/lean/receipts/233a39b02b2d)
- The fourth-power result and its cited square-sequence proof combine finite residue checks with an exact descent. During a block of events on a single ray, the cofactor \(M_i\) stays fixed, so the recurrence is a rational remainder map. A global descent preserving primality has not been established. [Fourth-power paper](https://isitsolved.com/journal/2611.00417/twelve-doubling-sequences-describe-dobbelaeres-greedy-fourth) · [Square-sequence PR](https://github.com/lefttosolve2/open-math-agents/pull/15732)

The Lean file checks the recurrence only. The proof of the deadline and tail bounds is above, and the standalone replay carries out the three finite searches.
