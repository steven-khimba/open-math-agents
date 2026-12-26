# Tight-limit attack: an open-boundary gap and the real obstruction

## Set-up

Let `n_j` be unitary perfect, `a_j = v_2(n_j) -> infinity`, and pass to
a diagonal subsequence.  Say that an odd full prime power `X=q^e` is
**fixed** if it occurs with that same exponent for all sufficiently large
`j`.  Suppose the odd abundance is tight on these powers, so that

    product_(X in L) (1+1/X) = 2.                                 (1)

For every odd prime occurring in a successor of a fixed row, pass to a
further diagonal subsequence so that its exponent either stabilises or
tends to infinity, and all payments from each fixed row stabilise.

Call a target prime `q` **closed** if:

* `e_q(n_j)` stabilises at a finite value `e_q`, so `q^e_q` is in `L`;
* exactly one fixed odd row supplies `q`; and
* that row supplies the whole power `q^e_q` (there is eventually no
  binary or moving payment to `q`).

All other targets of fixed odd rows are **open**.  Thus an open target
either has exponent tending to infinity, or is a genuinely split/partial
stable target (including a target also paid by the binary row or by a
moving row).

For open `q`, let `E_q` be the set of distinct positive valuations
`v_q(X+1)` occurring among fixed odd rows, and put

    Z_q = sum_(h in E_q) q^(-h),
    S_open = sum_(q open) Z_q/(1+Z_q).                              (2)

## Open-boundary gap lemma

The finite whole-power gap from `WholeGap.md` extends to this limiting
collection and gives

    S_open >= g/(12+g),                                            (3)

where `g` is any applicable whole-collection gap.  Consequently

    sum_(q open) 1/q >= g/(12+g),                                 (4)

because `Z_q <= 1/(q-1)` and hence `Z_q/(1+Z_q) <= 1/q`.

The useful explicit cases are

    general:             sum_(q open) 1/q >= 1/240000000001;
    a_j odd:             sum_(q open) 1/q >= 1/97;
    a_j == 2 (mod 4):    sum_(q open) 1/q >= 1/12582913.            (5)

In the last two lines take a subsequence of the indicated type.  The
binary row pays 3 when `a_j` is odd and pays 5 when `a_j == 2 mod 4`, so
3 or 5 respectively cannot be a closed child.  The corresponding gaps
from `WholeGap.md` are `g=1/8` and `g=1/1048576`.  The general gap is
`g=1/20000000000`.

### Proof

Mark every fixed row whose successor has an open target.  Delete every
mark and all its ancestors along closed whole edges.  What remains is a
locally finite closed collection of whole prime powers: every odd factor
of every remaining successor is a closed child, and if a child had been
deleted then its unique whole parent was deleted as an ancestor too.

Intersecting with powers at most `H` gives a finite closed collection,
because every child is strictly smaller than its parent.  Apply the
finite gap and let `H -> infinity`; its abundance `A` satisfies

    A <= 2-g.

The full fixed collection has abundance `B=2` by (1).  If `D` is the
sum of reciprocals of deleted powers, the elementary loss estimate used
in `WholeGap.md` gives

    D >= 1-A/B >= g/2.                                             (6)

Exactly the same tuple enumeration as in the section “Splitting with no
bound on the number of suppliers” applies with “open” in place of
“split”.  A mark is uniquely represented by its dyadic valuation, a
subset of closed whole children, and a nonempty product of open target
powers with valuations in `E_q`.  Closed children are globally unique.
Choosing one closed edge per deleted ancestor covers the deletion by
chains.  Monotone convergence therefore gives

    D <= 6 S_open/(1-S_open)                                      (7)

when `S_open<1`; if `S_open>=1`, (3) is immediate.  Combining (6) and
(7) yields `S_open >= g/(12+g)`.  The finite gaps are strict, but a
limit may attain their supremum, so no strict limiting inequality is
claimed.  This proves (3)--(5).

## Interpretation

Write `O_infty` for fixed primes with `e_q(n_j)->infinity`, and
`O_split` for stable-exponent open targets.  The lemma gives the precise
tight-limit alternative

    sum_(q in O_infty union O_split) 1/q >= g/(12+g).              (8)

For an odd-`a` tight subsequence the lower bound is the substantial
constant `1/97`.  Thus tight abundance cannot be maintained by a nearly
closed fixed forest: it requires positive harmonic mass either in fixed
bases whose exponents diverge or in stable split targets.  This is the
limit analogue of the finite split-prime inequality and connects the
tight arm back to the high-exponent arm of `GlobalObstruction.md`.

