#!/usr/bin/env python3
"""Complete bounded DFS certificates for a55 frontier states 165 and 166."""

if not __debug__:
    raise RuntimeError("two lower bounded DFS closures refuse optimised Python")

from hashlib import sha256
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run
import sys


DIRECTORY = Path(__file__).resolve().parent
ENGINE_PATH = DIRECTORY / "erdos1052-a55-next-two-bounded-dfs-closures-replay.py"
ENGINE_SHA256 = "b52b7562a5087835cb27f7fd50c82d48d671251f1cd8bdf000bcbf16cc817d76"
ALL_PREVIOUS_INDICES = {86, 144, 170, 171, 172, 173, 175, 176}
UPPER_RECORDS_SHA256 = "c5ca9334300a17129668cec2c8af914600fb752408477a8425cefdd311f925a5"

CASES = (
    {
        "index": 165,
        "state_id": "3eb3a16f19f0398ebea5faf7adc275df15284ab48318f26e104f7e790399ae5a",
        "work_sha256": "a1b85160e7794467afb4b372f156c26984e3301c5300dd25219ce6385aaecbc1",
        "operations": 14,
        "factor_inputs": 10,
        "max_factor_bits": 67,
        "upper_closures": 2,
        "trace_sha256": "9e1c534c98131482c7833f1389066f75a4ffc2a1b464e0b07664bf785bfb6e1b",
    },
    {
        "index": 166,
        "state_id": "c2e60856ed19a2d51e9ee13d5c1b45d119932b4d88d0e1f4092598e96526778e",
        "work_sha256": "bfbb4f0edbfe28918933626d11d5904ccb13401271e3707bbcb3d5a47750a8f2",
        "operations": 6,
        "factor_inputs": 4,
        "max_factor_bits": 63,
        "upper_closures": 1,
        "trace_sha256": "fc22e35f5dbbb0549d1983d7c86689b370c7a990596e6ad0269745f1fe63ee46",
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
    assert "two lower bounded DFS closures refuse optimised Python" in optimised.stderr
    assert file_sha(ENGINE_PATH) == ENGINE_SHA256
    new_indices = {case["index"] for case in CASES}
    assert len(new_indices | ALL_PREVIOUS_INDICES) == 10

    engine = run_path(str(ENGINE_PATH))
    globals_ = engine["main"].__globals__
    globals_["CASES"] = CASES
    # The engine separately proves distinction from this six-item base. The
    # stronger ten-item distinction is established immediately above.
    globals_["PREVIOUS_CLOSED_INDICES"] = {86, 144, 170, 173, 175, 176}
    globals_["MAX_FACTOR_INPUTS"] = 10
    globals_["MAX_UNCACHED_FACTOR_BITS"] = 67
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
        "a55 two lower bounded DFS closures: PASS "
        "(frontier indices 165,166; operations 14,6; "
        "logical remainder 167; max factor input 67 bits)"
    )


if __name__ == "__main__":
    main()
