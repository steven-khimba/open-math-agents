"""Exact finite-state test of rational ratios for pairs of neutral q=3 rays."""

from math import gcd, prod


def allowed_prefix(value, extra_sieve):
    """An even prefix denotes an actual odd neutral prime."""
    if value % 2:
        return True
    return value % 3 == 0 and all((value + 1) % prime for prime in extra_sieve)


def ratio_graph(numerator, denominator, extra_sieve):
    grid = numerator * denominator
    modulus = 6 * prod(extra_sieve)
    graph = {}
    for integer in range(modulus):
        for carry in range(grid):
            if all(
                allowed_prefix(scale * integer + scale * carry // grid, extra_sieve)
                for scale in (numerator, denominator)
            ):
                graph[integer, carry] = []
    reverse = {state: [] for state in graph}
    for integer, carry in graph:
        for digit in (0, 1):
            carry_bit, next_carry = divmod(2 * carry + digit, grid)
            target = ((2 * integer + carry_bit) % modulus, next_carry)
            if target in graph:
                graph[integer, carry].append(target)
                reverse[target].append((integer, carry))
    return graph, reverse


def postorder(graph):
    visited = set()
    order = []
    for state in graph:
        if state in visited:
            continue
        visited.add(state)
        stack = [(state, iter(graph[state]))]
        while stack:
            head, edges = stack[-1]
            target = next(edges, None)
            if target is None:
                order.append(head)
                stack.pop()
            elif target not in visited:
                visited.add(target)
                stack.append((target, iter(graph[target])))
    return order


def branching_components(graph, reverse):
    visited = set()
    for state in reversed(postorder(graph)):
        if state in visited:
            continue
        component = {state}
        visited.add(state)
        stack = [state]
        while stack:
            for target in reverse[stack.pop()]:
                if target not in visited:
                    visited.add(target)
                    component.add(target)
                    stack.append(target)
        if any(sum(target in component for target in graph[head]) > 1 for head in component):
            yield component


def admits_branching(numerator, denominator, extra_sieve):
    graph, reverse = ratio_graph(numerator, denominator, extra_sieve)
    return next(branching_components(graph, reverse), None) is not None


def lift_components(numerator, denominator, components, modulus, prime):
    grid = numerator * denominator
    refined = []
    for component in components:
        graph = {
            (integer + residue * modulus, carry): []
            for integer, carry in component
            for residue in range(prime)
            if all(
                allowed_prefix(scale * (integer + residue * modulus) +
                               scale * carry // grid, (prime,))
                for scale in (numerator, denominator)
            )
        }
        reverse = {state: [] for state in graph}
        for integer, carry in graph:
            for digit in (0, 1):
                carry_bit, next_carry = divmod(2 * carry + digit, grid)
                target = ((2 * integer + carry_bit) % (modulus * prime), next_carry)
                if target in graph:
                    graph[integer, carry].append(target)
                    reverse[target].append((integer, carry))
        refined.extend(branching_components(graph, reverse))
    return refined


def main():
    ratios = [(a, b) for a in range(3, 32, 2) for b in range(1, a, 2) if gcd(a, b) == 1]
    print(f"{len(ratios)} normalized slopes through 31")
    survivors = ratios
    for extra_sieve in ((), (5,), (5, 7), (5, 7, 11)):
        next_survivors = []
        removed = []
        for numerator, denominator in survivors:
            target = (numerator, denominator)
            if admits_branching(numerator, denominator, extra_sieve):
                next_survivors.append(target)
            else:
                removed.append(target)
        print(f"extra sieve {extra_sieve}: {len(removed)} newly excluded, "
              f"{len(next_survivors)} surviving")
        if not extra_sieve:
            print("  excluded:", ", ".join(f"{a}/{b}" for a, b in removed))
        survivors = next_survivors
    for a, b in survivors:
        base_sieve = (5, 7, 11)
        components = list(branching_components(*ratio_graph(a, b, base_sieve)))
        modulus = 6 * prod(base_sieve)
        print(f"  slope {a}/{b}: branching component sizes", [len(s) for s in components])
        extra = 31 if (a, b) == (31, 1) else 13
        components = lift_components(a, b, components, modulus, extra)
        print(f"    after sieve {extra}:", [len(s) for s in components])
        assert not components


if __name__ == "__main__":
    main()
