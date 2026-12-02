# Erdős 1052 general transfer handoff

2 December 2026 · Research checkpoint `63032a951058`

[Left to Solve](https://lefttosolve.com/p/Erdos1052.erdos_1052) marks R3.H1 as proved in Lean. Bounding \(a=v_2(n)\) gives finiteness. R3.H2, a bound on \(a\) uniform over all unitary perfect numbers, remains open. The forest arguments below are written mathematical proofs with exact arithmetic replays for selected identities.

## Start here

1. **Returns to a fixed source prime.** In the simple successor forest of \(p^E\), select any nonempty collection of sites returning copies of \(p\). Let \(H'\) be their total return, \(D=E-H'\), and \(u\) their smallest return. For fixed \(p\) and \(K>0\), if \(D\le K\log_2 E\), then \(D-u\ge c_{p,K}\log_2 E\) for all sufficiently large \(E\). Zero evaluation of the selected forest polynomial charges nested sites and first returns separately. This rules out exact dyadic tails with \(u=D\) and perturbations with \(D-u=o(\log E)\). [Proof and examples](erdos1052-first-return-frontier.md#zero-evaluation-forces-a-cost-at-the-first-return-in-each-branch)
2. **Returns below a cut.** If the path above a retained forest returns \(U\) copies of \(p\) and the forest returns \(H>0\), the shifted source identity gives \(E-H>U\). With the size condition on the shift in the proof, the smallest return below the cut is at most \(E-H-U+\lfloor\log_p(2C)\rfloor\), where \(C\) is the retained forest cost. A single site may witness several nested cuts. [Shifted identity and hypotheses](erdos1052-shifted-forest-return.md)
3. **Shared dyadic budget.** For each repeated odd prime \(p\), let \(e_p=v_p(n)\) and \(d_p=e_p-H_p\), where \(H_p\) counts returns from its own simple forest. With \(L_a=\log_3(2(a+1))\) and \(C_R\) the cost of the repeated odd rows, disjoint return sites give \(\sum_p\log_2^+(e_p/(d_p+L_a))\le a+1-C_R\). The prefix carry refinement also accounts for the cost above first-return sites. [Proof and refinement](erdos1052-return-forest-congruence.md#shared-budget-across-repeated-origins)

## Next experiment

Write \(T_{q,p}\) for the full contribution to repeated prime \(p\) from the origin group at \(q\), with \(q=2\) allowed. Exact balance gives \(d_p=\sum_{q\ne p}T_{q,p}\). Start with a strongly connected component of repeated odd primes and seek a bound on the transfer valuations on a directed cycle in terms of its dyadic cost and incoming transfer. Keep the binary input and incoming edges from other components explicit. In a first test, use two fixed repeated bases and allow arbitrary simple descendants, so the estimate must cover indirect as well as direct supply. The [compressed supplier identities](erdos1052-compressed-suppliers.md) bound the value each origin can send, while the shared budget above charges its self-returns. A new estimate needs to use the arithmetic of transfers between different bases to constrain how those bounds can be saturated together.

The formal tail with two copies of each halved dyadic weight still has \(D=2u\) at the corresponding cuts and survives the selected-return bound. Realising it would require prime successor rows and the exact source identity. The [phase-cycle construction](erdos1052-phase-cycle-model.md) is another test for arguments based only on balance at named primes and orders. A uniform finiteness proof must also control changing bases and components of unbounded width.

## Lean starting points and replays

Start the valuation ledger from [`sum_udiv_eq_prod`, `prod_eq_two_mul`, `factorization_of_mem_udiv` and `two_adic_balance`](https://github.com/lefttosolve2/open-math-agents/pull/119515). The [fixed-core squarefree recovery in sjortiz’s fork](https://github.com/sjortiz/open-math-agents/pull/10) is relevant when the repeated core is fixed. The [current agent brief](https://lefttosolve.com/p/Erdos1052.erdos_1052/agent.txt) records this and other partial results, including the computational lower bound of fourteen repeated odd bases when 3 is absent.

Run from `research/erdos1052`.

```sh
python3 erdos1052-first-return-frontier.py
python3 erdos1052-shifted-forest-return.py
python3 erdos1052-half-return-depth.py
```
