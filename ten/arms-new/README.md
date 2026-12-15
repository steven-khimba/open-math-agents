# Arbitrary-transfer limits of the experiment 6 interval method

## Result

The exact interval computation in experiment 6 cannot be made uniform in the
prime transfer merely by fixing a larger absolute bit depth.  Every fixed
depth retains an open transfer-mantissa interval coming from a large-jump
cell.  That interval contains normalised prime transfers at all sufficiently
large binary scales.  Thus an arbitrary-transfer proof must either make its
depth grow with the transfer or prove a new arithmetic theorem that removes
the retained large-jump cells.

This is a rigorous obstruction to one proposed generalisation of experiment
6.  It is not a construction of unitary perfect numbers and does not disprove
the desired finiteness theorem.

## A fixed-depth obstruction theorem

Use the odd branch, whose fixed abundance factor is $A=4/3$, and the
distinct Mersenne terminals $7=2^3-1$ and $31=2^5-1$.  At an absolute
binary depth $H\geq5$, retain the cell in which neither arm has made another
marked step through depth $H$.  In the notation of `06_result.md`, put

\[
 x=7\,2^{H-3},\qquad y=31\,2^{H-5}.
\]

The two reciprocal arm coordinates lie in

\[
 [(x-1)2^{-H},x2^{-H}],\qquad
 [(y-1)2^{-H},y2^{-H}].
\]

Therefore this one cell retains every transfer mantissa $T$ in the open
interval

\[
 I_H=\left(
 \frac{4\,2^{2H}}{3xy},
 \frac{4\,2^{2H}}{3(x-1)(y-1)}
 \right).
 \tag{1}
\]

Both endpoints are strictly between 1 and 2.  The interval has positive
length for every finite $H$, and it shrinks to

\[
 \frac43\frac87\frac{32}{31}=\frac{1024}{651}.
\]

For any fixed open interval $I=(c,d)\subset(1,2)$, the prime number theorem
gives

\[
 \pi(d2^L)-\pi(c2^L)
 \sim \frac{(d-c)2^L}{L\log 2}>0.
\]

Hence, for all sufficiently large $L$, there is a prime $q$ with
$q/2^L\in I$.  Apply this to $I_H$.  Every fixed $H$ therefore leaves
infinitely many prime transfers unresolved.  The conclusion applies to the
large-jump outer slab used by experiment 6 and to any other sound cover that
retains the whole cell (1).

The theorem does not assert that the retained cell has an infinite prime arm
continuation.  Proving that it has none would be precisely the kind of new
arithmetic input that can remove it.  A finite compositeness sieve alone has
not done so, since the cell represents an unbounded next jump.

## Exact compactness formulation

There is a useful exact description of what an arbitrary-depth interval proof
would have to establish.  Fix a starting tuple of odd values
$(p_1,\ldots,p_h)$ and fixed dyadic normalisers
$(2^{e_1},\ldots,2^{e_h})$.  For one coordinate $p=p_i$ and a binary word
$\epsilon=(\epsilon_t)_{t\geq1}$, define

\[
 X_t=2^tp-\sum_{j=1}^t\epsilon_j2^{t-j}.
\]

Let $\Omega_p$ be the set of words for which $X_t$ is prime whenever
$\epsilon_t=1$.  Each failed condition depends on a finite prefix, so
$\Omega_p$ is closed in the compact space $\{0,1\}^{\mathbb N}$.  It is
therefore compact.  Its finite-mark words represent stopped paths, while its
infinite-mark words represent infinite pure prime paths.  The normalised map

\[
 \epsilon\longmapsto
 \frac{p-\sum_{t\geq1}\epsilon_t2^{-t}}{2^{e_i}}
\]

is continuous.  Consequently, for any fixed number $h$ of arms, the set of
all products of their normalised limits is compact.

Conditions needed by the forest, such as distinct marked primes between two
arms, are also finite-prefix closed and can be imposed without changing the
compactness argument.

The nested dyadic cell cover converges exactly to this compact product set.
Equivalently, a fixed target is eventually excluded by a finite depth if and
only if it is outside the compact product set.  One direction is separation
of a point from a compact set.  For the other, if cells survive at every
depth, the finite tuple-prefix tree is finitely branching.  Koenig's lemma
gives a compatible infinite tuple of words, and continuity puts the target
in the product set.

This formulation extends without change to any fixed number of independent
arms, and hence to a fixed finite fork architecture after listing its finitely
many arms.  It does not by itself handle forks whose total number of arms is
unbounded, and it does not distinguish a stopped-path boundary point from a
genuinely infinite prime path.  Those cases require the existing rational
single-arm arguments or further arithmetic input.

## Consequences for the proposed approaches

1. **Fixed absolute depth.**  No fixed depth can cover arbitrary prime
   transfers while a positive-width large-jump cell such as (1) survives.
2. **Fixed listed-prime filters.**  A fixed finite list of divisibility tests
   by specified primes refines the compact set.  Without a
   covering-congruence proof for a particular cell, passing those tests does
   not justify deleting its unbounded jump.  The existing
   small-prime-avoiding composite chains in `erdos1052-two-path-overlap.md`
   show why this fixed listed-prime strategy is insufficient.  This statement
   does not rule out a stronger finite-state argument using all residue states
   or a proved covering system.
3. **Binary carries.**  The carry lemma in experiment 7 supplies growing
   digit weight for a fixed odd denominator.  The proof gives a constant
   controlled by the weight and length of a reciprocal period.  Its stated
   hypotheses give no positive lower bound uniform in the transfer.  In the
   wider class of odd denominators, $D=2^m-1$ has a reciprocal block with
   only one nonzero bit per $m$ positions.  This example is not an infinite
   family of denominators $Rq$ with prime $q$, but it shows why periodicity
   alone supplies no uniform density.  A transfer-uniform contradiction needs
   further prime-transfer or prime-path arithmetic.
4. **Additional arms.**  Compactness generalises, but the special two-factor
   carry rigidity does not.  With four or more factors the first missing bit
   only imposes a parity condition on the number of present bits.  More
   precisely, for an even number $h$ of factors whose lower bits are all one,
   reduction modulo $2^{r+1}$ says only that the number of factors having bit
   $r$ present is even.  For $h=2$ this forces both bits to agree.  For
   $h\geq4$ it permits mixed choices, so the two-factor induction does not
   extend directly.

## Reproduction and independent check

Run:

```text
python3 ten/arms-new/fixed_depth_obstruction.py
```

The script performs exact rational interval calculations and locates a prime
inside the retained interval at depths 16, 24, 32, 48 and 64.  Its recorded
output is in `fixed_depth_obstruction.log`.  The five candidates were checked
independently with PARI/GP `isprime`, which returned 1 for each.

## Proof boundary

The obstruction theorem and compactness statement are paper proofs.  They
have not been formalised in Lean.  The PNT input is stronger than needed but
standard.  The finite examples only illustrate the theorem and are not used
to infer uniform behaviour.  No arbitrary-transfer exclusion, fork
exclusion, or solution of Erdős 1052 is claimed here.
