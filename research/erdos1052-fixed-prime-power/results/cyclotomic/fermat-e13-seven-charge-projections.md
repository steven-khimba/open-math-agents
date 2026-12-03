# Retained leaf ranks and charge in the seven-leaf \(3^{13}\) case

Take the pure Fermat branch \(a=2^t,\ t\ge40,\ c=3^{13}\). Write
\(R=19683/16384\) and \(j(p)=v_3(p+1)\) for an ordinary prime.
An exactly-seven witness must have one of the first three leaf
tuples \(A=(11,23,31)\), \(C=(11,31,47)\). Its seventh leaf is at
most \(2^{61}\), and its ordinary gain lies in \((R-2^{-128},R)\).
There is a charged Fermat terminal \(r>H=84657701406932872530\).
In particular, at most eight units of ordinary charge occur through
\(3\cdot10^{18}\).
[First three leaves](fermat-e13-seven-first-leaves.md),
[terminal floor and leaf bound](fermat-e13-seven-restrictions.md).

The seven leaves together carry at most six units of charge. There
are therefore at least three units at internal ordinary primes,
including the charged terminal. Multiple units may occur at the
same prime, including that terminal. The new rank bounds for a
possible witness are

| First three | Fourth leaf upper bound | Fifth leaf upper bound | Sixth leaf upper bound |
|:--|--:|--:|--:|
| \(A\) | 786431 | 2147483647 | 26388279066623 |
| \(C\) | 786431 | 824633720831 | 79164837199871 |

## Deletion and the finite rank tests

To retain the first \(k\) leaves, remove the upward paths from each
of the other leaves and also remove \(r\) if still present. Every
removed vertex is strictly larger than each of the retained leaves.
The union removed is upward closed, so its complement is
downward closed. Its leaves are precisely the first \(k\). The
total charge of the retained support is at most
\(b=8-\sum_{i>k}j(p_i)\). The removed terminal supplies at least
one unit, distinct from the removed leaves' contributions.

Put \(C_\gamma(p)=1+\gamma/(p-1)\). A path starting at \(p>5\)
has gain at most \(C_{\gamma(p)}(p)\). Here \(\gamma=3/2\) if
\(p\) is charged and \(\gamma=2,13/8,5/4,29/16\) if \(p\) is
uncharged with residue \(1,2,3,4\) modulo five, respectively.
Overlapping paths can only reduce the gain of their union.
Using \(1-\prod_i x_i^{-1}\le\sum_i(x_i-1)\) for \(x_i\ge1\),
the retained deficit is bounded above by
\[
  2^{-128} + R\left(H^{-1}+
         \sum_{i>k}\frac{\gamma(p_i)}{p_i-1}\right).
\]
The term \(R/H\) safely accounts for the separately removed
terminal even if it already lay on a deleted path.
[Residue-dependent path caps](residue-path-gain-caps.md).

The following are exact numerical gaps. For the indicated cap \(b\),
the retained forest gain cannot be in \([R-2^{-K},R)\). Every test
uses the prefix labels already surviving the previous rank test.
Only caps \(2,\ldots,8\) are relevant because the fixed first three
leaves already spend two units.

| Rank | First three | \(K\) for \(b=2,\ldots,8\) |
|--:|:--|:--|
| 3 | \(A\) | 10, 16, 19, 22, 22, 27, 28 |
| 3 | \(C\) | 11, 16, 23, 23, 29, 29, 32 |
| 4 | \(A\) | 20, 20, 28, 30, 34, 40, 46 |
| 4 | \(C\) | 20, 24, 28, 36, 40, 42, 50 |
| 5 | \(A\) | 30, 30, 36, 40, 44, 50, 56 |
| 5 | \(C\) | 30, 36, 40, 48, 52, 52, 56 |

The rank-three continuation goes through \(10^{13}\) from one
pending tuple per shape. It leaves 17075 tuples in \(A\) and
14356 in \(C\), down from 19524 and 16591. The resulting 51
distinct first-four tuples give 5299 and 2900 checkpoint rows
at cutoff 10000. Their rank-four continuations through
\(10^{14}\) leave 15943 and 13657 full leaf tuples. Use the
existing unrestricted bit-50 gap through \(10^{17}\) for rank
four in \(C\) with cap eight. The rank-five label lists contain
319 and 331 distinct tuples, giving 11932 and 7752 checkpoint
rows at cutoff 4000. Use the existing unrestricted bit-56 gap
through \(1.12\cdot10^{18}\) for rank five at cap eight.
[Four-leaf gap](fermat-e13-four-leaves.md),
[five-leaf gap](fermat-e13-five-leaves.md).

