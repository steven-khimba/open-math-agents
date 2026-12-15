#!/usr/bin/env python3
"""Durable frontier runner for the scoped exponent-55 support search.

The hash-pinned generic enumerator is not edited.  This script compiles a
scoped copy with three optional hooks: the already audited denominator-support
prune, exact initial states, and a frontier callback.  Checkpoints are atomic
JSON files.  A pending task is removed only after its complete subtree returns,
so interruption can repeat work but cannot lose a branch.
"""

from argparse import ArgumentParser
from contextlib import contextmanager
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from inspect import getsource
import json
import os
from pathlib import Path
from resource import (
    RLIM_INFINITY, RLIMIT_AS, RUSAGE_SELF, getrlimit, getrusage, setrlimit,
)
from subprocess import TimeoutExpired
import sys
import tempfile
from tempfile import TemporaryDirectory
from threading import Event, Thread
from time import sleep

from fcntl import LOCK_EX, LOCK_NB, flock

SCHEMA = "erdos1052-a55-frontier-v1"
DIRECTORY = Path(__file__).resolve().parent
SUPPORT_PATH = DIRECTORY / "erdos1052-a55-partial-support-search.py"
SUPPORT_SPEC = spec_from_file_location("erdos1052_a55_partial_support_search", SUPPORT_PATH)
if SUPPORT_SPEC is None or SUPPORT_SPEC.loader is None:
    raise RuntimeError(f"cannot load support wrapper: {SUPPORT_PATH}")
support = module_from_spec(SUPPORT_SPEC)
SUPPORT_SPEC.loader.exec_module(support)
GENERIC_SHA256 = support.GENERIC_SHA256
SUPPORT_SHA256 = sha256(SUPPORT_PATH.read_bytes()).hexdigest()
MANAGER_PATH = Path(__file__).resolve()
MANAGER_SHA256 = sha256(MANAGER_PATH.read_bytes()).hexdigest()
PRE_TIMEOUT_MANAGER_SHA256 = (
    "43915d1555b13bb499caa057a83bc23512f9362d31403df3931b7cc1ecaf428e"
)

if not __debug__:
    raise RuntimeError("checkpoint manager refuses python -O; integrity checks are required")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def make_frontier_enumerator():
    """Compile an isolated enumerator with support-prune/frontier hooks."""
    require(
        sha256(support.GENERIC_SOURCE.read_bytes()).hexdigest() == GENERIC_SHA256,
        "hash-pinned generic enumerator changed",
    )
    source = getsource(support.BASE_ENUMERATE)
    old_signature = (
        "    binary_exponent, fixed=(), absent=(), minima=None, "
        "ordered_fixed=False, repeated_only=False\n"
        "):"
    )
    new_signature = (
        "    binary_exponent, fixed=(), absent=(), minima=None, "
        "ordered_fixed=False, repeated_only=False, denominator_prune=None, "
        "initial_states=None, frontier_depth=None, frontier_callback=None\n"
        "):"
    )
    overlap_guard = (
        "        if budget == 0 or any(residual.denominator % base == 0 for base in bases):\n"
        "            return\n\n"
        "        denominator_factors = certified_factors(residual.denominator)"
    )
    support_hook = (
        "        if budget == 0 or any(residual.denominator % base == 0 for base in bases):\n"
        "            return\n\n"
        "        if denominator_prune is not None and denominator_prune(\n"
        "            residual.denominator, budget, (*fixed, *rows)\n"
        "        ):\n"
        "            return\n\n"
        "        denominator_factors = certified_factors(residual.denominator)"
    )
    visited_line = "        visited += 1\n        if residual == 1:"
    frontier_hook = (
        "        visited += 1\n"
        "        if frontier_depth is not None and len(rows) >= frontier_depth:\n"
        "            if frontier_callback is None:\n"
        "                raise ValueError('frontier_callback is required')\n"
        "            frontier_callback(residual, budget, previous, bases, rows)\n"
        "            return\n"
        "        if residual == 1:"
    )
    root_call = (
        "    search(residual, budget, previous, fixed_bases | set(absent), ())\n"
        "    return tuple(sorted(set(solutions))), visited"
    )
    initial_hook = (
        "    if initial_states is None:\n"
        "        search(residual, budget, previous, fixed_bases | set(absent), ())\n"
        "    else:\n"
        "        for initial in initial_states:\n"
        "            search(*initial)\n"
        "    return tuple(sorted(set(solutions))), visited"
    )
    for needle in (old_signature, overlap_guard, visited_line, root_call):
        require(source.count(needle) == 1, f"scoped hook point changed: {needle!r}")
    source = source.replace(old_signature, new_signature)
    source = source.replace(overlap_guard, support_hook)
    source = source.replace(visited_line, frontier_hook)
    source = source.replace(root_call, initial_hook)
    namespace = dict(support.BASE_ENUMERATE.__globals__)
    namespace["small_divisors"] = support.lazy_small_divisors
    exec(compile(source, "<checkpointed-support-enumerator>", "exec"), namespace)
    return namespace["enumerate_unitary_perfect_numbers"]


