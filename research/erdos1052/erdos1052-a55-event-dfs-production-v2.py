#!/usr/bin/env python3
"""Production-v2 binding for the single-authority event-sourced a=55 DFS.

Initialisation and status do not advance the search.  Coverage changes only by
an explicitly requested ``run`` and only through the append-only operation log.
"""

from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import shutil
import tempfile
from threading import Event, Thread

DIRECTORY = Path(__file__).resolve().parent
ADAPTER_PATH = Path(__file__).resolve()
CORE_PATH = DIRECTORY / "erdos1052-a55-event-dfs-adapter.py"
CORE_SHA256 = "c05c1fb182fa69f712fe02131361b84eee983d925db70ec3f5fbe1f8c64e6657"
V2_PATH = DIRECTORY / "erdos1052-a55-cached-multi-prune-v2-driver.py"
V2_SHA256 = "b210e89ad5c7fd76df18bf21a009709e7f8a816a309a9f62423ebf27a5265cdf"
SOURCE_OUTER = (DIRECTORY / "checkpoints" /
                "a55-simple5-cached-multi-prune-v2-run.json").resolve()
SCHEMA = "erdos1052-event-dfs-production-manifest-v2"
ADAPTER_SHA256 = sha256(ADAPTER_PATH.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load_module(name, path, expected):
    require(file_sha(path) == expected, f"pinned module changed: {Path(path).name}")
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


core = load_module("erdos1052_event_dfs_production_core", CORE_PATH, CORE_SHA256)
multi = load_module("erdos1052_event_dfs_production_v2", V2_PATH, V2_SHA256)
base, manager = multi.runtime.base, multi.manager


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                             ensure_ascii=True).encode()).hexdigest()


def exact_keys(value, keys, message):
    require(isinstance(value, dict) and set(value) == set(keys), message)


def ensure_regular(path, description):
    path = Path(path)
    require(not path.is_symlink() and path.is_file(),
            f"{description} is not a regular file")


def production_case():
    arguments = manager.case_arguments("simple5")
    require(arguments == {"fixed": (5,), "minima": {3: 3, 11: 2}},
            "simple5 case changed")
    return {
        "binary_exponent": 55, "fixed": [5], "absent": [],
        "minima": [[3, 3], [11, 2]], "ordered_fixed": False,
        "repeated_only": False,
    }


def convert_root(source):
    manager.validate_state_for_case(source, "simple5")
    state = core.encode_state(
        Fraction(source["residual_numerator"], source["residual_denominator"]),
        source["budget"], source["previous"], set(source["bases"]),
        tuple(source["rows"]), False,
    )
    return core.state_work(state)


class OperationPruner:
    """Adapt the certified v2 pruner to embedded, linked log events."""

    def __init__(self):
        self.inner = multi.MultiPruner(verbose=False)
        self.sequence = self.before_state_id = None

    def set_operation(self, sequence, work):
        self.sequence, self.before_state_id = sequence, work["state"]["id"]

    def __call__(self, denominator, budget, accepted_rows):
        multi.MultiPruner.pending_events = []
        pruned = self.inner(denominator, budget, accepted_rows)
        pending = list(multi.MultiPruner.pending_events)
        multi.MultiPruner.pending_events = []
        require(len(pending) <= 1, "one state emitted multiple exact-prune events")
        event = None
        if pending:
            require(pruned, "exact-prune event emitted without a prune")
            event = {**pending[0], "operation_sequence": self.sequence,
                     "before_state_id": self.before_state_id}
        return pruned, event


class ProductionRuntime(core.Runtime):
    def __init__(self, case, cache):
        functions = dict(core.GENERIC)
        cached_factors = base.make_cached_factors(cache)

        def guarded_factors(value):
            if value in multi.BY_DENOMINATOR:
                raise ArithmeticError("attempted to factor an exact certified denominator")
            return cached_factors(value)

        functions["certified_factors"] = guarded_factors
        # Retained helpers resolve this callback through their run_path globals.
        generic_globals = functions["upper_bound"].__globals__
        supplier_function = getattr(functions["supplier_congruence"], "__wrapped__",
                                    functions["supplier_congruence"])
        require(generic_globals is supplier_function.__globals__,
                "generic helper namespaces diverged")
        generic_globals["certified_factors"] = guarded_factors
        self.operation_pruner = OperationPruner()
        super().__init__(case, functions=functions, cache=cache,
                         pruner=self.operation_pruner)