## Excluding total leaf charge seven and eight

The four-rank filtered lists contain 8746 tuples with leaf charge
seven and 11381 with leaf charge eight. Since all seven leaves are
below \(3\cdot10^{18}\), the respective maximum internal charge
below this cutoff is one and zero. The low-prime join enforces
this budget on its component records by subtracting the charge
of their leaf masks from their total charge. Different components
of a genuine forest have disjoint leaf masks, so charges add.
The continuation above 4000 keeps the ordinary total charge cap
of eight and allows all remaining internal charge placements.
It therefore includes the genuine cases even if the low-prime
internal bound is not carried as separate state after 4000.

The entire continuation through \(3\cdot10^{18}\) uses gap bit 82.

| Leaf charge | Cutoff 4000 checkpoints | Pending alternatives | States | Endpoints |
|--:|--:|--:|--:|--:|
| 7 | 5600 | 119172 | 1782608 | 0 |
| 8 | 1201 | 36679 | 215840 | 0 |

Among the surviving lower-charge tuples, the rank-five test
cuts the count from 5107 to 4769 in \(A\) and from 4366 to
4203 in \(C\). These 8972 tuples satisfy the leaf bounds above.
The cutoff-4000 join on those residual lists gives 11303
checkpoints and 368268 pending alternatives in \(A\), and 11031
checkpoints and 210591 pending alternatives in \(C\).
The exact-seven case with leaf charge at most six remains open.

## Replay

Compile the continuation from this directory and run the combined
script, supplying an existing temporary directory. The script
regenerates its leaf lists and checkpoints and checks that every
listed continuation exits with zero endpoints. The inherited
general rank-four/cap-eight and rank-five/cap-eight gaps have
their own replay instructions in the notes above.
[Combined replay output](fermat-e13-seven-charge-replay.out).

```sh
GMP_DIR=$(brew --prefix gmp)
c++ -O3 -std=c++17 -I"$GMP_DIR/include" -L"$GMP_DIR/lib" \
    check_fermat_e13_seven_continue.cpp -lgmpxx -lgmp -o /tmp/e13-seven-continue
mkdir -p /tmp/e13-seven-charge
bash replay_fermat_e13_seven_charge.sh /tmp/e13-seven-charge /tmp/e13-seven-continue
```

## Neutral path from the largest Mersenne leaf

Let \(p=2^{61}-1\), the seventh leaf in 2237 of the remaining
tuples. Its first parent is at least \(18p-1\) by the earlier
multiplier check. Thus removing the entire upward path from \(p\)
has absolute gain loss at most
\[
  R\left(\frac1p+\frac{2}{18p-2}\right)<2^{-60}-2^{-128}.
\]
It leaves six ordinary leaves. If the removed path contains a
charged nonterminal, reserve its charge and one unit from a
charged Fermat terminal. If it contains a terminal of charge
at least two, reserve both units from that terminal. Likewise,
if it contains a charged terminal and a different terminal is
charged, reserve one unit from each. All charged Fermat terminals
exceed the verified floor \(H\), so in each case the retained
forest has charge at most seven through the required cutoffs.
Each case would contradict the previous retained-six cap-seven
bit-60 gap. Therefore the path is neutral below its terminal.
If its terminal is charged, it spends one unit and is the only
charged terminal. An uncharged terminal on this path still
allows charge elsewhere.
[Prior cap-seven gap and terminal floor](fermat-e13-seven-restrictions.md).

Suppose the first parent is \(u=mp-1\), with \(m\) even. If
\(u\) is itself terminal then \(u\equiv1\bmod2^{42}\), giving
\(m\equiv-2\bmod2^{42}\). Thus every possible small multiplier
is for a neutral nonterminal. Because \(p\equiv1\bmod3\), it has
\(m\equiv2\bmod3\). The odd prime factors of \(m\) are
distinct ordinary siblings of \(p\). Their downward closures
are uniquely determined by the ordinary factors of their shifts,
and their leaves must be a subset of the six remaining labels.
The short exact replay combines these tests with compositeness
witnesses. It treats a multiplier whose candidate survives all
witnesses as possible, which suffices for a lower bound.

| First three | Tuples ending at \(p\) | First multiplier lower bound | Sibling leaves at the bound |
|:--|--:|--:|:--|
| \(A\) | 1118 | 1472 | 23 |
| \(C\) | 1119 | 6122 | 383 |

