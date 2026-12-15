#!/usr/bin/env python3
"""Frozen bounded runner for the disjoint low12 cyclotomic tranche.

This thin wrapper reuses the already-audited tranche12 supervisor implementation
byte-for-byte, but replaces only its pinned plan, output directory and wrapper
identity.  It starts no work without the explicit ``--run`` argument.
"""

if not __debug__:
    raise RuntimeError("low12 runner refuses optimised Python")

from hashlib import sha256
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
SOURCE_PATH = DIRECTORY / "erdos1052-a55-tranche12-runner.py"
SOURCE_SHA256 = "a25f366cd8c2532cbee29c79ebc53326087bb33e1ba2d767f1095a297b1016fa"
PLAN_PATH = DIRECTORY / "erdos1052-a55-low12-plan.json"
PLAN_SHA256 = "f981951b9c0072fcce7217b4cd2fa03bf56c042b507c86a033f0fd349aca71b8"
OUTPUT_PATH = DIRECTORY / "checkpoints" / "a55-cyclotomic-low12-v1"


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


assert file_sha(SOURCE_PATH) == SOURCE_SHA256
implementation = run_path(str(SOURCE_PATH))
implementation["PLAN_PATH"] = PLAN_PATH
implementation["PLAN_SHA256"] = PLAN_SHA256
implementation["OUTPUT_PATH"] = OUTPUT_PATH
implementation["__file__"] = str(Path(__file__).resolve())


if __name__ == "__main__":
    implementation["main"]()