ENUMERATE = make_frontier_enumerator()


def encode_state(residual, budget, previous, bases, rows):
    state = {
        "residual_numerator": residual.numerator,
        "residual_denominator": residual.denominator,
        "budget": budget,
        "previous": previous,
        "bases": sorted(bases),
        "rows": list(rows),
    }
    state["id"] = state_id(state)
    return state


def state_id(state):
    payload = {key: state[key] for key in (
        "residual_numerator", "residual_denominator", "budget", "previous",
        "bases", "rows",
    )}
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return sha256(encoded).hexdigest()


def decode_state(state):
    require(state.get("id") == state_id(state), "frontier state digest mismatch")
    return (
        Fraction(state["residual_numerator"], state["residual_denominator"]),
        state["budget"], state["previous"], set(state["bases"]), tuple(state["rows"]),
    )


def checkpoint_digest(checkpoint):
    payload = {key: value for key, value in checkpoint.items() if key != "digest"}
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return sha256(encoded).hexdigest()


def validate_state_for_case(state, case):
    require(
        state.get("bases") == sorted(set(state.get("bases", []))),
        "state bases are not canonical sorted unique values",
    )
    residual, budget, previous, bases, rows = decode_state(state)
    require(residual > 0, "residual must be positive")
    require(budget >= 0, "remaining budget must be nonnegative")
    require(all(row > 1 and row % 2 for row in rows), "tail rows must be odd and positive")
    require(tuple(sorted(rows)) == rows and len(set(rows)) == len(rows), "tail rows not ordered")
    require(previous == (rows[-1] if rows else 1), "previous row does not match tail")

    arguments = case_arguments(case)
    fixed = tuple(arguments.get("fixed", ()))
    absent = set(arguments.get("absent", ()))
    fixed_bases = set(fixed)
    expected_residual = Fraction(2 * 2**55, 2**55 + 1)
    for row in (*fixed, *rows):
        expected_residual /= support.MODULE["abundance"](row)
    expected_budget = 56 - sum(
        support.MODULE["dyadic_cost"](row) for row in (*fixed, *rows)
    )
    require(residual == expected_residual, "state residual does not recompose")
    require(budget == expected_budget, "state budget does not recompose")
    require(fixed_bases | absent <= bases, "state omits a fixed or absent base")

    tail_bases = bases - fixed_bases - absent
    require(len(tail_bases) == len(rows), "tail/base cardinality mismatch")
    for row in rows:
        divisors = [base for base in tail_bases if row % base == 0]
        require(len(divisors) == 1, "tail row does not have one recorded base")
    require(
        all(any(row % base == 0 for row in rows) for base in tail_bases),
        "recorded base has no tail row",
    )


