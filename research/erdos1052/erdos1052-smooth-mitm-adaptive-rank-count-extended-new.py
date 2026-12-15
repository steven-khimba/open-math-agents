#!/usr/bin/env python3
"""Extended-deadline wrapper over audited adaptive rank counting."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
from time import monotonic

if sys.flags.optimize != 0:
    raise RuntimeError("extended adaptive rank count refuses optimised Python")

DIRECTORY = Path(__file__).resolve().parent
SELF_PATH = Path(__file__).resolve()
ADAPTIVE_PATH = DIRECTORY / "erdos1052-smooth-mitm-adaptive-rank-count-new.py"
ADAPTIVE_SHA256 = "57de133da61aecf0d0bbcda8c38d03147e1f13e9068f05c2dba287180694c798"
SCHEMA = "erdos1052-smooth-mitm-adaptive-rank-count-extended-v1"
ALGORITHM = "audited-tighten-adaptive-colex-rank-count-extended-deadline-v1"
MAX_OPERATION_SECONDS = 50.0


def require(condition, message, error=RuntimeError):
    if not condition:
        raise error(message)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load_adaptive():
    require(file_sha(ADAPTIVE_PATH) == ADAPTIVE_SHA256,
            "pinned adaptive module changed")
    specification = spec_from_file_location("extended_adaptive_base", ADAPTIVE_PATH)
    require(specification is not None and specification.loader is not None,
            "cannot load pinned adaptive module")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


adaptive = load_adaptive()
base = adaptive.base


class ExtendedQuotaExceeded(base.QuotaExceeded):
    def __init__(self, message, progress):
        super().__init__(message)
        self.progress = progress


def _progress(context, current, stack, consumed, interval, event_count,
              split_count, leaf_count, empty_count, tightened_count,
              half_state_max, max_depth, chain, source_pins,
              operation_seconds, began, quota):
    remaining = []
    if current is not None:
        remaining.append([current[0], list(current[1][0]),
                          list(current[1][1]), current[2]])
    # ``stack`` is LIFO: the next processing order is reversed(stack).
    remaining.extend([[path, list(box[0]), list(box[1]), depth]
                      for path, box, depth in reversed(stack)])
    head = remaining[0] if remaining else None
    return {
        "status": "incomplete-quota", "quota": quota,
        "count_complete": False,
        "coverage": "completed-disjoint-leaves-only",
        "counts_are_lower_bounds": True,
        "consumed_count": consumed, "interval_count": interval,
        "partition_event_count": event_count, "split_count": split_count,
        "leaf_count": leaf_count, "empty_count": empty_count,
        "tightened_node_count": tightened_count,
        "half_state_max": half_state_max, "max_depth": max_depth,
        "partition_chain_sha256": chain,
        "next_head": head, "remaining_frontier_count": len(remaining),
        "remaining_frontier_sha256": base.digest(remaining),
        "full_frontier_disclosed": False,
        "frontier_resumable_from_this_record": False,
        "frontier_digest_reason": "full-frontier-used-transiently-only-to-compute-digest",
        "complete": False,
        "specification_sha256": base.digest(context["specification"]),
        "extended_module_sha256": file_sha(SELF_PATH),
        "adaptive_module_sha256": ADAPTIVE_SHA256,
        "base_stream_module_sha256": adaptive.BASE_SHA256,
        "source_pins": source_pins,
        "base_limits": dict(context["limits"]),
        "operation_seconds": operation_seconds,
        "elapsed_seconds": monotonic() - began,
    }


def count_interval_extended(*, factors, smooth_limit, minimum_row, maximum_row,
                            compulsory, forbidden, start_vector, stop_vector,
                            source_pins, limits=None,
                            operation_seconds=MAX_OPERATION_SECONDS):
    require(isinstance(operation_seconds, (int, float))
            and not isinstance(operation_seconds, bool)
            and 0 < operation_seconds <= MAX_OPERATION_SECONDS,
            "bad extended operation deadline")
    context = base._validate_inputs(
        factors=factors, smooth_limit=smooth_limit, minimum_row=minimum_row,
        maximum_row=maximum_row, compulsory=compulsory, forbidden=forbidden,
        start_vector=start_vector, stop_vector=stop_vector, limits=limits)
    source_pins = base._source_pins(source_pins)
    require(source_pins.get("extended_module_sha256") == file_sha(SELF_PATH),
            "source pins omit or misstate the live extended module")
    require(source_pins.get("adaptive_module_sha256") == ADAPTIVE_SHA256,
            "source pins omit the pinned adaptive module")
    require(source_pins.get("base_stream_module_sha256")
            == adaptive.BASE_SHA256, "source pins omit the pinned stream module")
    began = monotonic()
    deadline = began + operation_seconds
    roots = base._colex_boxes(context["start"], context["stop"],
                              context["maxima"],
                              context["limits"]["max_boxes"])
    stack = [(f"r{index:03d}", box, 0)
             for index, box in reversed(tuple(enumerate(roots)))]
    consumed = interval = split_count = leaf_count = empty_count = 0
    tightened_count = event_count = half_state_max = max_depth = 0
    chain, current = "0" * 64, None
    depth_limit = (context["limits"]["max_factors"]
                   * (context["limits"]["max_exponent"].bit_length() + 1))
    try:
        while stack:
            require(monotonic() <= deadline, "extended wall-clock quota crossed",
                    base.QuotaExceeded)
            require(event_count < context["limits"]["max_events"],
                    "adaptive partition event quota crossed", base.QuotaExceeded)
            require(len(stack) <= context["limits"]["max_stack_nodes"],
                    "adaptive stack quota crossed", base.QuotaExceeded)
            current = stack.pop()
            path, original, depth = current
            require(depth <= depth_limit, "adaptive depth quota crossed",
                    base.QuotaExceeded)
            tightened = adaptive.tighten_box(original, context)
            if tightened is None:
                event = {"kind": "empty", "path": path,
                         "low": list(original[0]), "high": list(original[1]),
                         "reason": "coordinatewise-low-product-exceeds-smooth-limit"}
                empty_count += 1
            else:
                try:
                    counts = base._join_box(tightened, context, deadline, False)
                except base.QuotaExceeded as error:
                    if str(error) != "half-state quota crossed":
                        raise
                    lower, upper = adaptive.split_box(tightened)
                    stack.append((path + "/1", upper, depth + 1))
                    stack.append((path + "/0", lower, depth + 1))
                    event = {"kind": "split", "path": path,
                             "original_low": list(original[0]),
                             "original_high": list(original[1]),
                             "tightened_low": list(tightened[0]),
                             "tightened_high": list(tightened[1]),
                             "lower_high": list(lower[1]),
                             "upper_low": list(upper[0])}
                    split_count += 1
                else:
                    box_consumed, box_interval, selected, left_count, right_count = counts
                    require(not selected, "extended count materialised rows",
                            base.IntegrityError)
                    candidate_consumed = consumed + box_consumed
                    candidate_interval = interval + box_interval
                    require(candidate_consumed.bit_length()
                            <= context["limits"]["max_count_bits"]
                            and candidate_interval.bit_length()
                            <= context["limits"]["max_count_bits"],
                            "adaptive count bit quota crossed", base.QuotaExceeded)
                    consumed, interval = candidate_consumed, candidate_interval
                    half_state_max = max(half_state_max, left_count, right_count)
                    max_depth = max(max_depth, depth)
                    leaf_count += 1
                    event = {"kind": "leaf", "path": path,
                             "original_low": list(original[0]),
                             "original_high": list(original[1]),
                             "tightened_low": list(tightened[0]),
                             "tightened_high": list(tightened[1]),
                             "consumed_count": box_consumed,
                             "interval_count": box_interval,
                             "left_half_states": left_count,
                             "right_half_states": right_count}
            if tightened is not None and tightened != original:
                tightened_count += 1
            chain = adaptive._chain(chain, event)
            event_count += 1
            current = None
        document = base._with_digest({
            "schema": SCHEMA, "algorithm": ALGORITHM,
            "extended_module_sha256": file_sha(SELF_PATH),
            "adaptive_module_sha256": ADAPTIVE_SHA256,
            "base_stream_module_sha256": adaptive.BASE_SHA256,
            "coverage": "inclusive-colex-slice-with-proven-invalid-highs-removed",
            "specification_sha256": base.digest(context["specification"]),
            "source_pins": source_pins, "start_vector": list(context["start"]),
            "stop_vector": list(context["stop"]),
            "product_interval": [context["product_lower"], context["product_upper"]],
            "root_box_count": len(roots), "partition_event_count": event_count,
            "partition_chain_sha256": chain, "split_count": split_count,
            "leaf_count": leaf_count, "empty_count": empty_count,
            "tightened_node_count": tightened_count, "max_depth": max_depth,
            "half_state_max": half_state_max,
            "consumed_count": consumed, "interval_count": interval,
            "count_method": "exact-rank-differences-over-adaptive-disjoint-colex-boxes",
            "vectors_materialised": False, "cursor_gcd_count": None,
            "acceptance_gcd_count": None,
            "operation_seconds": operation_seconds,
            "base_limits": dict(context["limits"]), "complete": True,
        })
        require(len(base.canonical_bytes(document))
                <= context["limits"]["max_artifact_bytes"],
                "adaptive artifact byte quota crossed", base.QuotaExceeded)
        require(monotonic() <= deadline, "extended wall-clock quota crossed",
                base.QuotaExceeded)
    except base.QuotaExceeded as error:
        progress = _progress(
            context, current, stack, consumed, interval, event_count,
            split_count, leaf_count, empty_count, tightened_count,
            half_state_max, max_depth, chain, source_pins,
            operation_seconds, began, str(error))
        raise ExtendedQuotaExceeded(str(error), progress) from error
    return document


if __name__ == "__main__":
    print("library module; run the extended adaptive replay")
