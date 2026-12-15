#!/usr/bin/env python3
"""Fixture-only bridge from the certified 189-item frontier to v3/v4 logs.

The published 193-item branch and the immutable derived-frontier artefact are
inputs only.  This module reconstructs the source cursor, turns each of the
four certified deletions into an explicit hash-chained boundary event, and can
create a temporary independent suffix store with a fresh cache identity.

There is deliberately no production creation or search command.  ``selftest``
uses temporary directories, exercises both semantic versions, and proves
crash/retry behaviour without modifying a published checkpoint.
"""

from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import shutil
import stat
from subprocess import PIPE, TimeoutExpired, run
import sys
import tempfile
from threading import Event, Thread
from time import monotonic

from fcntl import LOCK_EX, LOCK_NB, LOCK_SH, LOCK_UN, flock


if sys.flags.optimize != 0:
    raise RuntimeError("certified-frontier bridge refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
MODULE_PATH = Path(__file__).resolve()
FRONTIER_PATH = (
    DIRECTORY / "checkpoints" / "a55-certified-derived-frontier-20261206-01.json"
)
FRONTIER_FILE_SHA256 = "5c46f586405fc0f1dbdc8a7f3682fb9b622b962b97396e9c4a24dfccd8e324cc"
FRONTIER_DIGEST = "f5614860eea1ca969d1e65777439503bc646dce6ddf9c1bc838fafc90f1cf6f8"
FRONTIER_MODULE_PATH = DIRECTORY / "erdos1052-a55-certified-derived-frontier.py"
FRONTIER_MODULE_SHA256 = "8edf6ea4135ed4661e5243675ce9bc965b4a39b6218eb1f3d8f973780fdb0bba"
BRANCH_MODULE_PATH = DIRECTORY / "erdos1052-a55-independent-v3-branch.py"
BRANCH_MODULE_SHA256 = "ef3f9064767a0e96cc6f0619bd3d8c7b98d99930bf9ae10625ccc1ca8d2f9774"
HANDOFF_PATH = DIRECTORY / "erdos1052-a55-persistent-segment-handoff.py"
HANDOFF_SHA256 = "cb4b0af71e465a644d7bf4912a948f719a265ff72bf01882efbe3e70558c4c9e"
V4_PATH = DIRECTORY / "erdos1052-a55-event-dfs-production-v4.py"
V4_SHA256 = "0934b07cf5ae0383edbb42b7636b5a1623f43021bb999517a951d12a32e06dfe"

BRANCH_ROOT = (
    DIRECTORY / "checkpoints" / "a55-independent-v3-branch-20261206-01" / "branch"
)
BRANCH_DESCRIPTOR_SHA256 = "c103e2341956b5aa2106e2c9cdd96972e6631a9227fc97b6c8b2b73c4a7b9291"
EXPECTED_SOURCE_ITEMS = 193
EXPECTED_DERIVED_ITEMS = 189
EXPECTED_REMOVAL_INDICES = (0, 36, 59, 96)

GENESIS_SCHEMA = "erdos1052-a55-certified-frontier-search-genesis-v1"
REMOVAL_EVENT_SCHEMA = "erdos1052-a55-certified-removal-event-v1"
RUNNER_SCHEMA = "erdos1052-a55-certified-frontier-runner-v1"
SCOPE_PREFIX = "erdos1052-a55-certified-frontier-suffix"
POLICY = "independent-no-merge-certified-boundary"

MAX_FRONTIER_BYTES = 8 * 1024 * 1024
MAX_GENESIS_BYTES = 32 * 1024 * 1024
MAX_EVENT_BYTES = 2 * 1024 * 1024
MAX_WORK_ITEM_BYTES = 2 * 1024 * 1024
MAX_CACHE_BYTES = 64 * 1024 * 1024
MAX_RUNNER_BYTES = 192 * 1024 * 1024
MAX_BATCH_BYTES = 16 * 1024 * 1024
MAX_BATCH_OPERATIONS = 128
MIN_FREE_BYTES = 1024 * 1024 * 1024
QUALIFIED_CACHE = None
QUALIFIED_CACHE_DIGEST = None
ENGINE_VERIFIED = {"v3": False, "v4": False}


class BridgeError(ValueError):
    pass


def require(condition, message, error=BridgeError):
    if not condition:
        raise error(message)


def canonical_bytes(value):
    try:
        return json.dumps(
            value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
            allow_nan=False,
        ).encode("ascii")
    except (TypeError, ValueError) as error:
        raise BridgeError(f"non-canonical value: {error}") from error


def digest(value):
    return sha256(canonical_bytes(value)).hexdigest()


def file_sha(path):
    value = sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def valid_digest(value):
    return isinstance(value, str) and len(value) == 64 and all(
        character in "0123456789abcdef" for character in value)


def load_module(name, path, expected):
    require(file_sha(path) == expected, f"pinned module changed: {Path(path).name}")
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path}")
    module = module_from_spec(specification)
    sys.modules[name] = module
    try:
        specification.loader.exec_module(module)
    except Exception:
        sys.modules.pop(name, None)
        raise
    return module


frontier_module = load_module(
    "erdos1052_certified_frontier_bridge_source",
    FRONTIER_MODULE_PATH, FRONTIER_MODULE_SHA256)
branch_module = load_module(
    "erdos1052_certified_frontier_bridge_branch",
    BRANCH_MODULE_PATH, BRANCH_MODULE_SHA256)
handoff = load_module(
    "erdos1052_certified_frontier_bridge_handoff",
    HANDOFF_PATH, HANDOFF_SHA256)
v4 = load_module(
    "erdos1052_certified_frontier_bridge_v4", V4_PATH, V4_SHA256)
segment = handoff.segment
v3 = branch_module.v3


def read_canonical(path, description, maximum):
    path = Path(path)
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and not path.is_symlink(),
            f"{description} is unsafe")
    require(info.st_size <= maximum, f"{description} exceeds its byte limit")
    data = path.read_bytes()
    require(data.endswith(b"\n") and data.count(b"\n") == 1,
            f"{description} is not one newline-terminated record")
    try:
        value = json.loads(data[:-1].decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise BridgeError(f"invalid {description}: {error}") from error
    require(canonical_bytes(value) + b"\n" == data,
            f"{description} is not canonical")
    return value


def signed(document):
    result = deepcopy(document)
    result["digest"] = digest(result)
    return result


def write_exclusive(path, document, mode=0o600):
    data = canonical_bytes(document) + b"\n"
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, mode)
    try:
        with os.fdopen(descriptor, "wb", closefd=False) as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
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


