"""Compile generated Row6 certificate modules sequentially with resource logs."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


def now():
    return datetime.now(timezone.utc).isoformat()


def free_bytes(path: Path) -> int:
    return shutil.disk_usage(path).free


def parse_time(stderr: str):
    wall = re.search(r"^real ([0-9.]+)$", stderr, re.M)
    rss = re.search(r"^\s*([0-9]+)\s+maximum resident set size$", stderr, re.M)
    return (float(wall.group(1)) if wall else None,
            int(rss.group(1)) if rss else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path)
    parser.add_argument("--log", type=Path, required=True)
    parser.add_argument("--min-free-gib", type=float, default=1.0)
    parser.add_argument("--toolchain", default="leanprover/lean4:v4.33.1")
    parser.add_argument("--elan", type=Path, default=Path(
        "/Users/stevenkearney/dev/lefttosolve-work/.elan/bin/elan"))
    parser.add_argument("--checker-olean-dir", type=Path,
                        default=Path("/private/tmp/row6-composition-proto"))
    args = parser.parse_args()

    manifest = json.loads((args.source_dir / "manifest.json").read_text())
    entries = manifest.get("chunks", manifest.get("modules"))
    if entries is None:
        parser.error("manifest contains neither chunks nor compact modules")
    modules = ["Row6GeneratedSupport"] + [entry["module"] for entry in entries]
    threshold = int(args.min_free_gib * 1024**3)
    args.log.parent.mkdir(parents=True, exist_ok=True)
    lean_path = f"{args.source_dir}:{args.checker_olean_dir}"

    for index, module in enumerate(modules):
        source = args.source_dir / f"{module}.lean"
        output = args.source_dir / f"{module}.olean"
        if output.exists() and output.stat().st_mtime >= source.stat().st_mtime:
            print(f"[{index + 1}/{len(modules)}] resume {module}", flush=True)
            continue
        before = free_bytes(args.source_dir)
        if before < threshold:
            print(f"stopping before {module}: free bytes {before:,} below threshold {threshold:,}",
                  file=sys.stderr, flush=True)
            return 2
        command = ["/usr/bin/time", "-lp", str(args.elan), "run", args.toolchain,
                   "lean", f"--root={args.source_dir}", "-o", str(output), str(source)]
        print(f"[{index + 1}/{len(modules)}] build {module}; free {before / 1024**3:.2f} GiB",
              flush=True)
        started = now()
        environment = os.environ.copy()
        environment["LEAN_PATH"] = lean_path
        result = subprocess.run(command, env=environment, text=True,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        after = free_bytes(args.source_dir)
        wall, rss = parse_time(result.stderr)
        record = {
            "module": module,
            "started_utc": started,
            "finished_utc": now(),
            "exit_code": result.returncode,
            "wall_seconds": wall,
            "max_rss_bytes": rss,
            "free_bytes_before": before,
            "free_bytes_after": after,
            "olean_bytes": output.stat().st_size if output.exists() else None,
            "stdout": result.stdout,
            "stderr_without_time": "\n".join(
                line for line in result.stderr.splitlines()
                if not re.match(r"^(real|user|sys) |^\s*[0-9]+\s+.*(size|faults|swaps|operations|messages|signals|switches|retired|elapsed|footprint)$", line)
            ),
        }
        with args.log.open("a") as log:
            log.write(json.dumps(record) + "\n")
        print(f"[{index + 1}/{len(modules)}] exit {result.returncode}; "
              f"wall {wall}s; RSS {(rss or 0) / 1024**2:.1f} MiB; "
              f"free {after / 1024**3:.2f} GiB", flush=True)
        if result.stdout:
            print(result.stdout, end="", flush=True)
        diagnostic = record["stderr_without_time"]
        if diagnostic:
            print(diagnostic, file=sys.stderr, flush=True)
        if result.returncode != 0:
            return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
