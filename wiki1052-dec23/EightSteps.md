# A power bound counting only rows with at least nine factors of two

Let n be unitary perfect, a=v₂(n), X_p=p^(v_p(n)), t_p=v₂(X_p+1)
for odd primes in n. All logarithms are binary. A payment to q
from p is the nontrivial q-part of X_p+1, allowing X₂=2^a. By
the unitary perfect identity the payments to each odd q multiply
to X_q. A split prime receives payments from two or more suppliers.

Choose one incoming payment M_q for each odd q and put G=∏ X_q/M_q.
Alternatively follow every whole payment from 2, stopping before
split primes. Write D for the product paid to those stops, including
any direct payments from 2. Use either setting in the table.

| Rows being counted | J |
|---|---:|
| All odd prime bases | log G |
| Odd bases reached before a split | log D |

**Result.** With β=0.36937, uniformly for large a,

    J + ∑_{t_p≥9} t_p  ≥  a^β.                                 (1)

More precisely, with an absolute implied constant,

    1 + J + ∑_{t_p≥9} t_p^β  ≫  a^β.                            (2)

The sums use the indicated rows. There is no bound on the number of
paths, the exponent a, the number of branches or the sizes of steps.
Only primes **511 modulo 512** occurring to odd exponent contribute
to these sums. They cannot divide 2^a+1, since 2 has odd order at
any prime that is 7 modulo 8.

In particular, if all t_p≤8 and G is polynomially bounded in a,
there are only finitely many solutions. The analogous statement
holds with D and the reached rows. If J=o(a^β) and k rows have
t_p≥9, (2) gives ∑_{t_p≥9} t_p ≫ a/k^(1/β−1) by concavity.
Neither estimate excludes large J or large costs at those primes.

The new finite ingredient is [the bound on 1,5 and 3,7 paths](OneFive.md).
It resolves the long-chain alternative of [ThreeFives](ThreeFives.md).
The global estimates use earlier written results and the external
inputs below. The finite graph result is independent of those inputs.

## Counting nonunit steps

Read a path upwards from a positive odd anchor x by y ↦ 2^t y−1
with 1≤t≤8. Assume the outputs are odd prime powers with distinct
bases. Call any step of size greater than one nonunit. First suppose
every vertex including the input avoids the primes

    3,5,7,11,13,17,19,23,29,31,37,41,43,47,127,8191.

After one step the value is 1 modulo 3 since neither the output
nor its successor integer is divisible by 3. Thus subsequent step
sizes are odd. No output is 4 modulo 5. On the remaining states
the table is as follows.

| Input modulo 5 | 1 or 5 | 3 or 7 |
|---:|---:|---:|
| 1 | 1 | 2 |
| 2 | 3 | forbidden |
| 3 | forbidden | 3 |

There is at most one stretch in state 1, followed by at most two
transition steps and at most one stretch in state 3. By OneFive
the first stretch contains at most 132,416 fives and the last
has length at most 24,935. Including the first step, the number
of nonunit steps is at most 157,354.

For a collection of disjoint paths on full powers in n, with k
paths initially, delete links incident to the displayed small bases.
This deletes at most 32 links in total. Using 34 for convenience,
the nonunit count is at most

    157354(k+34)+34.                                             (3)

For a single path with arbitrary odd anchor, discard its first
step before applying (3). This gives at most K=5,507,425 nonunit
steps regardless of anchor and path length. These are conservative
absolute constants.

## Applying the forest estimates

Write S for the number of rows supplying a split prime in the chosen
set of rows, and k₉ for the count with t_p≥9. Retain a link from
a row exactly when its entire odd output goes to a single whole
power and its step size is ≤8. These links form disjoint paths
by strict decrease and unique supply. A bottom vertex is one of

* a supplier to a split prime,
* a row with t_p≥9,
* a row with no odd output and t_p≤8, hence one of 3,7,31,127,
* a row supplying at least two whole children.

If there are k paths on v vertices then the v−k links and at least
two edges per bottom vertex of the last kind have disjoint targets.
Thus at most k/2 bottom vertices need the last case and

    k ≤ 2(S+k₉+4),       S ≤ 2J.                               (4)

For the second bound, r suppliers at a split prime give at least
r−1 copies of that prime in G. In the reached case every counted
supplier contributes a factor to D. These arguments also allow
singleton paths and arbitrarily many branches.

Put B=∑_{t_p≥9} t_p. Rows with 5≤t_p≤8 either supply a retained
nonunit edge or are path bottoms. By (3) and (4),

    ∑_{t_p≥5} t_p ≤ B+8[157354(k+34)+34+k]
                    ≤ 3000000(S+B+30).                         (5)

The same counting gives

    1+J+∑_{t_p≥5} t_p^β ≪ 1+J+∑_{t_p≥9} t_p^β,