def cache_maps(document):
    return {"factors": document["factors"],
            "classifications": document["classifications"]}


def cache_maps_digest(document):
    return digest(cache_maps(document))


def validate_frontier_file():
    require(file_sha(FRONTIER_PATH) == FRONTIER_FILE_SHA256,
            "certified derived-frontier file changed")
    document = read_canonical(
        FRONTIER_PATH, "certified derived frontier", MAX_FRONTIER_BYTES)
    require(document.get("digest") == FRONTIER_DIGEST,
            "certified derived-frontier digest changed")
    require(document["digest"] == digest({
        key: value for key, value in document.items() if key != "digest"
    }), "certified derived-frontier self-digest changed")
    require(document.get("schema") ==
            "erdos1052-a55-certified-derived-frontier-v1"
            and document.get("status") == "non_executable_research_artefact"
            and document.get("scope", {}).get("execution_prohibited") is True,
            "derived-frontier execution prohibition changed")
    require(document.get("source", {}).get("work_items") == EXPECTED_SOURCE_ITEMS
            and document.get("derived_frontier", {}).get("work_items") ==
            EXPECTED_DERIVED_ITEMS,
            "derived-frontier item counts changed")
    require(len(document["derived_frontier"]["items"]) == EXPECTED_DERIVED_ITEMS,
            "derived-frontier list length changed")
    require(digest(document["derived_frontier"]["items"]) ==
            document["derived_frontier"]["work_sha256"],
            "derived-frontier work digest changed")
    require(tuple(item["source_index"] for item in document["removed"]) ==
            EXPECTED_REMOVAL_INDICES,
            "derived-frontier removal positions changed")
    for item in document["derived_frontier"]["items"]:
        v3.core.validate_work(item)
        require(len(canonical_bytes(item)) <= MAX_WORK_ITEM_BYTES,
                "derived work item exceeds its byte limit")
    return document


def qualify_production_boundary():
    """Rebuild the pinned derived artefact from the immutable branch replay."""
    global QUALIFIED_CACHE, QUALIFIED_CACHE_DIGEST
    artefact = validate_frontier_file()
    audit = frontier_module.load_audit()
    before_bundle = audit.snapshot_bundle(frontier_module.BRANCH_ROOT)
    require(digest(before_bundle) == artefact["source"]["bundle_sha256"],
            "published source bundle digest changed")
    if QUALIFIED_CACHE is not None:
        require(digest(QUALIFIED_CACHE) == QUALIFIED_CACHE_DIGEST,
                "in-process qualified boundary cache changed")
        require(before_bundle == QUALIFIED_CACHE["bundle"],
                "published source bundle changed after qualification")
        return deepcopy(QUALIFIED_CACHE)
    branch, origin, state, expected_head = frontier_module.replay_source(audit)
    rebuilt = frontier_module.build_artifact(
        branch, origin, state, expected_head, before_bundle,
        deepcopy(artefact["certificates"]))
    require(rebuilt == artefact,
            "certified frontier differs from independent source replay")
    require(audit.snapshot_bundle(frontier_module.BRANCH_ROOT) == before_bundle,
            "source replay changed the published branch bundle")
    QUALIFIED_CACHE = {
        "artefact": artefact, "branch": branch, "origin": origin,
        "source_state": state, "expected_head": expected_head,
        "bundle": before_bundle,
    }
    QUALIFIED_CACHE_DIGEST = digest(QUALIFIED_CACHE)
    return deepcopy(QUALIFIED_CACHE)


def removal_event(event_index, source_index, item, specification,
                  certificate, before, after):
    require(source_index == specification["source_index"],
            "removal source position changed")
    require(item["kind"] == specification["kind"]
            and item["state"]["id"] == specification["state_id"]
            and digest(item) == specification["work_sha256"],
            "removed item differs from its certificate binding")
    proof = {
        "certificate_name": certificate["name"],
        "script": certificate["script"],
        "script_sha256": certificate["script_sha256"],
        "note": certificate["note"],
        "note_sha256": certificate["note_sha256"],
        "stdout_sha256": certificate["stdout_sha256"],
        "final_line": certificate["final_line"],
        "exit_status": certificate["exit_status"],
    }
    premises = {}
    for key in ("cursor_digest", "overlap_base", "residual_denominator"):
        if key in specification:
            premises[key] = specification[key]
    document = {
        "schema": REMOVAL_EVENT_SCHEMA,
        "event_index": event_index,
        "event_order": "descending-source-index-preserves-live-positions",
        "source_index": source_index,
        "live_index": source_index,
        "before_work_items": len(before),
        "before_work_sha256": digest(before),
        "removed_kind": item["kind"],
        "removed_state_id": item["state"]["id"],
        "removed_work_sha256": digest(item),
        "reason": specification["reason"],
        "premises": premises,
        "certificate": proof,
        "after_work_items": len(after),
        "after_work_sha256": digest(after),
        "search_operation_delta": 0,
        "search_counter_policy": "source-totals-unchanged",
    }
    require(len(canonical_bytes(document)) <= MAX_EVENT_BYTES,
            "certificate removal event exceeds its byte limit")
    return signed(document)


