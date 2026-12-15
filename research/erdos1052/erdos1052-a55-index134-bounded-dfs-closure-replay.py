#!/usr/bin/env python3
"""Complete bounded DFS certificate for a55 frontier state 134."""

if not __debug__:
    raise RuntimeError("index134 bounded DFS closure refuses optimised Python")

from hashlib import sha256
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run
import sys


DIRECTORY = Path(__file__).resolve().parent
ENGINE_PATH = DIRECTORY / "erdos1052-a55-next-two-bounded-dfs-closures-replay.py"
ENGINE_SHA256 = "b52b7562a5087835cb27f7fd50c82d48d671251f1cd8bdf000bcbf16cc817d76"
ALL_PREVIOUS_INDICES = {86, 144, 151, 159, 165, 166, 170, 171, 172, 173, 175, 176}
UPPER_RECORDS_SHA256 = "5ea8b5c48f301e2bf13b0b57213635beef0c6ae53f975656f5fdd07c72797c80"

CASES = ({
    "index": 134,
    "state_id": "6ab41b1285351227daea0e8c28e2b4322c41f5c90198c2b2375bb16485ab6d1e",
    "work_sha256": "d5be5031a80c8cb54f0749ce035eaee2439d1f17374fbbed0783bf9bf5aee7d4",
    "operations": 11,
    "factor_inputs": 6,
    "max_factor_bits": 63,
    "upper_closures": 2,
    "trace_sha256": "2362e2cbde879ab7f784f1abd29c640339dd90f681d35cb2b02eb65ded266520",
},)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    optimised = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    assert optimised.returncode != 0
    assert "index134 bounded DFS closure refuses optimised Python" in optimised.stderr
    assert file_sha(ENGINE_PATH) == ENGINE_SHA256
    assert len({134} | ALL_PREVIOUS_INDICES) == 13

    engine = run_path(str(ENGINE_PATH))
    globals_ = engine["main"].__globals__
    globals_["CASES"] = CASES
    globals_["PREVIOUS_CLOSED_INDICES"] = {86, 144, 170, 171, 172, 173, 175}
    globals_["MAX_FACTOR_INPUTS"] = 6
    globals_["MAX_UNCACHED_FACTOR_BITS"] = 63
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
        "a55 index134 bounded DFS closure: PASS "
        "(11 operations; logical remainder 164; max factor input 63 bits)"
    )


if __name__ == "__main__":
    main()