def derive_at(work, runtime, sequence):
    runtime.operation_pruner.set_operation(sequence, work)
    result = core.derive(work, runtime)
    for event in result["exact_events"]:
        exact_keys(event, {"certificate_id", "target_sha256", "budget",
                           "accepted_rows_sha256", "operation_sequence",
                           "before_state_id"}, "exact-prune event keys mismatch")
        require(event["operation_sequence"] == sequence and
                event["before_state_id"] == work["state"]["id"],
                "exact-prune operation link mismatch")
        entry = multi.BY_ID.get(event["certificate_id"])
        require(entry is not None, "unknown exact-prune certificate")
        require(event["target_sha256"] == multi.runtime.target_sha(entry["denominator"]),
                "exact-prune target mismatch")
        require(type(event["budget"]) is int and
                0 <= event["budget"] <= entry["maximum_budget"],
                "exact-prune budget mismatch")
        multi.validate_event_row_digest(event)
    return result


def source_snapshot():
    ensure_regular(SOURCE_OUTER, "source outer descriptor")
    outer, inner, checkpoint, cache = multi.runtime.load_bound_run(SOURCE_OUTER)
    inner_path = Path(outer["inner_descriptor_path"])
    frontier_path, cache_path = Path(inner["checkpoint_path"]), Path(inner["cache_path"])
    for path, label in ((inner_path, "source inner descriptor"),
                        (frontier_path, "source frontier"),
                        (cache_path, "source cache")):
        ensure_regular(path, label)
    require(len(checkpoint["pending"]) == 186, "source pending frontier changed")
    require(checkpoint["completed_tasks"] == 0, "source completed counter changed")
    require(checkpoint["enumerator_visits"] == 197, "source visit baseline changed")
    require(checkpoint["support_prunes"] == 0, "source prune baseline changed")
    require(checkpoint["solutions"] == [], "source solutions changed")
    require(checkpoint["exact_prune_events"] == [], "source exact-prune baseline changed")
    roots = [convert_root(state) for state in checkpoint["pending"]]
    require(len({item["state"]["id"] for item in roots}) == len(roots),
            "converted source roots collide")
    return {"outer": outer, "inner": inner, "checkpoint": checkpoint,
            "cache": cache, "inner_path": inner_path,
            "frontier_path": frontier_path, "cache_path": cache_path,
            "roots": roots}


def manifest_document(snapshot, target_cache_path, target_cache):
    document = {
        "schema": SCHEMA, "adapter_sha256": ADAPTER_SHA256,
        "core_sha256": CORE_SHA256, "v2_driver_sha256": V2_SHA256,
        "mode": "production-v2", "case": production_case(),
        "roots": deepcopy(snapshot["roots"]),
        "baseline": {"visits": snapshot["checkpoint"]["enumerator_visits"],
                     "prunes": snapshot["checkpoint"]["support_prunes"],
                     "solutions": list(snapshot["checkpoint"]["solutions"])},
        "registry_sha256": multi.REGISTRY_SHA256,
        "registry": list(multi.REGISTRY_PUBLIC),
        "source": {
            "outer_path": str(SOURCE_OUTER), "outer_sha256": file_sha(SOURCE_OUTER),
            "inner_path": str(snapshot["inner_path"]),
            "inner_sha256": file_sha(snapshot["inner_path"]),
            "frontier_path": str(snapshot["frontier_path"]),
            "frontier_sha256": file_sha(snapshot["frontier_path"]),
            "cache_path": str(snapshot["cache_path"]),
            "cache_sha256": file_sha(snapshot["cache_path"]),
            "cache_id": snapshot["cache"].descriptor["cache_id"],
        },
        "cache": {"path": str(Path(target_cache_path).resolve()),
                  "cache_id": target_cache.descriptor["cache_id"],
                  "initial_factors": len(target_cache.document["factors"]),
                  "initial_classifications": len(target_cache.document["classifications"])},
    }
    document["digest"] = digest(document)
    return document


