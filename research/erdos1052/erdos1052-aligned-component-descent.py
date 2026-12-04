"""Replay the directed-closure descent test on the five known examples."""

from itertools import combinations
from math import gcd, prod


EXAMPLES = (
    (1, ((3, 1),), ()),
    (2, ((3, 1), (5, 1)), ((1, 6),)),
    (1, ((3, 2), (5, 1)), ()),
    (6, ((3, 1), (5, 1), (7, 1), (13, 1)), ((1, 6), (2, 60))),
    (
        18,
        ((3, 1), (5, 4), (7, 1), (11, 1), (13, 1), (19, 1),
         (37, 1), (79, 1), (109, 1), (157, 1), (313, 1)),
        ((1, 6),),
    ),
)


def is_unitary_perfect(exponent, rows):
    return (2**exponent + 1) * prod(x + 1 for x in rows) == (
        2 ** (exponent + 1) * prod(rows)
    )


def candidate_exponents(a, bases):
    candidates = {3} if a > 3 else set()
    for prime in bases:
        residue = 1
        for order in range(1, 2 * a):
            residue = 2 * residue % prime
            if residue == 1:
                if order % 2 == 0:
                    candidates.add(order // 2)
                break
    return sorted(candidates)


def seed_closure(exponent, rows, children):
    remaining_seed = 2**exponent + 1
    pending = []
    for row in rows:
        common = gcd(remaining_seed, row)
        if common == 1:
            continue
        pending.append(row)
        while common > 1:
            remaining_seed //= common
            common = gcd(remaining_seed, row)

    if remaining_seed != 1:
        return None

    reached = set(pending)
    while pending:
        parent = pending.pop()
        for child in children[parent] - reached:
            reached.add(child)
            pending.append(child)
    return reached


def verify():
    search_count = 0
    for a, factors, expected in EXAMPLES:
        rows = tuple(p**e for p, e in factors)
        assert is_unitary_perfect(a, rows)
        children = {
            parent: {child for child in rows if gcd(parent + 1, child) > 1}
            for parent in rows
        }

        candidates = candidate_exponents(a, [p for p, _ in factors])
        predicted = {}
        for b in candidates:
            closure = seed_closure(b, rows, children)
            if closure is not None and is_unitary_perfect(b, closure):
                predicted[b] = closure

        direct = {}
        for b in range(1, a):
            for size in range(len(rows) + 1):
                for retained in combinations(rows, size):
                    search_count += 1
                    if is_unitary_perfect(b, retained):
                        assert b not in direct, (a, b, retained)
                        direct[b] = set(retained)

        assert direct == predicted, (a, direct, predicted)
        descents = [(b, 2**b * prod(closure)) for b, closure in predicted.items()]

        assert tuple(descents) == expected, (a, descents, expected)
        print(f"a={a}, N={2**a * prod(rows)}: {descents}")

    print(f"Checked {search_count:,} exponent and subset pairs.")


if __name__ == "__main__":
    verify()
