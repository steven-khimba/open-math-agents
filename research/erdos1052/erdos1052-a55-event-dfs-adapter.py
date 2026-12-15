#!/usr/bin/env python3
"""Experimental single-authority event-sourced DFS for the audited cursor.

No production a=55 run is initialised by this module.  The executable surface
contains only bounded self-tests.  Production source loading is read-only and
exists so a later audited release can bind the exact current frontier/cache.
"""

from argparse import ArgumentParser
from contextlib import contextmanager
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, prod
import os
from pathlib import Path
from runpy import run_path
import shutil
import tempfile

from fcntl import LOCK_EX, LOCK_NB, flock


SCHEMA = "erdos1052-event-dfs-manifest-v1"
OP_SCHEMA = "erdos1052-event-dfs-operation-v1"
DIRECTORY = Path(__file__).resolve().parent
ADAPTER_PATH = Path(__file__).resolve()
LEDGER_PATH = DIRECTORY / "erdos1052-a55-cursor-ledger.py"
LEDGER_SHA256 = "33f4deb63a91fde1b8df70196686146361761cdfe31a804fb38fc6c8b46010ea"
CURSOR_SHA256 = "1852c784daf69dccdcc719541cb93334251aa49966253a9f650b2d5b42f00cd1"
GENERIC_SHA256 = "c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3"
MULTI_PATH = DIRECTORY / "erdos1052-a55-cached-multi-prune-driver.py"
MULTI_SHA256 = "de9fe677ac1e51af79d4a3f5acaf50c1b19c6da90faa25968d04a42eaf65b4b4"
PRODUCTION_OUTER = (
    DIRECTORY / "checkpoints" / "a55-simple5-cached-multi-prune-v1-run.json"
).resolve()
PRODUCTION_PINS = {
    "outer": "6dd3a351baea38fd50a99e495353f0e2e46207592a63804b740248490369d9a2",
    "inner": "d7a0dddd721eeeb36672f5a9ea2d7a0ebc55603fe2707d7732848273e942b8ba",
    "frontier": "eaa689bd83e30d32ad2832489428f44bf35c4fcef8a4551f3d1e0d8ad44642f4",
    "cache": "f2c6dd28d447880095a6448cc59623ff905fefce6820ddbb3a83e2088d89517b",
    "registry": "17af4d3821d8671ae815403eeeafa0dd242210689e9146e23220690cc12aaa9e",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load_module(name, path, expected):
    require(file_sha(path) == expected, f"pinned module changed: {Path(path).name}")
    specification = spec_from_file_location(name, path)
    if specification is None or specification.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


ledger = load_module("erdos1052_event_dfs_ledger", LEDGER_PATH, LEDGER_SHA256)
require(ledger.CURSOR_SHA256 == CURSOR_SHA256, "cursor pin mismatch")
require(ledger.GENERIC_SHA256 == GENERIC_SHA256, "generic pin mismatch")
cursor = ledger.cursor_module
GENERIC = cursor.REFERENCE
ADAPTER_SHA256 = file_sha(ADAPTER_PATH)


def digest(value):
    return sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode()).hexdigest()


def exact_keys(value, keys, message):
    require(isinstance(value, dict) and set(value) == set(keys), message)


def encode_fraction(value):
    return [value.numerator, value.denominator]


def decode_fraction(value):
    require(isinstance(value, list) and len(value) == 2
            and all(type(item) is int for item in value) and value[1] > 0,
            "invalid fraction")
    return Fraction(*value)


def encode_state(residual, budget, previous, bases, rows, count_visit=True):
    state = {
        "residual": encode_fraction(residual), "budget": budget,
        "previous": previous, "bases": sorted(bases), "rows": list(rows),
        "count_visit": count_visit,
    }
    state["id"] = state_id(state)
    return state


def state_id(state):
    payload = {key: state[key] for key in (
        "residual", "budget", "previous", "bases", "rows", "count_visit",
    )}
    return digest(payload)