def validate_checkpoint(checkpoint, verify_digest=True, compatible_manager=False):
    require(checkpoint.get("schema") == SCHEMA, "checkpoint schema mismatch")
    require(checkpoint.get("generic_sha256") == GENERIC_SHA256, "generic hash mismatch")
    require(checkpoint.get("support_sha256") == SUPPORT_SHA256, "support wrapper hash mismatch")
    allowed_managers = {MANAGER_SHA256}
    if compatible_manager:
        allowed_managers.add(PRE_TIMEOUT_MANAGER_SHA256)
    require(checkpoint.get("manager_sha256") in allowed_managers, "manager hash mismatch")
    require(checkpoint.get("case") in support.CASES, "unknown checkpoint case")
    require(
        sha256(support.GENERIC_SOURCE.read_bytes()).hexdigest() == GENERIC_SHA256,
        "hash-pinned generic enumerator changed",
    )
    if verify_digest:
        require(checkpoint.get("digest") == checkpoint_digest(checkpoint), "checkpoint digest mismatch")

    pending = checkpoint.get("pending")
    completed = checkpoint.get("completed_ids")
    roots = checkpoint.get("root_ids")
    refinements = checkpoint.get("refinements")
    catalog = checkpoint.get("state_catalog")
    require(isinstance(pending, list), "pending frontier must be a list")
    require(isinstance(completed, list), "completed IDs must be a list")
    require(isinstance(roots, list), "root IDs must be a list")
    require(isinstance(refinements, list), "refinements must be a list")
    require(isinstance(catalog, dict), "state catalog must be an object")
    completions = checkpoint.get("completions")
    operations = checkpoint.get("operations")
    require(isinstance(completions, list), "completions must be a list")
    require(isinstance(operations, list), "operation order must be a list")
    pending_ids = [state.get("id") for state in pending]
    require(len(set(pending_ids)) == len(pending_ids), "duplicate pending state")
    require(len(set(completed)) == len(completed), "duplicate completed state")
    require(len(set(roots)) == len(roots), "duplicate root state ID")
    require(not set(completed).intersection(pending_ids), "state both pending and completed")
    for identifier, state in catalog.items():
        require(identifier == state.get("id"), "state catalog key mismatch")
        validate_state_for_case(state, checkpoint["case"])
    for state in pending:
        require(catalog.get(state["id"]) == state, "pending state differs from catalog")

    parents = [entry.get("parent") for entry in refinements]
    require(len(set(parents)) == len(parents), "state refined twice")
    child_ids = [child for entry in refinements for child in entry.get("children", [])]
    require(len(set(child_ids)) == len(child_ids), "child state emitted twice")
    require(not set(roots).intersection(child_ids), "root state also appears as a child")
    require(not set(parents).intersection(pending_ids), "refined parent remains pending")
    active = set(pending_ids) | set(completed) | set(parents)
    require(active <= set(catalog), "active state missing from catalog")
    require(
        set(catalog) == set(roots) | set(child_ids),
        "state catalog is not exactly the recorded frontier tree",
    )
    require(set(roots) <= active, "root frontier coverage lost")
    require(set(child_ids) <= active, "refined child coverage lost")
    for entry in refinements:
        require(entry["parent"] in catalog, "refined parent missing from catalog")
        parent_depth = len(catalog[entry["parent"]]["rows"])
        require(
            all(len(catalog[child]["rows"]) > parent_depth for child in entry["children"]),
            "refinement child did not deepen the parent",
        )
    completion_parents = [entry.get("parent") for entry in completions]
    require(len(set(completion_parents)) == len(completion_parents), "state completed twice")
    require(
        not set(completion_parents).intersection(parents),
        "state appears in both refinement and completion ledgers",
    )
    empty_refinements = {
        entry["parent"] for entry in refinements if not entry.get("children")
    }
    require(
        set(completed) == set(completion_parents) | empty_refinements,
        "completed ID ledger mismatch",
    )
    refinement_by_parent = {entry["parent"]: entry for entry in refinements}
    completion_by_parent = {entry["parent"]: entry for entry in completions}
    require(
        len(operations) == len(refinements) + len(completions),
        "operation ledger length mismatch",
    )
    reachable = set(roots)
    processed = set()
    for operation in operations:
        require(
            set(operation) == {"kind", "parent"}
            and operation["kind"] in {"refine", "complete"},
            "malformed operation ledger entry",
        )
        parent = operation["parent"]
        require(parent in reachable, "operation parent is not reachable from a root")
        require(parent not in processed, "frontier state processed twice")
        if operation["kind"] == "refine":
            require(parent in refinement_by_parent, "operation lacks refinement result")
            reachable.update(refinement_by_parent[parent]["children"])
        else:
            require(parent in completion_by_parent, "operation lacks completion result")
        processed.add(parent)
    require(
        set(refinement_by_parent) | set(completion_by_parent) == processed,
        "result ledger has an orphan operation",
    )
    require(set(pending_ids) == reachable - processed, "pending frontier coverage mismatch")
    require(
        checkpoint.get("completed_tasks") == len(completed),
        "completed task counter mismatch",
    )
    require(
        all(isinstance(value, int) and value > 0 for value in checkpoint.get("solutions", [])),
        "solutions must be positive integers",
    )
    for key in ("enumerator_visits", "support_prunes", "completed_tasks"):
        require(isinstance(checkpoint.get(key), int) and checkpoint[key] >= 0, f"invalid {key}")
    ledger_entries = [checkpoint.get("seed"), *refinements, *completions]
    require(isinstance(ledger_entries[0], dict), "seed ledger missing")
    for entry in ledger_entries:
        require(isinstance(entry.get("visits"), int) and entry["visits"] >= 0, "bad ledger visits")
        require(
            isinstance(entry.get("support_prunes"), int) and entry["support_prunes"] >= 0,
            "bad ledger support-prune count",
        )
        require(
            isinstance(entry.get("solutions"), list)
            and all(isinstance(value, int) and value > 0 for value in entry["solutions"]),
            "bad ledger solutions",
        )
    require(
        checkpoint["enumerator_visits"] == sum(entry["visits"] for entry in ledger_entries),
        "visit ledger mismatch",
    )
    require(
        checkpoint["support_prunes"]
        == sum(entry["support_prunes"] for entry in ledger_entries),
        "support-prune ledger mismatch",
    )
    ledger_solutions = sorted({
        solution for entry in ledger_entries for solution in entry["solutions"]
    })
    require(checkpoint["solutions"] == ledger_solutions, "solution ledger mismatch")


