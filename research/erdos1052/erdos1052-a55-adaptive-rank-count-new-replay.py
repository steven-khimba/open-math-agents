#!/usr/bin/env python3
"""Exhaustive replay for exact tightening and adaptive colex rank counting."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product as cartesian_product
import json
from math import prod
from pathlib import Path
from random import Random
from subprocess import PIPE, run
import sys
from time import monotonic

if sys.flags.optimize != 0:
    raise RuntimeError("adaptive rank-count replay refuses optimised Python")

DIRECTORY = Path(__file__).resolve().parent
ADAPTIVE_PATH = DIRECTORY / "erdos1052-smooth-mitm-adaptive-rank-count-new.py"
BASE_REPLAY_PATH = DIRECTORY / "erdos1052-a55-saved-head-smooth-mitm-replay.py"
SELECTIVE_ARTIFACT_PATH = (
    DIRECTORY / "erdos1052-a55-saved-head-smooth-mitm-selective-artifact.json"
)
PROBE_PATH = DIRECTORY / "erdos1052-a55-whole-parent-rank-count-feasibility-new-probe.py"
ADAPTIVE_SHA256 = "57de133da61aecf0d0bbcda8c38d03147e1f13e9068f05c2dba287180694c798"
BASE_REPLAY_SHA256 = "c5dd395c43fd6f33d1aa9047446df457d7791a188bdb7830a5738c42f67d26fd"
SELECTIVE_ARTIFACT_SHA256 = (
    "98f95d8b82415d2324f96e59803c22e67babf403b614dd0565d57628b9428542"
)
PROBE_SHA256 = "e5e06feec05c49383cb9e2a9d28a3435ad7840fad880bd7c5936eb0e321a01f3"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load_pinned(name, path, expected):
    require(file_sha(path) == expected, f"pinned input changed: {path.name}")
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path.name}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def brute(factors, cap, minimum, maximum, start, stop):
    consumed = []
    for vector in cartesian_product(*[range(bound + 1) for _, bound in factors]):
        value = prod(base ** exponent
                     for (base, _), exponent in zip(factors, vector))
        if value <= cap and tuple(reversed(start)) <= tuple(reversed(vector)) \
                <= tuple(reversed(stop)):
            consumed.append((tuple(vector), value))
    lower, upper = -(-(minimum + 1) // 2), (maximum + 1) // 2
    return len(consumed), sum(lower <= value <= upper for _, value in consumed)


def exhaustive_tests(adaptive):
    factors, cap = ((3, 4), (5, 3), (7, 2), (11, 1)), 20_000
    valid = [tuple(vector) for vector in cartesian_product(
        *[range(bound + 1) for _, bound in factors])
        if prod(base ** exponent
                for (base, _), exponent in zip(factors, vector)) <= cap]
    valid.sort(key=adaptive.base.colex_key)
    random = Random(1052)
    cases = [(valid[0], valid[-1], 1, 39_999),
             ((2, 1, 0, 0), (3, 1, 1, 1), 29, 19_999),
             ((0, 0, 0, 0), (1, 1, 1, 0), 209, 209)]
    for _ in range(250):
        low = random.randrange(len(valid))
        high = random.randrange(low, len(valid))
        first = random.randrange(1, 39_999)
        cases.append((valid[low], valid[high], first,
                      random.randrange(first, 40_000)))
    pins = {"adaptive_module_sha256": ADAPTIVE_SHA256,
            "base_stream_module_sha256": adaptive.BASE_SHA256}
    forced_splits = 0
    for index, (start, stop, minimum, maximum) in enumerate(cases):
        limits = {"max_half_states": 3} if index < 20 else None
        actual = adaptive.count_interval_adaptive(
            factors=factors, smooth_limit=cap,
            minimum_row=minimum, maximum_row=maximum,
            compulsory=15, forbidden=77, start_vector=start,
            stop_vector=stop, source_pins=pins, limits=limits)
        require((actual["consumed_count"], actual["interval_count"])
                == brute(factors, cap, minimum, maximum, start, stop),
                "adaptive rank count differs from exhaustive enumeration")
        require(not actual["vectors_materialised"]
                and actual["cursor_gcd_count"] is None
                and actual["acceptance_gcd_count"] is None,
                "adaptive count invented rows or gcd counts")
        forced_splits += actual["split_count"]
    require(forced_splits > 0, "tiny half-state quota did not force splitting")
    return len(cases), forced_splits


def tightening_tests(adaptive):
    factors, cap = ((3, 2), (5, 2), (7, 1)), 100
    context = adaptive.base._validate_inputs(
        factors=factors, smooth_limit=cap, minimum_row=1, maximum_row=199,
        compulsory=3, forbidden=5, start_vector=(0, 0, 0),
        stop_vector=(0, 0, 0), limits=None)
    coordinate_intervals = [
        [(low, high) for low in range(bound + 1)
         for high in range(low, bound + 1)] for _, bound in factors]
    checked = 0
    for intervals in cartesian_product(*coordinate_intervals):
        low = tuple(item[0] for item in intervals)
        high = tuple(item[1] for item in intervals)
        tightened = adaptive.tighten_box((low, high), context)
        before = {tuple(vector) for vector in cartesian_product(
            *[range(lower, upper + 1) for lower, upper in intervals])
            if prod(base ** exponent
                    for (base, _), exponent in zip(factors, vector)) <= cap}
        if tightened is None:
            after = set()
        else:
            after = {tuple(vector) for vector in cartesian_product(
                *[range(lower, upper + 1)
                  for lower, upper in zip(*tightened)])
                if prod(base ** exponent
                        for (base, _), exponent in zip(factors, vector)) <= cap}
        require(before == after, "tightening removed or introduced a valid vector")
        checked += 1
    return checked


def saved_and_failure_box_tests(adaptive):
    base_replay = load_pinned(
        "adaptive_saved_base", BASE_REPLAY_PATH, BASE_REPLAY_SHA256)
    require(file_sha(SELECTIVE_ARTIFACT_PATH) == SELECTIVE_ARTIFACT_SHA256,
            "selective artifact pin changed")
    decision = json.loads(SELECTIVE_ARTIFACT_PATH.read_text(
        encoding="ascii"))["decision"]
    required = ((3, 11), (11, 4), (29, 1), (59, 2), (227, 1), (331, 1),
                (683, 1), (2971, 1), (4999, 1), (5393, 1), (25391, 1),
                (49391, 1), (41275621, 1), (48912491, 1), (7241830529, 1),
                (56089752671707511, 1), (43566774524335144948371487, 1),
                (39170694337062518001758950746875173, 1))
    pins = {"adaptive_module_sha256": ADAPTIVE_SHA256,
            "base_stream_module_sha256": adaptive.BASE_SHA256,
            "saved_base_replay_sha256": BASE_REPLAY_SHA256,
            "selective_artifact_sha256": SELECTIVE_ARTIFACT_SHA256}
    common = {
        "factors": base_replay.EXPECTED_FACTORS,
        "smooth_limit": decision["smooth_limit"],
        "minimum_row": decision["row_interval"][0],
        "maximum_row": decision["row_interval"][1],
        "compulsory": prod(base for base, _ in required),
        "forbidden": 4_555_915, "start_vector": base_replay.START_VECTOR,
        "stop_vector": tuple(decision["stop_vector"]), "source_pins": pins,
    }
    saved = adaptive.count_interval_adaptive(**common)
    require((saved["consumed_count"], saved["interval_count"]) == (18_956, 93),
            "adaptive saved-slice totals changed")

    probe = load_pinned("adaptive_probe", PROBE_PATH, PROBE_SHA256)
    _, whole = probe.inputs()
    context = adaptive.base._validate_inputs(
        **{key: value for key, value in whole.items() if key != "source_pins"})
    box = adaptive.base._colex_boxes(
        context["start"], context["stop"], context["maxima"], 256)[11]
    tightened = adaptive.tighten_box(box, context)
    require(tightened is not None and tightened[1][8] == 67,
            "base-59 exponent did not tighten exactly to 67")
    counts = adaptive.base._join_box(
        tightened, context, monotonic() + 10.0, False)
    require(max(counts[3], counts[4]) <= 50_000,
            "tightened failure box still crosses half-state quota")
    return saved, max(counts[3], counts[4])


def main():
    probe = run([sys.executable, "-O", str(Path(__file__).resolve())],
                stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False)
    require(probe.returncode != 0
            and "adaptive rank-count replay refuses optimised Python"
            in probe.stderr and "PASS" not in probe.stdout,
            "optimisation refusal failed")
    adaptive = load_pinned("adaptive_rank_count", ADAPTIVE_PATH, ADAPTIVE_SHA256)
    cases, splits = exhaustive_tests(adaptive)
    boxes = tightening_tests(adaptive)
    _, failure_max = saved_and_failure_box_tests(adaptive)
    print("adaptive rank-count replay: PASS "
          f"({cases} exhaustive counts; {boxes} tightening boxes; "
          f"{splits} forced splits; saved 18956/93; r011 max {failure_max})")


if __name__ == "__main__":
    main()