def validate_state(state):
    exact_keys(state, {
        "residual", "budget", "previous", "bases", "rows", "count_visit", "id",
    }, "state keys mismatch")
    residual = decode_fraction(state["residual"])
    require(residual > 0, "state residual must be positive")
    require(type(state["budget"]) is int and state["budget"] >= 0, "bad state budget")
    require(type(state["previous"]) is int and state["previous"] >= 1, "bad previous")
    require(state["bases"] == sorted(set(state["bases"]))
            and all(type(base) is int and base > 1 for base in state["bases"]),
            "bad state bases")
    require(all(type(row) is int and row > 1 and row % 2 for row in state["rows"]),
            "bad state rows")
    require(state["rows"] == sorted(set(state["rows"])), "state rows not ordered")
    require(state["previous"] == (state["rows"][-1] if state["rows"] else 1)
            or not state["rows"], "state previous mismatch")
    require(type(state["count_visit"]) is bool, "count_visit must be boolean")
    require(state["id"] == state_id(state), "state digest mismatch")


def decode_state(state):
    validate_state(state)
    return (
        decode_fraction(state["residual"]), state["budget"], state["previous"],
        set(state["bases"]), tuple(state["rows"]),
    )


def normalise_case(case):
    exact_keys(case, {
        "binary_exponent", "fixed", "absent", "minima", "ordered_fixed",
        "repeated_only",
    }, "case keys mismatch")
    require(type(case["binary_exponent"]) is int and case["binary_exponent"] > 0,
            "bad binary exponent")
    require(isinstance(case["fixed"], list)
            and all(type(row) is int and row > 1 for row in case["fixed"]), "bad fixed")
    require(isinstance(case["absent"], list)
            and case["absent"] == sorted(set(case["absent"])), "bad absent")
    require(isinstance(case["minima"], list), "bad minima")
    minima = {}
    for pair in case["minima"]:
        require(isinstance(pair, list) and len(pair) == 2
                and all(type(item) is int and item > 0 for item in pair), "bad minimum")
        require(pair[0] not in minima, "duplicate minimum base")
        minima[pair[0]] = pair[1]
    require(type(case["ordered_fixed"]) is bool and type(case["repeated_only"]) is bool,
            "bad case flags")
    return {
        "binary_exponent": case["binary_exponent"], "fixed": tuple(case["fixed"]),
        "absent": tuple(case["absent"]), "minima": minima,
        "ordered_fixed": case["ordered_fixed"], "repeated_only": case["repeated_only"],
    }


def bounded_case(exponent, **overrides):
    case = {
        "binary_exponent": exponent, "fixed": [], "absent": [], "minima": [],
        "ordered_fixed": False, "repeated_only": False,
    }
    case.update(overrides)
    normalise_case(case)
    return case


def initial_state(case, functions=GENERIC):
    arguments = normalise_case(case)
    exponent, fixed = arguments["binary_exponent"], arguments["fixed"]
    fixed_factors = [functions["certified_factors"](row) for row in fixed]
    require(all(len(factors) == 1 and factors[0][0] != 2 for factors in fixed_factors),
            "fixed rows must be odd prime powers")
    fixed_bases = {factors[0][0] for factors in fixed_factors}
    require(len(fixed_bases) == len(fixed), "fixed bases must be unique")
    require(not fixed_bases.intersection(arguments["absent"]),
            "fixed base cannot be absent")
    require(not (fixed_bases | set(arguments["absent"])).intersection(
        arguments["minima"],
    ), "fixed/absent and lower-bounded bases must be disjoint")
    residual = Fraction(2 * 2**exponent, 2**exponent + 1) / prod(
        map(functions["abundance"], fixed)
    )
    budget = exponent + 1 - sum(map(functions["dyadic_cost"], fixed))
    previous = max(fixed, default=1) if arguments["ordered_fixed"] else 1
    return encode_state(residual, budget, previous,
                        fixed_bases | set(arguments["absent"]), (), True)


class Runtime:
    def __init__(self, case, functions=GENERIC, cache=None, pruner=None):
        self.case_document = deepcopy(case)
        self.case = normalise_case(case)
        self.functions = functions
        self.cache = cache
        self.pruner = pruner
        self.binary_row = 2**self.case["binary_exponent"]

    def factors(self, value):
        return self.functions["certified_factors"](value)

    def prune(self, denominator, budget, rows):
        if self.pruner is None:
            return False, None
        return self.pruner(denominator, budget, rows)


