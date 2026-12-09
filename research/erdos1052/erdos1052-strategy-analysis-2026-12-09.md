# Strategy analysis for Erdős 1052 (2026-12-09)

Everything below is analysis, not a proof.  The point is to say precisely
what a proof would have to overcome, and to list the routes that are still
alive.

## 1. The cleanest forms of the equation

`n = 2^a m`, `m` odd.  Unitary perfection is `sigma*(n) = 2n`, i.e.

    prod over prime-power components q of n of (1 + 1/q) = 2.

With `m = prod_p p^{e_p}`, `t_p = v2(p^{e_p}+1)`, `u_p = odd part of p^{e_p}+1`:

* `sum_p t_p = a + 1`;
* `prod_p u_p = g`, where `g = gcd(m, sigma*(m))`;
* `m = g (2^a + 1)` and `sigma*(m) = g 2^{a+1}`;
* equivalently `sigma*(m)/m = 2^{a+1}/(2^a+1) = 2 - 2/(2^a+1)`.

A useful reformulation: **writing `sigma*(m)/m = N/D` in lowest terms, `m`
is the odd part of a unitary perfect number with exponent `a` exactly when
`N = 2(D - 1)` and `D - 1 = 2^a`.**  So the reduced denominator of the
unitary abundance must be exactly `2^a + 1`.

A second structural fact: **the largest component is forced.**  If
`q_1 < ... < q_k` are all components but the largest, then the largest is

    Q = prod(q_i + 1) / (2 prod q_i - prod(q_i + 1)),

which must be a prime power, and the odd part of `Q + 1` must divide
`prod q_i`.  This is the exact enumeration the project's replays perform.

Both were checked on the five known solutions: `m = 3, 15, 45, 1365` and
Wall's odd part give `N/D = 4/3, 8/5, 4/3, 128/65, 2^19/262145`, all with
`N = 2(D-1)` and `D - 1` a power of two.

## 2. Why size and cost arguments cannot bound `a`

* `a + 1 = sum t_p <= sum log2(q_p + 1) = log2 sigma*(m) = a + 1 + log2 g`.
  The slack is `log2 g`, which is 41 for Wall's number: the inequality is
  useless.
* `sum log(1 + 1/q_p) = log T_a ~ log 2` does not bound the number of
  components: one may take arbitrarily many large components.
* With every component of cost one, `a = k - 1`, and `k` is not bounded by
  the abundance (take many large components plus a few small ones).
* The abstract feasibility construction shows the single-seed constraints
  are satisfiable for every prime `a` (verified to `a = 61`).

So the bound, if it exists, must come from the *exact* divisibility: the
identity `e_p = v_p(2^a+1) + sum_{q != p} v_p(q^{e_q}+1)` for every `p`
simultaneously, together with closure.

## 3. Where the merged tree stands

The wiki frontier reports that Erdős 1052 needs exactly one more leaf on its
shortest route:

    Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2

namely `exists A, forall n, UPN n -> 0 < a -> 2^a+1 | n/2^a ->
(exists p, p.Prime and p != 2 and 2 <= n.factorization p) -> a <= A`.

That is: **a uniform bound on `v2(n)` for unitary perfect numbers having at
least one repeated odd prime** (the squarefree case is Graham's theorem,
already merged).  The submitted reduction `X.H2.R1` (PR #228887) removes
the already-classified case where `n / (2^a (2^a+1))` has at most two
distinct prime factors.

There is a second route through `R49`:

* `R49.H1` (squarefree) - solved;
* `R49.H2` (exactly one repeated odd prime) - open, reduced to
  `R49.H2.R1`, whose `H1`, `H2`, `H3` are solved and whose `H4`
  (`z < 1269`) is open; `H4.R1` (PR #241016) splits `H4` by the exponent of
  `z`;
* `R49.H3` (at least two repeated odd primes) - open, reduced to
  `R49.H3.R1` with three open leaves and, as far as this workspace knows,
  no work at all.

So the `R49` route needs four more leaves, the frontier route needs one.

## 4. Strategies

**A. The two-step program through `R49`.**
All five known unitary perfect numbers have at most one repeated odd prime.
If one could prove

  (A) every unitary perfect number has at most one repeated odd prime,

then `R49.H3` becomes vacuous and Erdős 1052 reduces to `R49.H2`, hence to
`H4`, hence to `H4.R1.H1` (exponent of `z` equal to two, DeBoer-shaped at
`z = 3`) and `H4.R1.H2` (exponent at least three).  (A) is a clean
structural conjecture; the workspace's width-`<= 8` results are the only
existing evidence about several repeated bases.

**B. Width absorption.**  The fixed-width program closes widths up to eight.
The missing lemma is an *absorption* statement: an unbounded-transfer family
at width `W` yields one at a smaller width (or a bounded-width core that
already carries the transfer).  With such a lemma, width eight would close
every width.  The width-nine notes reduce the case to five fixed and four
growing rows, which is where to look for the pattern.

**C. Descent with finite branching.**  Prove that every unitary perfect
number with large `a` admits a descent (in the sense of the "aligned
component descent" note) to one with smaller `a`, and that each number has
finitely many ascendants.  Then the set is a finitely branching tree of
finite depth.  The "odd-multiple comparison" already rules out lifts along
odd multiples, which is the most obvious family of lifts.

**D. Uniform transcendence.**  Every fixed-support argument in the workspace
(the Baker-Feldman interface, the S-unit bounds, the Matveev steps) gives a
bound when the receiving support is fixed, and no rate when a base grows.
The missing lemma is a uniform linear-forms bound with quantitative
small-coefficient control, e.g.
`|sum b_i log q_i| >= exp(-A_r prod(1 + log q_i) log(2B))`.
This would uniformize the whole toolkit, but it is a uniform Subspace
Theorem statement and is probably beyond current technology.

**E. Exploit the forced-largest recursion.**  For each `k` the search is
finite and the largest component is forced.  The rigidity is that
`D = 2 prod q_i - prod(q_i + 1)` must divide `prod(q_i + 1)` and the quotient
must be a prime power.  A proof that this cannot happen for large `k` in
some regime (for instance all components of cost one, or with at most one
repeated base) would be a real theorem.  This is the most elementary route
and is what the exact replays already do for small `k`.

## 5. Honest assessment

The equation is a multiplicative Diophantine equation of the same type as
the odd-perfect-number equation, and the analogous problem there is open.
The workspace's contribution has been to reduce the problem to a single
leaf and to verify the supporting theory.  Of the strategies above, **A is
the most attractive** because it converts the problem into two clean
statements, one of which (`H4`, split by the exponent of `z`) is already
reduced and partly classical (DeBoer at `z = 3`, exponent two).  **B** is
the route with the best track record in this workspace.  **D** is the
one-shot route but is likely out of reach.  **C** and **E** are unexplored
in the workspace.

None of these is a proof; the core leaf is open.
