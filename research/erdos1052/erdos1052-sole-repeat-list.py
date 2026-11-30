"""Reduce one repeated odd prime to nine possible bases when a >= 14."""

import importlib.util
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


CUTOFF = 2000  # The preceding sole-large-repeat certificate proves this base bound.
EXPECTED = (11, 13, 17, 19, 23, 29, 31, 37, 41, 53, 61, 71, 79, 83, 97,
            137, 139, 157, 173, 199, 211, 229, 257, 331, 641)
DIRECT = {13: 57, 29: 1, 31: 2, 37: 9, 61: 4, 71: 2, 79: 94, 137: 1,
          139: 29, 157: 10, 173: 4, 199: 1, 211: 1, 229: 3, 331: 4}

FORBIDDEN_PHASES = {
    11: (0, 3, 5), 17: (0, 1, 4, 5, 6), 19: (0, 1, 2, 4, 7), 23: (0, 1, 3, 4, 5),
    41: (0, 1, 2, 3, 7), 53: (0, 1, 2, 7), 83: (0, 1, 2), 97: (0, 1, 2, 3),
    257: (0, 1, 2, 3, 4, 6),
}


def load_helper(name):
    path = Path(__file__).with_name(f"erdos1052-{name}.py")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def visible_width(vertices):
    return sum(((p + 1) & -(p + 1)).bit_length() - 1 for p in vertices)


def odd_target(width, phase, minimum_a):
    a = max(minimum_a, width)
    if phase is not None:
        a += (2**phase - a) % 2**(phase+1)
    return Fraction(2 ** (a + 1), 2**a + 1)


