from math import isqrt

from check_isolated_three_charge_cap import primes_through


# Each row maps v_2(e) to a forced ordinary core root with an obstruction.
EXCLUSIONS = {
    17: {1: 5, 2: 41761, 3: 18913, 4: 257, 5: 1409, 6: 769, 7: 3329,
         12: 4169729, 13: 65537},
    257: {1: 5, 2: 17, 3: 193, 4: 97, 5: 65537, 6: 769, 7: 7681, 8: 25601,
          9: 40961, 11: 114689, 12: 319489, 13: 124665857, 14: 163841, 15: 11272193,
          16: 786433, 17: 409993217, 18: 26214401, 20: 715128833},
    353: {1: 5, 3: 12738353, 5: 193, 7: 257, 8: 3081217, 11: 54796289,
          14: 65537},
    401: {1: 41, 2: 137, 3: 17, 4: 4129, 5: 2737066433, 6: 257, 9: 15361, 10: 61441,
          11: 54878209, 15: 65537, 18: 23068673},
    449: {1: 100801, 3: 17, 5: 1217, 6: 769, 7: 257, 9: 60054529,
          12: 188417, 13: 163841, 14: 1179649, 15: 65537, 17: 786433},
}
TRIAL = primes_through(isqrt(max(root for cases in EXCLUSIONS.values() for root in cases.values()) + 1))


def forced_children(label, q):
    value = label + 1
    for divisor in TRIAL:
        if divisor * divisor > value:
            break
        while value % divisor == 0:
            value //= divisor
            if divisor not in (2, q):
                yield divisor
    if value > 1 and value not in (2, q):
        yield value


def obstruction(root, q):
    if root % 3 == 2:
        return ('negative terminal', root)
    allowed = {5, 11} if q == 17 else {5}
    paths = {}

    def descend(label, ancestors):
        path = (*ancestors, label)
        if label in paths:
            return ('repeated ordinary supply', label, paths[label], path)
        paths[label] = path
        if label % 3 == 2 and label not in allowed:
            return ('forbidden supplier of 3', label, path)
        for child in forced_children(label, q):
            reason = descend(child, path)
            if reason:
                return reason
        return None

    return descend(root, ())


if __name__ == '__main__':
    total = 0
    for q, heights in EXCLUSIONS.items():
        for height, root in heights.items():
            assert root != q and root % 2 == 1
            assert all(root % divisor for divisor in TRIAL if divisor * divisor <= root)
            assert pow(q, 1 << height, root) == root - 1
            reason = obstruction(root, q)
            assert reason
            total += 1
            print(q, height, root, *reason)
    print(total, 'exact core-height obstructions')
