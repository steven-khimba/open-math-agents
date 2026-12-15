#!/usr/bin/env python3
"""Qualification-only semantic boundary from production v2 to production v3.

Historical operations are replayed exclusively with the pinned v2 engine.  A
bridge record then binds their exact terminal state and current cache snapshot
to a separately validated v3 manifest.  The first post-boundary operation is
derived and replayed with v3.  This module writes only temporary self-test data;
it has no migration, publication, or search command.
"""

from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import shutil
import sys
import tempfile


DIRECTORY = Path(__file__).resolve().parent
MODULE_PATH = Path(__file__).resolve()
SEMANTIC_PATH = DIRECTORY / "erdos1052-a55-semantic-segment-adapter.py"
V3_PATH = DIRECTORY / "erdos1052-a55-event-dfs-production-v3.py"
SEMANTIC_SHA256 = "474ef812503b3574e1a6788267e93485b6d0a92b0280779feec18c1d31c575ea"
V3_SHA256 = "fb9158863c101cfc9d0bf54dc6f6812dbfdffbd22d5b468cbb97e437c88eda8f"
SCHEMA = "erdos1052-a55-v2-v3-semantic-bridge-v1"
STATE_SCHEMA = "erdos1052-a55-v2-terminal-state-v1"
MODULE_SHA256 = sha256(MODULE_PATH.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load_module(name, path, expected):
    require(file_sha(path) == expected, f"pinned module changed: {path.name}")
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


require(sys.flags.optimize == 0, "optimised Python disables audited assertions")
semantic = load_module("erdos1052_v2_v3_bridge_semantic", SEMANTIC_PATH,
                       SEMANTIC_SHA256)
v3 = load_module("erdos1052_v2_v3_bridge_v3", V3_PATH, V3_SHA256)
v2 = semantic.production


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def digest(value):
    return sha256(canonical_bytes(value)).hexdigest()


def exact_keys(value, keys, message):
    require(isinstance(value, dict) and set(value) == set(keys), message)


def clone_cache(source_document, destination):
    """Clone one captured cache document to a fresh v3 cache identity."""
    target = v3.base.make_cache(destination)
    target._validate(source_document)
    document = deepcopy(source_document)
    document["cache_id"] = target.document["cache_id"]
    v3.base.cache_module.atomic_write(target.path, document)
    cloned = v3.base.make_cache(target.path, document["cache_id"])
    require(cloned.document["factors"] == source_document["factors"]
            and cloned.document["classifications"]
            == source_document["classifications"],
            "v3 cache clone changed the captured maps")
    require(cloned.document["cache_id"] != source_document["cache_id"],
            "v3 cache clone reused the v2 identity")
    return cloned


def state_document(state):
    return {
        "schema": STATE_SCHEMA,
        "operation_count": state["operation_count"],
        "operation_head": state["head_digest"],
        "work": deepcopy(state["work"]),
        "totals": deepcopy(state["totals"]),
        "exact_events": deepcopy(state["exact_events"]),
    }


def validate_state(document):
    exact_keys(document, {"schema", "operation_count", "operation_head", "work",
                          "totals", "exact_events"},
               "bridge state keys mismatch")
    require(document["schema"] == STATE_SCHEMA, "bridge state schema mismatch")
    require(type(document["operation_count"]) is int
            and document["operation_count"] >= 0,
            "bridge operation count is invalid")
    require(isinstance(document["operation_head"], str)
            and len(document["operation_head"]) == 64,
            "bridge operation head is invalid")
    require(isinstance(document["work"], list) and document["work"],
            "bridge work stack is empty or invalid")
    for item in document["work"]:
        v3.core.validate_work(item)
    exact_keys(document["totals"], {"visits", "prunes", "solutions"},
               "bridge total keys mismatch")
    require(all(type(document["totals"][key]) is int
                and document["totals"][key] >= 0
                for key in ("visits", "prunes")),
            "bridge counters are invalid")
    require(isinstance(document["totals"]["solutions"], list)
            and isinstance(document["exact_events"], list),
            "bridge result collections are invalid")


def bridge_document(v2_manifest, v2_manifest_sha256, source_cache_sha256,
                    state, v3_manifest, v3_cache_sha256):
    boundary = state_document(state)
    document = {
        "schema": SCHEMA,
        "bridge_module_sha256": MODULE_SHA256,
        "historical": {
            "engine": "production-v2",
            "adapter_sha256": v2.ADAPTER_SHA256,
            "manifest_sha256": v2_manifest_sha256,
            "manifest_digest": v2_manifest["digest"],
            "registry_sha256": v2_manifest["registry_sha256"],
            "cache_id": v2_manifest["cache"]["cache_id"],
            "cache_sha256": source_cache_sha256,
        },
        "successor": {
            "engine": "production-v3-four-exact-prunes",
            "adapter_sha256": V3_SHA256,
            "manifest_digest": v3_manifest["digest"],
            "registry_sha256": v3_manifest["registry_sha256"],
            "cache_id": v3_manifest["cache"]["cache_id"],
            "cache_sha256": v3_cache_sha256,
        },
        "boundary": boundary,
        "boundary_sha256": digest(boundary),
    }
    document["digest"] = digest(document)
    return document


def validate_bridge(document, v2_manifest, v3_manifest,
                    v2_cache_document, v3_cache_document,
                    expected_boundary):
    exact_keys(document, {"schema", "bridge_module_sha256", "historical",
                          "successor", "boundary", "boundary_sha256", "digest"},
               "bridge keys mismatch")
    require(document["schema"] == SCHEMA, "bridge schema mismatch")
    require(document["bridge_module_sha256"] == MODULE_SHA256,
            "bridge module changed")
    exact_keys(document["historical"], {"engine", "adapter_sha256",
                                        "manifest_sha256", "manifest_digest",
                                        "registry_sha256", "cache_id",
                                        "cache_sha256"},
               "historical bridge keys mismatch")
    exact_keys(document["successor"], {"engine", "adapter_sha256",
                                       "manifest_digest", "registry_sha256",
                                       "cache_id", "cache_sha256"},
               "successor bridge keys mismatch")
    require(document["historical"]["engine"] == "production-v2"
            and document["historical"]["adapter_sha256"] == v2.ADAPTER_SHA256
            and document["historical"]["manifest_sha256"]
            == sha256(canonical_bytes(v2_manifest) + b"\n").hexdigest()
            and document["historical"]["manifest_digest"] == v2_manifest["digest"]
            and document["historical"]["registry_sha256"]
            == v2_manifest["registry_sha256"]
            and document["historical"]["cache_id"]
            == v2_manifest["cache"]["cache_id"]
            == v2_cache_document["cache_id"]
            and document["historical"]["cache_sha256"]
            == digest(v2_cache_document),
            "historical engine binding mismatch")
    require(document["successor"]["engine"]
            == "production-v3-four-exact-prunes"
            and document["successor"]["adapter_sha256"] == V3_SHA256
            and document["successor"]["manifest_digest"] == v3_manifest["digest"]
            and document["successor"]["registry_sha256"] == v3.REGISTRY_SHA256
            and document["successor"]["cache_id"]
            == v3_manifest["cache"]["cache_id"]
            == v3_cache_document["cache_id"]
            and document["successor"]["cache_sha256"]
            == digest(v3_cache_document),
            "successor engine binding mismatch")
    require(v2_manifest["case"] == v3_manifest["case"]
            and v2_manifest["roots"] == v3_manifest["roots"]
            and v2_manifest["baseline"] == v3_manifest["baseline"]
            and v2_manifest["source"] == v3_manifest["source"],
            "v2 and v3 search origins differ")
    require(v3_manifest["registry"][:len(v2_manifest["registry"])]
            == v2_manifest["registry"]
            and len(v3_manifest["registry"]) == len(v2_manifest["registry"]) + 1,
            "v3 registry is not a one-rule extension of v2")
    require(v2_cache_document["factors"] == v3_cache_document["factors"]
            and v2_cache_document["classifications"]
            == v3_cache_document["classifications"]
            and v3_manifest["cache"]["initial_factors"]
            == len(v3_cache_document["factors"])
            and v3_manifest["cache"]["initial_classifications"]
            == len(v3_cache_document["classifications"]),
            "successor cache is not an exact captured-map clone")
    validate_state(document["boundary"])
    require(canonical_bytes(document["boundary"])
            == canonical_bytes(expected_boundary),
            "bridge terminal state differs from verified v2 replay")
    require(document["boundary_sha256"] == digest(document["boundary"]),
            "bridge boundary digest mismatch")
    unsigned = {key: value for key, value in document.items() if key != "digest"}
    require(document["digest"] == digest(unsigned), "bridge digest mismatch")


def qualify_fixture(legacy_path, work_root, *, operation_limit):
    """Build and exercise one temporary v2→v3 boundary."""
    require(type(operation_limit) is int and operation_limit > 0,
            "fixture operation limit must be positive")
    work_root = Path(work_root)
    work_root.mkdir(parents=True, exist_ok=False)
    handle = semantic.LegacyHandle(legacy_path)
    try:
        names = handle.operation_names()
        require(operation_limit <= len(names), "fixture prefix is too short")
        manifest = handle.read_manifest()
        v2.validate_manifest(manifest)
        source_cache = semantic.read_canonical(manifest["cache"]["path"],
                                               "captured v2 cache")
        require(source_cache["cache_id"] == manifest["cache"]["cache_id"],
                "v2 cache identity differs from manifest")
        source_cache_sha256 = digest(source_cache)
        historical_cache = semantic.clone_cache(
            manifest, source_cache, work_root / "v2-replay-cache.json")
        runtime = v2.ProductionRuntime(manifest["case"], historical_cache)
        state = semantic.initial_semantic_state(manifest)
        for sequence, name in enumerate(names[:operation_limit]):
            operation = handle.read_operation(name)
            require(name == v2.core.op_name(sequence, operation.get("digest", "")),
                    "historical operation filename mismatch")
            state = semantic.apply_semantic(state, operation, runtime)
        manifest_sha256 = sha256(canonical_bytes(manifest) + b"\n").hexdigest()
    finally:
        handle.close()

    # The successor manifest is constructed from the same immutable source
    # roots, but its cache starts from the exact captured v2 cache maps.
    v3.verify_inherited_registry()
    snapshot = v3.v2.source_snapshot()
    v3.verify_fourth_artifacts(snapshot)
    successor_cache = clone_cache(source_cache, work_root / "v3-cache.json")
    successor_manifest = v3.manifest_document(
        snapshot, successor_cache.path, successor_cache)
    v3.validate_manifest(successor_manifest)
    successor_cache_document = deepcopy(successor_cache.document)
    successor_cache_sha256 = digest(successor_cache_document)
    bridge = bridge_document(
        manifest, manifest_sha256, source_cache_sha256, state,
        successor_manifest, successor_cache_sha256)
    validate_bridge(bridge, manifest, successor_manifest,
                    source_cache, successor_cache_document,
                    state_document(state))

    # The first continued operation starts at the old sequence and old head;
    # the manifest digest is provenance, not a replacement chain predecessor.
    successor_runtime = v3.v2.ProductionRuntime(
        successor_manifest["case"], successor_cache)
    before = bridge["boundary"]["work"][0]
    sequence = bridge["boundary"]["operation_count"]
    previous = bridge["boundary"]["operation_head"]
    result = v3.v2.derive_at(before, successor_runtime, sequence)
    operation = v3.core.operation_document(sequence, previous, before, result)
    v3.v2.validate_operation(
        operation, sequence, previous, before, successor_runtime)
    require(operation["sequence"] == operation_limit
            and operation["previous_digest"] == state["head_digest"],
            "first v3 operation does not extend the v2 head")

    # The fourth rule must be live at the boundary even when the real first
    # item happens not to reach that exact state.
    try:
        successor_runtime.factors(v3.cert4.RESIDUAL_DENOMINATOR)
    except ArithmeticError:
        pass
    else:
        raise AssertionError("v3 fourth target reached factorisation")
    return bridge, successor_manifest, source_cache, successor_cache_document, operation


def expect_error(function, text):
    try:
        function()
    except ValueError as error:
        require(text in str(error), f"wrong rejection: {error}")
    else:
        raise AssertionError(f"expected rejection containing: {text}")


def selftest():
    source_paths = v2.core.operation_paths(semantic.LEGACY_PATH)
    require(len(source_paths) >= 17, "production prefix is unexpectedly short")
    legacy_manifest = semantic.read_canonical(
        semantic.LEGACY_PATH / "manifest.json", "production legacy manifest")
    snapshot = v3.v2.source_snapshot()
    immutable_paths = {
        semantic.LEGACY_PATH / "manifest.json",
        Path(legacy_manifest["cache"]["path"]),
        v3.v2.SOURCE_OUTER,
        snapshot["inner_path"], snapshot["frontier_path"], snapshot["cache_path"],
        *source_paths[:17],
    }
    source_bytes = {
        path: path.read_bytes() for path in immutable_paths
    }
    with tempfile.TemporaryDirectory(prefix=".erdos1052-v2-v3-bridge-",
                                     dir=DIRECTORY) as temporary_name:
        root = Path(temporary_name)
        fixture = root / "legacy"
        (fixture / "operations").mkdir(parents=True)
        shutil.copy2(semantic.LEGACY_PATH / "manifest.json",
                     fixture / "manifest.json")
        for path in source_paths[:17]:
            shutil.copy2(path, fixture / "operations" / path.name)
        bridge, successor_manifest, v2_cache, v3_cache, operation = qualify_fixture(
            fixture, root / "work", operation_limit=17)
        require(bridge["boundary"]["operation_count"] == 17
                and operation["sequence"] == 17
                and len(successor_manifest["registry"]) == 4,
                "qualified boundary summary mismatch")

        legacy_manifest = semantic.read_canonical(
            fixture / "manifest.json", "fixture manifest")
        changed = deepcopy(bridge)
        changed["boundary"]["operation_head"] = "0" * 64
        expect_error(lambda: validate_bridge(
            changed, legacy_manifest, successor_manifest,
            v2_cache, v3_cache, bridge["boundary"]),
            "terminal state differs from verified v2 replay")
        changed = deepcopy(bridge)
        changed["successor"]["registry_sha256"] = legacy_manifest["registry_sha256"]
        changed["digest"] = digest({key: value for key, value in changed.items()
                                    if key != "digest"})
        expect_error(lambda: validate_bridge(
            changed, legacy_manifest, successor_manifest,
            v2_cache, v3_cache, bridge["boundary"]),
            "successor engine binding mismatch")
        for field in ("manifest_sha256", "cache_id", "cache_sha256"):
            changed = deepcopy(bridge)
            changed["historical"][field] = "0" * 64
            changed["digest"] = digest({key: value for key, value in changed.items()
                                        if key != "digest"})
            expect_error(lambda changed=changed: validate_bridge(
                changed, legacy_manifest, successor_manifest,
                v2_cache, v3_cache, bridge["boundary"]),
                "historical engine binding mismatch")
        for field in ("cache_id", "cache_sha256"):
            changed = deepcopy(bridge)
            changed["successor"][field] = "0" * 64
            changed["digest"] = digest({key: value for key, value in changed.items()
                                        if key != "digest"})
            expect_error(lambda changed=changed: validate_bridge(
                changed, legacy_manifest, successor_manifest,
                v2_cache, v3_cache, bridge["boundary"]),
                "successor engine binding mismatch")
        changed_cache = deepcopy(v3_cache)
        changed_cache["factors"] = {}
        expect_error(lambda: validate_bridge(
            bridge, legacy_manifest, successor_manifest,
            v2_cache, changed_cache, bridge["boundary"]),
            "successor engine binding mismatch")
        changed = deepcopy(bridge)
        changed["boundary"]["totals"]["visits"] += 1
        changed["boundary_sha256"] = digest(changed["boundary"])
        changed["digest"] = digest({key: value for key, value in changed.items()
                                    if key != "digest"})
        expect_error(lambda: validate_bridge(
            changed, legacy_manifest, successor_manifest,
            v2_cache, v3_cache, bridge["boundary"]),
            "terminal state differs from verified v2 replay")

    require(all(path.read_bytes() == value for path, value in source_bytes.items()),
            "bridge self-test changed a source artefact")
    print("v2-to-v3 semantic bridge self-test: ok")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest",))
    arguments = parser.parse_args()
    if arguments.action == "selftest":
        selftest()
    v3.manager.support.PARI.close()
    v2.manager.support.PARI.close()


if __name__ == "__main__":
    main()
