#!/usr/bin/env python3
"""Fixture-only bounded v3 suffix runner for an independent a=55 branch.

The immutable branch prefix is never modified. A continuation uses a new
cache, compressed suffix store, and audited external-head journal. The
semantic cursor is reconstructed from the logs, so it commits with the same
durable transition as each operation batch. No production CLI is exposed.
"""

from argparse import ArgumentParser
from contextlib import contextmanager
from copy import deepcopy
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import shutil
import stat
import tempfile
from threading import Event, RLock, Thread
from time import monotonic, sleep
from fcntl import LOCK_EX, LOCK_NB, LOCK_SH, LOCK_UN, flock

DIRECTORY = Path(__file__).resolve().parent
BRANCH_PATH = DIRECTORY / "erdos1052-a55-independent-v3-branch.py"
BRANCH_SHA256 = "ef3f9064767a0e96cc6f0619bd3d8c7b98d99930bf9ae10625ccc1ca8d2f9774"
HANDOFF_PATH = DIRECTORY / "erdos1052-a55-persistent-segment-handoff.py"
HANDOFF_SHA256 = "cb4b0af71e465a644d7bf4912a948f719a265ff72bf01882efbe3e70558c4c9e"
SCHEMA = "erdos1052-a55-independent-v3-suffix-runner-v1"
GENESIS_SCHEMA = "erdos1052-a55-independent-v3-suffix-genesis-v1"
SCOPE = "erdos1052-a55-independent-v3-suffix-v1"
MAX_RUNNER_BYTES = 192 * 1024 * 1024
MAX_CACHE_BYTES = 64 * 1024 * 1024
MAX_BATCH_BYTES = 16 * 1024 * 1024
MAX_BATCH_OPERATIONS = 128
MIN_FREE_BYTES = 1024 * 1024 * 1024
BRANCH_VALIDATION_LOCK = RLock()


class RunnerError(ValueError):
    pass


def require(condition, message, error=RunnerError):
    if not condition:
        raise error(message)


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def digest(value):
    return sha256(canonical_bytes(value)).hexdigest()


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


branch = load_module("erdos1052_independent_suffix_branch",
                     BRANCH_PATH, BRANCH_SHA256)
handoff = load_module("erdos1052_independent_suffix_handoff",
                      HANDOFF_PATH, HANDOFF_SHA256)
v3, segment = branch.v3, branch.segment


def signed(document):
    result = deepcopy(document)
    result["digest"] = digest(result)
    return result


def valid_digest(value):
    return isinstance(value, str) and len(value) == 64 and all(
        character in "0123456789abcdef" for character in value)


def write_exclusive(path, document):
    data = canonical_bytes(document) + b"\n"
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        os.write(descriptor, data)
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def fsync_directory(path):
    descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def tree_bytes(root):
    total = 0
    for path in Path(root).rglob("*"):
        require(not path.is_symlink(), "runner contains a symlink")
        if path.is_file():
            total += path.stat().st_size
    return total


def check_resources(root, additional=0):
    require(type(additional) is int and additional >= 0,
            "invalid projected runner bytes")
    require(tree_bytes(root) + additional <= MAX_RUNNER_BYTES,
            "runner byte quota would be crossed")
    require(shutil.disk_usage(root).free - additional >= MIN_FREE_BYTES,
            "runner free-space reserve would be crossed")


def initial_state(origin):
    return {"work": deepcopy(origin["roots"]),
            "totals": deepcopy(origin["baseline"]), "events": [],
            "head": origin["legacy_manifest_digest"], "operation_count": 0}


def apply_derived(state, document, result):
    state["work"] = v3.core.apply_result(state["work"], result)
    state["totals"]["visits"] += document["visit_delta"]
    state["totals"]["prunes"] += document["prune_delta"]
    state["totals"]["solutions"] = sorted(
        set(state["totals"]["solutions"]) | set(document["solutions"]))
    state["events"].extend(deepcopy(document["exact_events"]))
    state["head"] = document["digest"]
    state["operation_count"] += 1
    return state