This sharpens the retained-six annulus for the M61 branch.
With \(G(p)=(p+1)/p\), \(C(x)=(x+1)/(x-1)\) and \(m_0\) the
applicable lower bound, the retained gain is between
\((R-2^{-128})/(G(p)C(m_0p-1))\) and \(R/G(p)\).
The test does not require the candidate at \(m_0\) to be prime.

    python3 check_fermat_e13_m61_neutral_path.py /tmp/e13-seven-charge/remaining-tuples.out

[Multiplier replay output](fermat-e13-m61-neutral-path.out).

## Excluding sixth leaves above \(2^{31}-1\) next to M61

The exact retained-six annulus rules out all tuples with \(p_7=2^{61}-1\)
and \(p_6>2^{31}-1\). There were 428 such tuples in \(A\) and 545 in
\(C\). In each of the 13 groups with fixed shape and sixth leaf,
delete \(p_7\) and use only the six-leaf tuples induced by the
remaining seven-leaf envelope. The annulus sits strictly inside
the wider bit-58 interval, so the existing cutoff-4000 six-leaf
join covers every group. The continuation uses the exact rational
bounds and the cap of eight through \(3\cdot10^{18}\).
It does not assume the existence of a charged nonterminal.

The only preliminary endpoint occurs in \(C\) at
\(p_6=824633720831\). At that endpoint all eight available charge
units through the terminal floor have already been spent.
The exact first-supplier band closes it in one state, using a
maximum required cutoff of \(6573326246847915852<H\).
The tail above that cutoff is bounded without a charge restriction.
Thus \(p_7=2^{61}-1\) forces \(p_6\le2^{31}-1\), leaving 690
tuples in \(A\) and 574 in \(C\) for this last leaf.

After the combined charge replay, use its remaining tuples and the
same compiled seven-leaf continuation for this projection.

    python3 replay_fermat_e13_m61_upper_sixth.py /tmp/e13-seven-charge /tmp/e13-seven-continue

[Exact annulus replay output](fermat-e13-m61-upper-sixth.out).

## The case \(p_6=2^{31}-1\)

The same annulus excludes all 328 tuples with the two largest leaves
equal to \(2^{31}-1\) and \(2^{61}-1\). Retain the six smallest
leaves as above, including \(2^{31}-1\). Partition by fifth-leaf
interval to keep the checkpoint batches small. Every one of the
22 batches has zero numerical endpoints through \(3\cdot10^{18}\).
No condition on the parent or charge of the retained Mersenne
leaf is imposed.

    python3 replay_fermat_e13_m61_upper_sixth.py /tmp/e13-seven-charge /tmp/e13-seven-continue equal

[Exact double-Mersenne replay output](fermat-e13-m61-exact-m31.out).

The same exact annulus excludes the 285 tuples with
\(524287<p_6<2^{31}-1\) and \(p_7=2^{61}-1\). There are
11 batches, formed by sixth leaf and split further by fifth leaf
for \(A\) when \(p_6=786431\). They all finish with zero endpoints.
Thus an M61 seventh leaf forces \(p_6\le524287\).

    python3 replay_fermat_e13_m61_upper_sixth.py /tmp/e13-seven-charge /tmp/e13-seven-continue middle

[Intermediate sixth-rank replay output](fermat-e13-m61-middle-sixth.out).

## A charged seventh leaf

Every ordinary leaf has the form \(p=2^b3^j-1\), where \(b\ge1\)
and \(j\le9\). It cannot be a Fermat terminal at height \(t\ge40\).
The terminal congruence \(p\equiv1\bmod2^{42}\) would imply \(b=1\)
and hence \(p\le2\cdot3^9-1<2^{42}+1\).

Removing any charged seventh leaf's upward path consumes its charge
\(j(p_7)\) in addition to the one unit reserved from a charged terminal
above \(H\). If the terminal is on the removed path, both contributions
are removed. If it is on another path, its contribution lies above the
continuation cutoff. Thus the retained six-leaf support has charge at
most \(8-j(p_7)\) through a cutoff below \(H\). If \(mp_7-1\) is a
lower bound on the first parent, the exact gain annulus has endpoints
\[
  \frac{R-2^{-128}}{G(p_7)C(mp_7-1)},\qquad \frac{R}{G(p_7)}.
\]

For \(p_7=108086391056891903=3\cdot2^{55}-1\), the replay
checks every even multiplier below 48. Each requires a forbidden
core child or has an explicit compositeness divisor, so \(m=48\)
is a valid floor. The annulus lies inside the bit-56 interval.
It is enough to use the exact six-leaf tuple lists inherited from
the seven-leaf envelope, then run a bit-56 prefix join and use
charge cap seven at cutoff \(3\cdot10^{18}\).