def state_work(state):
    validate_state(state)
    return {"kind": "state", "state": state}


def continuation_work(kind, state, spec, cursor_value, acceptance):
    require(kind in {"candidate", "tail"}, "bad continuation kind")
    ledger.validate_cursor_shape(cursor_value, "continuation")
    return {
        "kind": f"{kind}_continuation", "state": state,
        "spec": spec, "cursor": cursor_value, "acceptance": acceptance,
    }


def validate_work(item):
    require(isinstance(item, dict), "work item must be an object")
    kind = item.get("kind")
    if kind == "state":
        exact_keys(item, {"kind", "state"}, "state work keys mismatch")
    elif kind in {"candidate_continuation", "tail_continuation"}:
        exact_keys(item, {"kind", "state", "spec", "cursor", "acceptance"},
                   "continuation work keys mismatch")
        ledger.validate_cursor_shape(item["cursor"], "work")
        require(item["cursor"] is not None, "terminal cursor cannot remain work")
    else:
        raise ValueError(f"unknown work kind: {kind!r}")
    validate_state(item["state"])
    require(ledger.canonical_json(item) == item, "work item is not canonical JSON")


def operation_result(replacement, outcome, visit_delta=0, prune_delta=0,
                     solutions=(), exact_events=()):
    for item in replacement:
        validate_work(item)
    return {
        "replacement": replacement, "outcome": ledger.canonical_json(outcome),
        "visit_delta": visit_delta, "prune_delta": prune_delta,
        "solutions": sorted(set(solutions)),
        "exact_events": ledger.canonical_json(exact_events),
    }


def prepare_state(work, runtime):
    state = work["state"]
    residual, budget, previous, bases, rows = decode_state(state)
    visit = int(state["count_visit"])
    fixed = runtime.case["fixed"]
    if residual == 1:
        solutions = ()
        if budget == 0 and runtime.case["minima"].keys() <= bases:
            solutions = (runtime.binary_row * prod(fixed) * prod(rows),)
        return operation_result([], {"kind": "terminal"}, visit_delta=visit,
                                solutions=solutions)
    if budget == 0:
        return operation_result([], {"kind": "closed", "reason": "zero_budget"},
                                visit_delta=visit)
    if any(residual.denominator % base == 0 for base in bases):
        return operation_result([], {"kind": "closed", "reason": "base_overlap"},
                                visit_delta=visit)
    pruned, event = runtime.prune(residual.denominator, budget, (*fixed, *rows))
    if pruned:
        events = () if event is None else (event,)
        return operation_result([], {"kind": "pruned"}, visit_delta=visit,
                                prune_delta=1, exact_events=events)
    denominator_factors = runtime.factors(residual.denominator)
    exponents = dict(denominator_factors)
    for base, minimum_exponent in runtime.case["minima"].items():
        if base not in bases:
            exponents[base] = max(exponents.get(base, 0), minimum_exponent)
    if runtime.case["repeated_only"]:
        exponents = {base: max(2, exponent) for base, exponent in exponents.items()}
    required = tuple(sorted(exponents.items()))
    if len(required) > budget:
        return operation_result([], {"kind": "closed", "reason": "required_budget"},
                                visit_delta=visit)
    minimum = max(previous + 2, (residual.numerator - 1) // (
        residual.numerator - residual.denominator
    )) | 1
    saturated = tuple(sorted(base for base in bases if residual.numerator % base))
    forbidden = prod(saturated)
    unavailable = prod(bases) * prod(exponents)
    small_saturated = tuple(base for base in saturated if base <= 13)
    parity = (int(residual.numerator % 3 != residual.denominator % 3)
              if 3 in saturated else None)
    unpaid = max((base for base in bases if residual.numerator % base == 0), default=0)
    if 2 * unpaid - 1 <= minimum:
        unpaid = 0

    def bound(lower):
        return runtime.functions["upper_bound"](
            required, budget, lower, small_saturated, unavailable, forbidden,
            unpaid, parity, runtime.case["repeated_only"],
        )

    if bound(minimum) < residual:
        return operation_result([], {"kind": "closed", "reason": "upper_bound"},
                                visit_delta=visit)
    minimum_cost = sum(min(runtime.functions["compulsory_options"](
        base, exponent, minimum, small_saturated,
    )) for base, exponent in required)
    row_limit = len(required) + budget - minimum_cost
    if parity is not None and row_limit % 2 != parity:
        row_limit -= 1
    acceptance = {
        "required": [list(pair) for pair in required], "forbidden": forbidden,
        "exponents": [list(pair) for pair in sorted(exponents.items())],
    }
    if row_limit <= 2:
        arguments = {
            "residual": residual, "budget": budget, "minimum": minimum,
            "known_bases": bases, "denominator_factors": denominator_factors,
        }
        spec = ledger.tail_spec(arguments)
        next_value = cursor.initial_tail_cursor(**arguments)
        continuation = continuation_work("tail", state, spec, next_value, acceptance)
        return operation_result([continuation], {"kind": "prepared_tail"},
                                visit_delta=visit)
    maximum = runtime.functions["last_possible_row"](residual, bound, minimum)
    arguments = {
        "required": required, "budget": budget, "minimum": minimum,
        "maximum": maximum, "residual": residual, "bases": bases,
        "saturated": small_saturated, "row_limit": row_limit,
        "repeated_only": runtime.case["repeated_only"],
    }
    spec = ledger.candidate_spec(arguments)
    next_value = cursor.initial_candidate_cursor(**arguments)
    continuation = continuation_work("candidate", state, spec, next_value, acceptance)
    return operation_result([continuation], {"kind": "prepared_candidate"},
                            visit_delta=visit)


