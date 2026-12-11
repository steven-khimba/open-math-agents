# Exponent seven in the one-baseline tight fork is impossible (2026-12-11)

This advances five-stream-plan step 4 (width-nine fork and coverage) by
settling a concrete open item in the **least-origin-reaches-other / tight-fork**
branch: the exponent-7 fork with **exactly one baseline daughter**, at both
anchors `(9,5)` and `(27,7)` and at every dyadic cost.

## The open item

The [cube tight-fork note](erdos1052-width9-cube-tight-fork-2026-12-10.md)
excludes exponent 3 (and, with the congruence restrictions for every odd prime
exponent, exponent 5) above the `(9,5)` anchor at every cost. Its closing lines
say

> Exponent seven is further excluded when **both daughters are outside the
> baseline**.

and its earlier section records

> The larger budget above `(27,7)` and the larger exponents permitted by the
> congruences below remain open.

The [fork-box note](erdos1052-width9-fork-box-270-2026-12-10.md#one-baseline-daughter-with-a-tight-budget)
derives the one-baseline congruences (`f ≡ 1 mod 3`, `f ≡ 3 mod 4` for `c=2`,
`f ≡ 7 mod 8` for `c≥3`) and ends

> This leaves the size of `c` open.

For `f=7` the congruences hold (`7≡1 mod 3`, `7≡3 mod 4`, `7≡7 mod 8`), so the
one-baseline case was precisely the uncovered sub-case.  This note closes it,
and thereby bounds `c` for `f=7` (`c≤3`, then no solution).

## Setting

At an anchor `p=3` with tight budget `δ ∈ {1,3}` (partner `5` resp. `7`), one
baseline daughter means

    q^7 + 1 = 2^c · 3^u · s · t,   s + 1 = 2^d · 3^v,   t + 1 = 2^D · 3^w,
    u + v + w ≤ δ,    s | q + 1,    t = H_7(q) = (q^7+1)/(q+1),

with `s,t,q` distinct odd primes, none equal to `3` or the anchor partner.
Write `i = v₃(q+1)` and `A = q+1 = 2^c · 3^i · s`.

## Proposition

There is no such configuration, for either `δ` and for any `c,d,D,v,w`.

**Proof (all steps replayed).**

1. `t+1 = P(A)` with `P(A) = A⁶ − 7A⁵ + 21A⁴ − 35A³ + 35A² − 21A + 8`
   (substitute `q = A−1` into `H_7(q)+1`).

2. `H_7(q) ≡ 7 ≡ 1 (mod 3)` for every prime `q ≠ 3`.  Since `3 | t+1` would
   force `t ≡ −1 ≡ 2 (mod 3)`, we get `w = 0`: `t+1 = 2^D` is a pure power of
   two and `P(A) = 2^D`.

3. `t = 2^D − 1 ≡ 1 (mod 3)` (as `D` is odd), and `t ≡ 7 (mod 3^i)`, give
   `3^i | 6`, so `i ≤ 1`.  With `w=0` the budget gives `u = i` (odd LTE at
   `f=7` has no extra 3-adic term) and `v ≤ δ − i`.

4. `t ≡ 7 (mod 2^c)` and `t = 2^D − 1` give `2^D ≡ 8 (mod 2^c)`.  For `c ≥ 4`
   this forces `D = 3` (otherwise `2^D ≡ 0 mod 16`), i.e. `t = 7`, impossible
   because `H_7(q) ≥ H_7(5) = 13021`.  Hence `c ≤ 3`.

5. Put `B = A/2^c = 3^i s` (odd) and `F_c(B) = P(2^c B)/2^c`.  For `c ∈ {1,2}`
   the polynomial `F_c(B)` is **odd** for every odd `B`, so `c = D` and
   `t = 2^c − 1 ∈ {1,3}` — not an admissible daughter.  Hence `c = 3`.

6. For `c = 3`, `F₃(B) = 2^{D−3}`.  `F₃'(B)` is odd (its only odd term is
   `−21`), so `F₃` has a unique root `β` in `ℤ₂`, and Taylor expansion gives
   `v₂(F₃(B)) = v₂(B − β)`.  Hensel lifting yields
   `v₂(β+1) = 1`, `v₂(β+3) = 3`.  But `B = 3^i(2^d 3^v − 1) ≡ −3^i (mod 2^d)`,
   so for `d ≥ 4` we have `v₂(B−β) = v₂(β+3^i) ≤ 3`.  Since `t = H_7(q) ≥
   13021` forces `D ≥ 14`, a solution needs `v₂(F₃(B)) = D−3 ≥ 11`, a
   contradiction.  Thus `d ≤ 3`, and the finitely many `(δ,i,v,d)` with
   `d ≤ 3` are checked directly; none produces prime `q,s,t` in the required
   configuration.  `∎`

The argument does not use primality of `t` beyond `t > 7`, so the exclusion is
stronger than needed: no one-baseline `f=7` fork exists at either budget even
before the primality filters.

## Replay

Replay from the repository root (needs SymPy for `isprime`):

    python3 -B experiments/w9_tight_seven_baseline.py

Verified output (exit 0):

    (i)   H_7(q)+1 = P(q+1): identity verified for q=5..199
    (ii)  H_7(q) == 1 mod 3 for all prime q != 3, hence w = 0
    (iii) i = v_3(q+1) <= 1; u = i, v <= delta - i
    (iv)  c <= 3 (c >= 4 would force D = 3 and t = 7 < 13021)
    (v)   c=1,2 excluded: F_c(B) odd => D=c => t in {1,3}
    (vi)  F_3 has unique 2-adic root beta with v2(beta+1)=1, v2(beta+3)=3
    (vi)  d >= 4 impossible (v_2(F_3(B))<=3 < D-3>=11); only d<=3 enumerated
    (vi)  enumerated 19 (delta,i,v,d) cases with c=3, d<=3: no valid fork
    cross-check: raw box searched 113 primes q; no one-baseline f=7 fork
    CONCLUSION: the exponent-7 one-baseline tight fork is impossible at both anchors (9,5) and (27,7), for every dyadic cost.

An independent clean-room brute force over the wider box `c,d ≤ 39`, both
budgets, testing `q = 2^c 3^i s − 1` prime and `H_7(q)+1` a power of two,
tested 307 prime `q` and found **no** hit.

## Scope and what remains open

* Settled here: exponent **seven** with **one baseline daughter** at both
  tight anchors and every cost.  Together with the earlier results this
  excludes `f ∈ {3,5,7}` at the tight fork in all daughter topologies.
* Not touched: exponents `f ≥ 11` in the one-baseline tight fork.  The same
  `P(A)` method specializes to any fixed odd prime `f` (replace the degree-6
  `P` by `((A−1)^f+1)/A + 1`) but the 2-adic root and its valuations must be
  recomputed per exponent; this is a finite computation for each fixed `f`,
  not a uniform argument.
* The two-repeat case in which the least repeated origin reaches the other
  (both even and odd origin), and the three-to-five-repeat fixed sets, remain
  the larger open items of plan step 4.  This note settles one finite fork
  sub-case inside that frontier; it is not a closure of the frontier itself.

No existing files were modified.  Added: `experiments/w9_tight_seven_baseline.py`
and this note.