def project_certified_frontier(qualified):
    artefact = qualified["artefact"]
    source_work = qualified["source_state"]["work"]
    require(len(source_work) == EXPECTED_SOURCE_ITEMS,
            "source cursor length changed")
    certificates = {item["name"]: item for item in artefact["certificates"]}
    specifications = {item["source_index"]: item for item in artefact["removed"]}
    live = deepcopy(source_work)
    events = []
    for event_index, source_index in enumerate(
            sorted(specifications, reverse=True)):
        specification = specifications[source_index]
        before = deepcopy(live)
        item = live[source_index]
        del live[source_index]
        events.append(removal_event(
            event_index, source_index, item, specification,
            certificates[specification["certificate"]], before, live))
    require(live == artefact["derived_frontier"]["items"],
            "certificate events do not produce the published 189-item order")
    require(digest(live) == artefact["derived_frontier"]["work_sha256"],
            "certificate event result digest changed")
    complement = [index for index in range(EXPECTED_SOURCE_ITEMS)
                  if index not in specifications]
    ordering = [{
        "derived_index": derived_index,
        "source_index": source_index,
        "state_id": live[derived_index]["state"]["id"],
        "work_sha256": digest(live[derived_index]),
    } for derived_index, source_index in enumerate(complement)]
    require(ordering[0]["source_index"] == 1,
            "derived search cursor does not resume at source index 1")
    return live, events, ordering


def engine_contract(version):
    if version == "v3":
        return {
            "version": "v3", "adapter_sha256": branch_module.V3_SHA256,
            "operation_schema": v3.core.OP_SCHEMA,
            "registry_sha256": v3.REGISTRY_SHA256,
        }
    require(version == "v4", "unsupported successor semantic version")
    return {
        "version": "v4", "adapter_sha256": V4_SHA256,
        "operation_schema": v4.OPERATION_SCHEMA,
        "registry_sha256": v4.REGISTRY_SHA256,
    }


def genesis_document(qualified, successor_cache, version):
    work, removal_events, ordering = project_certified_frontier(qualified)
    source = qualified["source_state"]
    artefact = qualified["artefact"]
    contract = engine_contract(version)
    cache_document = deepcopy(successor_cache.document)
    require(len(canonical_bytes(cache_document)) <= MAX_CACHE_BYTES,
            "successor genesis cache exceeds its byte limit")
    body = {
        "schema": GENESIS_SCHEMA,
        "lineage_policy": POLICY,
        "merge_supported": False,
        "source": {
            "frontier_file": str(FRONTIER_PATH.relative_to(DIRECTORY)),
            "frontier_file_sha256": FRONTIER_FILE_SHA256,
            "frontier_digest": artefact["digest"],
            "branch_id": qualified["branch"]["branch_id"],
            "branch_digest": qualified["branch"]["digest"],
            "semantic_state_sha256": qualified["branch"]["semantic_state_sha256"],
            "operation_count": source["operation_count"],
            "operation_head": source["head"],
            "work_items": len(source["work"]),
            "work_sha256": digest(source["work"]),
            "totals": deepcopy(source["totals"]),
            "exact_events_sha256": digest(source["events"]),
            "exact_events_count": len(source["events"]),
        },
        "certified_transition": {
            "policy": "four-administrative-closures-do-not-increment-search-counters",
            "events": removal_events,
            "events_sha256": digest(removal_events),
            "source_items": EXPECTED_SOURCE_ITEMS,
            "derived_items": EXPECTED_DERIVED_ITEMS,
            "derived_work_sha256": digest(work),
            "ordering": ordering,
            "ordering_sha256": digest(ordering),
        },
        "successor": {
            **contract,
            "first_sequence": source["operation_count"],
            "initial_work": deepcopy(work),
            "initial_work_sha256": digest(work),
            "initial_totals": deepcopy(source["totals"]),
            "historical_exact_events": deepcopy(source["events"]),
            "boundary_events": deepcopy(removal_events),
        },
        "cache_pin": {
            "cache_id": successor_cache.descriptor["cache_id"],
            "canonical_sha256": digest(cache_document),
            "maps_sha256": cache_maps_digest(cache_document),
            "document": cache_document,
        },
        "limits": {
            "max_frontier_bytes": MAX_FRONTIER_BYTES,
            "max_genesis_bytes": MAX_GENESIS_BYTES,
            "max_event_bytes": MAX_EVENT_BYTES,
            "max_work_item_bytes": MAX_WORK_ITEM_BYTES,
            "max_cache_bytes": MAX_CACHE_BYTES,
            "max_runner_bytes": MAX_RUNNER_BYTES,
            "max_batch_bytes": MAX_BATCH_BYTES,
            "max_batch_operations": MAX_BATCH_OPERATIONS,
            "min_free_bytes": MIN_FREE_BYTES,
        },
    }
    result = signed(body)
    require(len(canonical_bytes(result)) <= MAX_GENESIS_BYTES,
            "bridge genesis exceeds its byte limit")
    return result


def active_state(genesis):
    successor = genesis["successor"]
    return {
        "work": deepcopy(successor["initial_work"]),
        "totals": deepcopy(successor["initial_totals"]),
        "events": (deepcopy(successor["historical_exact_events"])
                   + deepcopy(successor["boundary_events"])),
        "head": genesis["digest"],
        "operation_count": successor["first_sequence"],
    }


def state_digest(state):
    return digest(state)


def runner_descriptor(genesis, manifest, control):
    return signed({
        "schema": RUNNER_SCHEMA,
        "lineage_policy": POLICY,
        "merge_supported": False,
        "genesis_digest": genesis["digest"],
        "engine_version": genesis["successor"]["version"],
        "operation_schema": genesis["successor"]["operation_schema"],
        "cache_id": genesis["cache_pin"]["cache_id"],
        "cache_maps_sha256": genesis["cache_pin"]["maps_sha256"],
        "store_manifest_digest": manifest["digest"],
        "handoff_id": control["handoff_id"],
        "initial_control_digest": control["digest"],
        "limits": deepcopy(genesis["limits"]),
    })