def validate_manifest(document, *, refresh_source=True):
    exact_keys(document, {"schema", "adapter_sha256", "core_sha256",
                           "v2_driver_sha256", "mode", "case", "roots",
                           "baseline", "registry_sha256", "registry", "source",
                           "cache", "digest"}, "production manifest keys mismatch")
    require(document["schema"] == SCHEMA, "manifest schema mismatch")
    require(document["adapter_sha256"] == ADAPTER_SHA256, "production adapter changed")
    require(document["core_sha256"] == CORE_SHA256, "event core changed")
    require(document["v2_driver_sha256"] == V2_SHA256, "v2 driver changed")
    require(document["mode"] == "production-v2", "manifest mode mismatch")
    require(document["case"] == production_case(), "production case mismatch")
    require(document["registry_sha256"] == multi.REGISTRY_SHA256 and
            document["registry"] == list(multi.REGISTRY_PUBLIC),
            "exact-prune registry changed")
    require(document["baseline"] == {"visits": 197, "prunes": 0, "solutions": []},
            "source baseline mismatch")
    exact_keys(document["source"], {"outer_path", "outer_sha256", "inner_path",
                                    "inner_sha256", "frontier_path",
                                    "frontier_sha256", "cache_path", "cache_sha256",
                                    "cache_id"}, "source binding keys mismatch")
    exact_keys(document["cache"], {"path", "cache_id", "initial_factors",
                                   "initial_classifications"},
               "cache binding keys mismatch")
    require(Path(document["source"]["outer_path"]) == SOURCE_OUTER,
            "wrong source outer path")
    for key in ("outer", "inner", "frontier", "cache"):
        path = Path(document["source"][f"{key}_path"])
        ensure_regular(path, f"source {key}")
        require(file_sha(path) == document["source"][f"{key}_sha256"],
                f"source {key} changed")
    target_path = Path(document["cache"]["path"])
    require(target_path.is_absolute() and
            target_path != Path(document["source"]["cache_path"]),
            "target cache path is unsafe")
    ensure_regular(target_path, "target cache")
    require(document["digest"] == digest({key: value for key, value in document.items()
                                           if key != "digest"}),
            "manifest digest mismatch")
    for item in document["roots"]:
        core.validate_work(item)
        require(item["kind"] == "state" and not item["state"]["count_visit"],
                "production root visit convention changed")
    if refresh_source:
        snapshot = source_snapshot()
        require(document["roots"] == snapshot["roots"],
                "production roots do not exactly match source frontier")
        require(document["source"]["cache_id"] == snapshot["cache"].descriptor["cache_id"],
                "source cache identity changed")


def validate_operation(document, sequence, previous, before, runtime):
    exact_keys(document, {"schema", "sequence", "previous_digest", "before",
                           "replacement", "outcome", "visit_delta", "prune_delta",
                           "solutions", "exact_events", "digest"},
               "operation keys mismatch")
    require(document["schema"] == core.OP_SCHEMA and document["sequence"] == sequence,
            "operation sequence/schema mismatch")
    require(document["previous_digest"] == previous, "operation chain mismatch")
    require(document["before"] == before, "operation work head mismatch")
    expected = derive_at(before, runtime, sequence)
    for key, value in expected.items():
        require(document[key] == value, f"operation replay mismatch: {key}")
    require(document["digest"] == digest({key: value for key, value in document.items()
                                          if key != "digest"}),
            "operation digest mismatch")


def load(path, *, refresh_source=True):
    path = Path(path).resolve()
    require(not path.is_symlink() and path.is_dir(),
            "event log is not a real directory")
    manifest_path, operations_path = path / "manifest.json", path / "operations"
    ensure_regular(manifest_path, "event manifest")
    require(not operations_path.is_symlink() and operations_path.is_dir(),
            "operations path is not a real directory")
    with open(manifest_path, encoding="ascii") as stream:
        manifest = json.load(stream)
    validate_manifest(manifest, refresh_source=refresh_source)
    cache = base.make_cache(manifest["cache"]["path"], manifest["cache"]["cache_id"])
    runtime = ProductionRuntime(manifest["case"], cache)
    work, previous = deepcopy(manifest["roots"]), manifest["digest"]
    totals, operations, exact_events = deepcopy(manifest["baseline"]), [], []
    for sequence, operation_path in enumerate(core.operation_paths(path)):
        with open(operation_path, encoding="ascii") as stream:
            document = json.load(stream)
        require(operation_path.name == core.op_name(sequence, document.get("digest", "")),
                "operation filename mismatch")
        require(work, "operation follows exhausted search")
        validate_operation(document, sequence, previous, work[0], runtime)
        work = core.apply_result(work, document)
        totals["visits"] += document["visit_delta"]
        totals["prunes"] += document["prune_delta"]
        totals["solutions"] = sorted(set(totals["solutions"]) |
                                      set(document["solutions"]))
        exact_events.extend(document["exact_events"])
        previous = document["digest"]
        operations.append(document)
    return {"path": path, "manifest": manifest, "runtime": runtime,
            "cache": cache, "work": work, "totals": totals,
            "head_digest": previous, "operations": operations,
            "exact_events": exact_events}


