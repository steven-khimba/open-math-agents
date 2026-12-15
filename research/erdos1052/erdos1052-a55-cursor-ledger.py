#!/usr/bin/env python3
"""Rooted, append-only transactions for the audited row cursor.

This module is deliberately separate from every existing a=55 checkpoint.
It derives the initial cursor from a canonical job specification and obtains
the current cursor only by replaying every immutable transition from that
root.  A transition publishes the outcome of processing the yielded item and
the exact successor cursor in one atomic file.

The outcome callback must be deterministic and free of non-idempotent external
side effects: a crash before the transaction rename deliberately repeats the
same item.  A crash after the rename has committed both outcome and successor.
"""

from argparse import ArgumentParser
from contextlib import contextmanager
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import shutil
import tempfile

from fcntl import LOCK_EX, LOCK_NB, flock


SCHEMA = "erdos1052-a55-cursor-ledger-v1"
TRANSACTION_SCHEMA = "erdos1052-a55-cursor-transition-v1"
DIRECTORY = Path(__file__).resolve().parent
DRIVER_PATH = Path(__file__).resolve()
CURSOR_PATH = DIRECTORY / "erdos1052-a55-candidate-cursor.py"
CURSOR_SHA256 = "1852c784daf69dccdcc719541cb93334251aa49966253a9f650b2d5b42f00cd1"
GENERIC_SHA256 = "c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


require(file_sha(CURSOR_PATH) == CURSOR_SHA256, "audited cursor module changed")
_SPEC = spec_from_file_location("erdos1052_a55_candidate_cursor_ledger", CURSOR_PATH)
if _SPEC is None or _SPEC.loader is None:
    raise RuntimeError(f"cannot load cursor module: {CURSOR_PATH}")
cursor_module = module_from_spec(_SPEC)
_SPEC.loader.exec_module(cursor_module)
require(cursor_module.GENERIC_SHA256 == GENERIC_SHA256, "generic pin mismatch")
DRIVER_SHA256 = file_sha(DRIVER_PATH)


def canonical_json(value):
    """Strictly convert a value into the JSON subset used by the ledger."""
    if isinstance(value, Fraction):
        return {"fraction": [value.numerator, value.denominator]}
    if isinstance(value, dict):
        require(all(type(key) is str for key in value), "JSON object key is not a string")
        return {key: canonical_json(value[key]) for key in sorted(value)}
    if isinstance(value, (tuple, list)):
        return [canonical_json(item) for item in value]
    if isinstance(value, (set, frozenset)):
        return [canonical_json(item) for item in sorted(value)]
    require(type(value) in (int, str, bool) or value is None,
            f"unsupported ledger value: {type(value).__name__}")
    return value


def encoded_digest(value):
    return sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode()).hexdigest()


def exact_keys(value, keys, message):
    require(isinstance(value, dict) and set(value) == set(keys), message)


def positive_int(value, message):
    require(type(value) is int and value > 0, message)
    return value


def nonnegative_int(value, message):
    require(type(value) is int and value >= 0, message)
    return value


def decode_fraction(value, name):
    require(isinstance(value, list) and len(value) == 2, f"bad {name} fraction")
    numerator, denominator = value
    require(type(numerator) is int and type(denominator) is int and denominator > 0,
            f"bad {name} fraction")
    return Fraction(numerator, denominator)


def sorted_unique_integers(value, name):
    require(isinstance(value, list), f"{name} must be a list")
    require(all(type(item) is int and item > 1 for item in value), f"bad {name} value")
    require(value == sorted(set(value)), f"{name} is not sorted and unique")
    return set(value)


def pairs(value, name, minimum_second=0):
    require(isinstance(value, list), f"{name} must be a list")
    result = []
    for pair in value:
        require(isinstance(pair, list) and len(pair) == 2, f"bad {name} pair")
        first, second = pair
        require(type(first) is int and first > 1 and type(second) is int
                and second >= minimum_second, f"bad {name} pair")
        result.append((first, second))
    require(result == sorted(result) and len(set(result)) == len(result),
            f"{name} is not canonical")
    return tuple(result)