def create_fixture_runner(qualified, destination, version, crash_at=None):
    """Create a temporary qualification runner; not a production publisher."""
    require(crash_at in (None, "after_store", "after_control",
                         "after_descriptor", "after_publish"),
            "invalid runner creation crash point")
    destination = Path(os.path.abspath(destination))
    require(not destination.exists(), "runner destination already exists")
    parent = destination.parent
    parent_info = parent.lstat()
    require(stat.S_ISDIR(parent_info.st_mode) and not parent.is_symlink()
            and parent.resolve(strict=True) == parent,
            "runner parent must be an existing real directory")
    for protected in (frontier_module.BRANCH_ROOT.resolve(strict=True),
                      (DIRECTORY / "checkpoints").resolve(strict=True)):
        try:
            destination.relative_to(protected)
        except ValueError:
            pass
        else:
            raise BridgeError(
                "runner destination is inside a protected source root")
    # The handoff binding deliberately records the absolute store path.  A
    # containing-directory rename would therefore invalidate its inode/path
    # anchor.  Build at the final fixture path and publish completion by
    # writing ``runner.json`` last; injected pre-publication failures are
    # cleaned up and an unplanned partial directory fails validation closed.
    destination.mkdir(mode=0o700)
    fsync_directory(parent)
    temporary = destination
    published = False
    try:
        branch_descriptor = read_canonical(
            BRANCH_ROOT / "branch.json", "source branch descriptor", 1024 * 1024)
        require(file_sha(BRANCH_ROOT / "branch.json") == BRANCH_DESCRIPTOR_SHA256,
                "source branch descriptor file changed")
        source_cache = v3.v2.base.make_cache(
            BRANCH_ROOT / "cache.json", branch_descriptor["cache_id"])
        successor_cache = branch_module.clone_cache(
            source_cache.document, temporary / "cache.json")
        require(successor_cache.descriptor["cache_id"] !=
                source_cache.descriptor["cache_id"],
                "successor reused the source cache identity")
        write_exclusive(temporary / ".lock", {})
        genesis = genesis_document(qualified, successor_cache, version)
        write_exclusive(temporary / "genesis.json", genesis)
        scope = f"{SCOPE_PREFIX}-{version}-v1"
        segment.create_store(
            temporary / "store", scope=scope,
            operation_schema=genesis["successor"]["operation_schema"],
            first_sequence=genesis["successor"]["first_sequence"],
            previous_operation_digest=genesis["digest"],
            max_store_bytes=96 * 1024 * 1024,
            min_free_bytes=MIN_FREE_BYTES,
            max_segment_uncompressed_bytes=MAX_BATCH_BYTES,
            max_segment_compressed_bytes=MAX_BATCH_BYTES,
            max_operations_per_segment=MAX_BATCH_OPERATIONS,
            predecessor=genesis)
        if crash_at == "after_store":
            raise RuntimeError("injected crash after store creation")
        manifest = segment.load_manifest(temporary / "store")
        head = segment.scan_store(temporary / "store")["head"]
        boundary = {
            "schema": handoff.SEMANTIC_BOUNDARY_SCHEMA,
            "qualifier_sha256": handoff.SEMANTIC_SHA256,
            "operation_count": 0,
            "operation_head": genesis["digest"],
            "state_sha256": state_digest(active_state(genesis)),
        }
        binding = handoff.store_binding(
            temporary / "store", manifest, boundary)
        control = handoff.control_document(
            os.urandom(16).hex(), binding, 0, "committed", head, None, None)
        handoff.create_control_directory(
            temporary / "control", control, MIN_FREE_BYTES)
        if crash_at == "after_control":
            raise RuntimeError("injected crash after control creation")
        descriptor = runner_descriptor(genesis, manifest, control)
        write_exclusive(temporary / "runner.json", descriptor)
        check_resources(temporary)
        fsync_directory(temporary)
        if crash_at == "after_descriptor":
            raise RuntimeError("injected crash after descriptor creation")
        published = True
        fsync_directory(destination.parent)
        if crash_at == "after_publish":
            raise RuntimeError("injected crash after runner publication")
        return validate_runner(destination)
    finally:
        if not published:
            shutil.rmtree(temporary, ignore_errors=True)


def exact_runner_entries(root):
    expected = {"runner.json", "genesis.json", ".lock", "cache.json",
                "cache.json.lock", "store", "control"}
    require({path.name for path in root.iterdir()} == expected,
            "runner entries mismatch")
    for name in ("runner.json", "genesis.json", ".lock", "cache.json",
                 "cache.json.lock"):
        require(stat.S_ISREG(os.lstat(root / name).st_mode),
                f"runner entry is unsafe: {name}")
    for name in ("store", "control"):
        require(stat.S_ISDIR(os.lstat(root / name).st_mode),
                f"runner directory is unsafe: {name}")


def validate_genesis(genesis):
    expected_top_keys = {
        "schema", "lineage_policy", "merge_supported", "source",
        "certified_transition", "successor", "cache_pin", "limits", "digest",
    }
    require(isinstance(genesis, dict) and set(genesis) == expected_top_keys,
            "genesis keys changed")
    require(genesis.get("schema") == GENESIS_SCHEMA
            and genesis.get("lineage_policy") == POLICY
            and genesis.get("merge_supported") is False,
            "genesis policy changed")
    require(genesis.get("digest") == digest({
        key: value for key, value in genesis.items() if key != "digest"
    }), "genesis digest changed")
    require(genesis["source"]["frontier_file_sha256"] == FRONTIER_FILE_SHA256
            and genesis["source"]["frontier_digest"] == FRONTIER_DIGEST,
            "genesis frontier binding changed")
    transition = genesis["certified_transition"]
    events = transition["events"]
    require(len(events) == 4 and transition["events_sha256"] == digest(events),
            "genesis certificate event set changed")
    live_count = EXPECTED_SOURCE_ITEMS
    for event_index, event in enumerate(events):
        require(event["schema"] == REMOVAL_EVENT_SCHEMA
                and event["event_index"] == event_index
                and event["digest"] == digest({
                    key: value for key, value in event.items() if key != "digest"
                }), "genesis certificate event changed")
        require(event["before_work_items"] == live_count
                and event["after_work_items"] == live_count - 1,
                "certificate event cursor count changed")
        live_count -= 1
    require(live_count == EXPECTED_DERIVED_ITEMS,
            "certificate events did not remove exactly four items")
    successor = genesis["successor"]
    contract = engine_contract(successor["version"])
    for key, value in contract.items():
        require(successor[key] == value,
                f"successor engine binding changed: {key}")
    require(len(successor["initial_work"]) == EXPECTED_DERIVED_ITEMS
            and successor["initial_work_sha256"] ==
            digest(successor["initial_work"])
            == transition["derived_work_sha256"],
            "successor work binding changed")
    for item in successor["initial_work"]:
        v3.core.validate_work(item)
    require(len(canonical_bytes(genesis)) <= MAX_GENESIS_BYTES,
            "genesis exceeds its byte limit")
    pinned_cache = genesis["cache_pin"]["document"]
    source_branch = read_canonical(
        BRANCH_ROOT / "branch.json", "source branch descriptor", 1024 * 1024)
    source_cache = v3.v2.base.make_cache(
        BRANCH_ROOT / "cache.json", source_branch["cache_id"])
    source_cache._validate(pinned_cache)
    require(pinned_cache["cache_id"] != source_cache.document["cache_id"],
            "genesis successor cache reused the source cache identity")
    require(cache_maps(pinned_cache) == cache_maps(source_cache.document),
            "genesis successor cache maps differ from the pinned source cache")
    class CacheView:
        document = pinned_cache
        descriptor = {"cache_id": pinned_cache["cache_id"]}
    expected = genesis_document(
        qualify_production_boundary(), CacheView(), successor["version"])
    require(genesis == expected,
            "genesis differs from the independently rebuilt certified boundary")
    return genesis


