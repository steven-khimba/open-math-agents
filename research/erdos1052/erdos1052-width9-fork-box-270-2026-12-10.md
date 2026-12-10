# Width-nine fork: rectangular replay and total-cost check to 270 (2026-12-10)

Run `python3 experiments/w9_fork_box.py 90` for the rectangular control
or `python3 experiments/w9_fork_box.py 270 --total-cost` for the simplex.

## Extended box

Same fork system as `erdos1052-width9-fork-cost-box-2026-12-09.md` /
`erdos1052-width9-three-singleton-candidates-2026-12-09.md` (anchor `p=3`):
`q^f+1 = 2^c·3^u·s·t`, `s+1 = 2^d·3^v`, `t+1 = 2^{d'}·3^{v'}`,
`u+v+v' ≤ δ ∈ {1,3}`, `s,t` prime `≠3`, `q` prime distinct from `3` and the
anchor partner (`5` resp. `7`), `f` prime. Search over `c,d,d' ≤ B`;
daughters are required prime *before* forming `N = 2^c·3^u·s·t − 1`
(previous notes counted candidates the same way up to their convention).

* `B=45` rerun (validation): 35,505 candidates, no hits. (The one spurious
  hit before fixing the exponent filter was `(δ,q,f) = (3,13,2)`:
  `13²+1 = 2·5·17` with `s+1=2·3`, `t+1=2·3²` — excluded because the fork
  structure needs **odd** prime `f`; `f=2` is not a fork exponent.)
* **Rectangular `B=90`: 113,130 candidates, no valid fork.** Each
  coordinate is at most 90.
* **Total cost `c+d+d' ≤ 270`: 361,694 candidates, no valid fork.**
  The counts are 55,384 at `δ=1` and 306,310 at `δ=3`. All costs are
  positive, so each daughter cost is at most 268. For each tested
  daughter pair the loop runs `c=1,…,270−d−d'`. For example, the
  `δ=1` pair `s=7,t=31` with `u=0` admits `(c,d,d')=(91,3,5)`.
  The rectangular control omits it.

The general fixed-set bound is `C_S ≥ 11`. The stronger `C_S ≥ 47`
uses the [all-high three-singleton hypotheses](erdos1052-width9-cost-lower-bound-2026-12-09.md).

Prime-power test is exact (`integer_nthroot` for every odd prime exponent,
then primality of the root).

## Analytic side: what closing the fork still needs

Write `A = 2^c3^u`, `B = s+1`, `C = t+1` (all `{2,3}`-units). The fork is

    q^f = A(B−1)(C−1) − 1 = ABC − AB − AC + A − 1,

a four-term expression in S-units (`S={2,3}`) minus a prime power — not a
two-term S-unit equation, so the effective S-unit theorem does not apply
directly. The three-logarithm form (see
`erdos1052-width9-fork-three-log-2026-12-09.md`)

    f·log q − C₂·log 2 − C_p·log p = log(1−1/B) + log(1−1/C) − log(1+1/q^f)

has `C_p ≤ 5` in the known local cores, and Matveev bounds `f` in terms of
`log q` (vacuous uniformly) — the missing input remains a bound on `C₂`
(equivalently on `q^f`). The size relation `f·log q ≈ C₂·log 2` forces
`f = O(C₂)` and, in the non-baseline case, constraint (B) gives
`s,t ≥ 2f+1`, so `|Λ| ≤ 2/(2f+1) + 1/q^f`, using
`−log(1−1/B) ≤ 1/(B−1)`. Combined with Matveev this
is `log f < K·(1+log B)·log q·log 2·log p` with `B = max(f,C₂,C_p)` — still
growing in `q`, hence no uniform bound. No new ingredient closing the fork
was found in this stream; the box extension to `C₂ ≤ 270` is the concrete
progress, and the sub-case remains open beyond it.

## One baseline daughter with a tight budget

Suppose `δ=1`, `s | q+1`, `t ∤ q+1`, and `3 | q+1`.
By LTE the contribution at 3 is `u = v₃(q+1) + v₃(f)`.
The budget forces `u=1`, `v₃(q+1)=1`, `f ≠ 3`, and `v=v'=0`.
Both daughters are therefore Mersenne primes greater than 3,
`q+1=2^c·3·s`, and `H_f(q) = (q^f+1)/(q+1) = t`. The latter
uses that the total valuation at the baseline daughter is one.

Modulo 3, `q ≡ -1` gives `H_f(q) ≡ f`, and the odd Mersenne index of
`t` gives `t ≡ 1`. Hence `f ≡ 1 (mod 3)`. If `c=1`, then
`q ≡ 1 (mod 4)` and the alternating sum `H_f(q) ≡ 1 (mod 4)`,
contradicting `t ≡ 3 (mod 4)`. For `c=2` the same sum gives
`f ≡ 3 (mod 4)`, and for `c≥3` it gives `f ≡ 7 (mod 8)`.
This leaves the size of `c` open.
