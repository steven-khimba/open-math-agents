"""Exact checks for the positive depth-cut identities on synthetic forests."""

from math import prod
from random import Random


def check(parents, shifts, charges):
    size = len(parents)
    children = [[] for _ in parents]
    roots = []
    for i, parent in enumerate(parents):
        if parent is None:
            roots.append(i)
        else:
            children[parent].append(i)

    actual = [0] * size
    depth = [0] * size
    for i, parent in enumerate(parents):
        depth[i] = shifts[i] + (depth[parent] if parent is not None else 0)
    for i in reversed(range(size)):
        actual[i] = 2**shifts[i] * 3**charges[i] * prod(actual[j] for j in children[i]) - 1
        assert actual[i] > 1

    score = depth.copy()
    positive = {
        i for i in range(size)
        if parents[i] is not None and shifts[i] == 1 and charges[i] == 0
        and len(children[i]) == 1
    }
    run_lengths = []
    for i in sorted(positive):
        if parents[i] in positive:
            continue
        run = [i]
        while children[run[-1]][0] in positive:
            run.append(children[run[-1]][0])
        run_lengths.append(len(run))
        for j in run:
            score[j] = depth[run[-1]] + 1

    effective = score.copy()
    for i, parent in enumerate(parents):
        if parent is not None:
            effective[i] = max(score[i], effective[parent])
    assert sum(b * (h - d) for b, h, d in zip(shifts, effective, depth)) >= sum(
        length * (length + 1) // 2 for length in run_lengths
    )

    actual_product = prod(actual[i] for i in roots)
    B = sum(shifts)
    exponent = B - 1
    total_visible = total_marks = 0

    def proxy(i, h):
        if score[i] >= h:
            return (1, 0, 1, 0) if i in positive else (-1, 0, 1, 1)
        value, visible, marks, negative_marks = 1, shifts[i], 0, 0
        for child in children[i]:
            subvalue, subvisible, submarks, subnegative = proxy(child, h)
            value *= subvalue
            visible += subvisible
            marks += submarks
            negative_marks += subnegative
        return 2**shifts[i] * 3**charges[i] * value - 1, visible, marks, negative_marks

    for h in range(1, exponent + 1):
        result = [proxy(root, h) for root in roots]
        masked = prod(item[0] for item in result)
        visible = sum(item[1] for item in result)
        marks = sum(item[2] for item in result)
        negative = sum(item[3] for item in result)
        assert (actual_product - masked) % 2**h == 0
        assert abs(masked) <= 2**(visible + negative) * 3**sum(charges)
        assert visible == sum(b for b, d in zip(shifts, effective) if d < h)
        total_visible += visible
        total_marks += marks

    cap = [min(d, exponent) for d in effective]
    assert total_visible == exponent * B - sum(b * d for b, d in zip(shifts, cap))
    assert total_marks == sum(
        cap[i] - (cap[parent] if parent is not None else 0)
        for i, parent in enumerate(parents)
    )
    assert total_marks <= B
    assert 2 * sum(b * d for b, d in zip(shifts, cap)) >= (
        2 * sum(b * d for b, d in zip(shifts, depth))
        + sum(length * (length + 1) for length in run_lengths) - 2*B
    )
    # The full minus-one scores can increase the positive frontier
    # count, while the accumulated negative count stays bounded.
    positive = {
        i for i in range(size)
        if parents[i] is not None and (actual[i] - 1) % 2**(shifts[i] + 1) == 0
    }
    for i, parent in enumerate(parents):
        minus = actual[i] - 1
        score[i] = (depth[i] - shifts[i] + (minus & -minus).bit_length() - 1
                    if i in positive else depth[i])
        effective[i] = max(score[i], effective[parent] if parent is not None else 0)
    total_negative = 0
    total_visible = 0
    for h in range(1, exponent + 1):
        result = [proxy(root, h) for root in roots]
        masked = prod(item[0] for item in result)
        visible = sum(item[1] for item in result)
        negative = sum(item[3] for item in result)
        assert (actual_product - masked) % 2**h == 0
        assert abs(masked) <= 2**(visible + negative) * 3**sum(charges)
        total_negative += negative
        total_visible += visible
    cap = [min(d, exponent) for d in effective]
    assert total_visible == exponent * B - sum(b * d for b, d in zip(shifts, cap))
    assert total_negative <= B

    def residue_proxy(i, h, marked):
        precision = h - depth[i] + shifts[i]
        if parents[i] is not None and precision > 0:
            residue = actual[i] % 2**precision
            if residue != actual[i]:
                marked.append((actual[i], residue))
                return residue
        return 2**shifts[i] * 3**charges[i] * prod(
            residue_proxy(child, h, marked) for child in children[i]
        ) - 1

    for h in range(1, exponent + 1):
        marked = []
        masked = prod(residue_proxy(root, h, marked) for root in roots)
        assert (actual_product - masked) % 2**h == 0
        assert (actual_product + 1) * prod(r for _, r in marked) >= (
            (masked + 1) * prod(v for v, _ in marked)
        )

    return len(run_lengths), sum(run_lengths)


def main():
    random = Random(1052)
    total_runs = total_length = 0
    for test in range(500):
        size = random.randrange(8, 41)
        if test % 3 == 0:
            parents = [None] + [i - 1 for i in range(1, size)]
        else:
            parents = [None] + [
                None if random.randrange(7) == 0 else random.randrange(i)
                for i in range(1, size)
            ]
        supplied = {p for p in parents if p is not None}
        shifts = [
            1 if i in supplied and random.randrange(4) else random.randrange(2, 6)
            for i in range(size)
        ]
        charges = [int(random.randrange(12) == 0) for _ in parents]
        runs, length = check(parents, shifts, charges)
        total_runs += runs
        total_length += length
    print(f"500 exact forest replays, {total_runs} unit runs, {total_length} unit vertices")
    check_half_precision()


def check_half_precision():
    cases = 0
    for exponent in range(4, 43):
        seed_power = 2**exponent
        for precision in range((exponent + 1) // 2, exponent + 1):
            high_bit = 2**precision
            x = 2**(exponent - precision)
            scale = 2**(2*precision - exponent)
            for residue in range(1, 129, 2):
                if residue > 1 and residue**6 <= seed_power:
                    budget = (residue - 1) // scale
                    for m in range(1, min(x - 1, budget) + 1):
                        a = x - m
                        divisor = a & -a
                        for k in range(1, budget // m + 1, 2):
                            complement = (m*k*scale - residue + 1)*x + (residue - 1)*m + k
                            assert complement <= 0 or complement * divisor < a
                            cases += 1
                if (residue + 2)**6 <= seed_power:
                    max_m = ((residue + 1)*x + 1) // (high_bit - residue - 1)
                    for m in range(1, max_m + 1):
                        a = x + m
                        divisor = a & -a
                        max_k = ((residue + 1)*a - 1) // (high_bit*m - 1)
                        for k in range(1, max_k + 1, 2):
                            d = m*k*scale
                            delay = (d - residue)*x - residue*m - k
                            complement = a - delay
                            assert delay < 0 or complement <= 0 or complement * divisor < a
                            cases += 1
    print(f"{cases} exact affine half-precision candidate checks")


if __name__ == "__main__":
    main()