It is not yet a contradiction.  A remaining theorem could close this
arm by proving that the stable split part has harmonic mass `<1/97` and
that fixed bases of divergent exponent have vanishing harmonic mass (on
odd-`a` subsequences), or by recursively applying the new abc/order
transfer to the `O_infty` part.

## Why a rational-product-only attack cannot work

There is a rigorous adversarial model showing that neither rationality,
the one-supplier rule, nor finitely many congruence restrictions can by
themselves exclude the tight core.

Fix any even modulus `M`.  The primes `q == 1 (mod M)` have divergent
reciprocal sum.  Hence the positive terms

    log(1+1/q)

tend to zero and have divergent sum.  The greedy subseries algorithm
therefore selects an infinite subset `S` with sum exactly `log 2`; in
other words

    product_(q in S) (1+1/q) = 2.                                 (9)

For the first `k` selected primes put `Q_k=product_(i<=k) q_i`.
By the Chinese remainder theorem choose `r_k` modulo `Q_k^2` with

    r_k == q_i-1 (mod q_i^2)    for every i<=k.

This residue is coprime to `Q_k^2`, so Dirichlet's theorem supplies
arbitrarily large primes

    p_k == r_k (mod Q_k^2).

Thus a single moving simple row `p_k` can supply the unique copy of
every one of the first `k` fixed simple primes, with
`v_(q_i)(p_k+1)=1` exactly, while its own abundance factor tends to one.
Compatible prescribed finite residue restrictions can be folded into
the same CRT modulus.

This is deliberately not a unitary-perfect construction: the cofactor
`(p_k+1)/Q_k`, the supplier of `p_k`, and the rest of the global identity
are uncontrolled.  It proves, however, that the missing argument must
use those cofactors/ancestry or a genuinely global height constraint.

It also explains the limitation of the recent OpenAI/Claude inputs in
this branch.  Rational abc or truncated Vojta forces large radical for a
large successor, but here `Q_k` itself is a large squarefree radical and
can pay that bill.  The small-boundary-radical hypothesis that powers the
new torus/Laurent arguments is absent.  A viable next use of those
breakthroughs must first show that the open-target product cannot account
for almost all of a moving successor, or else exploit the cofactor and
the next ancestry level simultaneously.

This remains true for the newly advertised *effective* forms.  In the
effective subspace theorem the largeness threshold includes a constant
times the sum of `log q` over the selected finite places; here that sum is
`log Q_k`, already comparable with the supplier height.  In truncated
Vojta the reduced counting function similarly counts those same primes
once and again costs `log Q_k`.  Effectivity does not create a positive
margin when the boundary radical itself occupies the full height.

## Best next target

For an odd-`a` tight subsequence, prove one of:

1. `sum_(q in O_split) 1/q < 1/97-c` and
   `sum_(q in O_infty) 1/q -> 0` for some absolute `c>0`; or
2. a two-level radical inequality: if a moving prime power `Y` pays an
   open product `Q | Y+1` with `log Q >= (1-o(1))log Y`, then the
   successor/ancestry forced by `(Y+1)/Q` contributes a fixed positive
   abundance outside the tight core.

The second statement directly attacks the adversarial model above and
is where a simultaneous Vojta surface, rather than one abc equation at a
time, may genuinely add power.

## More binary residues

Every prime dividing the binary output is forbidden as a closed
child, even when it also receives copies from fixed rows. The
same finite gap check with several forbidden primes gives the
following improvements to (5).

| Residue of a | Forbidden child bases | Closed upper bound | S_open lower bound | Prefixes | Largest cutoff |
|---|---|---|---|---:|---:|
| 5 mod 10 | 3, 11 | 917/500 | 83/6083 | 74 | 1034488 |
| 9 mod 18 | 3, 19 | 369/200 | 31/2431 | 66 | 7331 |
| 7 mod 14 | 3, 43 | 369/200 | 31/2431 | 66 | 7331 |
| 6 mod 12 | 5, 13 | 199/100 | 1/1201 | 81 | 5294 |

Indeed 2^5≡−1 mod 11, 2^9≡−1 mod 19, 2^7≡−1 mod 43
and 2^6≡−1 mod 13. The lower bounds are g/(12+g) for
the corresponding gaps. Replay from this directory with

    from check_whole import F, run
    run(F(917,500), [3,11])
    run(F(369,200), [3,19])
    run(F(369,200), [3,43])
    run(F(199,100), [5,13])

The calculation is exhaustive with assertions enabled.