def decode_spec(work):
    kind, arguments, _ = ledger.normalise_spec(work["spec"])
    expected = "candidate_rows" if work["kind"] == "candidate_continuation" else "one_or_two_rows"
    require(kind == expected, "continuation spec kind mismatch")
    return arguments


def successor_replacement(work, successor):
    if successor is None:
        return []
    kind = "candidate" if work["kind"] == "candidate_continuation" else "tail"
    return [continuation_work(
        kind, work["state"], work["spec"], successor, work["acceptance"],
    )]


def process_candidate(work, runtime):
    arguments = decode_spec(work)
    item, successor = cursor.next_candidate(work["cursor"], **arguments)
    replacement = successor_replacement(work, successor)
    if item is None:
        return operation_result(replacement, {"kind": "candidate_no_item"})
    row, base = item
    state = work["state"]
    residual, budget, _previous, bases, rows = decode_state(state)
    acceptance = work["acceptance"]
    required = tuple(tuple(pair) for pair in acceptance["required"])
    exponents = dict(acceptance["exponents"])
    if gcd(row + 1, acceptance["forbidden"]) != 1:
        return operation_result(replacement, {"kind": "candidate_closed", "reason": "gcd"})
    cost = runtime.functions["dyadic_cost"](row)
    if cost > budget or (len(required) == budget and cost > 1):
        return operation_result(replacement, {"kind": "candidate_closed", "reason": "cost"})
    if base is None and row >= 2**64 and runtime.cache is not None:
        classification = runtime.cache.classify_prime_power(row)
        if classification is None:
            return operation_result(replacement, {
                "kind": "candidate_closed", "reason": "large_not_prime_power",
            })
        base = classification[0]
    if base is None:
        if not runtime.functions["passes_small_primary_sieve"](row):
            return operation_result(replacement, {"kind": "candidate_closed", "reason": "sieve"})
        factors = runtime.factors(row)
        if len(factors) != 1:
            return operation_result(replacement, {
                "kind": "candidate_closed", "reason": "not_prime_power",
            })
        base = factors[0][0]
    if base in bases:
        return operation_result(replacement, {"kind": "candidate_closed", "reason": "used_base"})
    if base in exponents:
        if row < base**exponents[base]:
            return operation_result(replacement, {
                "kind": "candidate_closed", "reason": "required_exponent",
            })
    elif len(required) > budget - cost:
        return operation_result(replacement, {
            "kind": "candidate_closed", "reason": "required_capacity",
        })
    child = encode_state(
        residual / runtime.functions["abundance"](row), budget - cost, row,
        bases | {base}, (*rows, row), True,
    )
    replacement.insert(0, state_work(child))
    return operation_result(replacement, {
        "kind": "candidate_child", "row": row, "base": base, "child": child["id"],
    })


