#!/usr/bin/env python3
"""Fixture-only resumable bridge from the frozen 189-item view to 177 items.

This module preserves the original 193-item operation history and its four
certified administrative boundary events, then appends exactly twelve further
certificate events whose result is the immutable 177-item research artefact.
It can create and advance only temporary qualification runners; there is no
production creation, publication, or search command.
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


if sys.flags.optimize != 0:
    raise RuntimeError("certified 177-frontier bridge refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
MODULE_PATH = Path(__file__).resolve()
BASE_BRIDGE_PATH = DIRECTORY / "erdos1052-a55-certified-frontier-resumable-bridge.py"
BASE_BRIDGE_SHA256 = "6e696a6f21d252592493f35b84a36a9b4c31bb9be153ae8e3a169dbf71fc4ffa"
DERIVATION_PATH = DIRECTORY / "erdos1052-a55-certified-derived-177-frontier.py"
DERIVATION_SHA256 = "38097b32b07e4a420eadd14f4742c1f25f163970f561c6ea7e4a88af5275d5df"
FRONTIER_PATH = (
    DIRECTORY / "checkpoints" /
    "a55-certified-derived-frontier-177-20261206-01.json"
)
FRONTIER_FILE_SHA256 = "c718787b4b3bf150ec3b5f300c8db986591b9d2262aa8f657a6245029cd6309f"
FRONTIER_DIGEST = "3e09bc69966705b5e138bdb3b993700b18d33fec2b1224255db0464b218963af"

EXPECTED_ORIGINAL_ITEMS = 193
EXPECTED_SOURCE_ITEMS = 189
EXPECTED_DERIVED_ITEMS = 177
EXPECTED_REMOVAL_INDICES = (60, 62, 63, 92, 113, 129,
                            141, 142, 160, 168, 170, 187)

GENESIS_SCHEMA = "erdos1052-a55-certified-177-frontier-search-genesis-v1"
REMOVAL_EVENT_SCHEMA = "erdos1052-a55-certified-177-removal-event-v1"
RUNNER_SCHEMA = "erdos1052-a55-certified-177-frontier-runner-v1"
SCOPE_PREFIX = "erdos1052-a55-certified-177-frontier-suffix"
POLICY = "independent-no-merge-two-certified-boundaries"

MAX_FRONTIER_BYTES = 8 * 1024 * 1024
MAX_GENESIS_BYTES = 40 * 1024 * 1024
MAX_EVENT_BYTES = 2 * 1024 * 1024
MAX_CACHE_BYTES = 64 * 1024 * 1024
MAX_RUNNER_BYTES = 192 * 1024 * 1024
MAX_BATCH_BYTES = 16 * 1024 * 1024
MAX_BATCH_OPERATIONS = 128
MIN_FREE_BYTES = 1024 * 1024 * 1024

QUALIFIED_CACHE = None
QUALIFIED_CACHE_DIGEST = None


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


def load_module(name, path, expected):
    info = Path(path).lstat()
    require(stat.S_ISREG(info.st_mode) and not Path(path).is_symlink(),
            f"pinned module is unsafe: {Path(path).name}")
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


base = load_module("a55_certified_177_bridge_base", BASE_BRIDGE_PATH,
                   BASE_BRIDGE_SHA256)
derivation = load_module("a55_certified_177_bridge_derivation", DERIVATION_PATH,
                         DERIVATION_SHA256)


def signed(document):
    result = deepcopy(document)
    result["digest"] = digest(result)
    return result


def validate_frontier_file():
    require(file_sha(FRONTIER_PATH) == FRONTIER_FILE_SHA256,
            "certified 177-item frontier file changed")
    document = base.read_canonical(
        FRONTIER_PATH, "certified 177-item frontier", MAX_FRONTIER_BYTES)
    require(document.get("digest") == FRONTIER_DIGEST
            and document["digest"] == digest({
                key: value for key, value in document.items() if key != "digest"
            }), "certified 177-item frontier digest changed")
    require(document.get("schema") ==
            "erdos1052-a55-certified-derived-frontier-177-v1"
            and document.get("status") == "non_executable_research_artefact"
            and document.get("scope", {}).get("execution_prohibited") is True,
            "certified 177-item frontier policy changed")
    require(document["source"]["work_items"] == EXPECTED_SOURCE_ITEMS
            and document["derived_frontier"]["work_items"] ==
            EXPECTED_DERIVED_ITEMS
            and len(document["derived_frontier"]["items"]) ==
            EXPECTED_DERIVED_ITEMS,
            "certified 177-item frontier counts changed")
    require(document["derived_frontier"]["work_sha256"] ==
            digest(document["derived_frontier"]["items"]),
            "certified 177-item work digest changed")
    require(tuple(item["source_index"] for item in document["removed"]) ==
            EXPECTED_REMOVAL_INDICES,
            "certified 177-item removal positions changed")
    for item in document["derived_frontier"]["items"]:
        base.v3.core.validate_work(item)
    return document


def qualification_inputs_digest(base_qualified, artefact):
    return digest({
        "base_bundle": digest(base_qualified["bundle"]),
        "base_artefact": base_qualified["artefact"]["digest"],
        "frontier_file_sha256": file_sha(FRONTIER_PATH),
        "frontier_digest": artefact["digest"],
        "derivation_sha256": file_sha(DERIVATION_PATH),
        "certificate_script_sha256": file_sha(derivation.CERTIFICATE["script"]),
        "certificate_note_sha256": file_sha(derivation.CERTIFICATE["note"]),
    })


def qualify_production_boundary():
    """Independently replay both frozen certificate boundaries, once/process."""
    global QUALIFIED_CACHE, QUALIFIED_CACHE_DIGEST
    artefact = validate_frontier_file()
    base_qualified = base.qualify_production_boundary()
    inputs = qualification_inputs_digest(base_qualified, artefact)
    if QUALIFIED_CACHE is not None:
        require(digest(QUALIFIED_CACHE) == QUALIFIED_CACHE_DIGEST,
                "in-process 177-boundary cache changed")
        require(QUALIFIED_CACHE["inputs_digest"] == inputs,
                "qualified 177-boundary inputs changed")
        return deepcopy(QUALIFIED_CACHE)

    source = derivation.load_source()
    require(source == base_qualified["artefact"],
            "177 derivation source differs from qualified 189 boundary")
    audit = derivation.load_module(
        "a55_177_bridge_audit", derivation.AUDIT_PATH, derivation.AUDIT_SHA256)
    branch_module = audit.load_branch_module()
    records = derivation.exact_proof_records(source, audit, branch_module)
    certificate = derivation.run_certificate()
    rebuilt = derivation.build_artifact(source, certificate, records)
    require(rebuilt == artefact,
            "177 frontier differs from independent certificate replay")
    require(audit.snapshot_bundle(audit.BRANCH_ROOT) == base_qualified["bundle"],
            "177 certificate replay changed the published source bundle")
    require(qualification_inputs_digest(base_qualified, artefact) == inputs,
            "177 qualification changed a pinned input")
    result = {
        "artefact": artefact,
        "base": base_qualified,
        "records": records,
        "certificate": certificate,
        "inputs_digest": inputs,
    }
    QUALIFIED_CACHE = deepcopy(result)
    QUALIFIED_CACHE_DIGEST = digest(QUALIFIED_CACHE)
    return deepcopy(result)


def removal_event(event_index, source_index, item, specification,
                  certificate, before, after):
    require(source_index == specification["source_index"]
            and item["kind"] == specification["kind"]
            and item["state"]["id"] == specification["state_id"]
            and digest(item) == specification["work_sha256"],
            "removed item differs from its exact certificate binding")
    document = {
        "schema": REMOVAL_EVENT_SCHEMA,
        "event_index": event_index,
        "event_order": "descending-189-source-index-preserves-live-positions",
        "source_index": source_index,
        "live_index": source_index,
        "before_work_items": len(before),
        "before_work_sha256": digest(before),
        "removed_kind": item["kind"],
        "removed_state_id": item["state"]["id"],
        "removed_work_sha256": digest(item),
        "reason": specification["reason"],
        "exact_proof": deepcopy(specification["proof"]),
        "certificate": {
            key: deepcopy(certificate[key]) for key in (
                "name", "script", "script_sha256", "note", "note_sha256",
                "proof_sha256", "exit_status", "stdout_sha256", "final_line",
            )
        },
        "after_work_items": len(after),
        "after_work_sha256": digest(after),
        "search_operation_delta": 0,
        "search_counter_policy": "source-totals-unchanged",
    }
    require(len(canonical_bytes(document)) <= MAX_EVENT_BYTES,
            "177 certificate event exceeds its byte limit")
    return signed(document)


def project_certified_frontier(qualified):
    artefact = qualified["artefact"]
    source = qualified["base"]["artefact"]["derived_frontier"]["items"]
    require(len(source) == EXPECTED_SOURCE_ITEMS,
            "qualified 189-item source length changed")
    specifications = {item["source_index"]: item for item in artefact["removed"]}
    require(tuple(sorted(specifications)) == EXPECTED_REMOVAL_INDICES,
            "qualified 177 removals changed")
    live = deepcopy(source)
    events = []
    for event_index, source_index in enumerate(sorted(specifications, reverse=True)):
        before = deepcopy(live)
        item = live[source_index]
        del live[source_index]
        events.append(removal_event(
            event_index, source_index, item, specifications[source_index],
            artefact["certificate"], before, live))
    require(live == artefact["derived_frontier"]["items"]
            and digest(live) == artefact["derived_frontier"]["work_sha256"],
            "twelve certificate events do not produce the frozen 177 order")

    _, base_events, base_ordering = base.project_certified_frontier(
        qualified["base"])
    complement = [index for index in range(EXPECTED_SOURCE_ITEMS)
                  if index not in specifications]
    ordering = []
    for derived_index, source_index in enumerate(complement):
        item = live[derived_index]
        base_link = base_ordering[source_index]
        require(base_link["derived_index"] == source_index
                and base_link["work_sha256"] == digest(item),
                "189-to-original ordering link changed")
        ordering.append({
            "derived_index": derived_index,
            "source_189_index": source_index,
            "source_193_index": base_link["source_index"],
            "state_id": item["state"]["id"],
            "work_sha256": digest(item),
        })
    require(len(base_events) == 4 and len(events) == 12
            and len(ordering) == EXPECTED_DERIVED_ITEMS,
            "certified lineage cardinality changed")
    return live, base_events, events, base_ordering, ordering


def genesis_document(qualified, successor_cache, version):
    work, base_events, events, base_ordering, ordering = \
        project_certified_frontier(qualified)
    source_state = qualified["base"]["source_state"]
    contract = base.engine_contract(version)
    cache_document = deepcopy(successor_cache.document)
    require(len(canonical_bytes(cache_document)) <= MAX_CACHE_BYTES,
            "successor genesis cache exceeds its byte limit")
    body = {
        "schema": GENESIS_SCHEMA,
        "lineage_policy": POLICY,
        "merge_supported": False,
        "source": {
            "original_frontier_file": str(base.FRONTIER_PATH.relative_to(DIRECTORY)),
            "original_frontier_file_sha256": base.FRONTIER_FILE_SHA256,
            "original_frontier_digest": base.FRONTIER_DIGEST,
            "frontier_177_file": str(FRONTIER_PATH.relative_to(DIRECTORY)),
            "frontier_177_file_sha256": FRONTIER_FILE_SHA256,
            "frontier_177_digest": qualified["artefact"]["digest"],
            "branch_id": qualified["base"]["branch"]["branch_id"],
            "branch_digest": qualified["base"]["branch"]["digest"],
            "semantic_state_sha256":
                qualified["base"]["branch"]["semantic_state_sha256"],
            "operation_count": source_state["operation_count"],
            "operation_head": source_state["head"],
            "original_work_items": len(source_state["work"]),
            "original_work_sha256": digest(source_state["work"]),
            "totals": deepcopy(source_state["totals"]),
            "exact_events_sha256": digest(source_state["events"]),
            "exact_events_count": len(source_state["events"]),
        },
        "certified_lineage": {
            "original_193_to_189": {
                "events": deepcopy(base_events),
                "events_sha256": digest(base_events),
                "source_items": EXPECTED_ORIGINAL_ITEMS,
                "derived_items": EXPECTED_SOURCE_ITEMS,
                "derived_work_sha256":
                    qualified["base"]["artefact"]["derived_frontier"]["work_sha256"],
                "ordering": deepcopy(base_ordering),
                "ordering_sha256": digest(base_ordering),
            },
            "source_189_to_177": {
                "events": deepcopy(events),
                "events_sha256": digest(events),
                "source_items": EXPECTED_SOURCE_ITEMS,
                "derived_items": EXPECTED_DERIVED_ITEMS,
                "derived_work_sha256": digest(work),
                "ordering": deepcopy(ordering),
                "ordering_sha256": digest(ordering),
            },
            "policy": (
                "sixteen-administrative-closures-do-not-increment-search-counters"
            ),
        },
        "successor": {
            **contract,
            "first_sequence": source_state["operation_count"],
            "initial_work": deepcopy(work),
            "initial_work_sha256": digest(work),
            "initial_totals": deepcopy(source_state["totals"]),
            "historical_exact_events": deepcopy(source_state["events"]),
            "boundary_events": deepcopy(base_events) + deepcopy(events),
        },
        "cache_pin": {
            "cache_id": successor_cache.descriptor["cache_id"],
            "canonical_sha256": digest(cache_document),
            "maps_sha256": base.cache_maps_digest(cache_document),
            "document": cache_document,
        },
        "limits": {
            "max_frontier_bytes": MAX_FRONTIER_BYTES,
            "max_genesis_bytes": MAX_GENESIS_BYTES,
            "max_event_bytes": MAX_EVENT_BYTES,
            "max_cache_bytes": MAX_CACHE_BYTES,
            "max_runner_bytes": MAX_RUNNER_BYTES,
            "max_batch_bytes": MAX_BATCH_BYTES,
            "max_batch_operations": MAX_BATCH_OPERATIONS,
            "min_free_bytes": MIN_FREE_BYTES,
        },
    }
    result = signed(body)
    require(len(canonical_bytes(result)) <= MAX_GENESIS_BYTES,
            "177 bridge genesis exceeds its byte limit")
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


def check_resources(root, additional=0):
    require(type(additional) is int and additional >= 0,
            "invalid projected runner bytes")
    require(base.tree_bytes(root) + additional <= MAX_RUNNER_BYTES,
            "runner byte quota would be crossed")
    require(shutil.disk_usage(root).free - additional >= MIN_FREE_BYTES,
            "runner free-space reserve would be crossed")


def create_fixture_runner(qualified, destination, version, crash_at=None):
    require(crash_at in (None, "after_store", "after_control",
                         "after_descriptor", "after_publish"),
            "invalid runner creation crash point")
    destination = Path(os.path.abspath(destination))
    require(not destination.exists(), "runner destination already exists")
    parent = destination.parent
    info = parent.lstat()
    require(stat.S_ISDIR(info.st_mode) and not parent.is_symlink()
            and parent.resolve(strict=True) == parent,
            "runner parent must be an existing real directory")
    for protected in (base.frontier_module.BRANCH_ROOT.resolve(strict=True),
                      (DIRECTORY / "checkpoints").resolve(strict=True)):
        try:
            destination.relative_to(protected)
        except ValueError:
            pass
        else:
            raise BridgeError("runner destination is inside a protected source root")
    destination.mkdir(mode=0o700)
    base.fsync_directory(parent)
    published = False
    try:
        branch_descriptor = base.read_canonical(
            base.BRANCH_ROOT / "branch.json", "source branch descriptor", 1024 * 1024)
        require(file_sha(base.BRANCH_ROOT / "branch.json") ==
                base.BRANCH_DESCRIPTOR_SHA256,
                "source branch descriptor file changed")
        source_cache = base.v3.v2.base.make_cache(
            base.BRANCH_ROOT / "cache.json", branch_descriptor["cache_id"])
        successor_cache = base.branch_module.clone_cache(
            source_cache.document, destination / "cache.json")
        require(successor_cache.descriptor["cache_id"] !=
                source_cache.descriptor["cache_id"],
                "successor reused the source cache identity")
        base.write_exclusive(destination / ".lock", {})
        genesis = genesis_document(qualified, successor_cache, version)
        base.write_exclusive(destination / "genesis.json", genesis)
        scope = f"{SCOPE_PREFIX}-{version}-v1"
        base.segment.create_store(
            destination / "store", scope=scope,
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
        manifest = base.segment.load_manifest(destination / "store")
        head = base.segment.scan_store(destination / "store")["head"]
        boundary = {
            "schema": base.handoff.SEMANTIC_BOUNDARY_SCHEMA,
            "qualifier_sha256": base.handoff.SEMANTIC_SHA256,
            "operation_count": 0,
            "operation_head": genesis["digest"],
            "state_sha256": state_digest(active_state(genesis)),
        }
        binding = base.handoff.store_binding(destination / "store", manifest, boundary)
        control = base.handoff.control_document(
            os.urandom(16).hex(), binding, 0, "committed", head, None, None)
        base.handoff.create_control_directory(
            destination / "control", control, MIN_FREE_BYTES)
        if crash_at == "after_control":
            raise RuntimeError("injected crash after control creation")
        base.write_exclusive(
            destination / "runner.json", runner_descriptor(genesis, manifest, control))
        check_resources(destination)
        base.fsync_directory(destination)
        if crash_at == "after_descriptor":
            raise RuntimeError("injected crash after descriptor creation")
        published = True
        base.fsync_directory(parent)
        if crash_at == "after_publish":
            raise RuntimeError("injected crash after runner publication")
        return validate_runner(destination)
    finally:
        if not published:
            shutil.rmtree(destination, ignore_errors=True)


def validate_genesis(genesis):
    require(isinstance(genesis, dict) and set(genesis) == {
        "schema", "lineage_policy", "merge_supported", "source",
        "certified_lineage", "successor", "cache_pin", "limits", "digest",
    }, "177 genesis keys changed")
    require(genesis["schema"] == GENESIS_SCHEMA
            and genesis["lineage_policy"] == POLICY
            and genesis["merge_supported"] is False
            and genesis["digest"] == digest({
                key: value for key, value in genesis.items() if key != "digest"
            }), "177 genesis policy or digest changed")
    lineage = genesis["certified_lineage"]
    old = lineage["original_193_to_189"]
    new = lineage["source_189_to_177"]
    require(len(old["events"]) == 4 and old["events_sha256"] == digest(old["events"])
            and len(new["events"]) == 12
            and new["events_sha256"] == digest(new["events"]),
            "177 genesis certificate event sets changed")
    require([event["source_index"] for event in new["events"]] ==
            list(reversed(EXPECTED_REMOVAL_INDICES)),
            "177 genesis event ordering changed")
    live_count = EXPECTED_SOURCE_ITEMS
    live_digest = old["derived_work_sha256"]
    for event_index, event in enumerate(new["events"]):
        require(event["schema"] == REMOVAL_EVENT_SCHEMA
                and event["event_index"] == event_index
                and event["digest"] == digest({
                    key: value for key, value in event.items() if key != "digest"
                }) and event["before_work_items"] == live_count
                and event["before_work_sha256"] == live_digest
                and event["after_work_items"] == live_count - 1,
                "177 genesis removal chain changed")
        live_count -= 1
        live_digest = event["after_work_sha256"]
    require(live_count == EXPECTED_DERIVED_ITEMS
            and live_digest == new["derived_work_sha256"],
            "177 genesis removal chain result changed")
    successor = genesis["successor"]
    contract = base.engine_contract(successor["version"])
    require(all(successor[key] == value for key, value in contract.items()),
            "177 successor engine binding changed")
    require(len(successor["initial_work"]) == EXPECTED_DERIVED_ITEMS
            and successor["initial_work_sha256"] == digest(successor["initial_work"])
            == new["derived_work_sha256"]
            and successor["boundary_events"] == old["events"] + new["events"],
            "177 successor work or boundary history changed")
    for item in successor["initial_work"]:
        base.v3.core.validate_work(item)
    pinned = genesis["cache_pin"]["document"]
    source_branch = base.read_canonical(
        base.BRANCH_ROOT / "branch.json", "source branch descriptor", 1024 * 1024)
    source_cache = base.v3.v2.base.make_cache(
        base.BRANCH_ROOT / "cache.json", source_branch["cache_id"])
    source_cache._validate(pinned)
    require(pinned["cache_id"] != source_cache.document["cache_id"]
            and base.cache_maps(pinned) == base.cache_maps(source_cache.document),
            "177 genesis cache is not a fresh exact-map clone")
    class CacheView:
        document = pinned
        descriptor = {"cache_id": pinned["cache_id"]}
    expected = genesis_document(
        qualify_production_boundary(), CacheView(), successor["version"])
    require(genesis == expected,
            "genesis differs from independently rebuilt 177 boundary")
    return genesis


def validate_runner(path):
    root = Path(os.path.abspath(path))
    require(stat.S_ISDIR(os.lstat(root).st_mode) and not root.is_symlink()
            and root.resolve(strict=True) == root,
            "runner root is unsafe")
    base.exact_runner_entries(root)
    descriptor = base.read_canonical(
        root / "runner.json", "runner descriptor", 1024 * 1024)
    genesis = validate_genesis(base.read_canonical(
        root / "genesis.json", "runner genesis", MAX_GENESIS_BYTES + 1))
    require(isinstance(descriptor, dict) and set(descriptor) == {
        "schema", "lineage_policy", "merge_supported", "genesis_digest",
        "engine_version", "operation_schema", "cache_id", "cache_maps_sha256",
        "store_manifest_digest", "handoff_id", "initial_control_digest",
        "limits", "digest",
    }, "177 runner descriptor keys changed")
    require(descriptor["schema"] == RUNNER_SCHEMA
            and descriptor["digest"] == digest({
                key: value for key, value in descriptor.items() if key != "digest"
            }) and descriptor["lineage_policy"] == POLICY
            and descriptor["merge_supported"] is False
            and descriptor["genesis_digest"] == genesis["digest"]
            and descriptor["engine_version"] == genesis["successor"]["version"]
            and descriptor["operation_schema"] ==
            genesis["successor"]["operation_schema"]
            and descriptor["cache_id"] == genesis["cache_pin"]["cache_id"]
            and descriptor["limits"] == genesis["limits"],
            "177 runner descriptor binding changed")
    cache = base.v3.v2.base.make_cache(root / "cache.json", descriptor["cache_id"])
    pinned = genesis["cache_pin"]["document"]
    require(digest(pinned) == genesis["cache_pin"]["canonical_sha256"]
            and base.cache_maps_digest(pinned) == descriptor["cache_maps_sha256"]
            == genesis["cache_pin"]["maps_sha256"],
            "177 runner cache pin changed")
    base.cache_extends(cache.document, pinned)
    manifest = base.segment.load_manifest(root / "store")
    require(manifest["digest"] == descriptor["store_manifest_digest"]
            and manifest["operation_schema"] == descriptor["operation_schema"]
            and manifest["scope"] ==
            f"{SCOPE_PREFIX}-{descriptor['engine_version']}-v1"
            and manifest["genesis"]["predecessor"] == genesis
            and manifest["genesis"]["first_sequence"] ==
            genesis["successor"]["first_sequence"]
            and manifest["genesis"]["previous_operation_digest"] == genesis["digest"],
            "177 runner store genesis changed")
    require(manifest["limits"] == {
        "max_store_bytes": 96 * 1024 * 1024,
        "min_free_bytes": MIN_FREE_BYTES,
        "max_segment_uncompressed_bytes": MAX_BATCH_BYTES,
        "max_segment_compressed_bytes": MAX_BATCH_BYTES,
        "max_operations_per_segment": MAX_BATCH_OPERATIONS,
    }, "177 runner store limits changed")
    control = base.handoff.reconcile(root / "control")
    require(control["handoff_id"] == descriptor["handoff_id"]
            and control["binding"]["manifest_digest"] == manifest["digest"]
            and control["binding"]["semantic_boundary"]["state_sha256"] ==
            state_digest(active_state(genesis)),
            "177 runner control binding changed")
    initial_head = {
        "segment_count": 0, "operation_count": 0,
        "next_sequence": manifest["genesis"]["first_sequence"],
        "last_operation_digest": manifest["genesis"]["previous_operation_digest"],
        "last_segment_digest": manifest["digest"],
    }
    initial_control = base.handoff.control_document(
        descriptor["handoff_id"], control["binding"], 0, "committed",
        initial_head, None, None)
    require(initial_control["digest"] == descriptor["initial_control_digest"],
            "177 runner initial control binding changed")
    check_resources(root)
    return {"path": root, "descriptor": descriptor, "genesis": genesis,
            "cache": cache, "manifest": manifest, "control": control}


def runtime_for(validated):
    return base.runtime_for(validated)


def replay_runner(path):
    validated = validate_runner(path)
    runtime = runtime_for(validated)
    state = active_state(validated["genesis"])
    version = validated["descriptor"]["engine_version"]
    state, metadata = base.segment.replay_store(
        validated["path"] / "store", state,
        lambda current, operation: base.apply_operation(
            current, operation, runtime, version),
        expected_head=validated["control"]["durable_head"])
    require(metadata["anchor_lag"] == 0
            and metadata["head"] == validated["control"]["durable_head"],
            "177 runner semantic replay differs from durable head")
    return validated, runtime, state, metadata


def request_id(descriptor, control, operation_count):
    return digest({
        "schema": "erdos1052-a55-certified-177-frontier-append-request-v1",
        "runner_digest": descriptor["digest"],
        "generation": control["generation"],
        "control_digest": control["digest"],
        "operation_count": operation_count,
    })


def advance_fixture_runner(path, operation_limit, *, transition_id,
                           expected_generation, expected_control_digest,
                           crash_at=None, memory_mib=512, wall_seconds=30):
    require(type(operation_limit) is int
            and 0 < operation_limit <= MAX_BATCH_OPERATIONS,
            "invalid operation limit")
    require(type(memory_mib) is int and 64 <= memory_mib <= 4096,
            "invalid memory limit")
    require(isinstance(wall_seconds, (int, float)) and wall_seconds > 0,
            "invalid wall-clock limit")
    with base.runner_lock(path):
        validated, runtime, state, _ = replay_runner(path)
        control = validated["control"]
        expected_id = request_id(validated["descriptor"], {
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
        manager = base.v3.manager if version == "v3" else base.v4.v3.manager
        manager.install_memory_guard(memory_mib)
        stop, timed_out = Event(), Event()
        def wall_guard():
            if not stop.wait(wall_seconds):
                timed_out.set()
                manager.terminate_pari()
        timer = Thread(target=wall_guard, daemon=True,
                       name=f"certified-177-frontier-{version}-wall")
        timer.start()
        started = monotonic()
        try:
            for _ in range(operation_limit):
                if (not state["work"] or timed_out.is_set()
                        or monotonic() - started >= wall_seconds):
                    break
                operation = base.next_operation(state, runtime, version)
                require(not timed_out.is_set(),
                        "wall-clock limit reached during derivation", TimeoutError)
                operations.append(operation)
                base.apply_operation(state, operation, runtime, version)
                require(len(canonical_bytes(operations)) <= MAX_BATCH_BYTES,
                        "operation batch byte quota would be crossed")
                check_resources(validated["path"])
        finally:
            stop.set()
            timer.join()
        require(operations, "bounded batch produced no operation")
        check_resources(validated["path"], len(canonical_bytes(operations)) + 4096)
        result = base.handoff.append_storage_batch(
            validated["path"] / "control", operations,
            transition_id=transition_id,
            expected_generation=expected_generation,
            expected_control_digest=expected_control_digest,
            crash_at=crash_at)
        _, _, replayed, _ = replay_runner(path)
        return {"outcome": result["append_outcome"],
                "control": base.handoff.reconcile(validated["path"] / "control"),
                "state": replayed, "operations": len(operations)}


def expect_error(function, fragment):
    try:
        function()
    except (BridgeError, base.handoff.HandoffError, base.segment.StoreError,
            OSError, RuntimeError, ValueError) as error:
        require(fragment in str(error), f"wrong rejection: {error}", AssertionError)
    else:
        raise AssertionError(f"expected rejection containing {fragment!r}")


def selftest():
    protected = {
        FRONTIER_PATH: FRONTIER_PATH.read_bytes(),
        base.FRONTIER_PATH: base.FRONTIER_PATH.read_bytes(),
    }
    protected.update({path: path.read_bytes()
                      for path in base.frontier_module.BRANCH_ROOT.rglob("*")
                      if path.is_file()})
    qualified = qualify_production_boundary()
    work, old_events, events, old_order, ordering = \
        project_certified_frontier(qualified)
    require(len(work) == 177 and len(old_events) == 4 and len(events) == 12
            and len(old_order) == 189 and len(ordering) == 177,
            "qualified 177 boundary size mismatch")
    require([event["source_index"] for event in events] ==
            list(reversed(EXPECTED_REMOVAL_INDICES)),
            "qualified 177 event order changed")

    with tempfile.TemporaryDirectory(
            prefix=".certified-177-bridge-selftest-", dir=DIRECTORY) as name:
        root = Path(name)
        for point in ("after_store", "after_control", "after_descriptor"):
            target = root / f"crash-{point}"
            expect_error(lambda p=point, t=target: create_fixture_runner(
                qualified, t, "v3", crash_at=p), "injected crash")
            require(not target.exists(), f"partial runner survived {point}")

        published = root / "published"
        expect_error(lambda: create_fixture_runner(
            qualified, published, "v3", crash_at="after_publish"),
            "injected crash")
        checked = validate_runner(published)

        def resign(document):
            document["digest"] = digest({
                key: value for key, value in document.items() if key != "digest"
            })
            return document

        changed_event = deepcopy(checked["genesis"])
        event = changed_event["certified_lineage"]["source_189_to_177"]["events"][0]
        event["reason"] += " false"
        changed_event["certified_lineage"]["source_189_to_177"]["events"][0] = signed({
            key: value for key, value in event.items() if key != "digest"
        })
        new_lineage = changed_event["certified_lineage"]["source_189_to_177"]
        new_lineage["events_sha256"] = digest(new_lineage["events"])
        changed_event["successor"]["boundary_events"] = (
            changed_event["certified_lineage"]["original_193_to_189"]["events"]
            + new_lineage["events"])
        expect_error(lambda: validate_genesis(resign(changed_event)),
                     "independently rebuilt 177 boundary")

        changed_order = deepcopy(checked["genesis"])
        links = changed_order["certified_lineage"]["source_189_to_177"]
        links["ordering"][0]["source_193_index"] += 1
        links["ordering_sha256"] = digest(links["ordering"])
        expect_error(lambda: validate_genesis(resign(changed_order)),
                     "independently rebuilt 177 boundary")

        changed_work = deepcopy(checked["genesis"])
        changed_work["successor"]["initial_work"][0:2] = reversed(
            changed_work["successor"]["initial_work"][0:2])
        changed_work["successor"]["initial_work_sha256"] = digest(
            changed_work["successor"]["initial_work"])
        changed_work["certified_lineage"]["source_189_to_177"][
            "derived_work_sha256"] = changed_work["successor"]["initial_work_sha256"]
        expect_error(lambda: validate_genesis(resign(changed_work)),
                     "removal chain result changed")

        for version in ("v3", "v4"):
            runner = root / f"runner-{version}"
            initial_runner = create_fixture_runner(qualified, runner, version)
            initial = initial_runner["control"]
            token = request_id(initial_runner["descriptor"], initial, 1)
            try:
                advance_fixture_runner(
                    runner, 1, transition_id=token,
                    expected_generation=0,
                    expected_control_digest=initial["digest"],
                    crash_at="after_segment")
            except OSError:
                pass
            recovered = base.handoff.reconcile(runner / "control")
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
                    qualified["base"]["source_state"]["operation_count"] + 1,
                    f"{version} replay did not advance exactly once")

    after = {
        FRONTIER_PATH: FRONTIER_PATH.read_bytes(),
        base.FRONTIER_PATH: base.FRONTIER_PATH.read_bytes(),
    }
    after.update({path: path.read_bytes()
                  for path in base.frontier_module.BRANCH_ROOT.rglob("*")
                  if path.is_file()})
    require(after == protected, "177 bridge self-test changed a source artefact")
    print("certified 177 frontier resumable bridge fixture self-test: ok")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest",))
    arguments = parser.parse_args()
    if arguments.action == "selftest":
        selftest()
    base.v3.manager.support.PARI.close()
    base.v4.v3.manager.support.PARI.close()


if __name__ == "__main__":
    main()
