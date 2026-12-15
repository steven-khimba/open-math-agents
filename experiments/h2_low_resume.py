"""Recover interrupted 25-prefix runs with finer checkpoints, preserving completed chunks."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from h2_low_forest import setup, prefixes, Q
from h2_3e19_charge_replay import native_input, run_checkpointed


def resume(e, jobs):
    fixed, b, u = setup(e, None)
    cap = b - 1
    root = Path(".cache_hargrave") / f"low-{e}-None-{cap}-200"
    binary = root / "cover"
    digest = sha256(binary.read_bytes()).digest()
    states = prefixes(fixed, cap, u)
    params = (
        2**72 - 1,
        2**170 - 1,
        u / (1 + Q(1, 2**257)) / (1 + Q(2, 2**200)),
        0,
        True,
        cap,
        [],
        u,
    )
    for lo in range(0, len(states), 25):
        hi = min(lo + 25, len(states))
        key = sha256(digest + native_input(states[lo:hi], *params).encode()).hexdigest()
        file = root / "checks" / f"{lo}-{hi}-{key}.json"
        if file.exists():
            counts = json.loads(file.read_text())
        else:
            counts = run_checkpointed(
                binary, states, lo, hi, params, root / "individual", 1, jobs
            )
            if sha256(binary.read_bytes()).digest() != digest:
                raise RuntimeError("binary changed")
            with TemporaryDirectory(dir=root) as tmp:
                pending = Path(tmp) / "counts"
                pending.write_text(json.dumps(counts) + "\n")
                pending.replace(file)
        if len(counts) != 3 or counts[0] < hi - lo or any(counts[1:]):
            raise ValueError((lo, hi, counts))
    print(
        run_checkpointed(binary, states, 0, len(states), params, root / "checks", 25, 1)
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("e", type=int, choices=[11, 13])
    p.add_argument("--jobs", type=int, default=1)
    args = p.parse_args()
    resume(args.e, args.jobs)
