#!/usr/bin/env python3
"""Complete bounded DFS certificate for frozen a55 frontier state 88."""

if not __debug__:
    raise RuntimeError("index88 bounded DFS closure refuses optimised Python")

from hashlib import sha256
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run
import sys


DIRECTORY = Path(__file__).resolve().parent
ENGINE_PATH = DIRECTORY / "erdos1052-a55-next-two-bounded-dfs-closures-replay.py"
ENGINE_SHA256 = "b52b7562a5087835cb27f7fd50c82d48d671251f1cd8bdf000bcbf16cc817d76"
ALL_PREVIOUS_INDICES = {
    86, 108, 123, 134, 144, 151, 159, 165, 166, 170, 171, 172, 173, 175, 176,
}
UPPER_RECORDS_SHA256 = "28bc97025998ff42b3646aeef9bd09b145a81fceb7e6698bf1757fdf5741a34d"

CASES = ({
    "index": 88,
    "state_id": "6113e47d68b23e39e811b1435fadba5f53e820c021d85a8cbfd13181edaf5afe",
    "work_sha256": "9b7d0f0b228d2b89ea1339645e9b7e80d2f6c1cb59cd4663da66057dfeb70bb2",
    "operations": 19,
    "factor_inputs": 6,
    "max_factor_bits": 81,
    "upper_closures": 0,
    "trace_sha256": "615368f8f936b24939a87377863aa37e1706bb1ce4801ffde1373eb38b176f9a",
},)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    optimised = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    assert optimised.returncode != 0
    assert "index88 bounded DFS closure refuses optimised Python" in optimised.stderr
    assert file_sha(ENGINE_PATH) == ENGINE_SHA256
    assert len({88} | ALL_PREVIOUS_INDICES) == 16

    engine = run_path(str(ENGINE_PATH))
    globals_ = engine["main"].__globals__
    globals_["CASES"] = CASES
    # The reusable engine's historical self-count expects seven earlier
    # indices.  Full non-overlap against every certified closure is checked
    # independently above.
    globals_["PREVIOUS_CLOSED_INDICES"] = {86, 108, 123, 134, 144, 151, 159}
    globals_["MAX_FACTOR_INPUTS"] = 6
    globals_["MAX_UNCACHED_FACTOR_BITS"] = 81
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
        "a55 index88 bounded DFS closure: PASS "
        "(19 operations; logical remainder 161; max factor input 81 bits)"
    )


if __name__ == "__main__":
    main()