def cache_extends(current, pinned):
    require(current["cache_id"] == pinned["cache_id"],
            "live cache identity differs from genesis")
    for section in ("factors", "classifications"):
        require(all(current[section].get(key) == value
                    for key, value in pinned[section].items()),
                f"live cache changed a pinned {section} entry")
    return True


def validate_runner(path):
    root = Path(path).resolve()
    require(stat.S_ISDIR(os.lstat(root).st_mode), "runner root is unsafe")
    exact_runner_entries(root)
    descriptor = read_canonical(root / "runner.json", "runner descriptor", 1024 * 1024)
    genesis = validate_genesis(read_canonical(
        root / "genesis.json", "runner genesis", MAX_GENESIS_BYTES + 1))
    descriptor_keys = {
        "schema", "lineage_policy", "merge_supported", "genesis_digest",
        "engine_version", "operation_schema", "cache_id",
        "cache_maps_sha256", "store_manifest_digest", "handoff_id",
        "initial_control_digest", "limits", "digest",
    }
    require(isinstance(descriptor, dict) and set(descriptor) == descriptor_keys,
            "runner descriptor keys changed")
    require(descriptor.get("schema") == RUNNER_SCHEMA
            and descriptor.get("digest") == digest({
                key: value for key, value in descriptor.items() if key != "digest"
            }), "runner descriptor changed")
    require(descriptor["lineage_policy"] == POLICY
            and descriptor["merge_supported"] is False,
            "runner lineage policy changed")
    require(descriptor["genesis_digest"] == genesis["digest"]
            and descriptor["engine_version"] == genesis["successor"]["version"]
            and descriptor["operation_schema"] ==
            genesis["successor"]["operation_schema"]
            and descriptor["limits"] == genesis["limits"],
            "runner descriptor/genesis binding changed")
    cache = v3.v2.base.make_cache(root / "cache.json", descriptor["cache_id"])
    require((root / "cache.json").stat().st_size <= MAX_CACHE_BYTES,
            "runner cache exceeds its quota")
    pinned = genesis["cache_pin"]["document"]
    require(digest(pinned) == genesis["cache_pin"]["canonical_sha256"]
            and cache_maps_digest(pinned) == descriptor["cache_maps_sha256"]
            == genesis["cache_pin"]["maps_sha256"],
            "runner cache pin changed")
    cache_extends(cache.document, pinned)
    manifest = segment.load_manifest(root / "store")
    require(manifest["digest"] == descriptor["store_manifest_digest"]
            and manifest["operation_schema"] == descriptor["operation_schema"]
            and manifest["scope"] ==
            f"{SCOPE_PREFIX}-{descriptor['engine_version']}-v1"
            and manifest["genesis"]["predecessor"] == genesis
            and manifest["genesis"]["first_sequence"] ==
            genesis["successor"]["first_sequence"]
            and manifest["genesis"]["previous_operation_digest"] ==
            genesis["digest"],
            "runner store genesis changed")
    require(manifest["limits"] == {
        "max_store_bytes": 96 * 1024 * 1024,
        "min_free_bytes": MIN_FREE_BYTES,
        "max_segment_uncompressed_bytes": MAX_BATCH_BYTES,
        "max_segment_compressed_bytes": MAX_BATCH_BYTES,
        "max_operations_per_segment": MAX_BATCH_OPERATIONS,
    }, "runner store limits changed")
    control = handoff.reconcile(root / "control")
    require(control["handoff_id"] == descriptor["handoff_id"]
            and control["binding"]["manifest_digest"] == manifest["digest"]
            and control["binding"]["semantic_boundary"]["state_sha256"] ==
            state_digest(active_state(genesis)),
            "runner control binding changed")
    initial_head = {
        "segment_count": 0, "operation_count": 0,
        "next_sequence": manifest["genesis"]["first_sequence"],
        "last_operation_digest": manifest["genesis"][
            "previous_operation_digest"],
        "last_segment_digest": manifest["digest"],
    }
    initial_control = handoff.control_document(
        descriptor["handoff_id"], control["binding"], 0, "committed",
        initial_head, None, None)
    require(initial_control["digest"] == descriptor["initial_control_digest"],
            "runner initial control binding changed")
    check_resources(root)
    return {"path": root, "descriptor": descriptor, "genesis": genesis,
            "cache": cache, "manifest": manifest, "control": control}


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


def runtime_for(validated):
    cache = install_cache_limits(validated["cache"], validated["path"])
    case = validated["genesis"]["source"].get("case")
    # Older source summaries intentionally did not duplicate the case.  It is
    # immutable in the branch origin and is read through the pinned path.
    if case is None:
        origin = read_canonical(BRANCH_ROOT / "origin.json", "source branch origin",
                                4 * 1024 * 1024)
        case = origin["case"]
    if validated["descriptor"]["engine_version"] == "v3":
        if not ENGINE_VERIFIED["v3"]:
            branch_module.verify_v3()
            ENGINE_VERIFIED["v3"] = True
        return v3.v2.ProductionRuntime(case, cache)
    if not ENGINE_VERIFIED["v4"]:
        v4.verify_registry()
        ENGINE_VERIFIED["v4"] = True
    return v4.ProductionRuntime(case, cache)


