"""Exact path-cover replay for binary forests with sole repeated 3^11 or 3^13."""

import argparse
from fractions import Fraction as Q
from pathlib import Path
import subprocess
from sympy import factorint, primerange
from h2_3e19_charge_replay import run_checkpointed

CUTOFF = 127
HERE = Path(__file__).resolve().parent


def setup(e, phase):
    # Remove fixed trees, including the complete first seed layer if specified.
    todo = [3**e]
    if phase:
        todo.append(2 ** (1 << phase) + 1)
    fixed = set(todo[1:])
    h = j = 0
    while todo:
        p = todo.pop()
        f = factorint(p + 1)
        h += f.pop(2, 0)
        j += f.pop(3, 0)
        if fixed.intersection(f) or any(v != 1 for v in f.values()):
            raise ValueError("fixed collision")
        fixed.update(f)
        todo.extend(f)
    upper = Q(3 ** (e - j), 2 ** (h - 1)) * (2 ** (1 << phase) + 1 if phase else 1)
    return fixed, e - j, upper


def prefixes(fixed, cap, upper):
    rows = []
    for p in primerange(5, CUTOFF + 1):
        if p in fixed:
            continue
        f = factorint(p + 1)
        f.pop(2, 0)
        j = f.pop(3, 0)
        if all(v == 1 for v in f.values()):
            rows.append((p, j, frozenset(f)))

    def visit(i, ep, c, a):
        if i == len(rows):
            yield ep, c, a
            return
        p, j, children = rows[i]
        yield from visit(i + 1, ep, c, a)
        if c >= j and children <= ep and a * Q(p + 1, p) < upper:
            yield from visit(i + 1, (ep - children) | {p}, c - j, a * Q(p + 1, p))

    return list(visit(0, frozenset(), cap, Q(1)))


def build(directory, fixed, cap, upper):
    # Specialise only fixed primes, prefix cutoff and input guards.
    src = (HERE / "h2_3e19_phase2_path_cover.cpp").read_text()
    omitted = sorted(p for p in fixed if p > CUTOFF)
    for old, new in [
        ("p==101917", "(" + (" || ".join(f"p=={p}" for p in omitted) or "false") + ")"),
        (
            "x==101918",
            "(" + (" || ".join(f"x=={p+1}" for p in omitted) or "false") + ")",
        ),
        (
            "cap<2 || cap>14 || search.high_num!=4782969 || search.high_den!=4194304",
            f"cap!={cap} || search.high_num!={upper.numerator} || search.high_den!={upper.denominator}",
        ),
        ("search.extend(ep,c,a,b,4095)", f"search.extend(ep,c,a,b,{CUTOFF})"),
    ]:
        if src.count(old) != 1:
            raise RuntimeError(old)
        src = src.replace(old, new)
    path = directory / "cover.cpp"
    path.write_text(src)
    flags = subprocess.check_output(
        ["pkg-config", "--cflags", "--libs", "gmpxx"], text=True
    ).split()
    binary = directory / "cover"
    subprocess.run(
        [
            "c++",
            "-O3",
            "-std=c++17",
            "-DFULL_BINARY_FOREST",
            str(path),
            *flags,
            "-o",
            str(binary),
        ],
        check=True,
    )
    return binary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("e", type=int, choices=[11, 13])
    parser.add_argument("--phase", type=int, choices=[1, 3])
    parser.add_argument("--drop", type=int, default=0, choices=[0, 1, 2])
    parser.add_argument("--power", type=int, default=200)
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    fixed, budget, upper = setup(args.e, args.phase)
    cap = budget - args.drop
    lower = upper / (1 + Q(1, 2**257)) / (1 + Q(2, 2**args.power)) ** args.drop
    states = prefixes(fixed, cap, upper)
    print(args, sorted(fixed), budget, upper, len(states), flush=True)
    folder = Path(".cache_hargrave") / f"low-{args.e}-{args.phase}-{cap}-{args.power}"
    folder.mkdir(parents=True, exist_ok=True)
    binary = build(folder, fixed, cap, upper)
    params = (2**72 - 1, 2**170 - 1, lower, 0, True, cap, [], upper)
    counts = run_checkpointed(
        binary, states, 0, len(states), params, folder / "checks", 25, args.jobs
    )
    print("Totals", counts, flush=True)
    if any(counts[1:]):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
