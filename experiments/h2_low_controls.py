"""Reverse enumeration and reachable-target controls for low exponent replays."""

from pathlib import Path
from math import prod
from h2_low_forest import setup, prefixes, Q, CUTOFF
from h2_3e19_phase2_reverse_prefix import trees
from h2_3e19_charge_replay import run_native


def check(e, phase, drop):
    fixed, b, upper = setup(e, phase)
    cap = b - drop
    binary = Path(".cache_hargrave") / f"low-{e}-{phase}-{cap}-200" / "cover"
    choices = [row for row in trees(fixed, cap) if row[0] <= CUTOFF]

    def visit(limit, mask, h, c, ends):
        a = Q(2**h * 3 ** (cap - c), prod(ends))
        if a >= upper:
            return
        yield ends, c, a
        for i in range(limit):
            p, m, t, j = choices[i]
            if j <= c and not m & mask:
                yield from visit(i, mask | m, h + t, c - j, ends | {p})

    rev = list(visit(len(choices), 0, 0, cap, frozenset()))
    original = prefixes(fixed, cap, upper)
    assert len(set(rev)) == len(rev) == len(original) and set(rev) == set(original)
    # Choose known new endpoints above 127 with all children already present.
    controls = 0
    all_trees = trees(fixed, cap)
    for p, m, t, j in all_trees:
        if p <= CUTOFF:
            continue
        if any(
            q > CUTOFF and q < p and (1 << index) & m
            for index, (q, _, _, _) in enumerate(all_trees)
        ):
            continue
        # Derive the exact prefix by removing the root from the whole tree.
        a = Q(2**t * 3**j, p)
        if a >= upper:
            continue
        before = a * Q(p, p + 1)
        match = next((r for r in rev if r[2] == before), None)
        if not match:
            continue
        visits, hits, _ = run_native(
            binary, [match], 2**72 - 1, 2**170 - 1, a, 0, True, cap, [], upper
        )
        assert hits > 0 and visits > 1
        controls += 1
        if controls == 20:
            break
    assert controls > 0
    print(e, phase, drop, len(rev), "prefixes,", controls, "positive controls")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    import sys

    for e in (11, 13):
        check(e, 3, 0)
        if "--supply" in sys.argv:
            check(e, None, 1)