def apply_operation(state, operation, runtime, version):
    require(state["work"], "operation follows an exhausted cursor")
    if version == "v3":
        v3.v2.validate_operation(
            operation, state["operation_count"], state["head"],
            state["work"][0], runtime)
        state["work"] = v3.core.apply_result(state["work"], operation)
        state["totals"]["visits"] += operation["visit_delta"]
        state["totals"]["prunes"] += operation["prune_delta"]
        state["totals"]["solutions"] = sorted(
            set(state["totals"]["solutions"]) | set(operation["solutions"]))
        state["events"].extend(deepcopy(operation["exact_events"]))
        state["head"] = operation["digest"]
        state["operation_count"] += 1
        return state
    return v4.apply_operation(state, operation, runtime)


def replay_runner(path):
    validated = validate_runner(path)
    runtime = runtime_for(validated)
    state = active_state(validated["genesis"])
    version = validated["descriptor"]["engine_version"]
    def apply(current, operation):
        return apply_operation(current, operation, runtime, version)
    state, metadata = segment.replay_store(
        validated["path"] / "store", state, apply,
        expected_head=validated["control"]["durable_head"])
    require(metadata["anchor_lag"] == 0
            and metadata["head"] == validated["control"]["durable_head"],
            "runner semantic replay differs from durable head")
    return validated, runtime, state, metadata


def next_operation(state, runtime, version):
    before = state["work"][0]
    sequence, previous = state["operation_count"], state["head"]
    if version == "v3":
        result = v3.v2.derive_at(before, runtime, sequence)
        operation = v3.core.operation_document(sequence, previous, before, result)
        v3.v2.validate_operation(operation, sequence, previous, before, runtime)
        return operation
    result = v4.derive_at(before, runtime, sequence)
    operation = v4.operation_document(sequence, previous, before, result)
    v4.validate_operation(operation, sequence, previous, before, runtime)
    return operation


def request_id(descriptor, control, operation_count):
    return digest({
        "schema": "erdos1052-a55-certified-frontier-append-request-v1",
        "runner_digest": descriptor["digest"],
        "generation": control["generation"],
        "control_digest": control["digest"],
        "operation_count": operation_count,
    })


def runner_lock(root, shared=False):
    class Lock:
        def __enter__(self):
            flags = os.O_RDONLY | os.O_CLOEXEC
            if hasattr(os, "O_NOFOLLOW"):
                flags |= os.O_NOFOLLOW
            self.descriptor = os.open(Path(root) / ".lock", flags)
            require(stat.S_ISREG(os.fstat(self.descriptor).st_mode),
                    "runner lock is unsafe")
            try:
                flock(self.descriptor, (LOCK_SH if shared else LOCK_EX)
                      | (0 if shared else LOCK_NB))
            except BlockingIOError as error:
                os.close(self.descriptor)
                raise BridgeError("another runner writer holds the lock") from error
            return self
        def __exit__(self, _type, _value, _traceback):
            flock(self.descriptor, LOCK_UN)
            os.close(self.descriptor)
    return Lock()


def advance_fixture_runner(path, operation_limit, *, transition_id,
                           expected_generation, expected_control_digest,
                           crash_at=None, crash_before_prepare=False,
                           memory_mib=512, wall_seconds=30):
    require(type(operation_limit) is int
            and 0 < operation_limit <= MAX_BATCH_OPERATIONS,
            "invalid operation limit")
    require(type(memory_mib) is int and 64 <= memory_mib <= 4096,
            "invalid memory limit")
    require(isinstance(wall_seconds, (int, float)) and wall_seconds > 0,
            "invalid wall-clock limit")
    with runner_lock(path):
        validated, runtime, state, _ = replay_runner(path)
        control = validated["control"]
        expected_id = request_id(
            validated["descriptor"], {
                "generation": expected_generation,
                "digest": expected_control_digest,
            }, operation_limit)
        require(transition_id == expected_id,
                "transition id does not bind the append request")
        transition = control["last_transition"]
        if transition is not None and transition["transition_id"] == transition_id \
                and transition["from_generation"] == expected_generation \
                and transition["from_control_digest"] == expected_control_digest:
            return {"outcome": "already_committed", "control": control,
                    "state": state}
        require(control["generation"] == expected_generation
                and control["digest"] == expected_control_digest,
                "stale runner generation or control digest")
        operations = []
        version = validated["descriptor"]["engine_version"]
        manager = v3.manager if version == "v3" else v4.v3.manager
        manager.install_memory_guard(memory_mib)
        stop, timed_out = Event(), Event()
        def wall_guard():
            if not stop.wait(wall_seconds):
                timed_out.set()
                manager.terminate_pari()
        timer = Thread(target=wall_guard, daemon=True,
                       name=f"certified-frontier-{version}-wall")
        timer.start()
        started = monotonic()
        try:
            for _ in range(operation_limit):
                if (not state["work"] or timed_out.is_set()
                        or monotonic() - started >= wall_seconds):
                    break
                operation = next_operation(state, runtime, version)
                require(not timed_out.is_set(),
                        "wall-clock limit reached during derivation", TimeoutError)
                operations.append(operation)
                apply_operation(state, operation, runtime, version)
                require(len(canonical_bytes(operations)) <= MAX_BATCH_BYTES,
                        "operation batch byte quota would be crossed")
                check_resources(validated["path"])
        finally:
            stop.set()
            timer.join()
        require(operations, "bounded batch produced no operation")
        projected = len(canonical_bytes(operations)) + 4096
        require(projected <= MAX_BATCH_BYTES,
                "operation batch byte quota would be crossed")
        check_resources(validated["path"], projected)
        if crash_before_prepare:
            raise OSError("injected crash before prepared control")
        result = handoff.append_storage_batch(
            validated["path"] / "control", operations,
            transition_id=transition_id,
            expected_generation=expected_generation,
            expected_control_digest=expected_control_digest,
            crash_at=crash_at)
        checked, _, replayed, _ = replay_runner(path)
        require(checked["descriptor"]["digest"] == validated["descriptor"]["digest"]
                and replayed["head"] ==
                handoff.reconcile(validated["path"] / "control")[
                    "durable_head"]["last_operation_digest"],
                "committed runner cursor did not replay")
        return {"outcome": result["append_outcome"],
                "control": handoff.reconcile(validated["path"] / "control"),
                "state": replayed, "operations": len(operations)}


