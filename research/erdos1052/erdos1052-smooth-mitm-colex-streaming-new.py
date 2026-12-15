#!/usr/bin/env python3
"""Exact count-only and bounded resumable colex streaming for smooth MITM.

This is deliberately separate from the audited selective-v2 implementation.
It never materialises vectors outside the requested product interval.  A
stream store is a local crash-recovery mechanism, not a defence against a
hostile process able to rewrite the store and all of its hashes.
"""

from bisect import bisect_left, bisect_right
from contextlib import contextmanager
from fcntl import LOCK_EX, LOCK_NB, flock
from hashlib import sha256
import json
from math import gcd, prod
import os
from pathlib import Path
import re
import sys
from tempfile import mkstemp
from time import monotonic


if sys.flags.optimize != 0:
    raise RuntimeError("colex streaming smooth MITM refuses optimised Python")


SCHEMA = "erdos1052-smooth-mitm-colex-streaming-v1"
COUNT_SCHEMA = "erdos1052-smooth-mitm-rank-count-v1"
STORE_SCHEMA = "erdos1052-smooth-mitm-colex-stream-store-v1"
EVENT_SCHEMA = "erdos1052-smooth-mitm-colex-stream-event-v1"
ALGORITHM = "ordered-colex-box-rank-count-split-stream-v1"
HARD_LIMITS = {
    "max_factors": 64,
    "max_exponent": 512,
    "max_integer_bits": 8192,
    "max_count_bits": 8192,
    "max_boxes": 256,
    "max_half_states": 50_000,
    "max_chunk_rows": 25_000,
    "max_chunk_bytes": 8 * 1024 * 1024,
    "max_total_rows": 10_000_000,
    "max_total_output_bytes": 1024 * 1024 * 1024,
    "max_events": 200_000,
    "max_stack_nodes": 200_000,
    "max_partition_nodes_per_step": 1024,
    "max_seconds": 10.0,
    "max_artifact_bytes": 64 * 1024,
    "max_checkpoint_bytes": 1024 * 1024,
}


class InputError(ValueError):
    pass


class QuotaExceeded(RuntimeError):
    pass


class IntegrityError(RuntimeError):
    pass


def require(condition, message, error=InputError):
    if not condition:
        raise error(message)


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def digest(value):
    return sha256(canonical_bytes(value)).hexdigest()


def _with_digest(value):
    result = dict(value)
    result["digest"] = digest(result)
    return result


def _check_digest(value, name):
    require(isinstance(value, dict) and isinstance(value.get("digest"), str),
            f"{name} has no digest", IntegrityError)
    payload = {key: item for key, item in value.items() if key != "digest"}
    require(value["digest"] == digest(payload), f"{name} digest mismatch",
            IntegrityError)