def cache_maps_digest(document):
    return digest({"factors": document["factors"],
                   "classifications": document["classifications"]})


def install_cache_limits(cache, runner_root):
    original = cache._merge
    def bounded_merge(section, key, entry):
        current = cache._load()
        existing = current[section].get(key)
        require(existing is None or existing == entry,
                f"conflicting {section} cache result")
        if existing is None:
            candidate = deepcopy(current)
            candidate[section][key] = entry
            projected = len(canonical_bytes(candidate)) + 128
            require(projected <= MAX_CACHE_BYTES,
                    "runner cache byte quota would be crossed")
            check_resources(runner_root,
                            max(0, projected - cache.path.stat().st_size))
        return original(section, key, entry)
    cache._merge = bounded_merge
    return cache


def genesis_document(runner_id, branch_result):
    descriptor, origin = branch_result["branch"], branch_result["origin"]
    return signed({
        "schema": GENESIS_SCHEMA, "runner_id": runner_id,
        "branch_path": str(Path(branch_result["path"]).resolve()),
        "branch_id": descriptor["branch_id"],
        "branch_digest": descriptor["digest"],
        "origin_digest": origin["digest"],
        "branch_state_sha256": descriptor["semantic_state_sha256"],
        "origin_operation_count": origin["operation_count"],
        "origin_operation_head": origin["operation_head"],
        "lineage": "independent-no-merge",
        "coverage_claim": "this-branch-only",
        "v3_adapter_sha256": branch.V3_SHA256,
        "branch_module_sha256": BRANCH_SHA256,
        "handoff_module_sha256": HANDOFF_SHA256,
    })


def descriptor_document(runner_id, genesis, cache, store_manifest, control):
    return signed({
        "schema": SCHEMA, "runner_id": runner_id,
        "genesis_digest": genesis["digest"],
        "branch_path": genesis["branch_path"],
        "branch_id": genesis["branch_id"],
        "branch_digest": genesis["branch_digest"],
        "origin_digest": genesis["origin_digest"],
        "cache_id": cache.descriptor["cache_id"],
        "initial_cache_maps_sha256": cache_maps_digest(cache.document),
        "store_manifest_digest": store_manifest["digest"],
        "handoff_id": control["handoff_id"],
        "initial_control_digest": control["digest"],
        "lineage": "independent-no-merge",
        "coverage_claim": "this-branch-only", "merge_supported": False,
        "limits": {"max_runner_bytes": MAX_RUNNER_BYTES,
                   "max_cache_bytes": MAX_CACHE_BYTES,
                   "max_batch_bytes": MAX_BATCH_BYTES,
                   "max_batch_operations": MAX_BATCH_OPERATIONS,
                   "min_free_bytes": MIN_FREE_BYTES},
    })


@contextmanager
def runner_lock(path, shared=False):
    root = Path(path).resolve()
    flags = os.O_RDONLY | os.O_CLOEXEC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    descriptor = os.open(root / ".lock", flags)
    try:
        require(stat.S_ISREG(os.fstat(descriptor).st_mode),
                "runner lock is unsafe")
        try:
            flock(descriptor, (LOCK_SH if shared else LOCK_EX) |
                  (0 if shared else LOCK_NB))
        except BlockingIOError as error:
            raise RunnerError("another runner writer holds the lock") from error
        yield
    finally:
        flock(descriptor, LOCK_UN)
        os.close(descriptor)


def read_control(control_path, reconcile=False):
    if reconcile:
        return handoff.reconcile(control_path)
    with handoff.shared_control(control_path) as handle:
        return handoff.read_control(handle)


def validate_bound_branch(path):
    with BRANCH_VALIDATION_LOCK:
        path = Path(path).resolve()
        origin_path = path / "origin.json"
        require(stat.S_ISREG(os.lstat(origin_path).st_mode),
                "branch origin is unsafe")
        origin = branch.semantic.read_canonical(
            origin_path, "runner branch origin")
        legacy_path = Path(origin.get("legacy_path", "")).resolve()
        old = branch.LEGACY_PATH
        try:
            branch.LEGACY_PATH = legacy_path
            return branch.validate_branch(path)
        finally:
            branch.LEGACY_PATH = old