def expect_error(function, fragment):
    try:
        function()
    except (BridgeError, handoff.HandoffError, segment.StoreError,
            OSError, RuntimeError, ValueError) as error:
        require(fragment in str(error), f"wrong rejection: {error}", AssertionError)
    else:
        raise AssertionError(f"expected rejection containing {fragment!r}")


def timeout_process_test(version):
    """Run one destructive PARI-timeout test in its own short-lived process."""
    require(version in {"v3", "v4"}, "invalid timeout-test engine")
    qualified = qualify_production_boundary()
    with tempfile.TemporaryDirectory(
            prefix=f".certified-frontier-{version}-timeout-",
            dir=DIRECTORY) as name:
        runner = Path(name) / "runner"
        checked = create_fixture_runner(qualified, runner, version)
        control = checked["control"]
        durable_head = deepcopy(control["durable_head"])
        token = request_id(checked["descriptor"], control, 1)
        original_next = globals()["next_operation"]
        def delayed_operation(_state, _runtime, _version):
            Event().wait(0.05)
            return {}
        try:
            globals()["next_operation"] = delayed_operation
            expect_error(lambda: advance_fixture_runner(
                runner, 1, transition_id=token,
                expected_generation=control["generation"],
                expected_control_digest=control["digest"], wall_seconds=0.01),
                "wall-clock limit reached during derivation")
        finally:
            globals()["next_operation"] = original_next
        after = handoff.reconcile(runner / "control")
        require(after["digest"] == control["digest"]
                and after["durable_head"] == durable_head,
                f"{version} timeout advanced control or store")
    print(f"certified frontier {version} timeout subprocess: ok")


def run_timeout_subprocess(version):
    code = (
        "import importlib.util,sys;"
        "p=sys.argv[1];v=sys.argv[2];"
        "s=importlib.util.spec_from_file_location('bridge_timeout_child',p);"
        "m=importlib.util.module_from_spec(s);s.loader.exec_module(m);"
        "m.timeout_process_test(v)"
    )
    try:
        result = run(
            [sys.executable, "-I", "-c", code, str(MODULE_PATH), version],
            cwd=DIRECTORY, text=True, stdout=PIPE, stderr=PIPE,
            timeout=240, check=False)
    except TimeoutExpired as error:
        raise BridgeError(f"{version} timeout subprocess exceeded 240 seconds") from error
    require(result.returncode == 0,
            f"{version} timeout subprocess failed: {result.stderr[-2000:]}")
    require(result.stdout.splitlines()
            and result.stdout.splitlines()[-1] ==
            f"certified frontier {version} timeout subprocess: ok",
            f"{version} timeout subprocess success marker changed")