All 650 tuples with \(p_6\ge2^{31}-1\) close, in 11 batches with
zero endpoints. Consequently this charged seventh leaf forces
\(p_6\le18874367\).

    python3 replay_fermat_e13_m61_upper_sixth.py /tmp/e13-seven-charge /tmp/e13-seven-continue charged

[Charged seventh-leaf replay output](fermat-e13-charged-last.out).

The combined exact annulus bounds leave 3693 tuples in \(A\)
and 3043 in \(C\). Among them, 651 tuples end in M61 and
464 end in \(3\cdot2^{55}-1\). These lists include every tuple
from branches outside the annulus cuts.

    python3 check_fermat_e13_seven_retained_ranks.py remaining-forward /tmp/e13-seven-charge/envelope.out


## Restoring a deleted charged path

A projected numerical endpoint can lie inside the shifted annulus even
when it cannot extend to the true Fermat gain. To test it, restore the
known seventh leaf \(p\) first. Its gain is \(G(p)\). For projected
endpoint roots \(U\), put \(B=\max(4000,\max U)\). Every vertex of the
projected prefix is at most \(B\), because a higher vertex has an active
ancestor at least as large as itself. The replay treats all missing
vertices along the restored path through \(B\) explicitly.

A missing path vertex through \(B\) has at most one child on the restored
path. Every other ordinary child is in the projected prefix and must be
an active root there. Its parent was deleted, and each ordinary prime has
a unique parent if used. Thus the replay enumerates every possible
restored next vertex \(2^b3^jD-1\le B\), where \(D\) is the
product of the current path vertex and a subset of active roots. The
subset is removed from the active roots when used, and the step spends its
full charge \(j\). The replay also considers stopping the restored path
through \(B\). Above \(B\), no further ordinary leaf is missing. The
exact first-supplier band tests whether the resulting support can reach
\([R-2^{-82},R)\). It still accounts for every gain above its finite
cutoff without charging those vertices. Its charge budget applies through
that cutoff and therefore requires that each recorded cutoff be at most
\(H\). Treating a restored leaf above \(B\) as already present is safe
because a parent using it must exceed it, and gain factors commute.

The annulus for each charged seventh leaf uses the first even multiplier
that could give a prime parent after screening forbidden core factors and
repeated ordinary children. Every rejected candidate has a strong
compositeness witness or an impermissible shift. The retained charge
bound through \(3\cdot10^{18}\) is \(8-j(p)\). Restoring the known leaf
spends \(j(p)\), so the remaining budget reported at the projected
endpoint is exactly the allowed remaining budget for the restored
prefix. One unit remains reserved from a charged terminal above \(H\).
This reasoning also applies if that terminal lies on the restored path.

All 434 tuples spending at least three units at their seventh leaf
close. The 18 projected batches have 3080 endpoints. Their restored
prefix tests take 5155 states and use a maximum required cutoff of
\(223032432743936441<H\).

    python3 check_fermat_e13_seven_retained_ranks.py remaining-forward /tmp/e13-seven-charge/envelope.out > /tmp/e13-seven-charge/forward-tuples.out
    python3 replay_fermat_e13_charge_lift.py /tmp/e13-seven-charge /tmp/e13-seven-continue /tmp/e13-seven-charge/forward-tuples.out 3 4

[Restored charge-three and charge-four replay](fermat-e13-charge-lift-ge3.out).

The two remaining sixth-leaf values above 524287 for the charged
seventh leaf \(3\cdot2^{55}-1\) are 786431 and 18874367.
All 129 such tuples close in four shifted annulus batches,
with zero projected endpoints. Thus both \(2^{61}-1\)
and \(3\cdot2^{55}-1\) as seventh leaves force \(p_6\le524287\).

    python3 replay_fermat_e13_m61_upper_sixth.py /tmp/e13-seven-charge /tmp/e13-seven-continue charged-next

[Additional charged seventh-leaf replay](fermat-e13-charged-next.out).

All 716 tuples spending two units at their seventh leaf also close.
The ten projected batches take 2235581 states and leave 60224
endpoints. Restoring those paths takes 92096 prefix states. The maximum
required cutoff is \(36715217115789074551<H\).

    python3 replay_fermat_e13_charge_lift.py /tmp/e13-seven-charge /tmp/e13-seven-continue /tmp/e13-seven-charge/forward-tuples.out 2 2

[Restored charge-two replay](fermat-e13-charge-lift-eq2.out).

The remaining seventh leaves carry at most one unit of charge.
With the additional charged-largest-leaf rank cut, 5457 tuples remain,
3015 in \(A\) and 2442 in \(C\).

    python3 check_fermat_e13_seven_retained_ranks.py remaining-lift /tmp/e13-seven-charge/envelope.out

