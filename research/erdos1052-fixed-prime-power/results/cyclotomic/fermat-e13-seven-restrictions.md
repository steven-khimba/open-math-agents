# Large-leaf projection and mandatory leaves for the pure 3^13 Fermat packet

For a pure Fermat packet with repeated part 3^13 and t≥40,
the first two ordinary leaves are 11 and one of 23, 31, 47.
Depending on the second leaf, the third is at most 717,
709, or 275, respectively. These conclusions hold for
arbitrary leaf count. If the packet has exactly seven
ordinary leaves, its largest leaf is at most 2^61.

The packet spends nine units of 3-charge. Its dyadic
gain lane is R=19683/16384 and its exact gain is
G=R/(1+2^(-2^t)). The fixed core is
{5,7,13,17,19,103,617,398581}. At least one charged
terminal prime is above the floor
H=64546654221975470758 for t≥40. A terminal leaf
spending charge would have two-adic shift valuation
one, since the terminal prime is 1 modulo 4. Such a
leaf would equal 2·3^j−1≤2·3^9−1, which is below
the terminal floor. Thus a charged terminal is
distinct from every ordinary leaf.
[Core and lane](q3-charge-bounds.md),
[six-leaf gap and floor](fermat-e13-six-frontier.md)

## A charge knapsack independent of leaf count

The upward path cap starting at p is 1+γ/(p−1).
For a charged prime the value γ=3/2 is valid. For a
neutral ordinary prime with residue 1, 2, 3, or 4
modulo 5, use γ=2, 13/8, 5/4, or 29/16, respectively.

For a child p and a parent at least mp−1 with cap
parameter h, the path inequality follows from

    h−2 + p²(γm−h−m) + p(m+2−2γ) ≥ 0.

A mixed parent has multiplier at least ten, and
a charged parent has multiplier at least six. A
neutral pure parent over a charged child requires
an even shift, hence multiplier at least four.
A neutral pure parent over a neutral child has an
odd shift. Its classes 1 and 3 modulo 4 give the
two transformations p↦2p−1 and p↦8p−1 modulo 5.
At a residue-zero successor the proposed parent
would be composite. The replay verifies the
inequality for every permitted transition, and
the single-vertex cap is smaller than the stated
path cap.

For each possible leaf at or below H, record the
initial unary path to depth four. Stop either at
the recording cutoff or before a mixed parent or
a unary multiplier above the explicit threshold.
A mixed parent has an ordinary sibling at least
11, so it is at least 22p−1. Use the smaller of
the sharp path cap and the cap starting at the
stop threshold. Every smaller unary parent is
enumerated, respecting the fixed core and the
available charge. The resulting row gives a gain
upper bound for each exact recorded charge cost.

Initial recorded unary portions from different
leaves are disjoint. They use charge through H,
and a charged terminal outside H remains reserved.
Any charged leaf above H is also distinct from
this reserved terminal, so the recorded charges
and the number of such charged high leaves total
at most eight. A multiplicative knapsack over
the possible leaves through H uses the charge
as its only resource. The high charged paths
have the common cap 1+(3/2)/H. The high neutral
paths begin at distinct Mersenne primes and their
geometric excess sum is at most 8/[3(H−1)].
This supplies an upper bound with no restriction
on how many high leaves there are.

The exact replay gives an upper gain cap below
1.195419 without leaf 11, and below 1.190451 without
all of 23, 31, and 47. Both are below G for t≥40.
The only ordinary leaf possibilities from 11
through 47 outside the core are 11, 23, 31, 47.
Hence the two smallest leaves have the claimed form.

To bound the third, delete all upward paths from
the third and later leaves. Bound the retained
two-leaf gain using each retained leaf as the
mixed-sibling floor of the other path. For a
second leaf s, at most 8−charge(11)−charge(s)
removed leaves can be charged. The removed
charged paths use parameter 3/2, and the neutral
paths have the same geometric bound at the
third leaf cutoff. The gain loss is at most

    R·[(3/2)(8−charge(11)−charge(s))+8/3]/(p_3−1).

The resulting exact bounds are 717, 709, and 275.
[Mandatory-leaf replay](fermat-e13-mandatory-leaves.out)

## The charge-seven projection for a large seventh leaf

The previous bit-80 exact-six gap and path deletion
first give p_7≤2^82 if there are exactly seven
leaves. If p_7>2^61, it cannot be a Mersenne prime.
The only prime exponents between 61 and 82 are
67, 71, 73, 79, and their Mersenne numbers have
proper divisors 193707721, 228479, 439, 2687,
respectively. Thus p_7 is charged.

Delete its entire upward path. Its path log-gain is
at most (3/2)/(p_7−1), by the charged cap above.
The absolute loss is at most R times that quantity.
Since 3R/2<2, the retained six-leaf support has gain
in [R−2^(-60),R), after allowing the original Fermat
deficit below 2^(-128). The removed charged leaf is
distinct from the charged terminal. Thus if the
terminal lies above the cutoff then the retained
support has charge at most seven through the cutoff.

The complete six-leaf checkpoint was generated
in the wider bit-58 interval under charge cap eight,
so it includes every such retained support. The
grouped GMP continuation uses the stronger cap seven
and target bit60, retaining the original six-leaf
cap 2^59. It reaches 5368483 states and leaves two
endpoints. The exact seed-band continuation closes
both in three states. The maximum terminal floor
required is 84657701406932872530. An additional
modular replay extends the prior charged-terminal
floor H to this value for heights 40 through 64;
for t≥65 the order alone suffices. The extra scan
checks 551968 residue candidates and finds zero
survivors. The projected six-leaf support is
therefore impossible, which proves p_7≤2^61.

From this directory, replay the arbitrary-leaf
cap and the charge-seven projection as follows.
Regenerate the original six-leaf checkpoint as
described in the six-leaf note before the GMP run.
The GMP continuation reports the two endpoints
and exits with status one.

    python3 check_fermat_e13_mandatory_leaves.py
    python3 check_fermat_e13_six_terminal_floor.py
    python3 check_fermat_e13_seven_terminal_floor.py
    GMP_DIR=$(brew --prefix gmp)
    c++ -O3 -std=c++17 -I"$GMP_DIR/include" -L"$GMP_DIR/lib" check_fermat_e13_six_continue.cpp -lgmpxx -lgmp -o /tmp/fermat-e13-six-continue
    /tmp/fermat-e13-six-continue /tmp/fermat-e13-six-frontier.out 1120000000000000000 60 0 30943 576460752303423488 7 > /tmp/fermat-e13-six-cap7.out
    python3 check_fermat_e13_six_seed_band.py /tmp/fermat-e13-six-cap7.out 60

[Six-leaf checkpoint](fermat-e13-six-frontier.md),
[charge-seven continuation](fermat-e13-six-cap7-gap60.out),
[seed-band output](fermat-e13-six-cap7-gap60-seed-band.out),
[additional terminal-floor output](fermat-e13-seven-terminal-floor.out)

Exactly-seven packets below the new bound and packets with
more leaves remain open.