def normalise_spec(spec):
    """Validate and return the sole accepted external job representation."""
    require(isinstance(spec, dict), "job specification must be an object")
    kind = spec.get("kind")
    if kind == "candidate_rows":
        exact_keys(spec, {
            "kind", "required", "budget", "minimum", "maximum", "residual",
            "bases", "saturated", "row_limit", "repeated_only",
        }, "candidate job keys mismatch")
        required = pairs(spec["required"], "required", minimum_second=1)
        require(len({base for base, _ in required}) == len(required),
                "required base appears twice")
        budget = nonnegative_int(spec["budget"], "bad candidate budget")
        minimum = positive_int(spec["minimum"], "bad candidate minimum")
        maximum = positive_int(spec["maximum"], "bad candidate maximum")
        require(minimum <= maximum and minimum % 2 == 1,
                "candidate bounds must be ordered with an odd minimum")
        residual = decode_fraction(spec["residual"], "candidate residual")
        require(residual > 0, "candidate residual must be positive")
        bases = sorted_unique_integers(spec["bases"], "bases")
        saturated = sorted_unique_integers(spec["saturated"], "saturated")
        require(saturated <= bases, "saturated bases are not known bases")
        row_limit = nonnegative_int(spec["row_limit"], "bad row limit")
        require(type(spec["repeated_only"]) is bool, "repeated_only must be boolean")
        require(budget >= len(required), "required rows exceed budget")
        require(row_limit >= len(required), "required rows exceed row limit")
        arguments = {
            "required": required, "budget": budget, "minimum": minimum,
            "maximum": maximum, "residual": residual, "bases": bases,
            "saturated": tuple(sorted(saturated)), "row_limit": row_limit,
            "repeated_only": spec["repeated_only"],
        }
    elif kind == "one_or_two_rows":
        exact_keys(spec, {
            "kind", "residual", "budget", "minimum", "known_bases",
            "denominator_factors",
        }, "tail job keys mismatch")
        residual = decode_fraction(spec["residual"], "tail residual")
        require(residual > 1, "tail residual must exceed one")
        budget = nonnegative_int(spec["budget"], "bad tail budget")
        minimum = positive_int(spec["minimum"], "bad tail minimum")
        known_bases = sorted_unique_integers(spec["known_bases"], "known_bases")
        denominator_factors = pairs(
            spec["denominator_factors"], "denominator_factors", minimum_second=1,
        )
        require(len({base for base, _ in denominator_factors})
                == len(denominator_factors), "denominator factor appears twice")
        arguments = {
            "residual": residual, "budget": budget, "minimum": minimum,
            "known_bases": known_bases,
            "denominator_factors": denominator_factors,
        }
    else:
        raise ValueError(f"unknown cursor kind: {kind!r}")
    canonical = canonical_json(spec)
    require(canonical == spec, "job specification is not canonical JSON")
    return kind, arguments, canonical


def initial_cursor(kind, arguments):
    if kind == "candidate_rows":
        return cursor_module.initial_candidate_cursor(**arguments)
    return cursor_module.initial_tail_cursor(**arguments)


def next_cursor(kind, current, arguments):
    if kind == "candidate_rows":
        return cursor_module.next_candidate(current, **arguments)
    return cursor_module.next_tail(current, **arguments)


def validate_cursor_shape(value, name):
    require(value is None or isinstance(value, dict), f"{name} cursor must be object or null")
    if value is not None:
        exact_keys(value, {"schema", "kind", "fingerprint", "position", "digest"},
                   f"{name} cursor envelope keys mismatch")
        require(isinstance(value["position"], dict), f"{name} cursor position missing")
        require(canonical_json(value) == value, f"{name} cursor is not canonical JSON")


def manifest_document(spec):
    kind, arguments, canonical_spec = normalise_spec(spec)
    root = initial_cursor(kind, arguments)
    document = {
        "schema": SCHEMA,
        "driver_sha256": DRIVER_SHA256,
        "cursor_sha256": CURSOR_SHA256,
        "generic_sha256": GENERIC_SHA256,
        "job": canonical_spec,
        "root_cursor": root,
    }
    document["digest"] = encoded_digest(document)
    return document


def validate_manifest(document):
    exact_keys(document, {
        "schema", "driver_sha256", "cursor_sha256", "generic_sha256",
        "job", "root_cursor", "digest",
    }, "manifest keys mismatch")
    require(document["schema"] == SCHEMA, "manifest schema mismatch")
    require(document["driver_sha256"] == DRIVER_SHA256, "ledger driver changed")
    require(document["cursor_sha256"] == CURSOR_SHA256, "cursor pin mismatch")
    require(document["generic_sha256"] == GENERIC_SHA256, "generic pin mismatch")
    kind, arguments, _ = normalise_spec(document["job"])
    root = initial_cursor(kind, arguments)
    validate_cursor_shape(document["root_cursor"], "root")
    require(document["root_cursor"] == root, "manifest root is not the derived initial cursor")
    payload = {key: document[key] for key in document if key != "digest"}
    require(document["digest"] == encoded_digest(payload), "manifest digest mismatch")
    return kind, arguments