def publish_initial(path, manifest):
    # Caller holds every source lock and has just rederived the roots.
    validate_manifest(manifest, refresh_source=False)
    path = Path(path).resolve()
    require(not path.exists(), "event log already exists")
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = Path(tempfile.mkdtemp(prefix=f".{path.name}.init-", dir=path.parent))
    try:
        (temporary / "operations").mkdir()
        core.write_exclusive(temporary / "manifest.json", manifest)
        core.fsync_directory(temporary / "operations")
        core.fsync_directory(temporary)
        os.replace(temporary, path)
        core.fsync_directory(path.parent)
    finally:
        if temporary.exists():
            shutil.rmtree(temporary)


def refresh_locked_snapshot(snapshot):
    """Reload every source while its cooperating writer lock is held."""
    outer = multi.runtime.read_outer(SOURCE_OUTER)
    require(Path(outer["inner_descriptor_path"]) == snapshot["inner_path"],
            "source inner path changed")
    inner = base.read_descriptor(snapshot["inner_path"])
    require(Path(inner["checkpoint_path"]) == snapshot["frontier_path"]
            and Path(inner["cache_path"]) == snapshot["cache_path"],
            "source data path changed")
    checkpoint = manager.load_checkpoint(snapshot["frontier_path"])
    multi.validate_checkpoint(checkpoint)
    snapshot["cache"].document = snapshot["cache"]._load()
    require(len(checkpoint["pending"]) == 186 and checkpoint["completed_tasks"] == 0
            and checkpoint["enumerator_visits"] == 197
            and checkpoint["support_prunes"] == 0
            and checkpoint["solutions"] == []
            and checkpoint["exact_prune_events"] == [],
            "locked source baseline changed")
    snapshot.update(outer=outer, inner=inner, checkpoint=checkpoint,
                    roots=[convert_root(state) for state in checkpoint["pending"]])
    return snapshot


def clone_cache_with_source_locked(source, target):
    source_document, target_document = source._load(), target._load()
    target_document["factors"] = deepcopy(source_document["factors"])
    target_document["classifications"] = deepcopy(source_document["classifications"])
    base.cache_module.atomic_write(target.path, target_document)
    cloned = base.make_cache(target.path, target.document["cache_id"])
    require(cloned.document["factors"] == source_document["factors"]
            and cloned.document["classifications"] == source_document["classifications"],
            "cache maps changed during locked clone")
    return cloned


def initialise(path, target_cache_path, *, _source_guard=None,
               _publisher=publish_initial, _cache_factory=base.make_cache):
    path, target_cache_path = Path(path).resolve(), Path(target_cache_path).resolve()
    require(path != target_cache_path and target_cache_path != SOURCE_OUTER,
            "initialisation paths collide")
    cache_initialisation_lock = Path(f"{target_cache_path}.event-initialise")
    snapshot = source_snapshot()
    locks = (path, cache_initialisation_lock, SOURCE_OUTER, snapshot["inner_path"],
             snapshot["frontier_path"], snapshot["cache_path"])
    with base.exclusive_checkpoints(locks):
        require(not path.exists(), "event log already exists")
        require(not target_cache_path.exists(), "target cache already exists")
        snapshot = refresh_locked_snapshot(snapshot)
        source_paths = (SOURCE_OUTER, snapshot["inner_path"],
                        snapshot["frontier_path"], snapshot["cache_path"])
        source_before = {source_path: source_path.read_bytes()
                         for source_path in source_paths}
        try:
            target_cache = _cache_factory(target_cache_path)
            target_cache = clone_cache_with_source_locked(snapshot["cache"], target_cache)
            unchanged = all(source_path.read_bytes() == value
                            for source_path, value in source_before.items())
            if _source_guard is not None:
                unchanged = unchanged and bool(_source_guard())
            require(unchanged, "source artefact changed before publication")
            _publisher(path, manifest_document(snapshot, target_cache_path, target_cache))
            require(all(source_path.read_bytes() == value
                        for source_path, value in source_before.items()),
                    "source artefact changed during publication")
        except Exception:
            # Destinations were absent under these locks, so any visible output
            # belongs to this failed attempt, including write-then-fsync errors.
            if path.exists():
                shutil.rmtree(path)
            if target_cache_path.exists():
                target_cache_path.unlink()
            raise
    return load(path)