def validate_descriptor(root):
    root = Path(root).resolve()
    require(stat.S_ISDIR(os.lstat(root).st_mode), "runner path is unsafe")
    expected = {"runner.json", ".lock", "cache.json", "cache.json.lock",
                "store", "control"}
    require({path.name for path in root.iterdir()} == expected,
            "runner entries mismatch")
    for name in ("runner.json", ".lock", "cache.json", "cache.json.lock"):
        require(stat.S_ISREG(os.lstat(root / name).st_mode),
                f"runner entry is unsafe: {name}")
    require(stat.S_ISDIR(os.lstat(root / "store").st_mode)
            and stat.S_ISDIR(os.lstat(root / "control").st_mode),
            "runner store or control is unsafe")
    document = branch.semantic.read_canonical(root / "runner.json",
                                              "runner descriptor")
    keys = {"schema", "runner_id", "genesis_digest", "branch_path",
            "branch_id", "branch_digest", "origin_digest", "cache_id",
            "initial_cache_maps_sha256", "store_manifest_digest",
            "handoff_id", "initial_control_digest", "lineage",
            "coverage_claim", "merge_supported", "limits", "digest"}
    require(set(document) == keys, "runner descriptor keys mismatch")
    require(document["digest"] == digest({
        key: value for key, value in document.items() if key != "digest"
    }), "runner descriptor digest mismatch")
    require(document["schema"] == SCHEMA and document["lineage"] ==
            "independent-no-merge" and document["coverage_claim"] ==
            "this-branch-only" and document["merge_supported"] is False,
            "runner policy changed")
    require(document["limits"] == {
        "max_runner_bytes": MAX_RUNNER_BYTES,
        "max_cache_bytes": MAX_CACHE_BYTES,
        "max_batch_bytes": MAX_BATCH_BYTES,
        "max_batch_operations": MAX_BATCH_OPERATIONS,
        "min_free_bytes": MIN_FREE_BYTES}, "runner limits changed")
    for key in ("genesis_digest", "branch_digest", "origin_digest",
                "initial_cache_maps_sha256", "store_manifest_digest",
                "initial_control_digest"):
        require(valid_digest(document[key]), f"invalid runner digest: {key}")
    require(isinstance(document["runner_id"], str)
            and len(document["runner_id"]) == 32,
            "invalid runner identifier")
    branch_result = validate_bound_branch(document["branch_path"])
    branch_result["path"] = Path(document["branch_path"])
    require(document["branch_id"] == branch_result["branch"]["branch_id"]
            and document["branch_digest"] == branch_result["branch"]["digest"]
            and document["origin_digest"] == branch_result["origin"]["digest"],
            "runner branch binding changed")
    cache = v3.v2.base.make_cache(root / "cache.json", document["cache_id"])
    require((root / "cache.json").stat().st_size <= MAX_CACHE_BYTES,
            "runner cache exceeds its quota")
    for section in ("factors", "classifications"):
        for key, value in branch_result["cache"].document[section].items():
            require(cache.document[section].get(key) == value,
                    "runner cache lost or changed an origin entry")
    require(document["initial_cache_maps_sha256"] ==
            cache_maps_digest(branch_result["cache"].document),
            "runner initial cache binding changed")
    manifest = segment.load_manifest(root / "store")
    require(manifest["digest"] == document["store_manifest_digest"]
            and manifest["scope"] == SCOPE
            and manifest["operation_schema"] == v3.core.OP_SCHEMA,
            "runner suffix store changed")
    genesis = manifest["genesis"]["predecessor"]
    genesis_keys = {"schema", "runner_id", "branch_path", "branch_id",
                    "branch_digest", "origin_digest", "branch_state_sha256",
                    "origin_operation_count", "origin_operation_head",
                    "lineage", "coverage_claim", "v3_adapter_sha256",
                    "branch_module_sha256", "handoff_module_sha256", "digest"}
    require(set(genesis) == genesis_keys and genesis["digest"] == digest({
        key: value for key, value in genesis.items() if key != "digest"
    }), "runner genesis framing or digest changed")
    require(genesis["digest"] == document["genesis_digest"]
            and genesis["runner_id"] == document["runner_id"]
            and genesis["branch_path"] == document["branch_path"]
            and genesis["branch_id"] == document["branch_id"]
            and genesis["branch_digest"] == document["branch_digest"]
            and genesis["origin_digest"] == document["origin_digest"]
            and genesis["branch_state_sha256"] ==
            branch_result["branch"]["semantic_state_sha256"]
            and genesis["origin_operation_count"] ==
            branch_result["origin"]["operation_count"]
            and genesis["origin_operation_head"] ==
            branch_result["origin"]["operation_head"]
            and genesis["lineage"] == "independent-no-merge"
            and genesis["coverage_claim"] == "this-branch-only"
            and genesis["v3_adapter_sha256"] == branch.V3_SHA256
            and genesis["branch_module_sha256"] == BRANCH_SHA256
            and genesis["handoff_module_sha256"] == HANDOFF_SHA256,
            "runner genesis changed")
    control = read_control(root / "control")
    boundary = {"schema": handoff.SEMANTIC_BOUNDARY_SCHEMA,
                "qualifier_sha256": handoff.SEMANTIC_SHA256,
                "operation_count": 0,
                "operation_head": branch_result["origin"]["operation_head"],
                "state_sha256": branch_result["branch"]["semantic_state_sha256"]}
    require(control["handoff_id"] == document["handoff_id"]
            and control["binding"]["manifest_digest"] == manifest["digest"]
            and control["binding"]["semantic_boundary"] == boundary,
            "runner external head binding changed")
    initial_head = {"segment_count": 0, "operation_count": 0,
                    "next_sequence": manifest["genesis"]["first_sequence"],
                    "last_operation_digest":
                    manifest["genesis"]["previous_operation_digest"],
                    "last_segment_digest": manifest["digest"]}
    initial_control = handoff.control_document(
        document["handoff_id"], control["binding"], 0, "committed",
        initial_head, None, None)
    require(initial_control["digest"] == document["initial_control_digest"],
            "runner initial external head binding changed")
    check_resources(root)
    return {"descriptor": document, "branch": branch_result, "cache": cache,
            "manifest": manifest, "control": control, "path": root}


