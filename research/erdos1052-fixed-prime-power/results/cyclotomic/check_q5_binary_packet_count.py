"""Count high binary packets using distinct least leaves and exact rational gains."""

from fractions import Fraction
from itertools import combinations
from math import prod

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_odd import refined_chain_bound


Q = 5
BITS = 13
MAX = 555
DELTA = Fraction(1, 2**80)
TERMINAL_ERROR = 1 + Fraction(1, 32769)
CORE_ERROR = 1 + Fraction(1, Q**556)
CORE_PREFIX = Fraction(320, 313)
NO_THREE_CAP = Fraction(3, 2) / CORE_PREFIX

powers = [Q**j for j in range(MAX + 1)]
dyadic = [p.bit_length() - 1 for p in powers]
gains = [Fraction(p, 1 << d) for p, d in zip(powers, dyadic)]
_, eligible_leaves = eligible_subtrees(Q, 1 << BITS)
leaves = [p for p in eligible_leaves if p != 79]
path_caps = {p: refined_chain_bound(p, 3) for p in leaves}
fresh_cap = 1 / (1 - omitted_leaf_tail(BITS, True, Q))
assert fresh_cap * (1 + DELTA) < min(gains[1:])

cap = fresh_cap
charges = {}
for p in reversed(leaves):
    cap *= path_caps[p]
    charges[p] = [
        j for j in range(1, MAX + 1)
        if Fraction(p + 1, p) * (1 - DELTA)
        <= gains[j]
        <= min(cap, NO_THREE_CAP) * (1 + DELTA)
    ]
minima = [min(charges[p], default=MAX + 1) for p in leaves]
assert minima == [1, 10, 22, 28, 28, 87, 146, 146, 146, 146, 556, 556]
assert gains[1] < Fraction(4, 3)
assert 2 + sum(sorted(minima)[:3]) > 34
assert 2 + sum(sorted(minima)[:9]) > MAX
print('leaf minima', list(zip(leaves, minima)))

# Eight other packets would be necessary for nine total packets.
# Each DP state is a possible summed charge on distinct least leaves.
states = 0
for pool in combinations([p for p in leaves if charges[p]], 8):
    subtotal = {0}
    for size, p in enumerate(pool, start=1):
        cap = NO_THREE_CAP * (1 + DELTA)**size
        subtotal = {
            k + j for k in subtotal for j in charges[p]
            if k + j < MAX and dyadic[k] + dyadic[j] == dyadic[k + j]
            and gains[k + j] <= cap
        }
    states += len(subtotal)
    remainder = fresh_cap * prod(path_caps[p] for p in leaves if p not in pool)
    first_fixed = Fraction(4, 3) * TERMINAL_ERROR * (1 + DELTA)
    core_fixed = CORE_PREFIX * CORE_ERROR
    for j in subtotal:
        if 2 / gains[j] > first_fixed * core_fixed * remainder:
            continue
        for k in range(1, MAX - j + 1):
            if not Fraction(4, 3) < gains[k] <= first_fixed * remainder:
                continue
            if dyadic[k] + dyadic[j] != dyadic[k + j]:
                continue
            assert 2 / gains[k + j] > core_fixed * remainder
print('eight non-Fermat packets', states, 'states, zero survivors')
