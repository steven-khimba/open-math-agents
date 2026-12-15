# H1 analytic stream: eps/gamma progressions, root congruences, minimal seed primes (2026-12-10)

Stream 3 of `erdos1052-five-stream-plan-2026-12-10.md`. Replay:
`experiments/h1_analytic.py` (all assertions pass). Setting as in
`erdos1052-h1-seed-forest-identity-2026-12-10.md`: unique repeated odd prime
`z` with exponent 2, seven survivors `z ∈ {3,5,11,139,181,199,271}`,
`2^a+1 = z^ε·∏_{q∈R} q` (roots `R`, squarefree away from `z`),
`ε+γ = resid = 2−d₀`, `Σ_{q∈G} v₂(q+1) = a+1−V_z`.

## The eps table, exact progressions

`ε ≥ 1 ⟺ z | 2^a+1`. With `a₀ = ord_z(2)/2` (even order case), `ε ≥ 1 ⟺`
`a = a₀·odd`, and then LTE (`z | 2^{a₀}+1`, `v_z(2^{a₀}+1)=1` verified)
gives `ε = 1 + v_z(a/a₀)`. Combined with `ε ≤ resid`:

| `z` | `ord_z(2)` | `ε≥1` condition | cap from `ε≤resid` | `γ` |
|---|---|---|---|---|
| 3 | 2 | `a` odd | `v₃(a)=0` (resid 1) | `1−ε ∈ {0}` when `ε=1`, else `ε=0` impossible for odd `a`; `a` even ⇒ `ε=0, γ=1` |
| 5 | 4 | `a=2·odd` | `v₅(a/2)≤1` | `2−ε` |
| 11 | 10 | `a=5·odd` | `v₁₁(a/5)≤1` | `2−ε` |
| 139 | 138 | `a=69·odd` | `v₁₃₉(a/69)≤1` | `2−ε` |
| 181 | 180 | `a=90·odd` | `v₁₈₁(a/90)≤1` | `2−ε` |
| 199 | 99 (odd) | impossible (`ε=0` always) | — | `2` |
| 271 | 135 (odd) | impossible (`ε=0` always) | — | `2` |

For odd order, `ε=0` is a proof, not a search result: `2^a ≡ −1 (mod z)`
would give `ord_z(2) | 2a` and the order being odd forces `ord | a`,
hence `2^a ≡ 1 ≢ −1`. Control: `(z,a)=(3,1)` gives `ε=1, γ=0`, `G` empty,
`n=90`. The identity `K_z·z^{resid} = 2^{V_z}` is re-verified for all seven.

Consequences worth stating plainly:

* `z=199,271`: every root product is `2^a+1` itself (no `z` factor), and
  the seed forest must pay `γ=2` copies of `z` from successors in `G`.
* `z=181`: the `ε≥1` branch lives only on `a = 90·odd`, so `a ≥ 90` there;
  the `ε=0` branch has `γ=2`.
* `z=3`: resid is 1, so `v₃(a)=0` whenever `a` is odd; even `a` forces
  `ε=0, γ=1`.

## Root-order congruences

Every root `q | 2^a+1` satisfies `2^a ≡ −1 (mod q)`, `2^{2a} ≡ 1`, hence
`v₂(ord_q(2)) = v₂(a)+1`, the odd part of `ord_q(2)` divides the odd part
of `a`, and `q ≡ 1 (mod 2^{v₂(a)+1})`. Verified for all prime factors of
`2^a+1` for `a ≤ 64`. In particular a root in the `ε`-branch progression
above inherits both: its order's 2-part is pinned by `v₂(a)`, and
`a/a₀` odd pins `v₂(a) = v₂(a₀)`.

## Minimal seed prime

Let `q₁` be the least prime of `G`. Its odd successor factors are
`< q₁`, hence not in `G`; residual capacities on the forced closure are
zero, so `odd(q₁+1) = z^{γ₁}` with `γ₁ ≤ γ ≤ 2`, i.e.
`q₁ = 2^d·z^{γ₁} − 1` prime. Enumerated for `d ≤ 120` (script output):
e.g. for `z=3` the `γ₁=0` values are the Mersenne primes
`7,31,127,8191,131071,…`; only `q₁=11` among the enumerated `z=3` values
has even `ord_{q₁}(2)` (10), i.e. only `11` can be a **root** — every
Mersenne prime `2^d−1 > 3` has odd order `d` and can never divide any
`2^a+1`. Root-compatible minimal values per `z` (where
`v₂(ord)=v₂(a)+1` and `odd(ord)|odd(a)`):

| `z` | root-compatible `q₁` (q₁, ord, v₂(a), odd part) |
|---|---|
| 3 | (11, 10, 0, 5) |
| 5 | (3, 2, 0, 1), (19, 18, 0, 9) |
| 11 | (3, 2, 0, 1), (43, 14, 0, 7), (241, 24, 2, 3) |
| 139 | (277, 92, 1, 23) |
| 181 | (3, 2, 0, 1), (65521, 1170, 0, 585) |
| 199 | (397, 44, 1, 11), (79201, 3600, 3, 225) |
| 271 | (541, 540, 1, 135) |

So if the least seed prime is Mersenne `>3` (the generic enumerated case),
it is a non-root: some larger seed prime pays it exactly once. This does
not bound `a`, but it restricts the bottom of every seed tree.

## Honest endpoint

No bound on `a` follows from these ingredients: the dyadic sum
`Σ_G v₂(q+1) = a+1−V_z` grows with `a`, `|R| ≤ Σ_G v₂(q+1)` is vacuous for
large `a`, the abundance identity is automatic (seed-forest note), and the
`ε/γ` progressions are infinite families. What the analytic stream adds
is (i) the exact `a`-progressions and `v_z`-caps per survivor, (ii) the
root congruences, and (iii) the minimal-prime root-compatibility lists —
the constraints any seed forest for large `a` must satisfy, complementing
the per-`a` exact ILP of Stream 2 (`erdos1052-h1-targeted-ilp-2026-12-10.md`
and its update). A bound on `a` still requires a bound on the seed forest
itself (e.g. on `Σ_G v₂(q+1)` in terms of `log S` under indegree 1), which
remains open.