def atomic_write(path, checkpoint):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    checkpoint["manager_sha256"] = MANAGER_SHA256
    checkpoint["digest"] = checkpoint_digest(checkpoint)
    validate_checkpoint(checkpoint)
    descriptor, temporary = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(descriptor, "w") as stream:
            json.dump(checkpoint, stream, sort_keys=True, separators=(",", ":"))
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
        directory = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def load_checkpoint(path):
    with open(path) as stream:
        checkpoint = json.load(stream)
    validate_checkpoint(checkpoint, compatible_manager=True)
    return checkpoint


@contextmanager
def exclusive_checkpoint(path):
    lock_path = f"{path}.lock"
    with open(lock_path, "a+") as lock:
        try:
            flock(lock, LOCK_EX | LOCK_NB)
        except BlockingIOError as error:
            raise RuntimeError(f"checkpoint is already in use: {path}") from error
        yield


def case_arguments(case):
    return dict(support.CASES[case])


def build_frontier(case, depth):
    if depth < 1:
        raise ValueError("frontier depth must be positive")
    states = []

    def collect(*state):
        states.append(encode_state(*state))

    pruner = support.SupportPruner(verbose=False)
    solutions, visits = ENUMERATE(
        55, **case_arguments(case), denominator_prune=pruner,
        frontier_depth=depth, frontier_callback=collect,
    )
    require(len({state["id"] for state in states}) == len(states), "duplicate root state")
    return {
        "schema": SCHEMA,
        "generic_sha256": GENERIC_SHA256,
        "support_sha256": SUPPORT_SHA256,
        "manager_sha256": MANAGER_SHA256,
        "case": case,
        "frontier_depth": depth,
        "pending": states,
        "state_catalog": {state["id"]: state for state in states},
        "root_ids": [state["id"] for state in states],
        "completed_ids": [],
        "refinements": [],
        "completions": [],
        "operations": [],
        "solutions": list(solutions),
        "enumerator_visits": visits,
        "support_prunes": pruner.prunes,
        "seed": {
            "visits": visits,
            "support_prunes": pruner.prunes,
            "solutions": list(solutions),
        },
        "completed_tasks": 0,
    }