def process_tail(work, runtime):
    arguments = decode_spec(work)
    item, successor = cursor.next_tail(work["cursor"], **arguments)
    replacement = successor_replacement(work, successor)
    if item is None:
        return operation_result(replacement, {"kind": "tail_no_item"})
    _residual, _budget, _previous, bases, rows = decode_state(work["state"])
    tail_factors = [runtime.factors(row) for row in item]
    if any(len(factors) != 1 for factors in tail_factors):
        return operation_result(replacement, {"kind": "tail_closed", "reason": "not_prime_power"})
    tail_exponents = dict(factors[0] for factors in tail_factors)
    required = dict(work["acceptance"]["required"])
    if len(tail_exponents) != len(item) or bases.intersection(tail_exponents):
        return operation_result(replacement, {"kind": "tail_closed", "reason": "base_reuse"})
    if runtime.case["repeated_only"] and min(tail_exponents.values()) < 2:
        return operation_result(replacement, {"kind": "tail_closed", "reason": "not_repeated"})
    if any(tail_exponents.get(base, 0) < exponent for base, exponent in required.items()):
        return operation_result(replacement, {
            "kind": "tail_closed", "reason": "required_exponent",
        })
    solution = runtime.binary_row * prod(runtime.case["fixed"]) * prod(rows) * prod(item)
    return operation_result(replacement, {"kind": "tail_solution", "value": solution},
                            solutions=(solution,))


def derive(work, runtime):
    validate_work(work)
    if work["kind"] == "state":
        return prepare_state(work, runtime)
    if work["kind"] == "candidate_continuation":
        return process_candidate(work, runtime)
    return process_tail(work, runtime)


def apply_result(work_list, result):
    require(work_list, "cannot apply operation to exhausted work")
    return [*result["replacement"], *work_list[1:]]


def bounded_manifest(case):
    root = initial_state(case)
    document = {
        "schema": SCHEMA, "adapter_sha256": ADAPTER_SHA256,
        "ledger_sha256": LEDGER_SHA256, "cursor_sha256": CURSOR_SHA256,
        "generic_sha256": GENERIC_SHA256, "mode": "bounded",
        "case": deepcopy(case), "roots": [state_work(root)],
        "baseline": {"visits": 0, "prunes": 0, "solutions": []},
        "source": None,
    }
    document["digest"] = digest(document)
    return document


def validate_manifest(document):
    exact_keys(document, {
        "schema", "adapter_sha256", "ledger_sha256", "cursor_sha256",
        "generic_sha256", "mode", "case", "roots", "baseline", "source", "digest",
    }, "manifest keys mismatch")
    require(document["schema"] == SCHEMA, "manifest schema mismatch")
    require(document["adapter_sha256"] == ADAPTER_SHA256, "adapter changed")
    require(document["ledger_sha256"] == LEDGER_SHA256, "ledger changed")
    require(document["cursor_sha256"] == CURSOR_SHA256, "cursor changed")
    require(document["generic_sha256"] == GENERIC_SHA256, "generic changed")
    require(document["mode"] == "bounded", "production manifests are not yet authorised")
    normalise_case(document["case"])
    expected_root = state_work(initial_state(document["case"]))
    require(document["roots"] == [expected_root], "bounded root not derived from case")
    exact_keys(document["baseline"], {"visits", "prunes", "solutions"},
               "baseline keys mismatch")
    require(document["baseline"] == {"visits": 0, "prunes": 0, "solutions": []},
            "bounded baseline mismatch")
    require(document["source"] is None, "bounded manifest has source binding")
    payload = {key: document[key] for key in document if key != "digest"}
    require(document["digest"] == digest(payload), "manifest digest mismatch")