def replay_runner(root, reconcile=False):
    validated = validate_descriptor(root)
    control = (read_control(validated["path"] / "control", True)
               if reconcile else validated["control"])
    cache = install_cache_limits(validated["cache"], validated["path"])
    origin = validated["branch"]["origin"]
    runtime = v3.v2.ProductionRuntime(origin["case"], cache)
    state = initial_state(origin)
    def apply(current, operation):
        return branch.apply_operation(current, operation, runtime)
    state, _ = segment.replay_store(
        Path(validated["descriptor"]["branch_path"]) / "store", state, apply,
        expected_head=validated["branch"]["branch"]["store_head"])
    require(digest(state) == validated["branch"]["branch"][
        "semantic_state_sha256"], "runner origin state changed")
    state, metadata = segment.replay_store(
        validated["path"] / "store", state, apply,
        expected_head=control["durable_head"])
    require(metadata["anchor_lag"] == 0
            and metadata["head"] == control["durable_head"],
            "runner suffix differs from external head")
    return validated, control, runtime, state, metadata


def create_fixture_runner(branch_path, runner_path):
    branch.verify_v3()
    runner_path = Path(runner_path).resolve()
    require(not runner_path.exists(), "runner destination exists")
    runner_path.mkdir(mode=0o700, parents=True)
    write_exclusive(runner_path / ".lock", {})
    branch_result = validate_bound_branch(branch_path)
    branch_result["path"] = Path(branch_path).resolve()
    runner_id = os.urandom(16).hex()
    cache = branch.clone_cache(branch_result["cache"].document,
                               runner_path / "cache.json")
    require((runner_path / "cache.json").stat().st_size <= MAX_CACHE_BYTES,
            "initial runner cache exceeds its quota")
    genesis = genesis_document(runner_id, branch_result)
    segment.create_store(
        runner_path / "store", scope=SCOPE,
        operation_schema=v3.core.OP_SCHEMA,
        first_sequence=branch_result["origin"]["operation_count"],
        previous_operation_digest=branch_result["origin"]["operation_head"],
        max_store_bytes=96 * 1024 * 1024,
        min_free_bytes=MIN_FREE_BYTES,
        max_segment_uncompressed_bytes=MAX_BATCH_BYTES,
        max_segment_compressed_bytes=MAX_BATCH_BYTES,
        max_operations_per_segment=MAX_BATCH_OPERATIONS,
        predecessor=genesis)
    manifest = segment.load_manifest(runner_path / "store")
    head = segment.scan_store(runner_path / "store")["head"]
    boundary = {"schema": handoff.SEMANTIC_BOUNDARY_SCHEMA,
                "qualifier_sha256": handoff.SEMANTIC_SHA256,
                "operation_count": 0,
                "operation_head": branch_result["origin"]["operation_head"],
                "state_sha256": branch_result["branch"]["semantic_state_sha256"]}
    binding = handoff.store_binding(runner_path / "store", manifest, boundary)
    control = handoff.control_document(
        os.urandom(16).hex(), binding, 0, "committed", head, None, None)
    handoff.create_control_directory(runner_path / "control", control,
                                     MIN_FREE_BYTES)
    descriptor = descriptor_document(runner_id, genesis, cache, manifest, control)
    write_exclusive(runner_path / "runner.json", descriptor)
    fsync_directory(runner_path)
    check_resources(runner_path)
    return replay_runner(runner_path)


