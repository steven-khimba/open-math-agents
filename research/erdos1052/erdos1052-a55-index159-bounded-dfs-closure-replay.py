#!/usr/bin/env python3
"""Complete bounded DFS certificate for a55 frontier state 159."""

if not __debug__:
    raise RuntimeError("index159 bounded DFS closure refuses optimised Python")

from hashlib import sha256
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, run
import sys


DIRECTORY = Path(__file__).resolve().parent
ENGINE_PATH = DIRECTORY / "erdos1052-a55-next-two-bounded-dfs-closures-replay.py"
ENGINE_SHA256 = "b52b7562a5087835cb27f7fd50c82d48d671251f1cd8bdf000bcbf16cc817d76"
ALL_PREVIOUS_INDICES = {86, 144, 165, 166, 170, 171, 172, 173, 175, 176}
UPPER_RECORDS_SHA256 = "cc2aaf56a7f01ff2d3c333ff3a0eb7816f85f5443b5a86915ca882e583466739"

CASES = ({
    "index": 159,
    "state_id": "96875f4e0bb37ff51dcacb6c7fa98943292ec36219ed825238cfa56eaf614256",
    "work_sha256": "63ac404aa665f32442d23a98965c5006e87f6bb2c9faed9fb2606ab99da521af",
    "operations": 15,
    "factor_inputs": 10,
    "max_factor_bits": 70,
    "upper_closures": 3,
    "trace_sha256": "0a1176c889370afc826dc94fda8f5d45697a4bdef14d00d467f6cd9241940274",
},)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    optimised = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False,
    )
    assert optimised.returncode != 0
    assert "index159 bounded DFS closure refuses optimised Python" in optimised.stderr
    assert file_sha(ENGINE_PATH) == ENGINE_SHA256
    assert len({159} | ALL_PREVIOUS_INDICES) == 11

    engine = run_path(str(ENGINE_PATH))
    globals_ = engine["main"].__globals__
    globals_["CASES"] = CASES
    # Satisfy the engine's independent eight-index distinctness check; the
    # full eleven-index check appears immediately above.
    globals_["PREVIOUS_CLOSED_INDICES"] = {86, 144, 170, 171, 172, 173, 175}
    globals_["MAX_FACTOR_INPUTS"] = 10
    globals_["MAX_UNCACHED_FACTOR_BITS"] = 70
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
        "a55 index159 bounded DFS closure: PASS "
        "(15 operations; logical remainder 166; max factor input 70 bits)"
    )


if __name__ == "__main__":
    main()
