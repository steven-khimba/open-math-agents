#!/usr/bin/env python3
"""Exhaustive check of the unary universal-cut countermodel.

Vertex 0 is the distinguished supplier.  The original directed edge i ->
i-1 has constant logarithmic capacity L.  Every proper vertex subset that
contains 0 must have incoming capacity at least L.
"""


def incoming_capacity(mask: int, vertex_count: int, edge_capacity: int) -> int:
    total = 0
    for source in range(1, vertex_count):
        target = source - 1
        source_outside = ((mask >> source) & 1) == 0
        target_inside = ((mask >> target) & 1) == 1
        if source_outside and target_inside:
            total += edge_capacity
    return total


def check_path(vertex_count: int, edge_capacity: int = 100) -> int:
    full = (1 << vertex_count) - 1
    checked = 0
    for mask in range(1 << vertex_count):
        if (mask & 1) == 0 or mask == full:
            continue
        capacity = incoming_capacity(mask, vertex_count, edge_capacity)
        assert capacity >= edge_capacity, (vertex_count, mask, capacity)
        checked += 1
    return checked


def main() -> None:
    total = 0
    for vertex_count in range(2, 16):
        checked = check_path(vertex_count)
        total += checked
        print(f"vertices={vertex_count:2d} cuts={checked:5d} passed")
    print(f"all {total} proper supplier-containing cuts passed")


if __name__ == "__main__":
    main()

