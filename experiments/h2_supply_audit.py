"""Audit exact input coverage of the local low and 3^19 supply replays.

This checks the binding of saved counts to input and executable, not the
truth of the counts. Missing or unresolved chunks make the exit code nonzero.
"""

import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
from math import prod

from h2_low_forest import setup, prefixes
from h2_3e19_phase2_reverse_prefix import trees, reverse_prefixes
from h2_3e19_charge_replay import prefix_states

BASE = Path(".cache_hargrave")
EXPECTED = {
    "11": 3256,
    "13": 357,
    "11phase": 914,
    "13phase": 62,
    "19cap11": 14749,
    "19cap12": 36909,
    "19cap13": 82478,
}


def low_reverse(fixed, cap, upper):
    choices = [r for r in trees(fixed, cap) if r[0] <= 127]

    def visit(limit, mask, h, c, ends):
        a = Q(2**h * 3 ** (cap - c), prod(ends))
        if a >= upper:
            return
        yield ends, c, a
        for i in range(limit):
            p, m, t, j = choices[i]
            if j <= c and not m & mask:
                yield from visit(i, mask | m, h + t, c - j, ends | {p})

    return list(visit(len(choices), 0, 0, cap, frozenset()))


def audit(name):
    if name.startswith("19cap"):
        cap = int(name[-2:])
        power = {11: 128, 12: 170, 13: 224}[cap]
        upper = Q(4782969, 4194304)
        lower = upper / (1 + Q(1, 2**257)) / (1 + Q(2, 2**power)) ** (14 - cap)
        reverse = reverse_prefixes(cap, lower, upper, True)
        states = list(prefix_states(4095, cap, lower, upper))
        root = BASE / "h2-charge"
        binary = root / ("deep-full" if cap == 13 else "native-all-cover")
        folder = root / ("deep-cap13" if cap == 13 else f"cover-cap{cap}")
        width = 50 if cap == 11 else 25
        horizon = refine = 2**82 - 1
        tight = 0
        bounds = [(2**38, 8), (2**50, 9), (2**64, 10), (2**96, 11)]
    else:
        phase = 3 if name.endswith("phase") else None
        e = int(name[:2])
        fixed, budget, upper = setup(e, phase)
        cap = budget if phase else budget - 1
        lower = upper / (1 + Q(1, 2**257)) / (1 + Q(2, 2**200)) ** (budget - cap)
        reverse = low_reverse(fixed, cap, upper)
        states = prefixes(fixed, cap, upper)
        root = BASE / f"low-{e}-{phase}-{cap}-200"
        binary = root / "cover"
        folder = root / "checks"
        width = 25
        horizon, refine = 2**72 - 1, 2**170 - 1
        tight = 1
        bounds = []
    if not (
        len(states) == len(reverse) == len(set(reverse)) == EXPECTED[name]
        and set(reverse) == set(states)
    ):
        raise ValueError(f"Prefix mismatch for {name}")
    digest = sha256(binary.read_bytes()).digest()
    results = []
    missing = []
    def check_range(lo, hi, directory):
        rows = [
            [
                horizon,
                refine,
                lower.numerator,
                lower.denominator,
                upper.numerator,
                upper.denominator,
                tight,
                cap,
                len(bounds),
                0,
                hi - lo,
            ],
            *bounds,
        ]
        rows.extend(
            [c, a.numerator, a.denominator, len(ep), *sorted(ep)]
            for ep, c, a in states[lo:hi]
        )
        request = "".join(" ".join(map(str, row)) + "\n" for row in rows)
        key = sha256(digest + request.encode()).hexdigest()
        file = directory / f"{lo}-{hi}-{key}.json"
        if not file.exists():
            # A resumed low search stores each individual request first.
            # Prefer the combined checkpoint when both are present.
            if name in ("11", "13") and directory == folder:
                for i in range(lo, hi):
                    check_range(i, i + 1, root / "individual")
            else:
                missing.append((lo, hi))
            return
        counts = json.loads(file.read_text())
        if not (
            isinstance(counts, list)
            and len(counts) == 3
            and all(type(x) is int for x in counts)
            and counts[0] >= hi - lo
            and counts[1:] == [0, 0]
        ):
            raise ValueError((str(file), counts))
        results.append([lo, hi, key, counts[0]])
    for lo in range(0, len(states), width):
        check_range(lo, min(len(states), lo + width), folder)
    covered = sum(hi - lo for lo, hi, _, _ in results)
    visits = sum(r[-1] for r in results)
    print(
        name,
        covered,
        "of",
        len(states),
        "matched,",
        visits,
        "visits,",
        len(missing),
        "missing chunks",
        missing[:4],
        flush=True,
    )
    return dict(
        name=name,
        binary_sha256=digest.hex(),
        prefixes=len(states),
        covered=covered,
        visits=visits,
        missing=missing,
        results=results,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", choices=EXPECTED, nargs="+")
    parser.add_argument("--manifest", type=Path)
    args = parser.parse_args()
    reports = [audit(name) for name in args.cases]
    if args.manifest:
        args.manifest.write_text(json.dumps(reports, indent=1) + "\n")
    if any(r["missing"] for r in reports):
        raise SystemExit(1)