def operation_document(sequence, previous, before, result):
    document = {
        "schema": OP_SCHEMA, "sequence": sequence, "previous_digest": previous,
        "before": before, **result,
    }
    document["digest"] = digest(document)
    return document


def validate_operation(document, sequence, previous, before, runtime):
    exact_keys(document, {
        "schema", "sequence", "previous_digest", "before", "replacement", "outcome",
        "visit_delta", "prune_delta", "solutions", "exact_events", "digest",
    }, "operation keys mismatch")
    require(document["schema"] == OP_SCHEMA and document["sequence"] == sequence,
            "operation sequence/schema mismatch")
    require(document["previous_digest"] == previous, "operation chain mismatch")
    require(document["before"] == before, "operation work head mismatch")
    expected = derive(before, runtime)
    for key, value in expected.items():
        require(document[key] == value, f"operation replay mismatch: {key}")
    payload = {key: document[key] for key in document if key != "digest"}
    require(document["digest"] == digest(payload), "operation digest mismatch")


def fsync_directory(path):
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def write_exclusive(path, document):
    with open(path, "x", encoding="ascii") as stream:
        json.dump(document, stream, sort_keys=True, separators=(",", ":"))
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def initialise(path, manifest):
    validate_manifest(manifest)
    path = Path(path).resolve()
    require(not path.exists(), "event log already exists")
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = Path(tempfile.mkdtemp(prefix=f".{path.name}.init-", dir=path.parent))
    try:
        (temporary / "operations").mkdir()
        write_exclusive(temporary / "manifest.json", manifest)
        fsync_directory(temporary / "operations")
        fsync_directory(temporary)
        os.replace(temporary, path)
        fsync_directory(path.parent)
    finally:
        if temporary.exists():
            shutil.rmtree(temporary)


def operation_paths(path):
    result = []
    for entry in (Path(path) / "operations").iterdir():
        if entry.name.startswith(".pending-"):
            require(not entry.is_symlink() and entry.is_file(), "bad pending artifact")
            continue
        require(not entry.is_symlink() and entry.is_file() and entry.suffix == ".json",
                "bad operation artifact")
        result.append(entry)
    return sorted(result, key=lambda value: value.name)


def op_name(sequence, value):
    return f"{sequence:020d}-{value}.json"


def load(path):
    path = Path(path).resolve()
    with open(path / "manifest.json", encoding="ascii") as stream:
        manifest = json.load(stream)
    validate_manifest(manifest)
    runtime = Runtime(manifest["case"])
    work = deepcopy(manifest["roots"])
    previous = manifest["digest"]
    totals = deepcopy(manifest["baseline"])
    operations = []
    for sequence, operation_path in enumerate(operation_paths(path)):
        with open(operation_path, encoding="ascii") as stream:
            document = json.load(stream)
        require(operation_path.name == op_name(sequence, document.get("digest", "")),
                "operation filename mismatch")
        require(work, "operation follows exhausted search")
        validate_operation(document, sequence, previous, work[0], runtime)
        work = apply_result(work, document)
        totals["visits"] += document["visit_delta"]
        totals["prunes"] += document["prune_delta"]
        totals["solutions"] = sorted(set(totals["solutions"]) | set(document["solutions"]))
        previous = document["digest"]
        operations.append(document)
    return {"path": path, "manifest": manifest, "runtime": runtime, "work": work,
            "totals": totals, "head_digest": previous, "operations": operations}


@contextmanager
def exclusive(path):
    with open(f"{Path(path).resolve()}.lock", "a+") as stream:
        try:
            flock(stream, LOCK_EX | LOCK_NB)
        except BlockingIOError as error:
            raise RuntimeError("event log already in use") from error
        yield


def append_document(state, document, crash_at=None):
    operations = state["path"] / "operations"
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".pending-{document['sequence']:020d}-", dir=operations,
    )
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "w", encoding="ascii") as stream:
            json.dump(document, stream, sort_keys=True, separators=(",", ":"))
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        if crash_at == "before_publish":
            raise RuntimeError("injected pre-publication crash")
        final = operations / op_name(document["sequence"], document["digest"])
        os.link(temporary, final)
        if crash_at == "after_publish":
            raise RuntimeError("injected post-publication crash")
        fsync_directory(operations)
    finally:
        if temporary.exists():
            temporary.unlink()