def transition_matches(control, transition_id, generation, control_digest):
    transition = control["last_transition"]
    return (transition is not None
            and transition["transition_id"] == transition_id
            and transition["from_generation"] == generation
            and transition["from_control_digest"] == control_digest)


def requested_transition_id(descriptor, generation, control_digest,
                            max_operations):
    return digest({"schema": "erdos1052-a55-v3-suffix-request-v1",
                   "runner_id": descriptor["runner_id"],
                   "generation": generation,
                   "control_digest": control_digest,
                   "max_operations": max_operations})


def advance_fixture_runner(root, max_operations, *, transition_id,
                           expected_generation, expected_control_digest,
                           memory_mib=512, wall_seconds=30, crash_at=None,
                           crash_before_prepare=False):
    require(type(max_operations) is int
            and 0 < max_operations <= MAX_BATCH_OPERATIONS,
            "invalid operation limit")
    require(type(memory_mib) is int and 64 <= memory_mib <= 4096,
            "invalid memory limit")
    require(isinstance(wall_seconds, (int, float)) and wall_seconds > 0,
            "invalid wall-clock limit")
    with runner_lock(root):
        validated, control, runtime, state, _ = replay_runner(root, True)
        require(transition_id == requested_transition_id(
            validated["descriptor"], expected_generation,
            expected_control_digest, max_operations),
            "transition id does not bind the batch request")
        if transition_matches(control, transition_id, expected_generation,
                              expected_control_digest):
            return {"outcome": "already_committed", "control": control,
                    "state": state}
        require(control["generation"] == expected_generation
                and control["digest"] == expected_control_digest,
                "stale runner generation or control digest")
        v3.manager.install_memory_guard(memory_mib)
        stop, timed_out = Event(), Event()
        def wall_guard():
            if not stop.wait(wall_seconds):
                timed_out.set()
                v3.manager.terminate_pari()
        timer = Thread(target=wall_guard, daemon=True,
                       name="independent-v3-suffix-wall")
        timer.start()
        operations, started = [], monotonic()
        try:
            for _ in range(max_operations):
                if not state["work"] or timed_out.is_set() \
                        or monotonic() - started >= wall_seconds:
                    break
                sequence = state["operation_count"]
                result = v3.v2.derive_at(state["work"][0], runtime, sequence)
                require(not timed_out.is_set(),
                        "wall-clock limit reached during derivation", TimeoutError)
                document = v3.core.operation_document(
                    sequence, state["head"], state["work"][0], result)
                operations.append(document)
                apply_derived(state, document, result)
                require(len(canonical_bytes(operations)) <= MAX_BATCH_BYTES,
                        "operation batch byte quota would be crossed")
                check_resources(validated["path"])
            require(operations, "bounded batch produced no operation")
            if crash_before_prepare:
                raise OSError("injected crash before prepared control")
            result = handoff.append_storage_batch(
                validated["path"] / "control", operations,
                transition_id=transition_id,
                expected_generation=expected_generation,
                expected_control_digest=expected_control_digest,
                crash_at=crash_at)
        finally:
            stop.set()
            timer.join()
        checked, committed, _, replayed, _ = replay_runner(root, True)
        require(replayed["head"] == committed["durable_head"][
            "last_operation_digest"], "semantic cursor differs from durable head")
        require(checked["descriptor"]["runner_id"] ==
                validated["descriptor"]["runner_id"], "runner identity changed")
        return {"outcome": result["append_outcome"], "control": committed,
                "state": replayed, "operations": len(operations)}