def run(path, max_operations, memory_mib, wall_seconds=None, crash_at=None):
    require(type(max_operations) is int and max_operations > 0,
            "operation limit must be positive")
    require(crash_at in (None, "before_publish", "after_publish"),
            "bad crash point")
    if wall_seconds is not None:
        require(wall_seconds > 0, "wall-clock limit must be positive")
    manager.install_memory_guard(memory_mib)
    stop = Event()

    def timeout_guard():
        if not stop.wait(wall_seconds):
            os.write(2, (f"wall-clock limit reached after {wall_seconds:g}s; "
                         "event head remains recoverable\n").encode())
            manager.terminate_pari()
            os._exit(124)

    timer = None
    if wall_seconds is not None:
        timer = Thread(target=timeout_guard, daemon=True,
                       name="event-dfs-wall-clock")
        timer.start()
    try:
        with core.exclusive(path):
            state = load(path)
            for index in range(max_operations):
                if not state["work"]:
                    break
                sequence = len(state["operations"])
                result = derive_at(state["work"][0], state["runtime"], sequence)
                document = core.operation_document(
                    sequence, state["head_digest"], state["work"][0], result)
                core.append_document(
                    state, document, crash_at=crash_at if index == 0 else None)
                state["work"] = core.apply_result(state["work"], result)
                state["head_digest"] = document["digest"]
                state["operations"].append(document)
                state["totals"]["visits"] += document["visit_delta"]
                state["totals"]["prunes"] += document["prune_delta"]
                state["totals"]["solutions"] = sorted(
                    set(state["totals"]["solutions"]) | set(document["solutions"]))
            recovered = load(path, refresh_source=False)
            require(recovered["head_digest"] == state["head_digest"],
                    "batch replay mismatch")
            return recovered
    finally:
        stop.set()
        if timer is not None:
            timer.join()


def status(state):
    return {
        "pending_work_items": len(state["work"]),
        "operations": len(state["operations"]),
        "visits": state["totals"]["visits"],
        "prunes": state["totals"]["prunes"],
        "exact_prune_events": len(state["exact_events"]),
        "solutions": state["totals"]["solutions"],
        "cache_id": state["cache"].descriptor["cache_id"],
        "cached_factors": len(state["cache"].document["factors"]),
        "cached_classifications": len(state["cache"].document["classifications"]),
        "complete": not state["work"],
    }


