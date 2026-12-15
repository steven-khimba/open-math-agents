"""Bounded search for a q-connected four-edge unary tail.

This is finite evidence only.  It enumerates every prime ancestry from
q=225503 with at most eight edges and each dyadic cost in [1, 200], then
tests whether any reached prime starts four consecutive cost-one prime edges.
It does not search beyond those explicit bounds. PARI/GP ``isprime`` supplies
primality proofs for every accepted node and every tested terminal tail.
"""

import subprocess

from sympy import n_order


Q = 225503
MAX_DEPTH = 8
MAX_COST = 200


def trailing_tail(start, length=4):
    values = [start]
    for _ in range(length):
        values.append(2 * values[-1] - 1)
    return values


def pari_isprime(values):
    """Return proven primality flags from PARI/GP in one batch."""
    values = list(values)
    if not values:
        return []
    program = "\n".join(f"print(isprime({value}))" for value in values) + "\n"
    result = subprocess.run(
        ["gp", "-q"],
        input=program,
        text=True,
        capture_output=True,
        check=True,
    )
    flags = [line.strip() == "1" for line in result.stdout.splitlines()]
    assert len(flags) == len(values), result.stderr
    return flags


def replay():
    front = [(Q, ())]
    seen = {Q}
    level_counts = []
    survivors = []

    for depth in range(MAX_DEPTH + 1):
        level_counts.append(len(front))
        tails = [trailing_tail(value) for value, _ in front]
        tail_flags = pari_isprime(candidate for tail in tails for candidate in tail)
        for index, ((_, path), tail) in enumerate(zip(front, tails)):
            flags = tail_flags[5 * index : 5 * (index + 1)]
            if all(flags):
                order = n_order(2, tail[-1])
                order_v2 = (order & -order).bit_length() - 1
                if order_v2 >= 4:
                    survivors.append((path, tail, order))

        if depth == MAX_DEPTH:
            break

        candidates = [
            (2**cost * value - 1, path + (cost,))
            for value, path in front
            for cost in range(1, MAX_COST + 1)
        ]
        candidate_flags = pari_isprime(parent for parent, _ in candidates)
        next_front = []
        for (parent, path), prime in zip(candidates, candidate_flags):
            if parent not in seen and prime:
                seen.add(parent)
                next_front.append((parent, path))
        front = next_front

    assert level_counts == [1, 5, 14, 25, 18, 13, 4, 2, 1]
    assert len(seen) == 83
    assert not survivors
    print(
        "bounded q-connected search: depths 0..8, costs 1..200, "
        "83 prime nodes, no four-edge phase-compatible terminal tail"
    )


if __name__ == "__main__":
    replay()