def status(root):
    before = {path: path.read_bytes() for path in Path(root).rglob("*")
              if path.is_file()}
    with runner_lock(root, shared=True):
        validated, control, _, state, metadata = replay_runner(root)
    after = {path: path.read_bytes() for path in Path(root).rglob("*")
             if path.is_file()}
    require(before == after, "runner status changed a file")
    return {"runner_id": validated["descriptor"]["runner_id"],
            "generation": control["generation"],
            "suffix_operations": metadata["head"]["operation_count"],
            "total_operations": state["operation_count"],
            "pending_work_items": len(state["work"]),
            "totals": deepcopy(state["totals"]),
            "exact_events": len(state["events"]),
            "solutions": deepcopy(state["totals"]["solutions"]),
            "scope": "fixture-only-independent-branch"}


def expect_error(function, text):
    try:
        function()
    except (RunnerError, handoff.HandoffError, segment.StoreError,
            OSError, ValueError) as error:
        require(text in str(error), f"wrong error: {error}", AssertionError)
    else:
        raise AssertionError(f"expected error containing {text!r}")


def test_validation_lock(root):
    paths, expected = [], {}
    for index in (1, 2):
        path = root / f"validation-race-{index}"
        path.mkdir()
        legacy = (root / f"legacy-race-{index}").resolve()
        write_exclusive(path / "origin.json", {"legacy_path": str(legacy)})
        paths.append(path)
        expected[path.resolve()] = legacy
    original_validator, original_legacy = (
        branch.validate_branch, branch.LEGACY_PATH)
    observed, failures = {}, []
    def controlled(path):
        sleep(0.05)
        observed[Path(path).resolve()] = branch.LEGACY_PATH
        return {"path": Path(path).resolve()}
    def invoke(path):
        try:
            validate_bound_branch(path)
        except Exception as error:  # pragma: no cover - assertion evidence
            failures.append(error)
    try:
        branch.validate_branch = controlled
        threads = [Thread(target=invoke, args=(path,)) for path in paths]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        require(not failures and observed == expected,
                "branch validation lock did not isolate legacy origins")
        require(branch.LEGACY_PATH == original_legacy,
                "branch validation lock leaked the legacy origin")
        def raising(_path):
            raise RuntimeError("controlled validation failure")
        branch.validate_branch = raising
        try:
            validate_bound_branch(paths[0])
        except RuntimeError as error:
            require(str(error) == "controlled validation failure",
                    "wrong controlled validation failure")
        else:
            raise AssertionError("controlled validation did not fail")
        require(branch.LEGACY_PATH == original_legacy,
                "failed branch validation leaked the legacy origin")
    finally:
        branch.validate_branch = original_validator
        branch.LEGACY_PATH = original_legacy


