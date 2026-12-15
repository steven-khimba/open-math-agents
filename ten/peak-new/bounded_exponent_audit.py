"""Finite checks for bounded-exponent-envelope.md."""

from __future__ import annotations


def partitions(total: int, cap: int | None = None):
    if total == 0:
        yield ()
        return
    cap = min(total, total if cap is None else cap)
    for head in range(cap, 0, -1):
        for tail in partitions(total - head, head):
            yield (head,) + tail


def raw_rate(exponent: int, packet_partition: tuple[int, ...]) -> float:
    return min(
        (exponent / packet) ** (1 / rank)
        for rank, packet in enumerate(packet_partition, 1)
    )


best = {}
for exponent_cap in range(1, 11):
    candidates = [
        (raw_rate(exponent, packet_partition), exponent, packet_partition)
        for exponent in range(1, exponent_cap + 1)
        for packet_partition in partitions(exponent)
    ]
    best[exponent_cap] = max(candidates)

assert best[2][1:] == (2, (1, 1))
assert abs(best[2][0] - 2**0.5) < 1e-12
assert best[3][1:] == (3, (2, 1))
assert abs(best[3][0] - 1.5) < 1e-12

# The abstract L,L,C pattern saturates the cube-root-three envelope.
heights = {}
for m in range(1, 20):
    heights[3 * m] = 3**m
    heights[3 * m + 1] = 4 * 3 ** (m - 1)
    heights[3 * m + 2] = 2 * 3**m

for m in range(2, 19):
    # First low-exponent row: square 1+1 branch.
    assert heights[3 * m + 1] == 2 * heights[3 * m - 1]
    # Second low-exponent row: square 1+1 branch.
    assert heights[3 * m + 2] == 2 * heights[3 * m]
    # Following cubic row: its 2+1 branch.
    assert 2 * heights[3 * m + 3] == 3 * heights[3 * m + 2]
    assert heights[3 * m + 3] <= 3 * heights[3 * m + 1]

print("raw E=2:", best[2])
print("raw E=3:", best[3])
print("refined E=3:", 3 ** (1 / 3))
print("abstract cube-root pattern checked")