def selftest():
    protected = {FRONTIER_PATH: FRONTIER_PATH.read_bytes()}
    protected.update({path: path.read_bytes()
                      for path in frontier_module.BRANCH_ROOT.rglob("*")
                      if path.is_file()})
    qualified = qualify_production_boundary()
    work, events, ordering = project_certified_frontier(qualified)
    require(len(work) == 189 and len(events) == 4 and len(ordering) == 189,
            "qualified boundary size mismatch")
    require([event["source_index"] for event in events] == [96, 59, 36, 0],
            "certificate event order changed")

    with tempfile.TemporaryDirectory(
            prefix=".certified-frontier-bridge-selftest-", dir=DIRECTORY) as name:
        root = Path(name)
        for point in ("after_store", "after_control", "after_descriptor"):
            target = root / f"crash-{point}"
            expect_error(lambda p=point, t=target: create_fixture_runner(
                qualified, t, "v3", crash_at=p), "injected crash")
            require(not target.exists(), f"partial runner survived {point}")
        published = root / "crash-after-publish"
        expect_error(lambda: create_fixture_runner(
            qualified, published, "v3", crash_at="after_publish"),
            "injected crash")
        published_checked = validate_runner(published)

        def resign_genesis(document):
            document["digest"] = digest({
                key: value for key, value in document.items() if key != "digest"
            })
            return document

        changed_event = deepcopy(published_checked["genesis"])
        changed_event["certified_transition"]["events"][0]["reason"] += " false"
        changed_event["certified_transition"]["events"][0] = signed({
            key: value for key, value in
            changed_event["certified_transition"]["events"][0].items()
            if key != "digest"
        })
        changed_event["certified_transition"]["events_sha256"] = digest(
            changed_event["certified_transition"]["events"])
        changed_event["successor"]["boundary_events"] = deepcopy(
            changed_event["certified_transition"]["events"])
        expect_error(lambda: validate_genesis(resign_genesis(changed_event)),
                     "independently rebuilt certified boundary")

        changed_source = deepcopy(published_checked["genesis"])
        changed_source["source"]["branch_id"] = "0" * 32
        expect_error(lambda: validate_genesis(resign_genesis(changed_source)),
                     "independently rebuilt certified boundary")

        changed_order = deepcopy(published_checked["genesis"])
        changed_order["certified_transition"]["ordering"][0]["source_index"] = 2
        changed_order["certified_transition"]["ordering_sha256"] = digest(
            changed_order["certified_transition"]["ordering"])
        expect_error(lambda: validate_genesis(resign_genesis(changed_order)),
                     "independently rebuilt certified boundary")

        changed_work = deepcopy(published_checked["genesis"])
        changed_work["successor"]["initial_work"][0:2] = reversed(
            changed_work["successor"]["initial_work"][0:2])
        changed_work["successor"]["initial_work_sha256"] = digest(
            changed_work["successor"]["initial_work"])
        changed_work["certified_transition"]["derived_work_sha256"] = (
            changed_work["successor"]["initial_work_sha256"])
        expect_error(lambda: validate_genesis(resign_genesis(changed_work)),
                     "independently rebuilt certified boundary")

        protected_target = DIRECTORY / "checkpoints" / ".bridge-protected-test"
        expect_error(lambda: create_fixture_runner(
            qualified, protected_target, "v3"), "protected source root")
        require(not protected_target.exists(), "protected-root test created output")
        alias = root / "checkpoint-alias"
        alias.symlink_to(DIRECTORY / "checkpoints", target_is_directory=True)
        expect_error(lambda: create_fixture_runner(
            qualified, alias / ".bridge-alias-test", "v3"),
            "existing real directory")

        for version in ("v3", "v4"):
            runner = root / f"runner-{version}"
            validated = create_fixture_runner(qualified, runner, version)
            initial = validated["control"]
            first_state = active_state(validated["genesis"])
            require(first_state["work"][0] == work[0]
                    and validated["genesis"]["certified_transition"][
                        "ordering"][0]["source_index"] == 1,
                    f"{version} initial cursor order changed")
            token = request_id(validated["descriptor"], initial, 1)
            try:
                advance_fixture_runner(
                    runner, 1, transition_id=token,
                    expected_generation=0,
                    expected_control_digest=initial["digest"],
                    crash_at="after_segment")
            except OSError:
                pass
            recovered = handoff.reconcile(runner / "control")
            require(recovered["generation"] == 1
                    and recovered["durable_head"]["operation_count"] == 1,
                    f"{version} committed segment did not recover")
            retry = advance_fixture_runner(
                runner, 1, transition_id=token,
                expected_generation=0,
                expected_control_digest=initial["digest"])
            require(retry["outcome"] == "already_committed",
                    f"{version} exact retry was not idempotent")
            _, _, replayed, metadata = replay_runner(runner)
            require(metadata["head"]["operation_count"] == 1
                    and replayed["operation_count"] ==
                    qualified["source_state"]["operation_count"] + 1,
                    f"{version} replay cursor did not advance exactly once")

            if version == "v3":
                for point in ("after_prepare_replace", "after_prepare_fsync",
                              "after_commit_replace", "after_commit_fsync",
                              "segment:after_temp_fsync",
                              "segment:after_publish",
                              "segment:after_directory_fsync",
                              "segment:after_anchor_replace",
                              "segment:after_anchor_fsync"):
                    current_point = handoff.reconcile(runner / "control")
                    checked_point = validate_runner(runner)
                    point_token = request_id(
                        checked_point["descriptor"], current_point, 1)
                    try:
                        advance_fixture_runner(
                            runner, 1, transition_id=point_token,
                            expected_generation=current_point["generation"],
                            expected_control_digest=current_point["digest"],
                            crash_at=point)
                    except OSError:
                        pass
                    recovered_point = handoff.reconcile(runner / "control")
                    require(recovered_point["generation"] ==
                            current_point["generation"] + 1,
                            f"runner did not recover {point}")
                    exact_point = advance_fixture_runner(
                        runner, 1, transition_id=point_token,
                        expected_generation=current_point["generation"],
                        expected_control_digest=current_point["digest"])
                    require(exact_point["outcome"] == "already_committed",
                            f"exact retry failed for {point}")

            current = handoff.reconcile(runner / "control")
            checked = validate_runner(runner)
            next_token = request_id(checked["descriptor"], current, 1)
            try:
                advance_fixture_runner(
                    runner, 1, transition_id=next_token,
                    expected_generation=current["generation"],
                    expected_control_digest=current["digest"],
                    crash_before_prepare=True)
            except OSError:
                pass
            require(handoff.reconcile(runner / "control")["digest"] ==
                    current["digest"],
                    f"{version} pre-prepare crash advanced durable cursor")

            stale = handoff.reconcile(runner / "control")
            stale_checked = validate_runner(runner)
            expect_error(lambda: advance_fixture_runner(
                runner, 1, transition_id="0" * 64,
                expected_generation=stale["generation"],
                expected_control_digest=stale["digest"]),
                "transition id does not bind")
            lock_token = request_id(stale_checked["descriptor"], stale, 1)
            with runner_lock(runner):
                expect_error(lambda: advance_fixture_runner(
                    runner, 1, transition_id=lock_token,
                    expected_generation=stale["generation"],
                    expected_control_digest=stale["digest"]),
                    "another runner writer holds the lock")

            cross_checked, cross_runtime, cross_state, _ = replay_runner(runner)
            cross_operation = next_operation(
                cross_state, cross_runtime, version)
            cross_operation["schema"] = (
                v4.OPERATION_SCHEMA if version == "v3" else v3.core.OP_SCHEMA)
            cross_operation["digest"] = digest({
                key: value for key, value in cross_operation.items()
                if key != "digest"
            })
            expect_error(lambda: segment.append_segment(
                cross_checked["path"] / "store", [cross_operation]),
                "operation schema mismatch")

        runner = root / "runner-v3"
        original_cache_limit = globals()["MAX_CACHE_BYTES"]
        try:
            globals()["MAX_CACHE_BYTES"] = 1
            expect_error(lambda: validate_runner(runner),
                         "cache exceeds its byte limit")
        finally:
            globals()["MAX_CACHE_BYTES"] = original_cache_limit
        expect_error(lambda: advance_fixture_runner(
            runner, MAX_BATCH_OPERATIONS + 1,
            transition_id="0" * 64, expected_generation=0,
            expected_control_digest="0" * 64), "invalid operation limit")
        expect_error(lambda: advance_fixture_runner(
            runner, 1, transition_id="0" * 64, expected_generation=0,
            expected_control_digest="0" * 64, memory_mib=1),
            "invalid memory limit")
        expect_error(lambda: advance_fixture_runner(
            runner, 1, transition_id="0" * 64, expected_generation=0,
            expected_control_digest="0" * 64, wall_seconds=0),
            "invalid wall-clock limit")

        run_timeout_subprocess("v3")
        run_timeout_subprocess("v4")

    after = {FRONTIER_PATH: FRONTIER_PATH.read_bytes()}
    after.update({path: path.read_bytes()
                  for path in frontier_module.BRANCH_ROOT.rglob("*")
                  if path.is_file()})
    require(after == protected, "bridge self-test changed a source artefact")
    print("certified frontier resumable bridge fixture self-test: ok")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest",))
    arguments = parser.parse_args()
    if arguments.action == "selftest":
        selftest()
    v3.manager.support.PARI.close()
    v4.v3.manager.support.PARI.close()


if __name__ == "__main__":
    main()
