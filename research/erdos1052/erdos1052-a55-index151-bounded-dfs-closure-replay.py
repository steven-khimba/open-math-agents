#!/usr/bin/env python3
"""Complete bounded DFS certificate for a55 frontier state 151."""

if not __debug__:
    raise RuntimeError("index151 bounded DFS closure refuses optimised Python")

from hashlib import sha256
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run
import sys


DIRECTORY = Path(__file__).resolve().parent
ENGINE_PATH = DIRECTORY / "erdos1052-a55-next-two-bounded-dfs-closures-replay.py"
ENGINE_SHA256 = "b52b7562a5087835cb27f7fd50c82d48d671251f1cd8bdf000bcbf16cc817d76"
ALL_PREVIOUS_INDICES = {86, 144, 159, 165, 166, 170, 171, 172, 173, 175, 176}
UPPER_RECORDS_SHA256 = "9a18bb26922a2fb4596fccc54cdd22ab048b9cdf60cae51bd298395c1e0d8ea7"

CASES = ({
    "index": 151,
    "state_id": "4e3c381c7740cf6731d6a34631ec623203e6e8c0e9eaf59f20e28c8020aae549",
    "work_sha256": "1cf018c867b151ded8784f28a9847ae9c703d357026187eea1e017322c986d53",
    "operations": 7,
    "factor_inputs": 8,
    "max_factor_bits": 65,
    "upper_closures": 2,
    "trace_sha256": "c8e67e69f8153ab5de09aa8090b06c4a06d6e69250be6c213fabc1580fd021d9",
},)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    optimised = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    assert optimised.returncode != 0
    assert "index151 bounded DFS closure refuses optimised Python" in optimised.stderr
    assert file_sha(ENGINE_PATH) == ENGINE_SHA256
    assert len({151} | ALL_PREVIOUS_INDICES) == 12

    engine = run_path(str(ENGINE_PATH))
    globals_ = engine["main"].__globals__
    globals_["CASES"] = CASES
    globals_["PREVIOUS_CLOSED_INDICES"] = {86, 144, 170, 171, 172, 173, 175}
    globals_["MAX_FACTOR_INPUTS"] = 8
    globals_["MAX_UNCACHED_FACTOR_BITS"] = 65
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
        "a55 index151 bounded DFS closure: PASS "
        "(7 operations; logical remainder 165; max factor input 65 bits)"
    )


if __name__ == "__main__":
    main()
