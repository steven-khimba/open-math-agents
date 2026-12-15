#!/usr/bin/env python3
"""Complete bounded DFS certificate for a55 frontier state 108."""

if not __debug__:
    raise RuntimeError("index108 bounded DFS closure refuses optimised Python")

from hashlib import sha256
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run
import sys


DIRECTORY = Path(__file__).resolve().parent
ENGINE_PATH = DIRECTORY / "erdos1052-a55-next-two-bounded-dfs-closures-replay.py"
ENGINE_SHA256 = "b52b7562a5087835cb27f7fd50c82d48d671251f1cd8bdf000bcbf16cc817d76"
ALL_PREVIOUS_INDICES = {
    86, 123, 134, 144, 151, 159, 165, 166, 170, 171, 172, 173, 175, 176,
}
UPPER_RECORDS_SHA256 = "4021399475dae5b4717383e9dc534caf723c1b4226eaa7c77bb2c3599b9c5dc2"

CASES = ({
    "index": 108,
    "state_id": "0f5d54c1f8a56eeacf6a1c21650a56ce4cfcfaa89710b5d9879ebe4fee0b8c65",
    "work_sha256": "602cf69dabc04b333a3defffc44d0b09320df4646d0bf3b79c93ea81a6c3b64d",
    "operations": 22,
    "factor_inputs": 12,
    "max_factor_bits": 79,
    "upper_closures": 3,
    "trace_sha256": "39a8c107c9326ffd49839f943f8c34a4b1f284639ed282d43e070ba5ea52181e",
},)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    optimised = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    assert optimised.returncode != 0
    assert "index108 bounded DFS closure refuses optimised Python" in optimised.stderr
    assert file_sha(ENGINE_PATH) == ENGINE_SHA256
    assert len({108} | ALL_PREVIOUS_INDICES) == 15

    engine = run_path(str(ENGINE_PATH))
    globals_ = engine["main"].__globals__
    globals_["CASES"] = CASES
    globals_["PREVIOUS_CLOSED_INDICES"] = {86, 144, 170, 171, 172, 173, 175}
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
        "a55 index108 bounded DFS closure: PASS "
        "(22 operations; logical remainder 162; max factor input 79 bits)"
    )


if __name__ == "__main__":
    main()
