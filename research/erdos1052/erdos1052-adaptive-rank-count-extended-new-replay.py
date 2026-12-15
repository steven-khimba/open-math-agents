#!/usr/bin/env python3
"""Differential and quota replay for extended adaptive rank counting."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product as cartesian_product
from math import prod
from pathlib import Path
from random import Random
from subprocess import PIPE, run
import sys

if sys.flags.optimize != 0:
    raise RuntimeError("extended adaptive replay refuses optimised Python")

DIRECTORY = Path(__file__).resolve().parent
EXTENDED_PATH = DIRECTORY / "erdos1052-smooth-mitm-adaptive-rank-count-extended-new.py"
EXTENDED_SHA256 = "ca23de8e364c815ab5e1cb3d871411cbbf66312ff4844c7b2eb2e96c90414cb2"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def load_pinned():
    require(sha256(EXTENDED_PATH.read_bytes()).hexdigest() == EXTENDED_SHA256,
            "extended module pin changed")
    specification = spec_from_file_location("extended_replay_module", EXTENDED_PATH)
    require(specification is not None and specification.loader is not None,
            "cannot load extended module")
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
            consumed.append(value)
    lower, upper = -(-(minimum + 1) // 2), (maximum + 1) // 2
    return len(consumed), sum(lower <= value <= upper for value in consumed)


def inputs(module, start, stop, minimum=1, maximum=39_999, limits=None):
    return {
        "factors": ((3, 4), (5, 3), (7, 2), (11, 1)),
        "smooth_limit": 20_000, "minimum_row": minimum,
        "maximum_row": maximum, "compulsory": 15, "forbidden": 77,
        "start_vector": start, "stop_vector": stop, "limits": limits,
        "source_pins": {
            "extended_module_sha256": EXTENDED_SHA256,
            "adaptive_module_sha256": module.ADAPTIVE_SHA256,
            "base_stream_module_sha256": module.adaptive.BASE_SHA256,
        },
    }


def same_partition(first, second):
    keys = ("partition_event_count", "partition_chain_sha256", "split_count",
            "leaf_count", "empty_count", "tightened_node_count", "max_depth",
            "half_state_max", "consumed_count", "interval_count")
    return all(first[key] == second[key] for key in keys)


def main():
    probe = run([sys.executable, "-O", str(Path(__file__).resolve())],
                stdout=PIPE, stderr=PIPE, text=True, timeout=5, check=False)
    require(probe.returncode != 0
            and "extended adaptive replay refuses optimised Python" in probe.stderr
            and "PASS" not in probe.stdout, "optimisation refusal failed")
    module = load_pinned()
    factors = ((3, 4), (5, 3), (7, 2), (11, 1))
    valid = [tuple(vector) for vector in cartesian_product(
        *[range(bound + 1) for _, bound in factors])
        if prod(base ** exponent
                for (base, _), exponent in zip(factors, vector)) <= 20_000]
    valid.sort(key=module.base.colex_key)
    random = Random(1052)
    cases = [(valid[0], valid[-1], 1, 39_999)]
    for _ in range(99):
        low = random.randrange(len(valid))
        high = random.randrange(low, len(valid))
        first = random.randrange(1, 39_999)
        cases.append((valid[low], valid[high], first,
                      random.randrange(first, 40_000)))
    for start, stop, minimum, maximum in cases:
        keywords = inputs(module, start, stop, minimum, maximum)
        result = module.count_interval_extended(**keywords)
        audited = module.adaptive.count_interval_adaptive(**keywords)
        require((result["consumed_count"], result["interval_count"])
                == brute(factors, 20_000, minimum, maximum, start, stop),
                "extended count differs from exhaustive enumeration")
        require(same_partition(result, audited),
                "extended loop differs from audited loop")

    forced_inputs = inputs(module, valid[0], valid[-1], limits={
        "max_half_states": 3})
    forced = module.count_interval_extended(**forced_inputs)
    forced_audited = module.adaptive.count_interval_adaptive(**forced_inputs)
    require(forced["split_count"] > 0
            and same_partition(forced, forced_audited),
            "forced-split differential replay changed")

    # Top-of-loop event quota: next head must use LIFO processing order.
    quota_inputs = inputs(module, valid[0], valid[-1], limits={"max_events": 1})
    progresses = []
    for _ in range(2):
        try:
            module.count_interval_extended(**quota_inputs)
        except module.ExtendedQuotaExceeded as error:
            require(str(error) == "adaptive partition event quota crossed",
                    "wrong event quota outcome")
            progresses.append(error.progress)
        else:
            raise RuntimeError("event quota did not fail closed")
    progress = progresses[0]
    deterministic_first = {key: value for key, value in progresses[0].items()
                           if key != "elapsed_seconds"}
    deterministic_second = {key: value for key, value in progresses[1].items()
                            if key != "elapsed_seconds"}
    require(deterministic_first == deterministic_second
            and progress["partition_event_count"] == 1
            and progress["next_head"][0] == "r001"
            and progress["status"] == "incomplete-quota"
            and not progress["count_complete"]
            and progress["counts_are_lower_bounds"]
            and not progress["frontier_resumable_from_this_record"],
            "partial progress order or semantics are wrong")

    # A count-bit failure after tightening must not count its remaining head.
    bit_inputs = {
        "factors": ((2, 3), (3, 3), (5, 2)), "smooth_limit": 1000,
        "minimum_row": 1, "maximum_row": 1999,
        "compulsory": 3, "forbidden": 5,
        "start_vector": (0, 0, 0), "stop_vector": (1, 0, 0),
        "limits": {"max_count_bits": 1},
        "source_pins": quota_inputs["source_pins"],
    }
    try:
        module.count_interval_extended(**bit_inputs)
    except module.ExtendedQuotaExceeded as error:
        require(error.progress["consumed_count"] == 1
                and error.progress["partition_event_count"] == 1
                and error.progress["next_head"][0] == "r001"
                and error.progress["tightened_node_count"] == 0,
                "count-bit failure double-counted its remaining head")
    else:
        raise RuntimeError("count-bit quota did not fail closed")

    tightened_quota_inputs = {
        "factors": ((2, 3), (3, 3), (5, 2)), "smooth_limit": 100,
        "minimum_row": 1, "maximum_row": 199,
        "compulsory": 3, "forbidden": 5,
        "start_vector": (0, 0, 0), "stop_vector": (0, 2, 1),
        "limits": {"max_count_bits": 1},
        "source_pins": quota_inputs["source_pins"],
    }
    try:
        module.count_interval_extended(**tightened_quota_inputs)
    except module.ExtendedQuotaExceeded as error:
        require(error.progress["consumed_count"] == 0
                and error.progress["partition_event_count"] == 0
                and error.progress["next_head"][0] == "r000"
                and error.progress["tightened_node_count"] == 0,
                "join quota committed metrics for its tightened remaining head")
    else:
        raise RuntimeError("tightened join quota did not fail closed")

    try:
        module.count_interval_extended(
            **inputs(module, valid[0], valid[-1]),
            operation_seconds=1e-12)
    except module.ExtendedQuotaExceeded as error:
        require(str(error) == "extended wall-clock quota crossed"
                and error.progress["partition_event_count"] == 0
                and error.progress["remaining_frontier_count"] > 1
                and error.progress["next_head"][0] == "r000",
                "top-of-loop deadline quota recorded the wrong head")
    else:
        raise RuntimeError("tiny extended deadline did not fail closed")

    artifact_inputs = inputs(module, valid[0], valid[0], limits={
        "max_artifact_bytes": 1})
    try:
        module.count_interval_extended(**artifact_inputs)
    except module.ExtendedQuotaExceeded as error:
        require(str(error) == "adaptive artifact byte quota crossed"
                and not error.progress["count_complete"],
                "artifact quota lacks structured progress")
    else:
        raise RuntimeError("artifact quota did not fail closed")

    bad = inputs(module, valid[0], valid[-1])
    bad["source_pins"]["extended_module_sha256"] = "0" * 64
    try:
        module.count_interval_extended(**bad)
    except RuntimeError as error:
        require("live extended module" in str(error), "bad self pin misfired")
    else:
        raise RuntimeError("bad extended self pin was accepted")
    print("extended adaptive replay: PASS "
          "(100 exhaustive differentials; forced split; truthful quota heads)")


if __name__ == "__main__":
    main()