def commit_many(path, max_operations, crash_at=None):
    require(type(max_operations) is int and max_operations > 0, "bad operation limit")
    require(crash_at in (None, "before_publish", "after_publish"), "bad crash point")
    with exclusive(path):
        state = load(path)
        for index in range(max_operations):
            if not state["work"]:
                break
            result = derive(state["work"][0], state["runtime"])
            sequence = len(state["operations"])
            document = operation_document(
                sequence, state["head_digest"], state["work"][0], result,
            )
            append_document(state, document, crash_at=crash_at if index == 0 else None)
            state["work"] = apply_result(state["work"], result)
            state["head_digest"] = document["digest"]
            state["operations"].append(document)
        recovered = load(path)
        require(recovered["head_digest"] == state["head_digest"], "batch replay mismatch")
        return recovered


def run_in_memory(case, maximum=2_000_000):
    runtime = Runtime(case)
    work = [state_work(initial_state(case))]
    totals = {"visits": 0, "prunes": 0, "solutions": []}
    operations = 0
    phases = set()
    while work:
        require(operations < maximum, "bounded run operation limit exceeded")
        if work[0]["kind"].endswith("_continuation"):
            phases.add(work[0]["cursor"]["position"]["phase"])
        result = derive(work[0], runtime)
        work = apply_result(work, result)
        totals["visits"] += result["visit_delta"]
        totals["prunes"] += result["prune_delta"]
        totals["solutions"] = sorted(set(totals["solutions"]) | set(result["solutions"]))
        operations += 1
    return totals, operations, phases


def validate_production_source_read_only():
    """Validate the pinned source stack without creating an adapter run."""
    require(file_sha(MULTI_PATH) == MULTI_SHA256, "multi-prune driver changed")
    require(file_sha(PRODUCTION_OUTER) == PRODUCTION_PINS["outer"], "outer changed")
    multi = load_module("erdos1052_event_dfs_multi", MULTI_PATH, MULTI_SHA256)
    try:
        outer, inner, checkpoint, cache = multi.load_bound_run(PRODUCTION_OUTER)
        require(multi.REGISTRY_SHA256 == PRODUCTION_PINS["registry"], "registry changed")
        require(file_sha(outer["inner_descriptor_path"]) == PRODUCTION_PINS["inner"],
                "inner descriptor changed")
        require(file_sha(inner["checkpoint_path"]) == PRODUCTION_PINS["frontier"],
                "frontier changed")
        require(file_sha(inner["cache_path"]) == PRODUCTION_PINS["cache"], "cache changed")
        require(len(checkpoint["pending"]) == 186 and checkpoint["completed_tasks"] == 0,
                "production frontier status changed")
        return {
            "pending": len(checkpoint["pending"]), "operations": len(checkpoint["operations"]),
            "cache_id": cache.descriptor["cache_id"],
            "factors": len(cache.document["factors"]),
            "classifications": len(cache.document["classifications"]),
        }
    finally:
        multi.manager.support.PARI.close()