def ceil_div(numerator, denominator):
    return -(-numerator // denominator)


def colex_key(vector):
    return tuple(reversed(vector))


def _limits(overrides):
    result = dict(HARD_LIMITS)
    if overrides is not None:
        require(isinstance(overrides, dict)
                and set(overrides) <= set(result), "unknown limit")
        result.update(overrides)
    integer_keys = set(result) - {"max_seconds"}
    require(all(type(result[key]) is int and result[key] > 0
                for key in integer_keys), "integer limit is not positive")
    require(isinstance(result["max_seconds"], (int, float))
            and not isinstance(result["max_seconds"], bool)
            and result["max_seconds"] > 0, "bad max_seconds")
    for key, hard in HARD_LIMITS.items():
        require(result[key] <= hard, f"{key} exceeds hard ceiling")
    return result


def _bounded_vector_product(factors, vector, cap):
    value = 1
    for (base, _), exponent in zip(factors, vector):
        for _ in range(exponent):
            if value > cap // base:
                return None
            value *= base
    return value


def _validate_inputs(*, factors, smooth_limit, minimum_row, maximum_row,
                     compulsory, forbidden, start_vector, stop_vector, limits):
    limits = _limits(limits)
    require(isinstance(factors, (tuple, list))
            and 0 < len(factors) <= limits["max_factors"], "bad factors")
    factors = tuple(tuple(item) for item in factors)
    require(all(len(item) == 2 and type(item[0]) is int and item[0] > 1
                and type(item[1]) is int
                and 0 <= item[1] <= limits["max_exponent"]
                for item in factors), "bad factor entry")
    require(tuple(sorted(factors)) == factors
            and len({base for base, _ in factors}) == len(factors),
            "factors must have distinct sorted bases")
    require(all(base.bit_length() <= limits["max_integer_bits"]
                for base, _ in factors), "factor exceeds integer bound")
    require(type(smooth_limit) is int and smooth_limit > 0
            and smooth_limit.bit_length() <= limits["max_integer_bits"],
            "bad smooth limit")
    require(type(minimum_row) is int and type(maximum_row) is int
            and 1 <= minimum_row <= maximum_row <= 2 * smooth_limit - 1,
            "bad row interval")
    require(type(compulsory) is int and compulsory > 0
            and compulsory.bit_length() <= limits["max_integer_bits"],
            "bad compulsory product")
    require(type(forbidden) is int and forbidden > 0
            and forbidden.bit_length() <= limits["max_integer_bits"],
            "bad forbidden product")
    maxima = tuple(maximum for _, maximum in factors)

    def vector(value, name):
        require(isinstance(value, (tuple, list)) and len(value) == len(maxima),
                f"{name} length mismatch")
        result = tuple(value)
        require(all(type(item) is int and 0 <= item <= maximum
                    for item, maximum in zip(result, maxima)),
                f"{name} exponent out of range")
        return result

    start, stop = vector(start_vector, "start vector"), vector(
        stop_vector, "stop vector")
    require(colex_key(start) <= colex_key(stop), "cursor interval is reversed")
    require(_bounded_vector_product(factors, start, smooth_limit) is not None,
            "start product exceeds smooth limit")
    require(_bounded_vector_product(factors, stop, smooth_limit) is not None,
            "stop product exceeds smooth limit")
    specification = {
        "factors": [list(item) for item in factors],
        "smooth_limit": smooth_limit,
        "minimum_row": minimum_row,
        "maximum_row": maximum_row,
        "compulsory": compulsory,
        "forbidden": forbidden,
        "start_vector": list(start),
        "stop_vector": list(stop),
    }
    return {
        "factors": factors, "maxima": maxima, "smooth_limit": smooth_limit,
        "product_lower": ceil_div(minimum_row + 1, 2),
        "product_upper": (maximum_row + 1) // 2,
        "compulsory": compulsory, "forbidden": forbidden,
        "start": start, "stop": stop, "limits": limits,
        "specification": specification,
    }


def _lex_boxes(low, high, maxima):
    """Disjoint ordered boxes for one inclusive ordinary lex interval."""
    low, high, maxima = tuple(low), tuple(high), tuple(maxima)
    require(low <= high, "reversed colex bounds are empty")

    def recurse(lower, upper, caps):
        if not caps:
            return [((), ())]
        if lower == tuple(0 for _ in caps) and upper == caps:
            return [(lower, upper)]
        if lower[0] == upper[0]:
            return [((lower[0], *lo), (upper[0], *hi))
                    for lo, hi in recurse(lower[1:], upper[1:], caps[1:])]
        boxes = []
        for lo, hi in recurse(lower[1:], caps[1:], caps[1:]):
            boxes.append(((lower[0], *lo), (lower[0], *hi)))
        if lower[0] + 1 <= upper[0] - 1:
            boxes.append(((lower[0] + 1, *(0 for _ in caps[1:])),
                          (upper[0] - 1, *caps[1:])))
        for lo, hi in recurse(tuple(0 for _ in caps[1:]),
                              upper[1:], caps[1:]):
            boxes.append(((upper[0], *lo), (upper[0], *hi)))
        return boxes

    return recurse(low, high, maxima)


def _colex_boxes(start, stop, maxima, max_boxes):
    reversed_boxes = _lex_boxes(tuple(reversed(start)), tuple(reversed(stop)),
                                tuple(reversed(maxima)))
    require(len(reversed_boxes) <= max_boxes, "box quota crossed", QuotaExceeded)
    boxes = tuple((tuple(reversed(low)), tuple(reversed(high)))
                  for low, high in reversed_boxes)
    require(all(colex_key(low) <= colex_key(high) for low, high in boxes),
            "malformed colex box", IntegrityError)
    require(all(colex_key(boxes[index][1]) < colex_key(boxes[index + 1][0])
                for index in range(len(boxes) - 1)),
            "colex boxes overlap or are unordered", IntegrityError)
    return boxes


def _split_indices(lows, highs):
    left, right, left_weight, right_weight = [], [], 0, 0
    weighted = sorted(range(len(lows)),
                      key=lambda index: highs[index] - lows[index], reverse=True)
    for index in weighted:
        weight = (highs[index] - lows[index] + 1).bit_length()
        if left_weight <= right_weight:
            left.append(index)
            left_weight += weight
        else:
            right.append(index)
            right_weight += weight
    return tuple(sorted(left)), tuple(sorted(right))


def _half_states(indices, context, lows, highs, deadline):
    factors, cap, limits = (context["factors"], context["smooth_limit"],
                            context["limits"])
    states = []

    def recurse(offset, value, exponents):
        if monotonic() > deadline:
            raise QuotaExceeded("wall-clock quota crossed")
        if offset == len(indices):
            require(len(states) < limits["max_half_states"],
                    "half-state quota crossed", QuotaExceeded)
            states.append((value, tuple(exponents)))
            return
        index = indices[offset]
        base = factors[index][0]
        require(lows[index] * base.bit_length() <= limits["max_integer_bits"],
                "prime-power construction bound crossed", QuotaExceeded)
        power = base ** lows[index]
        for exponent in range(lows[index], highs[index] + 1):
            if power > cap // value:
                break
            recurse(offset + 1, value * power, (*exponents, exponent))
            if exponent == highs[index] or power > cap // base:
                break
            power *= base

    recurse(0, 1, ())
    return states


def _join_box(box, context, deadline, materialise):
    lows, highs = box
    left_indices, right_indices = _split_indices(lows, highs)
    require(set(left_indices).isdisjoint(right_indices)
            and set(left_indices) | set(right_indices)
            == set(range(len(context["factors"]))),
            "MITM split lost or duplicated a coordinate", IntegrityError)
    left = _half_states(left_indices, context, lows, highs, deadline)
    right = _half_states(right_indices, context, lows, highs, deadline)
    right.sort(key=lambda item: item[0])
    products = [item[0] for item in right]
    consumed_count, interval_count, selected = 0, 0, []
    for left_product, left_exponents in left:
        if monotonic() > deadline:
            raise QuotaExceeded("wall-clock quota crossed")
        consumed_count += bisect_right(products,
                                       context["smooth_limit"] // left_product)
        begin = bisect_left(products,
                            ceil_div(context["product_lower"], left_product))
        end = bisect_right(products,
                           context["product_upper"] // left_product)
        interval_count += end - begin
        require(consumed_count.bit_length() <= context["limits"]["max_count_bits"]
                and interval_count.bit_length()
                <= context["limits"]["max_count_bits"],
                "count bit quota crossed", QuotaExceeded)
        if materialise:
            require(interval_count <= context["limits"]["max_chunk_rows"],
                    "chunk row quota crossed", QuotaExceeded)
            for offset in range(begin, end):
                right_product, right_exponents = right[offset]
                vector = [0] * len(context["factors"])
                for index, exponent in zip(left_indices, left_exponents):
                    vector[index] = exponent
                for index, exponent in zip(right_indices, right_exponents):
                    vector[index] = exponent
                selected.append((tuple(vector), left_product * right_product))
    if materialise:
        selected.sort(key=lambda item: colex_key(item[0]))
        require(len(selected) == interval_count
                and len({vector for vector, _ in selected}) == interval_count,
                "materialised join lost or duplicated a vector", IntegrityError)
    return consumed_count, interval_count, selected, len(left), len(right)


def _node(path, box, counts):
    consumed, interval, _, left_count, right_count = counts
    return {
        "path": path, "low": list(box[0]), "high": list(box[1]),
        "consumed_count": consumed, "interval_count": interval,
        "half_state_max": max(left_count, right_count),
    }


def _count_roots(context, deadline):
    boxes = _colex_boxes(context["start"], context["stop"],
                         context["maxima"], context["limits"]["max_boxes"])
    roots, consumed, interval, half_state_max = [], 0, 0, 0
    for index, box in enumerate(boxes):
        counts = _join_box(box, context, deadline, False)
        node = _node(f"r{index:03d}", box, counts)
        roots.append(node)
        consumed += node["consumed_count"]
        interval += node["interval_count"]
        half_state_max = max(half_state_max, node["half_state_max"])
        require(consumed.bit_length() <= context["limits"]["max_count_bits"]
                and interval.bit_length() <= context["limits"]["max_count_bits"],
                "root count bit quota crossed", QuotaExceeded)
    return roots, consumed, interval, half_state_max


def count_interval(*, factors, smooth_limit, minimum_row, maximum_row,
                   compulsory, forbidden, start_vector, stop_vector,
                   source_pins, limits=None):
    """Return exact smooth and product-interval counts; apply no gcd filter."""
    context = _validate_inputs(
        factors=factors, smooth_limit=smooth_limit, minimum_row=minimum_row,
        maximum_row=maximum_row, compulsory=compulsory, forbidden=forbidden,
        start_vector=start_vector, stop_vector=stop_vector, limits=limits)
    source_pins = _source_pins(source_pins)
    deadline = monotonic() + context["limits"]["max_seconds"]
    roots, consumed, interval, half_state_max = _count_roots(context, deadline)
    document = _with_digest({
        "schema": COUNT_SCHEMA, "algorithm": ALGORITHM,
        "coverage": "inclusive-colex-slice",
        "specification_sha256": digest(context["specification"]),
        "source_pins": source_pins,
        "factors_sha256": digest(context["specification"]["factors"]),
        "start_vector": list(context["start"]),
        "stop_vector": list(context["stop"]),
        "product_interval": [context["product_lower"],
                             context["product_upper"]],
        "box_count": len(roots), "half_state_max": half_state_max,
        "consumed_count": consumed,
        "interval_count": interval,
        "count_method": "sum-of-bisect-rank-differences-over-disjoint-boxes",
        "vectors_materialised": False,
        "cursor_gcd_count": None, "acceptance_gcd_count": None,
        "gcd_count_reason": "row-dependent-filters-not-applied-in-count-only-mode",
        "limits": dict(context["limits"]), "complete": True,
    })
    require(len(canonical_bytes(document)) <= context["limits"]["max_artifact_bytes"],
            "count artifact byte quota crossed", QuotaExceeded)
    require(monotonic() <= deadline, "wall-clock quota crossed", QuotaExceeded)
    return document, roots


def _split_node(parent, context, deadline):
    low, high = tuple(parent["low"]), tuple(parent["high"])
    index = next((item for item in reversed(range(len(low)))
                  if low[item] < high[item]), None)
    require(index is not None, "oversized exact-vector node", IntegrityError)
    middle = (low[index] + high[index]) // 2
    lower_high, upper_low = list(high), list(low)
    lower_high[index], upper_low[index] = middle, middle + 1
    lower_box = (low, tuple(lower_high))
    upper_box = (tuple(upper_low), high)
    require(colex_key(lower_box[1]) < colex_key(upper_box[0]),
            "split children are not strictly colex ordered", IntegrityError)
    lower = _node(parent["path"] + "/0", lower_box,
                  _join_box(lower_box, context, deadline, False))
    upper = _node(parent["path"] + "/1", upper_box,
                  _join_box(upper_box, context, deadline, False))
    require(lower["consumed_count"] + upper["consumed_count"]
            == parent["consumed_count"], "split changed consumed count",
            IntegrityError)
    require(lower["interval_count"] + upper["interval_count"]
            == parent["interval_count"], "split changed interval count",
            IntegrityError)
    return lower, upper


def _split_byte_oversized_leaf(parent, context, deadline):
    if not any(low < high for low, high in zip(parent["low"], parent["high"])):
        raise QuotaExceeded("irreducible leaf exceeds chunk byte quota")
    return _split_node(parent, context, deadline)


def _last_smooth_vector(node, context):
    if node["consumed_count"] == 0:
        return None
    vector = list(node["low"])
    value = _bounded_vector_product(context["factors"], vector,
                                    context["smooth_limit"])
    require(value is not None, "nonempty node has invalid low cursor",
            IntegrityError)
    for index in reversed(range(len(vector))):
        base = context["factors"][index][0]
        while vector[index] < node["high"][index] \
                and value <= context["smooth_limit"] // base:
            vector[index] += 1
            value *= base
    return vector


def _leaf_event(parent, context, deadline):
    counts = _join_box((tuple(parent["low"]), tuple(parent["high"])),
                       context, deadline, True)
    consumed, interval_count, selected, left_count, right_count = counts
    require(consumed == parent["consumed_count"]
            and interval_count == parent["interval_count"],
            "materialised leaf count differs from rank count", IntegrityError)
    interval_rows = [[list(vector), value, 2 * value - 1]
                     for vector, value in selected]
    cursor_rows = [item for item in interval_rows
                   if gcd(item[2], context["compulsory"]) == 1]
    acceptance_rows = [item for item in cursor_rows
                       if gcd(item[2] + 1, context["forbidden"]) == 1]
    payload = {
        "kind": "leaf", "node": parent,
        "interval_count": interval_count,
        "cursor_candidate_count": len(cursor_rows),
        "acceptance_gcd_count": len(acceptance_rows),
        "interval_rows": interval_rows,
        "interval_sha256": digest(interval_rows),
        "cursor_candidates_sha256": digest(cursor_rows),
        "acceptance_gcd_sha256": digest(acceptance_rows),
        "first_interval_vector": interval_rows[0][0] if interval_rows else None,
        "last_interval_vector": interval_rows[-1][0] if interval_rows else None,
        "first_cursor_vector": parent["low"] if consumed else None,
        "last_cursor_vector": _last_smooth_vector(parent, context),
        "half_state_max": max(left_count, right_count),
    }
    require(len(canonical_bytes(payload)) <= context["limits"]["max_chunk_bytes"],
            "chunk byte quota crossed", QuotaExceeded)
    return payload


def _binding(context, source_pins):
    source_pins = _source_pins(source_pins)
    return digest({
        "schema": SCHEMA, "algorithm": ALGORITHM,
        "specification": context["specification"],
        "limits": context["limits"], "source_pins": source_pins,
    })


def _source_pins(source_pins):
    require(isinstance(source_pins, dict) and source_pins,
            "source_pins must be nonempty")
    require(all(isinstance(name, str) and name
                and isinstance(value, str) and len(value) == 64
                and all(character in "0123456789abcdef" for character in value)
                for name, value in source_pins.items()), "bad source pin")
    return dict(source_pins)


def _manifest_payload(binding, count_document, roots, source_pins, limits):
    return {
        "schema": STORE_SCHEMA, "algorithm": ALGORITHM, "binding": binding,
        "source_pins": dict(source_pins), "limits": dict(limits),
        "count_document": count_document, "roots": roots,
        "stack": list(roots), "events": [], "next_sequence": 0,
        "head_digest": None,
        "cumulative": {
            "leaf_consumed_count": 0, "interval_count": 0,
            "cursor_candidate_count": 0, "acceptance_gcd_count": 0,
            "event_bytes": 0,
        },
        "last_cursor_vector": None, "last_interval_vector": None,
        "complete": False,
        "durability": "event-fsync-before-atomic-manifest-replace-and-directory-fsync",
        "threat_scope": "crash-recovery-not-hostile-same-filesystem-rewrite",
    }


def _fsync_directory(path):
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def _atomic_replace(path, value, maximum_bytes):
    data = canonical_bytes(value) + b"\n"
    require(len(data) <= maximum_bytes, "checkpoint byte quota crossed",
            QuotaExceeded)
    descriptor, temporary = mkstemp(prefix=".tmp-", dir=path.parent)
    try:
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
        _fsync_directory(path.parent)
    finally:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass


def _write_immutable(path, value, maximum_bytes):
    data = canonical_bytes(value) + b"\n"
    require(len(data) <= maximum_bytes, "chunk byte quota crossed", QuotaExceeded)
    if path.exists():
        require(path.stat().st_size <= maximum_bytes,
                "immutable event collision exceeds byte quota", QuotaExceeded)
        require(path.read_bytes() == data, "immutable event collision",
                IntegrityError)
        return len(data)
    descriptor, temporary = mkstemp(prefix=".tmp-event-", dir=path.parent)
    try:
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.link(temporary, path)
        except FileExistsError:
            require(path.stat().st_size <= maximum_bytes,
                    "immutable event collision exceeds byte quota", QuotaExceeded)
            require(path.read_bytes() == data, "immutable event collision",
                    IntegrityError)
        _fsync_directory(path.parent)
    finally:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
    return len(data)


def _sweep_temporary_files(directory):
    if not directory.exists():
        return
    changed = False
    for path in directory.iterdir():
        if path.name.startswith((".tmp-", ".tmp-event-")):
            path.unlink()
            changed = True
    if changed:
        _fsync_directory(directory)


@contextmanager
def _locked(store):
    store.mkdir(parents=True, exist_ok=True)
    lock_path = store / ".lock"
    with lock_path.open("a+b") as lock:
        try:
            flock(lock, LOCK_EX | LOCK_NB)
        except BlockingIOError as error:
            raise IntegrityError("stream store is already in use") from error
        _sweep_temporary_files(store)
        _sweep_temporary_files(store / "events")
        yield


def _load_json(path, name, maximum_bytes):
    try:
        require(path.stat().st_size <= maximum_bytes,
                f"{name} byte quota crossed", QuotaExceeded)
        raw = path.read_bytes()
        require(raw.endswith(b"\n") and raw == canonical_bytes(
            json.loads(raw.decode("ascii"))) + b"\n",
                f"{name} is not canonical", IntegrityError)
        return json.loads(raw.decode("ascii"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise IntegrityError(f"cannot load {name}") from error


def _event_name(sequence, event_digest):
    return f"{sequence:08d}-{event_digest}.json"


def _apply_event(state, event, context, validate_rows=True):
    require(event.get("schema") == EVENT_SCHEMA
            and event.get("algorithm") == ALGORITHM,
            "event version mismatch", IntegrityError)
    require(event["sequence"] == state["next_sequence"],
            "event sequence gap", IntegrityError)
    require(event["previous_digest"] == state["head_digest"],
            "event hash-chain gap", IntegrityError)
    require(event["binding"] == state["binding"],
            "event belongs to another input", IntegrityError)
    require(state["stack"] and event["node"] == state["stack"][0],
            "event does not consume frontier head", IntegrityError)
    node = state["stack"][0]
    if event["kind"] == "split":
        children = event.get("children")
        require(isinstance(children, list) and len(children) == 2,
                "bad split event", IntegrityError)
        require(children[0]["path"] == node["path"] + "/0"
                and children[1]["path"] == node["path"] + "/1",
                "split path mismatch", IntegrityError)
        low, high = node["low"], node["high"]
        index = next((item for item in reversed(range(len(low)))
                      if low[item] < high[item]), None)
        require(index is not None, "split exact-vector node", IntegrityError)
        middle = (low[index] + high[index]) // 2
        expected_lower_high, expected_upper_low = list(high), list(low)
        expected_lower_high[index], expected_upper_low[index] = middle, middle + 1
        require(children[0]["low"] == low
                and children[0]["high"] == expected_lower_high
                and children[1]["low"] == expected_upper_low
                and children[1]["high"] == high,
                "split bounds mismatch", IntegrityError)
        require(children[0]["consumed_count"] + children[1]["consumed_count"]
                == node["consumed_count"]
                and children[0]["interval_count"] + children[1]["interval_count"]
                == node["interval_count"], "split count mismatch",
                IntegrityError)
        state["stack"] = children + state["stack"][1:]
    elif event["kind"] == "leaf":
        rows = event.get("interval_rows")
        require(isinstance(rows, list) and len(rows) == node["interval_count"],
                "leaf row count mismatch", IntegrityError)
        if validate_rows:
            require(all(isinstance(item, list) and len(item) == 3
                        and isinstance(item[0], list)
                        and len(item[0]) == len(context["factors"])
                        and all(type(exponent) is int
                                and node["low"][index] <= exponent
                                <= node["high"][index]
                                for index, exponent in enumerate(item[0]))
                        and type(item[1]) is int
                        and item[1] == prod(base ** exponent for (base, _), exponent
                                           in zip(context["factors"], item[0]))
                        and context["product_lower"] <= item[1]
                        <= context["product_upper"]
                        and item[2] == 2 * item[1] - 1 for item in rows),
                    "malformed interval row", IntegrityError)
            require(rows == sorted(rows, key=lambda item: colex_key(item[0])),
                    "leaf rows are not in colex order", IntegrityError)
            require(len({tuple(item[0]) for item in rows}) == len(rows),
                    "leaf rows duplicate a vector", IntegrityError)
            cursor = [item for item in rows
                      if gcd(item[2], context["compulsory"]) == 1]
            acceptance = [item for item in cursor
                          if gcd(item[2] + 1, context["forbidden"]) == 1]
            require(event["interval_sha256"] == digest(rows)
                    and event["cursor_candidates_sha256"] == digest(cursor)
                    and event["acceptance_gcd_sha256"] == digest(acceptance),
                    "leaf subset digest mismatch", IntegrityError)
            require(event["cursor_candidate_count"] == len(cursor)
                    and event["acceptance_gcd_count"] == len(acceptance),
                    "leaf subset count mismatch", IntegrityError)
            require(event["first_interval_vector"]
                    == (rows[0][0] if rows else None)
                    and event["last_interval_vector"]
                    == (rows[-1][0] if rows else None),
                    "leaf interval endpoints mismatch", IntegrityError)
            require(event["first_cursor_vector"]
                    == (node["low"] if node["consumed_count"] else None)
                    and event["last_cursor_vector"]
                    == _last_smooth_vector(node, context),
                    "leaf cursor endpoints mismatch", IntegrityError)
        cumulative = state["cumulative"]
        cumulative["leaf_consumed_count"] += node["consumed_count"]
        cumulative["interval_count"] += node["interval_count"]
        cumulative["cursor_candidate_count"] += event["cursor_candidate_count"]
        cumulative["acceptance_gcd_count"] += event["acceptance_gcd_count"]
        state["last_cursor_vector"] = event["last_cursor_vector"] \
            if event["last_cursor_vector"] is not None \
            else state["last_cursor_vector"]
        state["last_interval_vector"] = event["last_interval_vector"] \
            if event["last_interval_vector"] is not None \
            else state["last_interval_vector"]
        state["stack"] = state["stack"][1:]
    else:
        raise IntegrityError("unknown event kind")
    state["events"].append(_event_name(event["sequence"], event["digest"]))
    state["next_sequence"] += 1
    state["head_digest"] = event["digest"]
    state["complete"] = not state["stack"]


def _replay_manifest(store, manifest, context, binding, source_pins,
                     recompute_last, deadline=None):
    _check_digest(manifest, "manifest")
    require(manifest.get("schema") == STORE_SCHEMA
            and manifest.get("algorithm") == ALGORITHM,
            "stream store version mismatch", IntegrityError)
    require(manifest.get("binding") == binding, "stream input binding mismatch",
            IntegrityError)
    require(manifest.get("source_pins") == source_pins,
            "manifest source pins mismatch", IntegrityError)
    require(manifest.get("limits") == context["limits"],
            "manifest limits mismatch", IntegrityError)
    _check_digest(manifest["count_document"], "count document")
    require(manifest["count_document"].get("source_pins") == source_pins
            and manifest["count_document"].get("specification_sha256")
            == digest(context["specification"]),
            "count provenance mismatch", IntegrityError)
    initial = _manifest_payload(
        binding, manifest["count_document"], manifest["roots"],
        manifest["source_pins"], manifest["limits"])
    events_directory = store / "events"
    if deadline is None:
        deadline = monotonic() + context["limits"]["max_seconds"]
    last = None
    observed_bytes = 0
    require(len(manifest["events"]) <= context["limits"]["max_events"],
            "event quota crossed", QuotaExceeded)
    for expected_name in manifest["events"]:
        require(monotonic() <= deadline, "replay wall-clock quota crossed",
                QuotaExceeded)
        require(isinstance(expected_name, str) and re.fullmatch(
            r"[0-9]{8}-[0-9a-f]{64}\.json", expected_name) is not None,
                "invalid event filename", IntegrityError)
        event = _load_json(events_directory / expected_name, "event",
                           context["limits"]["max_chunk_bytes"])
        _check_digest(event, "event")
        require(expected_name == _event_name(event["sequence"], event["digest"]),
                "event filename mismatch", IntegrityError)
        _apply_event(initial, event, context)
        observed_bytes += len(canonical_bytes(event)) + 1
        require(observed_bytes <= context["limits"]["max_total_output_bytes"],
                "replay output byte quota crossed", QuotaExceeded)
        initial["cumulative"]["event_bytes"] = observed_bytes
        last = event
    for key in ("stack", "events", "next_sequence", "head_digest",
                "cumulative", "last_cursor_vector", "last_interval_vector",
                "complete"):
        require(initial[key] == manifest[key], f"manifest {key} mismatch",
                IntegrityError)
    require(len(manifest["stack"]) <= context["limits"]["max_stack_nodes"],
            "checkpoint stack quota crossed", QuotaExceeded)
    if manifest["complete"]:
        require(manifest["cumulative"]["leaf_consumed_count"]
                == manifest["count_document"]["consumed_count"]
                and manifest["cumulative"]["interval_count"]
                == manifest["count_document"]["interval_count"],
                "complete store does not equal root count", IntegrityError)
    if recompute_last and last is not None:
        if last["kind"] == "split":
            expected = _split_node(last["node"], context, deadline)
            require(last["children"] == list(expected),
                    "last split does not recompute", IntegrityError)
        else:
            expected = _leaf_event(last["node"], context, deadline)
            for key, value in expected.items():
                require(last[key] == value, f"last leaf {key} does not recompute",
                        IntegrityError)
    return manifest


def initialise_store(store_path, *, source_pins, factors, smooth_limit,
                     minimum_row, maximum_row, compulsory, forbidden,
                     start_vector, stop_vector, limits=None):
    """Count the full root interval, then durably create a fresh stream store."""
    store = Path(store_path).resolve()
    context = _validate_inputs(
        factors=factors, smooth_limit=smooth_limit, minimum_row=minimum_row,
        maximum_row=maximum_row, compulsory=compulsory, forbidden=forbidden,
        start_vector=start_vector, stop_vector=stop_vector, limits=limits)
    binding = _binding(context, source_pins)
    with _locked(store):
        require(not (store / "manifest.json").exists(),
                "stream store already initialised", IntegrityError)
        (store / "events").mkdir(exist_ok=True)
        count_document, roots = count_interval(
            **context["specification"], source_pins=source_pins,
            limits=context["limits"])
        manifest = _with_digest(_manifest_payload(
            binding, count_document, roots, source_pins, context["limits"]))
        _atomic_replace(store / "manifest.json", manifest,
                        context["limits"]["max_checkpoint_bytes"])
    return manifest


def load_store(store_path, *, source_pins, factors, smooth_limit, minimum_row,
               maximum_row, compulsory, forbidden, start_vector, stop_vector,
               limits=None, recompute_last=True):
    store = Path(store_path).resolve()
    context = _validate_inputs(
        factors=factors, smooth_limit=smooth_limit, minimum_row=minimum_row,
        maximum_row=maximum_row, compulsory=compulsory, forbidden=forbidden,
        start_vector=start_vector, stop_vector=stop_vector, limits=limits)
    binding = _binding(context, source_pins)
    with _locked(store):
        manifest = _load_json(store / "manifest.json", "manifest",
                              context["limits"]["max_checkpoint_bytes"])
        return _replay_manifest(store, manifest, context, binding, source_pins,
                                recompute_last)


def stream_step(store_path, *, source_pins, factors, smooth_limit, minimum_row,
                maximum_row, compulsory, forbidden, start_vector, stop_vector,
                limits=None, max_leaf_chunks=1):
    """Commit at most max_leaf_chunks, with bounded ordered split work."""
    require(type(max_leaf_chunks) is int and max_leaf_chunks > 0,
            "bad max_leaf_chunks")
    store = Path(store_path).resolve()
    context = _validate_inputs(
        factors=factors, smooth_limit=smooth_limit, minimum_row=minimum_row,
        maximum_row=maximum_row, compulsory=compulsory, forbidden=forbidden,
        start_vector=start_vector, stop_vector=stop_vector, limits=limits)
    binding = _binding(context, source_pins)
    with _locked(store):
        manifest = _load_json(store / "manifest.json", "manifest",
                              context["limits"]["max_checkpoint_bytes"])
        deadline = monotonic() + context["limits"]["max_seconds"]
        _replay_manifest(store, manifest, context, binding, source_pins, True,
                         deadline)
        leaves, nodes = 0, 0
        while manifest["stack"] and leaves < max_leaf_chunks:
            require(nodes < context["limits"]["max_partition_nodes_per_step"],
                    "partition-node step quota crossed", QuotaExceeded)
            require(manifest["next_sequence"] < context["limits"]["max_events"],
                    "event quota crossed", QuotaExceeded)
            require(monotonic() <= deadline, "wall-clock quota crossed",
                    QuotaExceeded)
            parent = manifest["stack"][0]
            leaf = False
            if parent["interval_count"] <= context["limits"]["max_chunk_rows"]:
                try:
                    payload = _leaf_event(parent, context, deadline)
                    leaf = True
                except QuotaExceeded as error:
                    if str(error) != "chunk byte quota crossed":
                        raise
            if not leaf:
                children = _split_byte_oversized_leaf(parent, context, deadline) \
                    if parent["interval_count"] \
                    <= context["limits"]["max_chunk_rows"] \
                    else _split_node(parent, context, deadline)
                payload = {"kind": "split", "node": parent,
                           "children": list(children)}

            def make_event(event_payload):
                return _with_digest({
                "schema": EVENT_SCHEMA, "algorithm": ALGORITHM,
                "binding": binding, "sequence": manifest["next_sequence"],
                "previous_digest": manifest["head_digest"], **event_payload,
                })

            event = make_event(payload)
            event_bytes = len(canonical_bytes(event)) + 1
            if leaf and event_bytes > context["limits"]["max_chunk_bytes"]:
                children = _split_byte_oversized_leaf(parent, context, deadline)
                payload = {"kind": "split", "node": parent,
                           "children": list(children)}
                event = make_event(payload)
                event_bytes = len(canonical_bytes(event)) + 1
                leaf = False
            require(event_bytes <= context["limits"]["max_chunk_bytes"],
                    "event byte quota crossed", QuotaExceeded)
            require(manifest["cumulative"]["event_bytes"] + event_bytes
                    <= context["limits"]["max_total_output_bytes"],
                    "total output byte quota crossed", QuotaExceeded)
            if event["kind"] == "leaf":
                require(manifest["cumulative"]["interval_count"]
                        + event["interval_count"]
                        <= context["limits"]["max_total_rows"],
                        "total row quota crossed", QuotaExceeded)
            name = _event_name(event["sequence"], event["digest"])
            written = _write_immutable(store / "events" / name, event,
                                       context["limits"]["max_chunk_bytes"])
            require(written == event_bytes, "event byte accounting mismatch",
                    IntegrityError)
            payload_manifest = {key: value for key, value in manifest.items()
                                if key != "digest"}
            _apply_event(payload_manifest, event, context)
            payload_manifest["cumulative"]["event_bytes"] += event_bytes
            require(len(payload_manifest["stack"])
                    <= context["limits"]["max_stack_nodes"],
                    "checkpoint stack quota crossed", QuotaExceeded)
            if payload_manifest["complete"]:
                require(payload_manifest["cumulative"]["leaf_consumed_count"]
                        == payload_manifest["count_document"]["consumed_count"]
                        and payload_manifest["cumulative"]["interval_count"]
                        == payload_manifest["count_document"]["interval_count"],
                        "final stream totals differ from root count", IntegrityError)
            manifest = _with_digest(payload_manifest)
            _atomic_replace(store / "manifest.json", manifest,
                            context["limits"]["max_checkpoint_bytes"])
            nodes += 1
            if leaf:
                leaves += 1
        return manifest


if __name__ == "__main__":
    print("library module; run the colex-streaming replay")
