"""Exact finite regression for the stopped-closure capacity argument.

This checks the five known examples at several thresholds; it does not prove
the general argument or exhaust other unitary perfect numbers.
"""

from collections import Counter, deque
from math import prod

from importlib.machinery import SourceFileLoader
from pathlib import Path

ledger = SourceFileLoader(
    "ledger", str(Path(__file__).with_name("erdos1052-exact-ledger-check.py"))
).load_module()


def check(name, a, odd_rows, threshold):
    exponents = dict(odd_rows)
    values = {p: p**e for p, e in odd_rows}
    successors = {p: ledger.factor(values[p] + 1) for p in exponents}
    seed = ledger.factor(2**a + 1)

    # The binary forest consists precisely of reachable simple odd rows.
    forest = set()
    queue = deque(p for p in seed if p != 2 and exponents[p] == 1)
    while queue:
        p = queue.popleft()
        if p in forest:
            continue
        forest.add(p)
        queue.extend(q for q in successors[p] if q != 2 and exponents[q] == 1)

    binary_outputs = Counter({p: v for p, v in seed.items() if p != 2})
    for p in forest:
        binary_outputs.update({q: v for q, v in successors[p].items() if q != 2})
    transfer = Counter({p: v for p, v in binary_outputs.items() if exponents[p] > 1})
    low_transfer = Counter({p: v for p, v in transfer.items() if values[p] <= threshold})

    # Stop at low repeated rows; simple rows and high repeated rows are followed.
    closure = set()
    queue = deque(p for p in transfer if values[p] > threshold)
    while queue:
        p = queue.popleft()
        if p in closure:
            continue
        closure.add(p)
        queue.extend(
            q for q in successors[p]
            if q != 2 and (exponents[q] == 1 or values[q] > threshold)
        )

    assert forest.isdisjoint(closure), (name, threshold)
    boundary = Counter()
    for p in closure:
        boundary.update({q: v for q, v in successors[p].items() if q != 2 and q not in closure})
    assert all(exponents[q] > 1 and values[q] <= threshold for q in boundary)
    low_capacity = prod(values[p] for p in exponents if exponents[p] > 1 and values[p] <= threshold)
    joint = low_transfer + boundary
    joint_product = prod(p**v for p, v in joint.items())
    assert low_capacity % joint_product == 0, (name, threshold, joint, low_capacity)

    cost = lambda p: successors[p][2]
    c_binary = sum(map(cost, forest))
    c_closure = sum(map(cost, closure))
    c_remaining = sum(cost(p) for p in exponents if p not in forest | closure)
    assert c_binary + c_closure + c_remaining == a + 1
    assert 2 ** (c_binary + c_closure) * low_capacity >= 2**a + 1
    if threshold == 9:
        complement = set(exponents) - forest - closure
        if exponents.get(3) != 2:
            assert not complement, (name, complement)
        elif exponents[5] == 1:
            assert complement == {3, 5}, (name, complement)
        else:
            assert complement == {3}, (name, complement)
            assert 5 in forest | closure
        incoming = Counter({p: v for p, v in seed.items() if p in complement})
        outgoing = Counter()
        for p in forest | closure:
            incoming.update({q: v for q, v in successors[p].items() if q in complement})
        for p in complement:
            outgoing.update({q: v for q, v in successors[p].items() if q != 2 and q not in complement})
        if complement == {3, 5}:
            assert incoming == {3: 1} and not outgoing
        elif complement == {3}:
            assert incoming == {3: 2} and outgoing == {5: 1}
    print(f"{name:5} X={threshold:4} forest={len(forest):2} closure={len(closure):2} remaining_cost={c_remaining:2} low_capacity={low_capacity}")


for example in ledger.EXAMPLES:
    for cutoff in (9, 25, 100, 1000):
        check(*example, cutoff)