def selftest():
    phases = set()
    for exponent in (*range(1, 16), 17, 19, 21):
        expected_solutions, expected_visits = GENERIC["enumerate_unitary_perfect_numbers"](exponent)
        actual, _operations, seen = run_in_memory(bounded_case(exponent))
        require(tuple(actual["solutions"]) == expected_solutions,
                f"solution mismatch at exponent {exponent}")
        require(actual["visits"] == expected_visits,
                f"visit mismatch at exponent {exponent}")
        phases.update(seen)
    for case in (
        bounded_case(6, absent=[3]),
        bounded_case(10, minima=[[3, 2]]),
        bounded_case(10, fixed=[3]),
        bounded_case(10, fixed=[3], ordered_fixed=True),
    ):
        arguments = normalise_case(case)
        expected_solutions, expected_visits = GENERIC["enumerate_unitary_perfect_numbers"](
            arguments["binary_exponent"], fixed=arguments["fixed"],
            absent=arguments["absent"], minima=arguments["minima"],
            ordered_fixed=arguments["ordered_fixed"],
            repeated_only=arguments["repeated_only"],
        )
        actual, _operations, seen = run_in_memory(case)
        require(tuple(actual["solutions"]) == expected_solutions
                and actual["visits"] == expected_visits,
                f"case-variant equivalence mismatch: {case}")
        phases.update(seen)
    require({"direct", "required", "smooth1", "smooth2", "repeated"} - phases
            <= {"repeated"}, "candidate phase coverage changed")

    # Repeated-only is a distinct case and must exercise that phase explicitly.
    repeated = bounded_case(9, repeated_only=True)
    expected = GENERIC["enumerate_unitary_perfect_numbers"](9, repeated_only=True)
    actual, _count, seen = run_in_memory(repeated)
    require(tuple(actual["solutions"]) == expected[0] and actual["visits"] == expected[1],
            "repeated-only equivalence mismatch")
    phases.update(seen)
    repeated_arguments = {
        "required": (), "budget": 5, "minimum": 3, "maximum": 500,
        "residual": Fraction(17, 13), "bases": {3}, "saturated": (3,),
        "row_limit": 3, "repeated_only": True,
    }
    repeated_state = encode_state(Fraction(17, 13), 5, 1, {3}, (), True)
    repeated_spec = ledger.candidate_spec(repeated_arguments)
    repeated_work = continuation_work(
        "candidate", repeated_state, repeated_spec,
        cursor.initial_candidate_cursor(**repeated_arguments),
        {"required": [], "forbidden": 3, "exponents": []},
    )
    require(derive(repeated_work, Runtime(repeated))["outcome"]["kind"].startswith("candidate_"),
            "repeated candidate adapter did not advance")
    phases.add(repeated_work["cursor"]["position"]["phase"])
    require("repeated" in phases and "single" in phases and "pair" in phases,
            f"cursor phase coverage incomplete: {phases}")

    with tempfile.TemporaryDirectory() as temporary_name:
        root = Path(temporary_name)
        case = bounded_case(6)
        path = root / "events"
        initialise(path, bounded_manifest(case))
        while load(path)["work"]:
            commit_many(path, 64)
        final = load(path)
        expected = GENERIC["enumerate_unitary_perfect_numbers"](6)
        require(tuple(final["totals"]["solutions"]) == expected[0]
                and final["totals"]["visits"] == expected[1],
                "durable exponent-6 equivalence mismatch")

        crash = root / "crash"
        initialise(crash, bounded_manifest(case))
        before = load(crash)
        try:
            commit_many(crash, 1, crash_at="before_publish")
        except RuntimeError as error:
            require("pre-publication" in str(error), "wrong pre-crash failure")
        else:
            raise AssertionError("pre-publication crash did not fire")
        require(load(crash)["head_digest"] == before["head_digest"],
                "pre-publication crash advanced log")
        try:
            commit_many(crash, 1, crash_at="after_publish")
        except RuntimeError as error:
            require("post-publication" in str(error), "wrong post-crash failure")
        else:
            raise AssertionError("post-publication crash did not fire")
        require(len(load(crash)["operations"]) == 1, "published operation not recovered")

        # A middle deletion cannot be interpreted as a valid suffix rollback.
        commit_many(crash, 3)
        paths = operation_paths(crash)
        paths[1].unlink()
        try:
            load(crash)
        except ValueError:
            pass
        else:
            raise AssertionError("middle operation deletion accepted")

    status = validate_production_source_read_only()
    require(status == {
        "pending": 186, "operations": 10,
        "cache_id": "e6932d1c-a302-4670-9e2d-d36bff08096a",
        "factors": 25, "classifications": 1270,
    }, "production read-only status changed")
    print("single-authority event-DFS adapter self-test passed")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest", "verify-production-source"))
    arguments = parser.parse_args()
    if arguments.action == "selftest":
        selftest()
    else:
        print(json.dumps(validate_production_source_read_only(), sort_keys=True))


if __name__ == "__main__":
    main()