def selftest():
    # The pinned core owns exhaustive bounded outcome and crash qualification.
    core.selftest()
    snapshot = source_snapshot()
    source_paths = (SOURCE_OUTER, snapshot["inner_path"], snapshot["frontier_path"],
                    snapshot["cache_path"])
    before = {path: path.read_bytes() for path in source_paths}
    with tempfile.TemporaryDirectory() as temporary_name:
        root = Path(temporary_name)

        def cache_then_fail(path):
            base.make_cache(path)
            raise OSError("injected cache post-write fsync failure")

        try:
            initialise(root / "cache-failed-events", root / "cache-failed.json",
                       _cache_factory=cache_then_fail)
        except OSError as error:
            require("cache post-write" in str(error), "wrong cache boundary failure")
        else:
            raise AssertionError("cache post-write failure did not fire")
        require(not (root / "cache-failed-events").exists()
                and not (root / "cache-failed.json").exists(),
                "cache post-write failure left an output")

        def publish_then_fail(path, manifest):
            publish_initial(path, manifest)
            raise OSError("injected log post-rename fsync failure")

        try:
            initialise(root / "publish-failed-events", root / "publish-failed-cache.json",
                       _publisher=publish_then_fail)
        except OSError as error:
            require("log post-rename" in str(error), "wrong log boundary failure")
        else:
            raise AssertionError("log post-rename failure did not fire")
        require(not (root / "publish-failed-events").exists()
                and not (root / "publish-failed-cache.json").exists(),
                "log post-rename failure left an output")

        try:
            initialise(root / "guard-failed-events", root / "guard-failed-cache.json",
                       _source_guard=lambda: False)
        except ValueError as error:
            require("before publication" in str(error),
                    "wrong injected source-change failure")
        else:
            raise AssertionError("injected source change did not block publication")
        require(not (root / "guard-failed-events").exists()
                and not (root / "guard-failed-cache.json").exists(),
                "source-change failure left a published output")

        state = initialise(root / "events", root / "cache.json")
        report = status(state)
        require(report["pending_work_items"] == 186 and report["operations"] == 0
                and report["visits"] == 197 and report["prunes"] == 0
                and report["cached_factors"] == 26
                and report["cached_classifications"] == 1290,
                "temporary production clone status mismatch")
        require(state["cache"].descriptor["cache_id"]
                != snapshot["cache"].descriptor["cache_id"],
                "production cache identity was reused")
        require(state["cache"].document["factors"] == snapshot["cache"].document["factors"]
                and state["cache"].document["classifications"]
                == snapshot["cache"].document["classifications"],
                "production cache clone changed content")
        require(state["runtime"].functions["certified_factors"] is
                state["runtime"].functions["upper_bound"].__globals__["certified_factors"],
                "retained generic helper bypasses production factor binding")

        manifest_path = state["path"] / "manifest.json"
        saved = manifest_path.read_bytes()
        manifest_path.unlink()
        manifest_path.symlink_to(SOURCE_OUTER)
        try:
            load(state["path"], refresh_source=False)
        except ValueError:
            pass
        else:
            raise AssertionError("symlinked manifest accepted")
        manifest_path.unlink()
        manifest_path.write_bytes(saved)

        operations_path = state["path"] / "operations"
        operations_path.rename(state["path"] / "real-operations")
        operations_path.symlink_to(state["path"] / "real-operations",
                                   target_is_directory=True)
        try:
            load(state["path"], refresh_source=False)
        except ValueError:
            pass
        else:
            raise AssertionError("symlinked operations directory accepted")
        operations_path.unlink()
        (state["path"] / "real-operations").rename(operations_path)

        with core.exclusive(state["path"]):
            try:
                with core.exclusive(state["path"]):
                    raise AssertionError("nested event-log lock unexpectedly entered")
            except RuntimeError as error:
                require("already in use" in str(error), "wrong lock-contention failure")

        init_lock = Path(f"{root / 'locked-cache.json'}.event-initialise")
        with base.exclusive_checkpoints((root / "locked-events", init_lock)):
            try:
                initialise(root / "locked-events", root / "locked-cache.json")
            except RuntimeError:
                pass
            else:
                raise AssertionError("initialisation lock contention was ignored")
        require(not (root / "locked-events").exists()
                and not (root / "locked-cache.json").exists(),
                "lock-contention failure published an artefact")

        try:
            state["runtime"].factors(next(iter(multi.BY_DENOMINATOR)))
        except ArithmeticError:
            pass
        else:
            raise AssertionError("registered target reached factorisation")

        # A cache write may survive a processor failure without advancing work.
        head_before = state["head_digest"]
        require(state["cache"].factors(8051) == ((83, 1), (97, 1)),
                "cache-before-operation test factorisation failed")
        cached_reload = load(state["path"], refresh_source=False)
        require(cached_reload["head_digest"] == head_before
                and len(cached_reload["operations"]) == 0
                and "8051" in cached_reload["cache"].document["factors"],
                "cache-before-operation interruption changed coverage")

        # Qualify all three exact targets through derive and operation replay,
        # without advancing any actual frontier root.
        exact_cases = (
            (multi.runtime.cert1, multi.REGISTRY[0]),
            (multi.runtime.cert2, multi.REGISTRY[1]),
            (multi.cert3, multi.REGISTRY[2]),
        )
        for sequence, (certificate, entry) in enumerate(exact_cases, 41):
            require(certificate.PREFIX[0] == 5, "certificate fixed prefix changed")
            rows = tuple(certificate.PREFIX[1:])
            synthetic = core.encode_state(
                Fraction(certificate.RESIDUAL_NUMERATOR,
                         certificate.RESIDUAL_DENOMINATOR),
                entry["maximum_budget"], rows[-1], {5}, rows, False)
            work = core.state_work(synthetic)
            result = derive_at(work, state["runtime"], sequence)
            require(result["outcome"]["kind"] == "pruned"
                    and result["prune_delta"] == 1
                    and len(result["exact_events"]) == 1,
                    f"exact target did not derive a linked prune: {entry['id']}")
            document = core.operation_document(sequence, "0" * 64, work, result)
            validate_operation(document, sequence, "0" * 64, work,
                               state["runtime"])
            tampered = deepcopy(document)
            tampered["exact_events"][0]["budget"] -= 1
            tampered["digest"] = digest({key: value for key, value in tampered.items()
                                         if key != "digest"})
            try:
                validate_operation(tampered, sequence, "0" * 64, work,
                                   state["runtime"])
            except ValueError:
                pass
            else:
                raise AssertionError("tampered exact-prune operation accepted")

        processor = state["runtime"].operation_pruner.inner
        state["runtime"].operation_pruner.inner = lambda *_args: (_ for _ in ()).throw(
            RuntimeError("injected processor failure"))
        try:
            derive_at(work, state["runtime"], 99)
        except RuntimeError as error:
            require("processor failure" in str(error), "wrong processor failure")
        else:
            raise AssertionError("injected processor failure did not fire")
        finally:
            state["runtime"].operation_pruner.inner = processor
        require(not core.operation_paths(state["path"]),
                "processor failure advanced the operation log")

        factor_fallback = state["cache"].factor_fallback
        state["cache"].factor_fallback = lambda _value: (_ for _ in ()).throw(
            RuntimeError("injected PARI failure"))
        try:
            state["cache"].factors(18446744073709551629)
        except RuntimeError as error:
            require("PARI failure" in str(error), "wrong PARI failure")
        else:
            raise AssertionError("injected PARI failure did not fire")
        finally:
            state["cache"].factor_fallback = factor_fallback
        require(state["head_digest"] == head_before
                and not core.operation_paths(state["path"]),
                "PARI failure advanced the operation log")

        # Exercise every publication boundary and non-overwriting behaviour on
        # a disposable production manifest with a deterministic fake processor.
        fake_result = core.operation_result([], {"kind": "fault-test"})
        fake_document = core.operation_document(
            0, state["manifest"]["digest"], state["work"][0], fake_result)
        try:
            core.append_document(state, fake_document, crash_at="before_publish")
        except RuntimeError as error:
            require("pre-publication" in str(error), "wrong pre-publication failure")
        else:
            raise AssertionError("pre-publication failure did not fire")
        require(not core.operation_paths(state["path"]),
                "pre-publication failure advanced the log")

        unserialisable = dict(fake_document)
        unserialisable["outcome"] = {"kind": object()}
        try:
            core.append_document(state, unserialisable)
        except TypeError:
            pass
        else:
            raise AssertionError("serialisation failure did not fire")
        require(not core.operation_paths(state["path"]),
                "serialisation failure advanced the log")

        try:
            core.append_document(state, fake_document, crash_at="after_publish")
        except RuntimeError as error:
            require("post-publication" in str(error), "wrong post-publication failure")
        else:
            raise AssertionError("post-publication failure did not fire")
        require(len(core.operation_paths(state["path"])) == 1,
                "published operation was not recovered")
        try:
            core.append_document(state, fake_document)
        except FileExistsError:
            pass
        else:
            raise AssertionError("operation overwrite was accepted")

    require(all(path.read_bytes() == value for path, value in before.items()),
            "self-test changed source artefact")
    print("production v2 event-DFS adapter self-test passed")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "status", "run", "selftest"))
    parser.add_argument("event_log", nargs="?")
    parser.add_argument("--cache")
    parser.add_argument("--max-operations", type=int)
    parser.add_argument("--memory-mib", type=int, default=2048)
    parser.add_argument("--wall-seconds", type=float)
    arguments = parser.parse_args()
    try:
        if arguments.action == "selftest":
            selftest()
            return
        if arguments.event_log is None:
            parser.error("event-log path is required")
        if arguments.action == "init":
            if arguments.cache is None:
                parser.error("init requires --cache")
            state = initialise(arguments.event_log, arguments.cache)
        elif arguments.action == "status":
            state = load(arguments.event_log)
        else:
            if arguments.max_operations is None:
                parser.error("run requires an explicit --max-operations")
            state = run(arguments.event_log, arguments.max_operations,
                        arguments.memory_mib, arguments.wall_seconds)
        print(json.dumps(status(state), sort_keys=True))
    finally:
        manager.support.PARI.close()


if __name__ == "__main__":
    main()
