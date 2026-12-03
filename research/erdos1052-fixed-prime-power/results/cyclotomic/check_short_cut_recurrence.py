from fractions import Fraction
from itertools import combinations, permutations
from math import isqrt, prod


def is_prime(value):
    return value > 1 and all(value % divisor for divisor in range(2, isqrt(value) + 1))


children = {leaf: () for leaf in [3, 7, 31, 127, 8191, 131071]}
shift = {leaf: (leaf + 1).bit_length() - 1 for leaf in children}
assert all(is_prime(leaf) and leaf + 1 == 2 ** shift[leaf] for leaf in children)


def supplier(*roots):
    child_product = prod(roots)
    for bits in range(1, 20):
        label = 2 ** bits * child_product - 1
        if label not in children and is_prime(label):
            children[label] = roots
            shift[label] = bits
            return label
    raise AssertionError("no supplier in the replay range")


first = supplier(3, 7)
second = supplier(31)
third = supplier(8191)
fourth = supplier(first)
fifth = supplier(second, third)
early = {3, 7, 31, 127, 8191}
added = {first, second, third, fourth, fifth, 131071}
final = early | added
last = supplier(fourth)
ambient = final | {last}
assert len({child for roots in children.values() for child in roots}) == sum(
    len(roots) for roots in children.values()
)


def terminals(cut):
    consumed = {child for vertex in cut for child in children[vertex]}
    assert consumed <= cut
    return cut - consumed


def terminal_product(cut):
    return prod(terminals(cut))


def span(cut):
    return sum(shift[vertex] for vertex in cut)


gain = Fraction(2 ** span(ambient), terminal_product(ambient))


def defect(cut):
    return terminal_product(cut) - 2 ** span(cut) / gain


old_defect = defect(early)
new_defect = defect(final)
delta = span(final) - span(early)
persistent = prod(terminals(early) & terminals(final))
assert 0 < old_defect and 0 < new_defect
assert old_defect.denominator != 1 and new_defect.denominator != 1
ledger_target = 2 ** delta * old_defect - new_defect
assert ledger_target.denominator == 1 and ledger_target.numerator % persistent == 0

orders = {}
for order in permutations(sorted(added)):
    current = set(early)
    entries = []
    for label in order:
        if not set(children[label]) <= current:
            break
        spectator = prod(terminals(current) - set(children[label]))
        before = terminal_product(current)
        current.add(label)
        assert terminal_product(current) == 2 ** shift[label] * before - spectator
        used = span(current) - span(early)
        assert spectator < 2 ** used * old_defect
        entries.append((used, spectator))
    else:
        assert sum(2 ** (delta - bits) * spectator for bits, spectator in entries) == ledger_target
        orders[order] = entries


def descendants(label):
    return set(children[label]).union(*(descendants(child) for child in children[label]))


antichain_cases = 0
for size in range(1, len(added) + 1):
    for antichain in combinations(sorted(added), size):
        if any(set(antichain) & descendants(label) for label in antichain):
            continue
        for last_added in antichain:
            for order, entries in orders.items():
                index = order.index(last_added)
                if index + 1 < size or set(order[index - size + 1:index + 1]) != set(antichain):
                    continue
                required = persistent * prod(vertex for vertex in antichain if vertex != last_added)
                assert entries[index][1] % required == 0
                assert required < 2 ** delta * old_defect
                antichain_cases += 1
                break
            else:
                raise AssertionError("no insertion order witnesses the antichain")

assert 131071 in added and any(order[0] == 131071 for order in orders)
assert terminal_product(early) < 2 ** shift[131071] * old_defect
print(f"{len(orders)} valid insertion orders and {antichain_cases} antichain-last cases verified")
