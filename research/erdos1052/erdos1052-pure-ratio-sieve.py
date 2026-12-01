"""Exclude selected rational ratios of pure prime-path limits by a carry graph."""

from itertools import product
from math import gcd, isqrt, prod


BITS = tuple(product((0, 1), repeat=2))
CLASSES = tuple(product((1, 3), repeat=2))


def prime_divisors(value):
    remaining = value
    for divisor in range(3, isqrt(value) + 1, 2):
        if remaining % divisor:
            continue
        yield divisor
        while remaining % divisor == 0:
            remaining //= divisor
    if remaining > 1:
        yield remaining


def carry_graph(a, b, first_class, second_class, extra_primes):
    modulus = 15 * prod(extra_primes)

    def marked_residues(cost_class):
        residue = 1 if cost_class == 1 else 13
        return {
            value for value in range(residue, modulus, 15)
            if all(value % p not in (0, p - 1) for p in extra_primes)
        }

    first_allowed = marked_residues(first_class)
    second_allowed = marked_residues(second_class)
    common = gcd(b, modulus)
    reduced_modulus = modulus // common
    inverse = pow(b // common, -1, reduced_modulus)
    todo = []
    for carry, elapsed, p in product(range(1 - b, a), range(4), first_allowed):
        right_side = a * p - carry
        if right_side % common:
            continue
        first_q = (right_side // common * inverse) % reduced_modulus
        for q in range(first_q, modulus, reduced_modulus):
            todo.append((carry, 0, elapsed, p, q))
    seen = set(todo)
    graph = {}
    first_carry_primes = tuple(prime_divisors(b))
    second_carry_primes = tuple(prime_divisors(a))

    while todo:
        state = todo.pop()
        carry, first_elapsed, second_elapsed, p, q = state
        t1 = (first_elapsed + 1) % 4
        t2 = (second_elapsed + 1) % 4
        edges = []
        graph[state] = edges
        for first_bit, second_bit in BITS:
            next_carry = 2 * carry - a * first_bit + b * second_bit
            if not 1 - b <= next_carry < a:
                continue
            next_p = (2 * p - first_bit) % modulus
            next_q = (2 * q - second_bit) % modulus
            if first_bit and (
                t1 != first_class or next_p not in first_allowed
                or any(next_carry % r in (0, -a % r) for r in first_carry_primes)
            ):
                continue
            if second_bit and (
                t2 != second_class or next_q not in second_allowed
                or any(next_carry % r in (0, b % r) for r in second_carry_primes)
            ):
                continue
            target = (
                next_carry, 0 if first_bit else t1, 0 if second_bit else t2,
                next_p, next_q,
            )
            edges.append((target, first_bit, second_bit))
            if target not in seen:
                seen.add(target)
                todo.append(target)
    return graph


def branching_mixed_component(graph):
    """Return whether a recurrent component could support two aperiodic paths."""
    incoming = {state: [] for state in graph}
    for source, edges in graph.items():
        for target, _, _ in edges:
            incoming[target].append(source)

    finished = []
    visited = set()
    for vertex in graph:
        if vertex in visited:
            continue
        visited.add(vertex)
        stack = [(vertex, iter(graph[vertex]))]
        while stack:
            source, edges = stack[-1]
            edge = next(edges, None)
            if edge is None:
                finished.append(source)
                stack.pop()
                continue
            target = edge[0]
            if target not in visited:
                visited.add(target)
                stack.append((target, iter(graph[target])))

    visited.clear()
    for vertex in reversed(finished):
        if vertex in visited:
            continue
        component = {vertex}
        visited.add(vertex)
        stack = [vertex]
        while stack:
            for source in incoming[stack.pop()]:
                if source not in visited:
                    visited.add(source)
                    component.add(source)
                    stack.append(source)
        count = 0
        first = second = False
        for source in component:
            for target, first_bit, second_bit in graph[source]:
                if target in component:
                    count += 1
                    first |= bool(first_bit)
                    second |= bool(second_bit)
        if first and second and count > len(component):
            return True
    return False


def unresolved(slopes, extra_primes):
    return [
        (a, b) for a, b in slopes
        if any(
            branching_mixed_component(carry_graph(a, b, first, second, extra_primes))
            for first, second in CLASSES
        )
    ]


if __name__ == "__main__":
    slopes = [
        (a, b) for a in range(3, 128, 2) for b in range(1, min(a, 32), 2)
        if gcd(a, b) == 1
    ]
    initial = len(slopes)
    assert initial == 737
    expected_counts = (45, 13, 7, 0)
    for primes, count in zip(((), (7,), (7, 11), (7, 11, 13)), expected_counts):
        slopes = unresolved(slopes, primes)
        assert len(slopes) == count, (primes, slopes)
        print(f"Additional primes {primes}: {count} unresolved", flush=True)
    print(f"Excluded {initial - len(slopes)} of {initial} ratios.")