def process_one(checkpoint, refine_extra=None, wall_seconds=None):
    if not checkpoint["pending"]:
        return False
    parent = checkpoint["pending"][0]
    initial = decode_state(parent)
    children = []

    def collect(*state):
        children.append(encode_state(*state))

    keywords = {
        "denominator_prune": support.SupportPruner(verbose=False),
        "initial_states": [initial],
    }
    if refine_extra is not None:
        if refine_extra < 1:
            raise ValueError("refine depth increment must be positive")
        keywords.update(
            frontier_depth=len(parent["rows"]) + refine_extra,
            frontier_callback=collect,
        )
    stop_timer = Event()

    def wall_clock_guard():
        if not stop_timer.wait(wall_seconds):
            os.write(
                2,
                f"wall-clock limit reached after {wall_seconds:g}s; checkpoint remains pending\n".encode(),
            )
            terminate_pari()
            os._exit(124)

    timer = None
    if wall_seconds is not None:
        require(wall_seconds > 0, "wall-clock limit must be positive")
        timer = Thread(target=wall_clock_guard, daemon=True, name="wall-clock-guard")
        timer.start()
    try:
        solutions, visits = ENUMERATE(
            55, **case_arguments(checkpoint["case"]), **keywords
        )
    finally:
        stop_timer.set()
        if timer is not None:
            timer.join()
    require(visits >= 1, "resumed subtree did not visit its root")
    entry = {
        "parent": parent["id"],
        "visits": visits - 1,
        "support_prunes": keywords["denominator_prune"].prunes,
        "solutions": list(solutions),
    }
    if refine_extra is None:
        replacement = []
        checkpoint["completed_ids"].append(parent["id"])
        checkpoint["completed_tasks"] += 1
        checkpoint["completions"].append(entry)
        checkpoint["operations"].append({"kind": "complete", "parent": parent["id"]})
    else:
        require(
            len({state["id"] for state in children}) == len(children),
            "duplicate refined child",
        )
        require(
            parent["id"] not in {state["id"] for state in children},
            "refinement reproduced its parent",
        )
        other_ids = {
            state["id"] for state in checkpoint["pending"][1:]
        } | set(checkpoint["completed_ids"])
        require(
            not other_ids.intersection(state["id"] for state in children),
            "refined child collides with existing state",
        )
        replacement = children
        for state in children:
            checkpoint["state_catalog"][state["id"]] = state
        checkpoint["refinements"].append({
            **entry,
            "children": [state["id"] for state in children],
        })
        checkpoint["operations"].append({"kind": "refine", "parent": parent["id"]})
        if not children:
            checkpoint["completed_ids"].append(parent["id"])
            checkpoint["completed_tasks"] += 1
    checkpoint["pending"] = replacement + checkpoint["pending"][1:]
    checkpoint["solutions"] = sorted(set(checkpoint["solutions"]) | set(solutions))
    # The parent state was counted when it entered the frontier.  A resumed
    # subtree counts it again, so only the remaining visits are new.
    checkpoint["enumerator_visits"] += visits - 1
    checkpoint["support_prunes"] += keywords["denominator_prune"].prunes
    return True


def terminate_pari():
    """Terminate and reap the persistent GP child before emergency exit."""
    process = support.PARI.process
    if process.poll() is not None:
        return
    process.terminate()
    try:
        process.wait(timeout=1)
    except TimeoutExpired:
        process.kill()
        process.wait(timeout=1)


def install_memory_guard(memory_mib):
    """Install a hard address-space limit or a fail-safe RSS watchdog."""
    if memory_mib <= 0:
        raise ValueError("--memory-mib must be positive")
    _, hard = getrlimit(RLIMIT_AS)
    requested = memory_mib * 1024**2
    capped = requested if hard == RLIM_INFINITY else min(requested, hard)
    try:
        setrlimit(RLIMIT_AS, (capped, hard))
        print(f"Python address-space cap={capped // 1024**2} MiB", flush=True)
        return
    except (ValueError, OSError):
        # macOS exposes RLIMIT_AS on this host but rejects attempts to set it.
        # Its ru_maxrss unit is bytes; Linux reports KiB.
        unit = 1 if sys.platform == "darwin" else 1024

        def watch_memory():
            while True:
                rss = getrusage(RUSAGE_SELF).ru_maxrss * unit
                if rss >= capped:
                    message = (
                        f"Python RSS guard reached {rss // 1024**2} MiB; "
                        "checkpoint remains pending\n"
                    )
                    os.write(2, message.encode())
                    terminate_pari()
                    os._exit(75)
                sleep(0.1)

        Thread(target=watch_memory, daemon=True, name="rss-memory-guard").start()
        print(
            f"RLIMIT_AS unavailable; Python RSS watchdog cap={capped // 1024**2} MiB",
            flush=True,
        )


