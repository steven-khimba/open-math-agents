#!/usr/bin/env python3
"""Complete bounded DFS certificates for a55 frontier states 108, 123, 134."""

if not __debug__:
    raise RuntimeError("three group-end DFS closures refuse optimised Python")

from hashlib import sha256
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run
import sys


DIRECTORY = Path(__file__).resolve().parent
ENGINE_PATH = DIRECTORY / "erdos1052-a55-next-two-bounded-dfs-closures-replay.py"
ENGINE_SHA256 = "b52b7562a5087835cb27f7fd50c82d48d671251f1cd8bdf000bcbf16cc817d76"
ALL_PREVIOUS_INDICES = {86, 144, 151, 159, 165, 166, 170, 171, 172, 173, 175, 176}
UPPER_RECORDS_SHA256 = "cbb25d019a470557866fb5d8138ecfcec81aacdc91b60cc15658050b6818cefd"

CASES = (
    {
        "index": 134,
        "state_id": "6ab41b1285351227daea0e8c28e2b4322c41f5c90198c2b2375bb16485ab6d1e",
        "work_sha256": "d5be5031a80c8cb54f0749ce035eaee2439d1f17374fbbed0783bf9bf5aee7d4",
        "operations": 11, "factor_inputs": 6, "max_factor_bits": 63,
        "upper_closures": 2, "trace_sha256": "2362e2cbde879ab7f784f1abd29c640339dd90f681d35cb2b02eb65ded266520",
    },
    {
        "index": 123,
        "state_id": "0581398996a1d4411cba64f47f1dc46212cad707c5f7bbb307dffac0127d0fb4",
        "work_sha256": "e1167a53571b15ed47ef232eb96cb328b1905ccb709b409f196f3ffea3a3ccc4",
        "operations": 19, "factor_inputs": 8, "max_factor_bits": 75,
        "upper_closures": 1, "trace_sha256": "beacdd5e2001fd302d96853f03dfbbc9d4089a55f6a0d3489563c9190fd9be4f",
    },
    {
        "index": 108,
        "state_id": "0f5d54c1f8a56eeacf6a1c21650a56ce4cfcfaa89710b5d9879ebe4fee0b8c65",
        "work_sha256": "602cf69dabc04b333a3defffc44d0b09320df4646d0bf3b79c93ea81a6c3b64d",
        "operations": 22, "factor_inputs": 12, "max_factor_bits": 79,
        "upper_closures": 3, "trace_sha256": "39a8c107c9326ffd49839f943f8c34a4b1f284639ed282d43e070ba5ea52181e",
    },
)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    optimised = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    assert optimised.returncode != 0
    assert "three group-end DFS closures refuse optimised Python" in optimised.stderr
    assert file_sha(ENGINE_PATH) == ENGINE_SHA256
    assert len({108, 123, 134} | ALL_PREVIOUS_INDICES) == 15
    engine = run_path(str(ENGINE_PATH))
    globals_ = engine["main"].__globals__
    globals_["CASES"] = CASES
    globals_["PREVIOUS_CLOSED_INDICES"] = {86, 144, 170, 171, 172}
    globals_["MAX_FACTOR_INPUTS"] = 12
    globals_["MAX_UNCACHED_FACTOR_BITS"] = 79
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
        "a55 three group-end DFS closures: PASS "
        "(indices 108,123,134; operations 22,19,11; "
        "logical remainder 162; max factor input 79 bits)"
    )


if __name__ == "__main__":
    main()