def tail_helpers(r, fifth):
    def allowed(p, simple_supplier):
        return p != r and (not simple_supplier or p % 3 == 1) and fifth.could_be_prime(p)

    @lru_cache(maxsize=32768)
    def terminal_tail(h, simple_supplier):
        limit = 128 * h
        coefficient = 2 + Fraction(4, limit)
        tail = fifth.mersenne_tail(h)
        odd_part = r
        while odd_part <= limit + 1:
            successor = odd_part << max(1, ((h + 1) // odd_part).bit_length())
            while successor <= limit + 1:
                p = successor - 1
                if allowed(p, simple_supplier):
                    tail += Fraction(2, p - 1)
                successor *= 2
            tail += coefficient * Fraction(2, successor)
            odd_part *= r
        return tail + coefficient * Fraction(r, (r - 1) * odd_part)

    def next_vertices(roots, seen, horizon, simple_supplier):
        for odd_part, children in fifth.bounded_subsets(roots, (horizon + 1) // 2):
            while 2 * odd_part <= horizon + 1:
                twos = max(1, ((seen + 1) // odd_part).bit_length())
                successor = odd_part << twos
                while successor <= horizon + 1:
                    p = successor - 1
                    if allowed(p, simple_supplier):
                        yield p, children, twos
                    successor *= 2
                    twos += 1
                odd_part *= r

    return terminal_tail, next_vertices


def initial_states(r, pure, terminal_tail, fermat, primes, minimum_a=14, minimum_e=2,
                   core_phase=None, modes=None):
    forced = set()
    if core_phase is not None:
        for p in primes:
            if pow(r, 2**core_phase, p) == p - 1:
                if pow(r, 2**core_phase, p*p) == p*p - 1:
                    return []
                forced.add(p)

    groups, terminals = pure.pure_trees(r)
    repeated = Fraction(1, r**minimum_e)
    loose_tail = terminal_tail(CUTOFF, False) + repeated
    tight_tail = terminal_tail(CUTOFF, True) + repeated
    states = []

    for _, weight, vertices, root_count in pure.forests(groups, (1 << len(terminals)) - 1):
        width = visible_width(vertices)
        lower = odd_target(width, None, minimum_a)
        if weight < lower * (1 - loose_tail - Fraction(2 * root_count, CUTOFF)):
            continue
        roots = tuple(sorted(q for q in vertices if not any(
            p > q and (p + 1) % q == 0 for p in vertices
        )))
        if not forced.issubset(roots):
            continue
        supplier = next((p for p in vertices if 3 in vertices and p % 3 == 2), None)
        if supplier is None:
            if modes is not None:
                modes.add((None, None))
            states.append((CUTOFF, weight, tuple(q for q in roots if q not in forced), width, None))
            continue

        phases = set()
        if r % 3 == 2 and r in fermat:
            phases.add(fermat[r])
        if supplier in roots and supplier in fermat:
            phases.add(fermat[supplier])
        for phase in phases:
            binary = {q for q, s in fermat.items() if s == phase and q != r}
            if not binary.issubset(roots) or binary.intersection(forced):
                continue
            pending = tuple(q for q in roots if q not in binary and q not in forced)
            target = odd_target(width, phase, minimum_a)
            if weight >= target * (1 - tight_tail - Fraction(2 * len(pending), CUTOFF)):
                if modes is not None:
                    modes.add((supplier, phase))
                states.append((CUTOFF, weight, pending, width, phase))
    return states


def exclude_states(r, states, terminal_tail, next_vertices, minimum_a=14, minimum_e=2):
    repeated = Fraction(r**minimum_e + 1, r**minimum_e)
    count = 0
    stack = list(states)
    while stack:
        seen, weight, roots, width, phase = stack.pop()
        count += 1
        target = odd_target(width, phase, minimum_a) / repeated
        assert count <= 100_000 and weight < target, (r, count, seen)
        deficit = 1 - weight / target
        cutoff = max(seen, int(weight / (2 - weight)))
        horizon = cutoff
        while (Fraction(2 * len(roots), horizon)
               + terminal_tail(horizon, phase is not None)) >= deficit:
            horizon *= 2
            assert horizon < 2**127, (r, count, horizon)
        if horizon == cutoff:
            continue
        for p, children, twos in next_vertices(roots, cutoff, horizon, phase is not None):
            remaining = tuple(sorted(set(roots).difference(children) | {p}))
            stack.append((p, weight * Fraction(p + 1, p), remaining, width + twos, phase))
    return count


def verify():
    pure = load_helper("large-repeat-pure-forest")
    fifth = load_helper("fifth-core")
    pure.CUTOFF = CUTOFF
    factors = pure.least_factors()
    primes = tuple(p for p in range(3, CUTOFF + 1, 2) if factors[p] == p)
    fermat = {5: 1}
    for s in range(2, CUTOFF.bit_length()):
        step = 2**(s+2)
        for p in range(step + 1, CUTOFF + 1, step):
            if factors[p] == p and pow(2, 2**s, p) == p - 1:
                fermat[p] = s
    assert fermat == {5: 1, 17: 2, 257: 3, 641: 5}

    survivors = []
    for r in primes:
        if r in (3, 5):
            continue
        terminal_tail, next_vertices = tail_helpers(r, fifth)
        states = initial_states(r, pure, terminal_tail, fermat, primes)
        if not states:
            continue
        survivors.append(r)
        if r in DIRECT:
            assert exclude_states(r, states, terminal_tail, next_vertices) == DIRECT[r]
        for phase in FORBIDDEN_PHASES.get(r, ()):
            assert not initial_states(
                r, pure, terminal_tail, fermat, primes, core_phase=phase,
                minimum_e=max(3 if phase == 0 else 2, 2**phase),
            )
        if r in (83, 97, 257):
            exponent = {83: 8, 97: 16, 257: 32}[r]
            if r == 97:
                assert all(phase == 1 for _, _, _, _, phase in states)
                assert all(2**14 % q == q - 1 and q % 3 == 2
                           for q in (29, 113))
            minimum_a = 18 if r == 97 else 14
            states = initial_states(
                r, pure, terminal_tail, fermat, primes, minimum_a=minimum_a, minimum_e=exponent
            )
            if r == 257:
                assert states and all(phase == 3 for _, _, _, _, phase in states)
            else:
                count = exclude_states(
                    r, states, terminal_tail, next_vertices, minimum_a=minimum_a, minimum_e=exponent
                )
                assert count == {83: 127, 97: 97}[r]
        if r == 641:
            assert all(phase == 5 for _, _, _, _, phase in states)
            path = (6700417, 3350209, 335021)
            assert all(p != r and fifth.sole_core.factor_counts(p) == {p: 1} for p in path)
            assert pow(2, 32, path[0]) == path[0] - 1
            assert all((p + 1) % q == 0 for p, q in zip(path, path[1:]))
            assert (path[1] + 1) % 5 == 0 and (path[2] + 1) % 3 == 0
    assert tuple(survivors) == EXPECTED
    remaining = sorted(({3, 5} | set(survivors)) - DIRECT.keys() - {83, 97, 641})
    assert remaining == [3, 5, 11, 17, 19, 23, 41, 53, 257]
    print("Possible sole repeated bases:", remaining)
    print("For base 257, the repeated exponent is divisible by 32 with valuation 6 excluded, and a = 8 modulo 16.")


if __name__ == "__main__":
    verify()
