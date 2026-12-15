"""Replay the binary-transfer decomposition on the five known examples.

This checks finite data only; it is not a proof of the general identity.
"""

from collections import Counter, deque
from importlib.machinery import SourceFileLoader
from math import prod
from pathlib import Path

ledger = SourceFileLoader(
    "ledger", str(Path(__file__).with_name("erdos1052-exact-ledger-check.py"))
).load_module()


def valuation(value, prime):
    count = 0
    while value % prime == 0:
        value //= prime
        count += 1
    return count


def order_two(prime):
    residue, order = 2 % prime, 1
    while residue != 1:
        residue = (2 * residue) % prime
        order += 1
    return order


def verify(name, a, odd_rows):
    exponents = dict(odd_rows)
    seed = 2**a + 1
    seed_factors = ledger.factor(seed)
    assert 2 not in seed_factors
    assert all(q in exponents for q in seed_factors)

    forest = set()
    todo = deque(q for q in seed_factors if exponents[q] == 1)
    while todo:
        p = todo.popleft()
        if p in forest:
            continue
        forest.add(p)
        for q in ledger.factor(p + 1):
            if q != 2:
                assert q in exponents
                if exponents[q] == 1:
                    todo.append(q)

    binary_outputs = Counter(seed_factors)
    for p in forest:
        binary_outputs.update({q: v for q, v in ledger.factor(p + 1).items() if q != 2})
    for q in forest:
        assert binary_outputs[q] == 1
    transfer = prod(q**v for q, v in binary_outputs.items() if exponents[q] >= 2)
    j = sum(v for q, v in binary_outputs.items() if exponents[q] >= 2)

    repeated_seed = {q for q in seed_factors if exponents[q] >= 2}
    wieferich_excess = 0
    lift_sum = 0
    for q in seed_factors:
        order = order_two(q)
        assert order % 2 == 0
        d = order // 2
        lam = valuation(pow(2, d) + 1, q)
        assert seed_factors[q] == lam + valuation(a, q)
        if q in repeated_seed:
            wieferich_excess += lam - 1
            lift_sum += valuation(a, q)
        else:
            assert lam == 1 and valuation(a, q) == 0

    mersenne = 0
    branching = 0
    for p in forest:
        count = sum(v for q, v in ledger.factor(p + 1).items() if q != 2)
        if count == 0:
            mersenne += 1
        else:
            branching += count - 1

    right = len(seed_factors) + wieferich_excess + lift_sum - mersenne + branching
    assert j == right, (name, j, right)
    assert j == sum(ledger.factor(transfer).values())
    cost = sum(valuation(p + 1, 2) for p in forest)
    bit_cost = (transfer - 1).bit_length()
    defect = a + 1 - len(forest)
    assert a + 1 == cost + bit_cost
    leaves = 0
    exceptional = 0
    for p in forest:
        outputs = ledger.factor(p + 1)
        children = [q for q in outputs if q != 2 and exponents[q] == 1]
        repeated = [q for q in outputs if q != 2 and exponents[q] >= 2]
        if not children:
            leaves += 1
        if valuation(p + 1, 2) != 1 or len(children) != 1 or repeated:
            exceptional += 1
    assert 1 <= defect and leaves <= defect and exceptional <= 2 * defect
    print(f"{name}: D={transfer}, J={j}, seed_width={len(seed_factors)}, "
          f"W={wieferich_excess}, lift={lift_sum}, M={mersenne}, B={branching}, "
          f"defect={defect}, leaves={leaves}, exceptional={exceptional}")


for name, a, rows in ledger.EXAMPLES:
    verify(name, a, rows)

print("Verified five finite ledgers; no general theorem follows from this replay.")