def task_id(kind, before, item):
    return encoded_digest({
        "kind": kind, "before": before["digest"], "item": canonical_json(item),
    })


def transaction_document(sequence, previous_digest, kind, before, item, outcome, after):
    item_json = canonical_json(item)
    outcome_json = canonical_json(outcome)
    require(isinstance(outcome_json, dict), "candidate outcome must be an object")
    identifier = None if item is None else task_id(kind, before, item)
    if item is None:
        require(outcome_json == {"kind": "no_item"},
                "a non-yield transition must use the no_item outcome")
    else:
        require(type(outcome_json.get("kind")) is str and outcome_json["kind"],
                "yielded candidate outcome needs a nonempty kind")
        require(outcome_json["kind"] != "no_item",
                "yielded candidate cannot use the reserved no_item outcome")
    receipt = cursor_module.transition_receipt(before, item, after)
    document = {
        "schema": TRANSACTION_SCHEMA,
        "sequence": sequence,
        "previous_digest": previous_digest,
        "before": before,
        "item": item_json,
        "task_id": identifier,
        "outcome": outcome_json,
        "after": after,
        "receipt": receipt,
    }
    document["digest"] = encoded_digest(document)
    return document


def transition_filename(sequence, digest):
    return f"{sequence:020d}-{digest}.json"


def read_json(path):
    with open(path, encoding="ascii") as stream:
        return json.load(stream)