def selftest():
    for exponent in (6, 10, 15):
        direct, direct_visits = ENUMERATE(exponent)
        states = []
        first, first_visits = ENUMERATE(
            exponent, frontier_depth=2,
            frontier_callback=lambda *state: states.append(encode_state(*state)),
        )
        solutions = set(first)
        visits = first_visits
        for state in states:
            found, subtree_visits = ENUMERATE(
                exponent, initial_states=[decode_state(state)],
            )
            solutions.update(found)
            visits += subtree_visits - 1
        assert tuple(sorted(solutions)) == direct
        assert visits == direct_visits

    checkpoint = build_frontier("simple5", 1)
    before = json.loads(json.dumps(checkpoint))
    if checkpoint["pending"]:
        process_one(checkpoint, refine_extra=1)
        assert checkpoint["pending"] != before["pending"]
    with TemporaryDirectory() as temporary:
        path = Path(temporary) / "frontier.json"
        original = build_frontier("simple5", 1)
        atomic_write(path, original)
        original_bytes = path.read_bytes()

        # A killed worker has only mutated its private in-memory copy.  Until
        # atomic_write succeeds, the durable parent frontier is unchanged.
        candidate = deepcopy(original)
        if candidate["pending"]:
            process_one(candidate, refine_extra=1)
        assert path.read_bytes() == original_bytes

        # Failure at the final replacement also leaves the old checkpoint.
        replace = os.replace
        try:
            os.replace = lambda *_: (_ for _ in ()).throw(OSError("simulated crash"))
            try:
                atomic_write(path, candidate)
            except OSError as error:
                assert str(error) == "simulated crash"
            else:
                raise AssertionError("simulated atomic replacement did not fail")
        finally:
            os.replace = replace
        assert path.read_bytes() == original_bytes

        atomic_write(path, candidate)
        assert load_checkpoint(path) == candidate
    print("checkpoint/resume self-test passed")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "resume", "refine", "status", "selftest"))
    parser.add_argument("checkpoint", nargs="?")
    parser.add_argument("--case", choices=support.CASES, default="simple5")
    parser.add_argument("--depth", type=int, default=1)
    parser.add_argument("--max-tasks", type=int, default=1)
    parser.add_argument("--memory-mib", type=int, default=2048)
    parser.add_argument(
        "--wall-seconds", type=float, default=None,
        help="per-subtree wall-clock limit; timeout exits 124 with task still pending",
    )
    arguments = parser.parse_args()
    try:
        if arguments.action == "selftest":
            selftest()
            return
        if arguments.checkpoint is None:
            parser.error("checkpoint path is required")
        if arguments.action == "status":
            checkpoint = load_checkpoint(arguments.checkpoint)
            print(json.dumps({
                "case": checkpoint["case"],
                "pending": len(checkpoint["pending"]),
                "completed_tasks": checkpoint["completed_tasks"],
                "solutions": checkpoint["solutions"],
                "enumerator_visits": checkpoint["enumerator_visits"],
                "support_prunes": checkpoint["support_prunes"],
            }, sort_keys=True))
            return
        install_memory_guard(arguments.memory_mib)
        Path(arguments.checkpoint).parent.mkdir(parents=True, exist_ok=True)
        with exclusive_checkpoint(arguments.checkpoint):
            if arguments.action == "init":
                if Path(arguments.checkpoint).exists():
                    raise FileExistsError(arguments.checkpoint)
                checkpoint = build_frontier(arguments.case, arguments.depth)
                atomic_write(arguments.checkpoint, checkpoint)
            else:
                checkpoint = load_checkpoint(arguments.checkpoint)
                limit = arguments.max_tasks
                if limit < 1:
                    raise ValueError("--max-tasks must be positive")
                for _ in range(limit):
                    changed = process_one(
                        checkpoint,
                        refine_extra=arguments.depth if arguments.action == "refine" else None,
                        wall_seconds=arguments.wall_seconds,
                    )
                    if not changed:
                        break
                    atomic_write(arguments.checkpoint, checkpoint)
        print(json.dumps({
            "pending": len(checkpoint["pending"]),
            "completed_tasks": checkpoint["completed_tasks"],
            "solutions": checkpoint["solutions"],
        }, sort_keys=True))
    finally:
        support.PARI.close()


if __name__ == "__main__":
    main()
