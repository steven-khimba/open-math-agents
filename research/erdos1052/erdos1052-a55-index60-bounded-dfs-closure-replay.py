#!/usr/bin/env python3
"""Complete bounded DFS certificate for frozen a55 frontier state 60."""

if not __debug__:
    raise RuntimeError("index60 bounded DFS closure refuses optimised Python")

from hashlib import sha256
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run
import sys


DIRECTORY = Path(__file__).resolve().parent
ENGINE_PATH = DIRECTORY / "erdos1052-a55-next-two-bounded-dfs-closures-replay.py"
ENGINE_SHA256 = "b52b7562a5087835cb27f7fd50c82d48d671251f1cd8bdf000bcbf16cc817d76"
ALL_PREVIOUS_INDICES = {
    86, 88, 108, 123, 134, 144, 151, 159, 165, 166, 170, 171, 172, 173,
    175, 176,
}
UPPER_RECORDS_SHA256 = "e90b925f59e6b108def77ba194e33d7e15de72b2dddfb58924e6174ffb4365b1"

CASES = ({
    "index": 60,
    "state_id": "56180b224659fe6d5a853aabadb2ddcb643b88510787e780e67ffdcf6f0bd585",
    "work_sha256": "065f7d308345175d59dba02860012511d7df5c662e38948a1bd836513baa6957",
    "operations": 10,
    "factor_inputs": 8,
    "max_factor_bits": 88,
    "upper_closures": 2,
    "trace_sha256": "e6b995edbde766c66f3e580cbe692bc49ae4b1685c42c67738f7645397cdb2e4",
},)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    optimised = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    assert optimised.returncode != 0
    assert "index60 bounded DFS closure refuses optimised Python" in optimised.stderr
    assert file_sha(ENGINE_PATH) == ENGINE_SHA256
    assert len({60} | ALL_PREVIOUS_INDICES) == 17

    engine = run_path(str(ENGINE_PATH))
    globals_ = engine["main"].__globals__
    globals_["CASES"] = CASES
    globals_["PREVIOUS_CLOSED_INDICES"] = {86, 88, 108, 123, 134, 144, 151}
    globals_["MAX_FACTOR_INPUTS"] = 8
    globals_["MAX_UNCACHED_FACTOR_BITS"] = 88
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
        "a55 index60 bounded DFS closure: PASS "
        "(10 operations; logical remainder 160; max factor input 88 bits)"
    )


if __name__ == "__main__":
    main()