def write_fsync(path, value):
    with open(path, "x", encoding="ascii") as stream:
        json.dump(value, stream, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def fsync_directory(path):
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def initialise(path, spec):
    """Atomically create a new ledger directory; never clone an old ledger."""
    path = Path(path).resolve()
    require(not path.exists(), f"ledger already exists: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = Path(tempfile.mkdtemp(prefix=f".{path.name}.init-", dir=path.parent))
    try:
        transitions = temporary / "transitions"
        transitions.mkdir()
        write_fsync(temporary / "manifest.json", manifest_document(spec))
        fsync_directory(transitions)
        fsync_directory(temporary)
        os.replace(temporary, path)
        fsync_directory(path.parent)
    finally:
        if temporary.exists():
            shutil.rmtree(temporary)
    return load(path)


def transaction_paths(path):
    directory = Path(path) / "transitions"
    require(directory.is_dir(), "transition directory missing")
    result = []
    for entry in directory.iterdir():
        if entry.name.startswith(".pending-"):
            require(not entry.is_symlink() and entry.is_file(),
                    "invalid pending transition artifact")
            continue
        require(not entry.is_symlink() and entry.is_file() and entry.suffix == ".json",
                f"unexpected transition artifact: {entry.name}")
        result.append(entry)
    return sorted(result, key=lambda entry: entry.name)


def validate_transaction(document, expected_sequence, previous_digest, kind,
                         arguments, current, seen_tasks):
    exact_keys(document, {
        "schema", "sequence", "previous_digest", "before", "item", "task_id",
        "outcome", "after", "receipt", "digest",
    }, "transition keys mismatch")
    require(document["schema"] == TRANSACTION_SCHEMA, "transition schema mismatch")
    require(document["sequence"] == expected_sequence, "transition sequence mismatch")
    require(document["previous_digest"] == previous_digest, "transition chain mismatch")
    require(current is not None, "transition follows terminal cursor")
    validate_cursor_shape(document["before"], "before")
    validate_cursor_shape(document["after"], "after")
    require(document["before"] == current, "transition is not rooted at current cursor")
    expected_item, expected_after = next_cursor(kind, current, arguments)
    require(document["item"] == canonical_json(expected_item), "transition item replay mismatch")
    require(document["after"] == expected_after, "transition successor replay mismatch")
    expected_task = None if expected_item is None else task_id(kind, current, expected_item)
    require(document["task_id"] == expected_task, "transition task ID mismatch")
    if expected_task is None:
        require(document["outcome"] == {"kind": "no_item"}, "bad no-item outcome")
    else:
        require(expected_task not in seen_tasks, "candidate task processed twice")
        seen_tasks.add(expected_task)
        require(isinstance(document["outcome"], dict)
                and type(document["outcome"].get("kind")) is str
                and document["outcome"]["kind"]
                and document["outcome"]["kind"] != "no_item",
                "bad candidate outcome")
    require(document["receipt"] == cursor_module.transition_receipt(
        current, expected_item, expected_after,
    ), "transition receipt mismatch")
    payload = {key: document[key] for key in document if key != "digest"}
    require(document["digest"] == encoded_digest(payload), "transition digest mismatch")
    require(canonical_json(document) == document, "transition is not canonical JSON")
    return expected_after


def load(path):
    """Replay and validate the entire rooted ledger; no head cursor is trusted."""
    path = Path(path).resolve()
    require(path.is_dir(), f"ledger directory missing: {path}")
    manifest_path = path / "manifest.json"
    require(not manifest_path.is_symlink() and manifest_path.is_file(), "manifest missing")
    manifest = read_json(manifest_path)
    kind, arguments = validate_manifest(manifest)
    current = manifest["root_cursor"]
    previous_digest = manifest["digest"]
    transactions = []
    tasks = []
    seen_tasks = set()
    for sequence, transaction_path in enumerate(transaction_paths(path)):
        document = read_json(transaction_path)
        expected_name = transition_filename(sequence, document.get("digest", ""))
        require(transaction_path.name == expected_name, "transition filename mismatch")
        current = validate_transaction(
            document, sequence, previous_digest, kind, arguments, current, seen_tasks,
        )
        previous_digest = document["digest"]
        transactions.append(document)
        if document["task_id"] is not None:
            tasks.append({
                "task_id": document["task_id"], "item": document["item"],
                "outcome": document["outcome"], "sequence": sequence,
            })
    return {
        "path": path, "manifest": manifest, "kind": kind, "arguments": arguments,
        "current": current, "head_digest": previous_digest,
        "transactions": transactions, "tasks": tasks,
    }


@contextmanager
def exclusive(path):
    lock_path = f"{Path(path).resolve()}.lock"
    with open(lock_path, "a+") as lock:
        try:
            flock(lock, LOCK_EX | LOCK_NB)
        except BlockingIOError as error:
            raise RuntimeError(f"cursor ledger already in use: {path}") from error
        yield


def _append_document(state, document, crash_at=None):
    """Append one already validated transition while the caller holds the lock."""
    sequence = len(state["transactions"])
    transitions = state["path"] / "transitions"
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".pending-{sequence:020d}-", dir=transitions,
    )
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "w", encoding="ascii") as stream:
            json.dump(document, stream, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        if crash_at == "before_replace":
            raise RuntimeError("injected crash before transition replacement")
        final = transitions / transition_filename(sequence, document["digest"])
        # A same-directory hard link atomically publishes the already-fsynced
        # inode and, unlike replace, cannot overwrite an existing transaction.
        os.link(temporary, final)
        if crash_at == "after_replace":
            raise RuntimeError("injected crash after transition replacement")
        fsync_directory(transitions)
    finally:
        if temporary.exists():
            temporary.unlink()


def commit_one(path, processor, crash_at=None):
    """Process and atomically append exactly one raw cursor position.

    ``processor`` is called only for yielded items.  It must return a JSON
    object describing the child's complete deterministic outcome.  Injected
    crash points are test-only: ``before_replace`` leaves the input pending,
    while ``after_replace`` means the transaction is already committed.
    """
    require(crash_at in (None, "before_replace", "after_replace"),
            "unknown crash injection point")
    with exclusive(path):
        state = load(path)
        current = state["current"]
        if current is None:
            return None
        item, after = next_cursor(state["kind"], current, state["arguments"])
        outcome = {"kind": "no_item"} if item is None else processor(item)
        sequence = len(state["transactions"])
        document = transaction_document(
            sequence, state["head_digest"], state["kind"], current, item, outcome, after,
        )
        _append_document(state, document, crash_at=crash_at)
        # Re-read from disk, including the newly committed edge.
        reloaded = load(path)
        require(len(reloaded["transactions"]) == sequence + 1,
                "committed transition was not recovered")
        return document


def commit_many(path, processor, max_steps):
    """Efficiently commit a bounded batch, replaying the old ledger once.

    Each step remains a separately fsynced atomic transaction.  The batch
    never treats exhaustion, an exception, or a partial step as completion.
    """
    positive_int(max_steps, "max_steps must be positive")
    committed = []
    with exclusive(path):
        state = load(path)
        for _ in range(max_steps):
            current = state["current"]
            if current is None:
                break
            item, after = next_cursor(state["kind"], current, state["arguments"])
            outcome = {"kind": "no_item"} if item is None else processor(item)
            sequence = len(state["transactions"])
            document = transaction_document(
                sequence, state["head_digest"], state["kind"], current, item,
                outcome, after,
            )
            _append_document(state, document)
            state["current"] = after
            state["head_digest"] = document["digest"]
            state["transactions"].append(document)
            if document["task_id"] is not None:
                state["tasks"].append({
                    "task_id": document["task_id"], "item": document["item"],
                    "outcome": document["outcome"], "sequence": sequence,
                })
            committed.append(document)
        # A complete independent replay validates the batch before success is
        # reported; a killed process merely leaves a valid committed prefix.
        reloaded = load(path)
        require(reloaded["head_digest"] == state["head_digest"],
                "batch head did not replay")
    return committed


def candidate_spec(arguments):
    return {
        "kind": "candidate_rows",
        "required": [list(pair) for pair in arguments["required"]],
        "budget": arguments["budget"], "minimum": arguments["minimum"],
        "maximum": arguments["maximum"],
        "residual": [arguments["residual"].numerator, arguments["residual"].denominator],
        "bases": sorted(arguments["bases"]), "saturated": sorted(arguments["saturated"]),
        "row_limit": arguments["row_limit"],
        "repeated_only": arguments.get("repeated_only", False),
    }


def tail_spec(arguments):
    return {
        "kind": "one_or_two_rows",
        "residual": [arguments["residual"].numerator, arguments["residual"].denominator],
        "budget": arguments["budget"], "minimum": arguments["minimum"],
        "known_bases": sorted(arguments["known_bases"]),
        "denominator_factors": [list(pair) for pair in arguments["denominator_factors"]],
    }


def exhaust_ledger(path):
    capture = lambda item: {"kind": "captured", "item": canonical_json(item)}
    while load(path)["current"] is not None:
        commit_many(path, capture, 100_000)
    return load(path)


def selftest():
    # First retain all exhaustive/reference checks in the independently audited
    # cursor itself.  The ledger tests then exercise every phase through disk.
    cursor_module.selftest()
    candidate_cases = (
        dict(required=(), budget=4, minimum=3, maximum=51,
             residual=Fraction(7, 5), bases=set(), saturated=(), row_limit=4),
        dict(required=((3, 1),), budget=2, minimum=5, maximum=2001,
             residual=Fraction(11, 7), bases={5}, saturated=(5,), row_limit=2),
        dict(required=((3, 1),), budget=2, minimum=5, maximum=5005,
             residual=Fraction(101, 100), bases=set(), saturated=(), row_limit=3),
        dict(required=((3, 1), (7, 1)), budget=4, minimum=9, maximum=5011,
             residual=Fraction(65, 9), bases={5, 11}, saturated=(5, 11), row_limit=4),
        dict(required=(), budget=5, minimum=3, maximum=500,
             residual=Fraction(17, 13), bases={3}, saturated=(3,), row_limit=3,
             repeated_only=True),
        dict(required=((5, 2), (13, 1)), budget=2, minimum=41, maximum=165,
             residual=Fraction(17, 3), bases={7, 17}, saturated=(7, 17), row_limit=3),
    )
    phases = set()
    with tempfile.TemporaryDirectory() as temporary_name:
        temporary = Path(temporary_name)
        for index, arguments in enumerate(candidate_cases):
            path = temporary / f"candidate-{index}"
            initialise(path, candidate_spec(arguments))
            final = exhaust_ledger(path)
            phases.update(transaction["before"]["position"]["phase"]
                          for transaction in final["transactions"])
            expected = [canonical_json(item)
                        for item in cursor_module.collect_candidates(arguments)]
            require([task["item"] for task in final["tasks"]] == expected,
                    "ledger candidate sequence mismatch")
            require(len({task["task_id"] for task in final["tasks"]}) == len(final["tasks"]),
                    "duplicate candidate task IDs")
        require({"direct", "required", "smooth1", "smooth2", "repeated"} <= phases,
                f"ledger phase coverage incomplete: {phases}")

        for index, arguments in enumerate((
            dict(residual=Fraction(4, 3), budget=2, minimum=3,
                 known_bases=set(), denominator_factors=((3, 1),)),
            dict(residual=Fraction(8, 5), budget=3, minimum=3,
                 known_bases={3}, denominator_factors=((5, 1),)),
            dict(residual=Fraction(16, 11), budget=4, minimum=5,
                 known_bases={3, 5}, denominator_factors=((11, 1),)),
        )):
            path = temporary / f"tail-{index}"
            initialise(path, tail_spec(arguments))
            final = exhaust_ledger(path)
            expected = [canonical_json(item) for item in cursor_module.collect_tails(arguments)]
            require([task["item"] for task in final["tasks"]] == expected,
                    "ledger tail sequence mismatch")

        # Crash before rename leaves the exact input cursor pending.  Crash
        # after rename commits the complete outcome+successor transaction.
        arguments = candidate_cases[0]
        path = temporary / "crash"
        initialise(path, candidate_spec(arguments))
        before = load(path)
        try:
            commit_one(path, lambda _item: (_ for _ in ()).throw(
                RuntimeError("injected processor failure")
            ))
        except RuntimeError as error:
            require(str(error) == "injected processor failure", "wrong processor failure")
        else:
            raise AssertionError("processor failure did not fire")
        require(load(path)["current"] == before["current"],
                "processor failure advanced cursor")
        try:
            commit_one(path, lambda _item: {"kind": "bad", "value": 0.5})
        except ValueError as error:
            require("unsupported ledger value" in str(error),
                    "serialisation failed for wrong reason")
        else:
            raise AssertionError("invalid outcome serialised")
        require(load(path)["current"] == before["current"],
                "serialisation failure advanced cursor")
        try:
            commit_one(path, lambda _item: {"kind": "no_item"})
        except ValueError as error:
            require("reserved no_item" in str(error),
                    "reserved outcome failed for wrong reason")
        else:
            raise AssertionError("yielded task accepted reserved no_item outcome")
        require(load(path)["current"] == before["current"],
                "reserved outcome advanced cursor")
        try:
            commit_one(path, lambda item: {"kind": "captured", "item": canonical_json(item)},
                       crash_at="before_replace")
        except RuntimeError as error:
            require(str(error).startswith("injected crash"), "wrong injected failure")
        else:
            raise AssertionError("pre-replace crash did not fire")
        require(load(path)["current"] == before["current"], "pre-commit crash advanced cursor")
        try:
            commit_one(path, lambda item: {"kind": "captured", "item": canonical_json(item)},
                       crash_at="after_replace")
        except RuntimeError as error:
            require(str(error).startswith("injected crash"), "wrong injected failure")
        else:
            raise AssertionError("post-replace crash did not fire")
        after = load(path)
        require(len(after["transactions"]) == 1 and after["current"] != before["current"],
                "post-replace transaction was not recovered")
        exhaust_ledger(path)

        # A recomputed, otherwise plausible later-position digest cannot be
        # substituted: the transaction must replay from the derived root.
        path = temporary / "forgery"
        initialise(path, candidate_spec(arguments))
        commit_one(path, lambda item: {"kind": "captured", "item": canonical_json(item)})
        transition_path = transaction_paths(path)[0]
        forged = read_json(transition_path)
        forged["before"]["position"]["next_row"] += 2
        forged["before"]["digest"] = cursor_module.cursor_digest(forged["before"])
        forged["digest"] = encoded_digest({key: forged[key] for key in forged if key != "digest"})
        old_path = transition_path
        new_path = transition_path.with_name(transition_filename(0, forged["digest"]))
        old_path.unlink()
        write_fsync(new_path, forged)
        try:
            load(path)
        except ValueError as error:
            require("rooted at current cursor" in str(error), "forgery failed for wrong reason")
        else:
            raise AssertionError("plausible forged cursor was accepted")
    print("rooted atomic cursor-ledger self-test passed")


def status(path):
    state = load(path)
    return {
        "kind": state["kind"], "transactions": len(state["transactions"]),
        "candidate_tasks": len(state["tasks"]), "complete": state["current"] is None,
        "head_digest": state["head_digest"],
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "audit", "status", "selftest"))
    parser.add_argument("ledger", nargs="?")
    parser.add_argument("--spec", help="canonical JSON job specification for init")
    arguments = parser.parse_args()
    if arguments.action == "selftest":
        selftest()
        return
    if arguments.ledger is None:
        parser.error("ledger directory is required")
    if arguments.action == "init":
        if arguments.spec is None:
            parser.error("init requires --spec")
        document = read_json(arguments.spec)
        initialise(arguments.ledger, document)
    else:
        load(arguments.ledger)
    print(json.dumps(status(arguments.ledger), sort_keys=True))


if __name__ == "__main__":
    main()
