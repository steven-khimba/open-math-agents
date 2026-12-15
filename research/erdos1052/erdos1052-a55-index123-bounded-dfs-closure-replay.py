#!/usr/bin/env python3
"""Complete bounded DFS certificate for a55 frontier state 123."""

if not __debug__:
    raise RuntimeError("index123 bounded DFS closure refuses optimised Python")

from hashlib import sha256
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run
import sys


DIRECTORY = Path(__file__).resolve().parent
ENGINE_PATH = DIRECTORY / "erdos1052-a55-next-two-bounded-dfs-closures-replay.py"
ENGINE_SHA256 = "b52b7562a5087835cb27f7fd50c82d48d671251f1cd8bdf000bcbf16cc817d76"
ALL_PREVIOUS_INDICES = {86, 134, 144, 151, 159, 165, 166, 170, 171, 172, 173, 175, 176}
UPPER_RECORDS_SHA256 = "1335c97744671335cbcfda8f4f84e0e6936d38a352e002f9f7670aa049e2fd76"

CASES = ({
    "index": 123,
    "state_id": "0581398996a1d4411cba64f47f1dc46212cad707c5f7bbb307dffac0127d0fb4",
    "work_sha256": "e1167a53571b15ed47ef232eb96cb328b1905ccb709b409f196f3ffea3a3ccc4",
    "operations": 19,
    "factor_inputs": 8,
    "max_factor_bits": 75,
    "upper_closures": 1,
    "trace_sha256": "beacdd5e2001fd302d96853f03dfbbc9d4089a55f6a0d3489563c9190fd9be4f",
},)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    optimised = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    assert optimised.returncode != 0
    assert "index123 bounded DFS closure refuses optimised Python" in optimised.stderr
    assert file_sha(ENGINE_PATH) == ENGINE_SHA256
    assert len({123} | ALL_PREVIOUS_INDICES) == 14

    engine = run_path(str(ENGINE_PATH))
    globals_ = engine["main"].__globals__
    globals_["CASES"] = CASES
    globals_["PREVIOUS_CLOSED_INDICES"] = {86, 144, 170, 171, 172, 173, 175}
    globals_["MAX_FACTOR_INPUTS"] = 8
    globals_["MAX_UNCACHED_FACTOR_BITS"] = 75
    globals_["REQUIRE_UNCACHED_FACTOR_INPUTS"] = False
    globals_["UPPER_RECORDS_SHA256"] = UPPER_RECORDS_SHA256
    output = []
    globals_["print"] = lambda *values, **_kwargs: output.append(
        " ".join(str(value) for value in values))
    engine["main"]()
    assert len(output) == 1
    assert output[0].startswith("a55 next two bounded DFS closures: PASS")
    assert file_sha(ENGINE_PATH) == ENGINE_SHA256
    print(
        "a55 index123 bounded DFS closure: PASS "
        "(19 operations; logical remainder 163; max factor input 75 bits)"
    )


if __name__ == "__main__":
    main()
