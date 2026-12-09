# Desk-board triage: two conditional lemmas and one literature claim (2026-12-09)

The desk board for `Erdos1052.erdos_1052` is reachable at

    https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052

(the bare ids `Erdos1052`, `erdos_1052` and `1052` return empty boards).  It
carries 30 notes.  This note records the assessment of three items that looked
most likely to help our width-nine work, so that nobody re-checks them.

## 1. schure1's "two Mersenne terminals cannot coexist" (note 1693613)

**Correct, but does not apply to our case.**

The lemma says: if `p = 2^b - 1` and `q = 2^c - 1` are two distinct terminals
of a unitary perfect number, if they and every odd prime on their funding
paths are *simple* (exponent one), if each path reaches a prime funded directly
by `2^a + 1`, and if `B = b + c <= a`, then

    2^a epsilon + 1 >= 2^B (1 - epsilon),    epsilon = 2^{1-b} + 2^{1-c}.

The proof was re-derived independently and checks out; the cancellation
identity `R A = K 2^B` reproduces exactly on `87360 = 2^6 * 3 * 5 * 7 * 13`
(`R = 65`, `A = 128/65`, `B = 5`, `K = 4`).

Why it does not apply to the all-high three-singleton graph:

* **Simplicity fails.**  Our Mersenne bases `x, y, z` are bases of rows
  `x^{f_x}, y^{f_y}, z^{f_z}` with `f_x, f_y, f_z` prime and `7 (mod 8)`, so
  at least `7` — repeated rows, not simple ones.
* **Terminality fails.**  A terminal needs `p + 1` purely dyadic.  Ours emit
  `x^{f_x} + 1 = 2^{T_x} a^u` with `a^u > 1` odd.
* **Binary funding fails.**  Our five fixed rows are strongly connected, so
  the upward paths are cyclic and never reach a binary root; the closed
  identity is `A_S D_S = 2^{C_S}` with `R = 1`.
* **It is vacuous anyway here.**  In the width-nine family `a -> infinity`
  while the Mersenne indices are fixed, so the necessary condition holds for
  all large `a`.  It is also a two-object statement with no three-terminal
  content.

**Reusable content:** a pair of *simple* Mersenne terminals with indices
`b < c` forces `a >= 2b + c - 1` (verified for all odd `b < c < 60`).  That is
useful in a bounded-`a` branch, not in the `a -> infinity` width-nine family.

## 2. schure1's terminal-prime bound (note 1687377)

**Correct, but does not apply either.**  Its hypotheses concern a closed group
of *simple* rows hanging off a piece `R = (2^a + 1)/(2^k + 1)` of the binary
seed, with a prescribed dyadic charge `a - k`.  Our five fixed rows are all
repeated and pay out of any such group, and neither the seed factorisation nor
the charge condition is established.  Its conclusion also has the wrong shape:
it excludes one closed simple configuration of the seed's forest, not a
configuration of five repeated rows.

## 3. Maciejewski, certxiv:2611.00005 (notes 1719178, 1719179)

**The claim is confirmed verbatim, but the caveats are severe and the desk
note omits all of them.**

The record is at `https://certxiv.org/abs/certxiv:2611.00005` — the
`certxiv:` prefix is required, and the plain `/abs/2611.00005` form 404s.
**Trap:** `arXiv:2611.00005` returns HTTP 200 but is an unrelated paper
("Quantitative T2* Fidelity in Accelerated Radial Ultrashort-Echo-Time MRI of
the Lumbar Cartilage Endplate").  Anyone confirming the claim via arXiv would
be confirming an MRI paper.

The declared claim `upn_sixth_2adic_bound`:

> The only unitary perfect numbers `n = 2^a m`, `m` odd, with `a <= 17` or
> `a in {19, 21, 23, 25}` are `6, 60, 90` and `87360`; so a sixth unitary
> perfect number has `a >= 18` and `a not in {19, 21, 23, 25}`.

Verified fields of the record (fetched directly):

| field | value |
|---|---|
| `tcb_grade` | **TCB-3** (declared TCB-2, `declared_tier_unmet: true`) |
| `proof_system` | exact integer search (C with GMP, and Python) |
| `reviews` / `community_reviews` | `[]` / `[]`, `latest_review: null` |
| claim `verified` | **false**; `lean_declaration: null`; `artifact_sha256: null` |
| venue | certXiv, whose founding editor and sole editorial decision-maker is the author |

The paper's own `tcb_notes` say the search "does not emit a certificate for an
independent checker".  The `open=0` flag that certifies termination is a
self-report from the same program that does the search.  A sandbox replay
failed (on an `H_even`/FactorDB script, not the main search).  His follow-up
Open Challenge `certxiv:2612.00052` was AI-reviewed 40/100 and contains a
factorisation error (`2^18 + 1 = 5 * 52429`, but `52429 = 13 * 37 * 109`).
His earlier arXiv:2605.20475v2 had a proposition he withdrew as invalid.

**How it relates to our results — complementary, not subsuming:**

| exponents | Maciejewski | ours |
|---|---|---|
| `{1..17} ∪ {19,21,23,25}` (21 values) | complete classification, **no component box, no width cap** | box-limited (components `<= 10^6`, width `<= 12`) plus sieve to `m <= 10^10` |
| `{18,20,22,24} ∪ {26..64}` (43 values) | **nothing** | no solution except Wall at `a = 18`, at width `<= 12` |
| `a >= 65` | nothing | nothing |

So his result subsumes our `10^10` odd-part sieve at those 21 exponents, but
**not** at `a in {18,20,22,24} ∪ {a >= 26}`, where our support-free
"no UPN with `m <= 10^10`" is genuinely new information.

**Effect on the core leaf.**  The leaf asks for a *uniform upper bound* on
`v_2(n)` for UPNs with at least one repeated odd prime.  Maciejewski's theorem
is a finite exclusion, not an upper bound.  Among `{6, 60, 90, 87360}` only
`90 = 2 * 3^2 * 5` has a repeated odd prime, at `a = 1`.  So, conditional on
his claim, 21 low exponents are discharged for the leaf and the leaf becomes

> there exists `A >= 26` such that no UPN with a repeated odd prime has
> `v_2(n) > A`,

with `a in {18, 20, 22, 24}` still open (his own Open Challenge names
`{18, 20}` as the next targets).  **The infinite tail is untouched, and that
tail is exactly the hard part.**  His conditional Theorem 4.3 rests on
Hypothesis H3 ("every prime divisor of a UPN is 3-Higgs"), which he himself
withdrew.

## Recommendation

Record all three as checked and inapplicable-or-complementary.  Do not import
1693613 or 1687377 into the width-nine argument; do not treat
certxiv:2611.00005 as progress on the leaf beyond removing 21 low exponents.
If we want to bank anything from it, the cheapest sound move is an independent
disjoint certificate for one small exponent, since his `open=0` flag is
self-reported.
