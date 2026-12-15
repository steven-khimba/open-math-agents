#!/usr/bin/env python3
"""Memory-bounded adaptive rank counting over pinned colex-streaming v1."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
from time import monotonic


if sys.flags.optimize != 0:
    raise RuntimeError("adaptive smooth rank count refuses optimised Python")

DIRECTORY = Path(__file__).resolve().parent
SELF_PATH = Path(__file__).resolve()
BASE_PATH = DIRECTORY / "erdos1052-smooth-mitm-colex-streaming-new.py"
BASE_SHA256 = "38160ba13749c4808ef11d6ce685d55581483139a7b63774191a97bce35c0e0c"
SCHEMA = "erdos1052-smooth-mitm-adaptive-rank-count-v1"
ALGORITHM = "tighten-lows-adaptive-colex-split-rank-count-v1"


def require(condition, message, error=RuntimeError):
    if not condition:
        raise error(message)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load_base():
    require(file_sha(BASE_PATH) == BASE_SHA256, "pinned base module changed")
    specification = spec_from_file_location("adaptive_rank_count_base", BASE_PATH)
    require(specification is not None and specification.loader is not None,
            "cannot load pinned base module")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


base = load_base()


def tighten_box(box, context):
    """Return a safe coordinatewise tightening, or None for an empty box.

    For coordinate i, all other exponents are at least their box lows.  Thus
    other_low_product * base_i**e > smooth_limit proves that every vector with
    exponent e at i is invalid, independently of the other coordinates.
    """
    low, high = tuple(box[0]), tuple(box[1])
    lower_product = base._bounded_vector_product(
        context["factors"], low, context["smooth_limit"])
    if lower_product is None:
        return None
    tightened = list(high)
    for index, ((coordinate_base, _), exponent) in enumerate(
            zip(context["factors"], low)):
        power = coordinate_base ** exponent
        require(lower_product % power == 0,
                "lower product division failed", base.IntegrityError)
        other_low = lower_product // power
        allowed, full_product = exponent, lower_product
        while allowed < high[index] \
                and full_product <= context["smooth_limit"] // coordinate_base:
            full_product *= coordinate_base
            allowed += 1
        tightened[index] = allowed
    result = (low, tuple(tightened))
    require(all(lower <= upper for lower, upper in zip(*result)),
            "tightening reversed a coordinate", base.IntegrityError)
    return result


def split_box(box):
    low, high = box
    index = next((item for item in reversed(range(len(low)))
                  if low[item] < high[item]), None)
    require(index is not None, "exact-vector box exceeded half-state quota",
            base.IntegrityError)
    middle = (low[index] + high[index]) // 2
    lower_high, upper_low = list(high), list(low)
    lower_high[index], upper_low[index] = middle, middle + 1
    children = ((low, tuple(lower_high)), (tuple(upper_low), high))
    require(base.colex_key(children[0][1]) < base.colex_key(children[1][0]),
            "adaptive children are not colex ordered", base.IntegrityError)
    return children


def _chain(previous, event):
    return sha256(bytes.fromhex(previous) + base.canonical_bytes(event)).hexdigest()


def count_interval_adaptive(*, factors, smooth_limit, minimum_row, maximum_row,
                            compulsory, forbidden, start_vector, stop_vector,
                            source_pins, limits=None):
    """Return exact counts, tightening and splitting boxes before any cap raise."""
    context = base._validate_inputs(
        factors=factors, smooth_limit=smooth_limit, minimum_row=minimum_row,
        maximum_row=maximum_row, compulsory=compulsory, forbidden=forbidden,
        start_vector=start_vector, stop_vector=stop_vector, limits=limits)
    source_pins = base._source_pins(source_pins)
    require(source_pins.get("adaptive_module_sha256") == file_sha(SELF_PATH),
            "source pins omit or misstate the live adaptive module")
    require(source_pins.get("base_stream_module_sha256") == BASE_SHA256,
            "source pins omit the pinned base module")
    deadline = monotonic() + context["limits"]["max_seconds"]
    roots = base._colex_boxes(
        context["start"], context["stop"], context["maxima"],
        context["limits"]["max_boxes"])
    stack = [(f"r{index:03d}", box, 0)
             for index, box in reversed(tuple(enumerate(roots)))]
    consumed = interval = split_count = leaf_count = empty_count = 0
    tightened_count = event_count = half_state_max = max_depth = 0
    chain = "0" * 64
    depth_limit = (context["limits"]["max_factors"]
                   * (context["limits"]["max_exponent"].bit_length() + 1))
    while stack:
        require(monotonic() <= deadline, "wall-clock quota crossed",
                base.QuotaExceeded)
        require(event_count < context["limits"]["max_events"],
                "adaptive partition event quota crossed", base.QuotaExceeded)
        require(len(stack) <= context["limits"]["max_stack_nodes"],
                "adaptive stack quota crossed", base.QuotaExceeded)
        path, original, depth = stack.pop()
        require(depth <= depth_limit, "adaptive depth quota crossed",
                base.QuotaExceeded)
        tightened = tighten_box(original, context)
        if tightened is None:
            event = {"kind": "empty", "path": path,
                     "low": list(original[0]), "high": list(original[1]),
                     "reason": "coordinatewise-low-product-exceeds-smooth-limit"}
            empty_count += 1
        else:
            if tightened != original:
                tightened_count += 1
            try:
                counts = base._join_box(tightened, context, deadline, False)
            except base.QuotaExceeded as error:
                if str(error) != "half-state quota crossed":
                    raise
                lower, upper = split_box(tightened)
                stack.append((path + "/1", upper, depth + 1))
                stack.append((path + "/0", lower, depth + 1))
                event = {
                    "kind": "split", "path": path,
                    "original_low": list(original[0]),
                    "original_high": list(original[1]),
                    "tightened_low": list(tightened[0]),
                    "tightened_high": list(tightened[1]),
                    "lower_high": list(lower[1]),
                    "upper_low": list(upper[0]),
                }
                split_count += 1
            else:
                box_consumed, box_interval, selected, left_count, right_count = counts
                require(not selected, "adaptive count materialised rows",
                        base.IntegrityError)
                consumed += box_consumed
                interval += box_interval
                require(consumed.bit_length() <= context["limits"]["max_count_bits"]
                        and interval.bit_length()
                        <= context["limits"]["max_count_bits"],
                        "adaptive count bit quota crossed", base.QuotaExceeded)
                half_state_max = max(half_state_max, left_count, right_count)
                max_depth = max(max_depth, depth)
                leaf_count += 1
                event = {
                    "kind": "leaf", "path": path,
                    "original_low": list(original[0]),
                    "original_high": list(original[1]),
                    "tightened_low": list(tightened[0]),
                    "tightened_high": list(tightened[1]),
                    "consumed_count": box_consumed,
                    "interval_count": box_interval,
                    "left_half_states": left_count,
                    "right_half_states": right_count,
                }
        chain = _chain(chain, event)
        event_count += 1
    document = base._with_digest({
        "schema": SCHEMA, "algorithm": ALGORITHM,
        "base_stream_module_sha256": BASE_SHA256,
        "coverage": "inclusive-colex-slice-with-proven-invalid-highs-removed",
        "specification_sha256": base.digest(context["specification"]),
        "source_pins": source_pins,
        "start_vector": list(context["start"]),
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
        "gcd_count_reason": "row-dependent-filters-not-applied-in-count-only-mode",
        "limits": dict(context["limits"]), "complete": True,
    })
    require(len(base.canonical_bytes(document))
            <= context["limits"]["max_artifact_bytes"],
            "adaptive artifact byte quota crossed", base.QuotaExceeded)
    require(monotonic() <= deadline, "wall-clock quota crossed",
            base.QuotaExceeded)
    return document


if __name__ == "__main__":
    print("library module; run the adaptive-rank-count replay")