def selftest():
    branch.verify_v3()
    with tempfile.TemporaryDirectory(
            prefix=".independent-suffix-selftest-", dir=DIRECTORY) as name:
        root = Path(name)
        prefix, runner = root / "branch", root / "runner"
        branch.create_fixture_branch(prefix, 17)
        _, initial, _, state, _ = create_fixture_runner(prefix, runner)
        require(state["operation_count"] == 17
                and initial["generation"] == 0, "runner origin mismatch")
        require(status(runner)["suffix_operations"] == 0,
                "new runner has a suffix")
        transition = requested_transition_id(
            validate_descriptor(runner)["descriptor"], 0, initial["digest"], 1)
        try:
            advance_fixture_runner(
                runner, 1, transition_id=transition,
                expected_generation=0, expected_control_digest=initial["digest"],
                crash_at="after_segment")
        except OSError:
            pass
        recovered = handoff.reconcile(runner / "control")
        require(recovered["generation"] == 1
                and recovered["durable_head"]["operation_count"] == 1,
                "runner did not recover a committed semantic operation")
        retry = advance_fixture_runner(
            runner, 1, transition_id=transition,
            expected_generation=0, expected_control_digest=initial["digest"])
        require(retry["outcome"] == "already_committed",
                "runner exact retry was not idempotent")
        after = status(runner)
        require(after["suffix_operations"] == 1
                and after["total_operations"] == 18,
                "runner cursor did not advance exactly once")
        committed = read_control(runner / "control")
        old_head = deepcopy(committed["durable_head"])
        descriptor = validate_descriptor(runner)["descriptor"]
        cache_path = runner / "cache.json"
        cache_before = cache_path.read_bytes()
        v3.v2.base.make_cache(cache_path, descriptor["cache_id"]).factors(15)
        require(cache_path.read_bytes() != cache_before,
                "cache-only lead test did not add an entry")
        require(read_control(runner / "control")["durable_head"] == old_head,
                "cache-only lead advanced the cursor")
        before_prepare_id = requested_transition_id(
            descriptor, committed["generation"], committed["digest"], 1)
        try:
            advance_fixture_runner(
                runner, 1, transition_id=before_prepare_id,
                expected_generation=committed["generation"],
                expected_control_digest=committed["digest"],
                crash_before_prepare=True)
        except OSError:
            pass
        require(handoff.reconcile(runner / "control")["durable_head"] == old_head,
                "pre-prepare interruption advanced the cursor")
        for point in ("after_prepare_replace", "after_prepare_fsync",
                      "after_commit_replace", "after_commit_fsync"):
            current = handoff.reconcile(runner / "control")
            descriptor = validate_descriptor(runner)["descriptor"]
            token = requested_transition_id(
                descriptor, current["generation"], current["digest"], 1)
            try:
                advance_fixture_runner(
                    runner, 1, transition_id=token,
                    expected_generation=current["generation"],
                    expected_control_digest=current["digest"], crash_at=point)
            except OSError:
                pass
            recovered = handoff.reconcile(runner / "control")
            require(recovered["generation"] == current["generation"] + 1,
                    f"runner did not recover {point}")
            exact = advance_fixture_runner(
                runner, 1, transition_id=token,
                expected_generation=current["generation"],
                expected_control_digest=current["digest"])
            require(exact["outcome"] == "already_committed",
                    f"runner retry failed for {point}")
        expect_error(lambda: advance_fixture_runner(
            runner, MAX_BATCH_OPERATIONS + 1,
            transition_id=sha256(b"oversized").hexdigest(),
            expected_generation=committed["generation"],
            expected_control_digest=committed["digest"]),
            "invalid operation limit")
        test_validation_lock(root)
        status(runner)
    print("independent v3 suffix runner fixture self-test: ok")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest",))
    arguments = parser.parse_args()
    if arguments.action == "selftest":
        selftest()
    v3.manager.support.PARI.close()


if __name__ == "__main__":
    main()