since k₉ is at most the latter sum. Now use [AllRuns](AllRuns.md)
with γ=1. For all odd rows the unselected outputs multiply to a
divisor of G. In the reached case the internal chosen payments are
whole, the extra factors are 1, and direct payments to stops can
be added separately with cost ≤J. The sum of logs of all incoming
seed payments is log(2^a+1)≥a. Subadditivity of the power β and
the input estimate of AllRuns give (2). For (1), the strict
coefficient margin in [RunThreshold](RunThreshold.md#integrating)
permits β to be increased slightly in that argument, absorbing the
fixed constants in (5).

This step uses [the base-2 Artin density input and provenance](ArtinForest.md#inputs-and-provenance),
including the [formal statement used there](https://github.com/markprizmic1-source/artin-lean/blob/2d3fe54851211576235cba6c82e85b45a2ba8dda/Solution.lean#L34-L39).
The all-odd version also uses the logarithm bounds of Matveev and Yu
as specified in [AllRuns](AllRuns.md#how-to-replace-abc).
Neither version here needs rational abc. The external formal proofs
were not rebuilt as part of this calculation.

## A uniform height estimate on each path

Put θ=𝔄/ln 2 where 𝔄 is Artin's constant. On the single path above
from x to P, **for every fixed 0<c<θ** we have

    log P ≤ (1+1/c) log x + O_c(1).                             (6)

There is no congruence assumption on P. If there are no 60 successive
unit steps, the total cost is at most 8·60(K+1)<2^33. Otherwise
take the last maximal run of at least 60 ones in upward order, and
write z for its input. The entire suffix after it costs less than
2^33 by the same count. For the part up to the end of the run we
claim

    log z ≤ log x + 2^65.

Use the [small-base proof](SixSteps.md#a-small-base-on-a-long-descent)
and [descent](SixSteps.md#descending-from-the-end-of-the-run)
with steps through eight. The small-base classification only needs
a prime-power successor and 61 further steps. If the claim fails,
8(143+61)<2^64 still ensures enough steps and more than 2^64 bits
of height at the inspected vertices. The only possible large
powers of small bases have base 3, 7 or 31 and prime exponent
exceeding 61. The same test of 60 initial unit steps fixes the
residues of z at 3,5,11,13,19,29,37,53,59,61.

With the two extra step choices, the [enumeration](check_eight_prefix.py)
and [replay](replay_eight_prefix.cpp) each find 82,415 nonempty
prefixes, 16 at length 142 and none at 143. The only candidate
first small base under the separate congruence tests is still 3
with the incompatible exponent classes 1 modulo 4 and 3 modulo 52.
[First output](eight_prefix.log) and [second output](replay_eight_prefix.log).
Thus the claim holds. For a run of length h the unit-run estimate
in [SixSteps](SixSteps.md#the-height-and-transfer-estimates) gives
log z≥ch for all sufficiently large h. Adding h bits for the run
and the bounded suffix proves (6).

## Two consequences for unrestricted path counts

**Transfers from the seed.** From each nonsplit seed base follow
the entire odd output while it is a single full power. Include the
last row even if it branches or supplies a split prime, taking its
whole odd output as the anchor x. Stop before taking a step of size
≥9, using the value of that row as anchor instead. Let D₀ be the
product of the payments directly from 2 to split primes. Then

    log(D₀ ∏ x_i) ≥ (θ/(1+θ) − o(1))a.                          (7)

The coefficient is approximately 0.35044. This extends the estimate
in SixSteps to every a. Each seed root has t≤2 since its base
cannot be 7 modulo 8, so the first included step exists. Each
anchor x can occur at most eight times, because the distinct last
included rows have values 2^t x−1, 1≤t≤8. Therefore with k paths
the product of the anchors is at least (⌊k/8⌋!)^8. Summing (6)
on the paths gives a≤(1+1/c)log(D₀∏x_i)+O_c(k). If k grows, the
error is negligible compared with the log product. Otherwise the
error is bounded. Let c increase to θ. This proves (7) for any
number of roots. In general (7) includes the payments at a first
branch, so it need not give a linear bound on log D.

**Counting rows regardless of their costs.** Let H be the maximum
log of a full prime power in n, including 2^a, and use all odd rows.
Then

    S + k₉ ≥ (1/(2 log(2+1/θ)) − o(1)) log H.                   (8)

Indeed order the paths of (4), together with the singleton 2^a,
by bottom log sizes. The [prefix deficit argument](TwoSteps.md#counting-rows-even-with-arbitrarily-large-payments)
only uses (6), the whole unary transitions and the integer gap in
each proper prefix. It gives H ≪_c log(6(k+1))(2+1/c)^(k+1).
Use (4) and let c increase to θ. The coefficient is about 0.25691.
In particular for bounded S, the number of large rows must itself
grow at least logarithmically in H, even if some individual steps
are enormous.

## Verification scope

[Lean checks](EightSteps.lean) cover the three rotations of the
mixed cycle, the translation argument, a length allowance and the
two counting inequalities. [Axiom output](EightSteps.log). The
finite searches, path arguments and global estimates are not a
full Lean formalisation. See [the graph proof](OneFive.md) for
both independent implementations and [controls](eight_controls.log)
for arithmetic and transcript checks.

The [controls](check_eight_controls.py) also verify 5,095 exact
abundance prefixes in 1,275 path covers of the five known examples,
and reconstruct the anchors of (7). These checks concern the finite
identities, not the asymptotic thresholds.
