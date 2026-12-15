#!/usr/bin/env python3
"""Fixture-only semantic boundary from immutable v3 history to a v4 suffix.

Every v3 operation is replayed with the pinned v3 validator. Only the exact
terminal cursor may seed a separately framed v4 operation chain. No saved
branch, suffix store, cache or search cursor is modified by this module.
"""

from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys
import tempfile


DIRECTORY = Path(__file__).resolve().parent
MODULE_PATH = Path(__file__).resolve()
V3_PATH = DIRECTORY / "erdos1052-a55-event-dfs-production-v3.py"
V4_PATH = DIRECTORY / "erdos1052-a55-event-dfs-production-v4.py"
V3_SHA256 = "fb9158863c101cfc9d0bf54dc6f6812dbfdffbd22d5b468cbb97e437c88eda8f"
V4_SHA256 = "0934b07cf5ae0383edbb42b7636b5a1623f43021bb999517a951d12a32e06dfe"
SCHEMA = "erdos1052-a55-v3-v4-semantic-bridge-v1"
BOUNDARY_SCHEMA = "erdos1052-a55-v3-terminal-v4-genesis-v1"
MODULE_SHA256 = sha256(MODULE_PATH.read_bytes()).hexdigest()


class BridgeError(ValueError):
    pass


def require(condition, message, error=BridgeError):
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
    sys.modules[name] = module
    try:
        specification.loader.exec_module(module)
    except Exception:
        sys.modules.pop(name, None)
        raise
    return module


v3 = load_module("erdos1052_v3_v4_bridge_v3", V3_PATH, V3_SHA256)
v4 = load_module("erdos1052_v3_v4_bridge_v4", V4_PATH, V4_SHA256)


def initial_state(manifest):
    return {
        "work": deepcopy(manifest["roots"]),
        "totals": deepcopy(manifest["baseline"]),
        "events": [], "head": manifest["digest"], "operation_count": 0,
    }


def apply_result(state, operation):
    state["work"] = v3.core.apply_result(state["work"], operation)
    state["totals"]["visits"] += operation["visit_delta"]
    state["totals"]["prunes"] += operation["prune_delta"]
    state["totals"]["solutions"] = sorted(
        set(state["totals"]["solutions"]) | set(operation["solutions"]))
    state["events"].extend(deepcopy(operation["exact_events"]))
    state["head"] = operation["digest"]
    state["operation_count"] += 1
    return state


def replay_v3(manifest, operations, runtime):
    validate_runtime_binding(runtime, manifest, "v3")
    state = initial_state(manifest)
    for sequence, operation in enumerate(operations):
        require(state["work"], "v3 operation follows an exhausted cursor")
        v3.v2.validate_operation(
            operation, sequence, state["head"], state["work"][0], runtime)
        apply_result(state, operation)
    return state


def boundary_state(state):
    require(state["work"], "cannot upgrade an exhausted v3 cursor")
    document = {
        "schema": BOUNDARY_SCHEMA,
        "operation_count": state["operation_count"],
        "operation_head": state["head"],
        "before": deepcopy(state["work"][0]),
        "before_state_id": state["work"][0]["state"]["id"],
        "work": deepcopy(state["work"]),
        "totals": deepcopy(state["totals"]),
        "exact_events": deepcopy(state["events"]),
    }
    document["digest"] = digest(document)
    return document


def bridge_document(v3_manifest, v4_manifest, state, v3_cache, v4_cache):
    # Creation is the one point at which the immutable snapshots must exactly
    # equal the live manifest-named cache files. Later suffix replay may grow
    # those files, but may never change a captured entry.
    validate_manifest_cache(
        v3_manifest, v3_cache, "v3", compare_live=True)
    validate_manifest_cache(
        v4_manifest, v4_cache, "v4", exact_initial=True, compare_live=True)
    boundary = boundary_state(state)
    document = {
        "schema": SCHEMA, "bridge_module_sha256": MODULE_SHA256,
        "semantic_policy": v4.SEMANTIC_UPGRADE,
        "historical": {
            "engine": "production-v3", "adapter_sha256": V3_SHA256,
            "manifest_digest": v3_manifest["digest"],
            "registry_sha256": v3.REGISTRY_SHA256,
            "operation_schema": v3.core.OP_SCHEMA,
            "operation_count": state["operation_count"],
            "operation_head": state["head"],
        },
        "successor": {
            "engine": v4.MODE, "adapter_sha256": V4_SHA256,
            "manifest_digest": v4_manifest["digest"],
            "registry_sha256": v4.REGISTRY_SHA256,
            "operation_schema": v4.OPERATION_SCHEMA,
            "first_sequence": state["operation_count"],
            "previous_digest": state["head"],
            "before_state_id": boundary["before_state_id"],
        },
        "cache_bridge": {
            "v3_cache_id": v3_cache["cache_id"],
            "v4_cache_id": v4_cache["cache_id"],
            "v3_cache_sha256": digest(v3_cache),
            "v4_cache_sha256": digest(v4_cache),
            "factors_sha256": digest(v3_cache["factors"]),
            "classifications_sha256": digest(v3_cache["classifications"]),
        },
        "boundary": boundary,
    }
    document["digest"] = digest(document)
    return document


def validate_bridge(document, v3_manifest, v4_manifest,
                    v3_cache, v4_cache, expected_state):
    """Validate framing against an already independently replayed state."""
    keys = {"schema", "bridge_module_sha256", "semantic_policy", "historical",
            "successor", "cache_bridge", "boundary", "digest"}
    require(isinstance(document, dict) and set(document) == keys,
            "bridge keys changed")
    require(document["schema"] == SCHEMA, "bridge schema changed")
    require(document["bridge_module_sha256"] == MODULE_SHA256,
            "bridge module changed")
    require(document["semantic_policy"] == v4.SEMANTIC_UPGRADE,
            "bridge semantic policy changed")
    require(document["digest"] == digest({
        key: value for key, value in document.items() if key != "digest"}),
        "bridge digest changed")

    v3.validate_manifest(v3_manifest, refresh_source=False)
    v4.validate_manifest(v4_manifest, refresh_source=False)
    require(v3_manifest["case"] == v4_manifest["case"]
            and v3_manifest["roots"] == v4_manifest["roots"]
            and v3_manifest["baseline"] == v4_manifest["baseline"]
            and v3_manifest["source"] == v4_manifest["source"],
            "v3 and v4 search origins differ")

    bound3 = validate_manifest_cache(v3_manifest, v3_cache, "v3")
    bound4 = validate_manifest_cache(
        v4_manifest, v4_cache, "v4", exact_initial=True)

    expected_boundary = boundary_state(expected_state)
    require(document["boundary"] == expected_boundary,
            "boundary differs from independent v3 replay")
    require(document["historical"] == {
        "engine": "production-v3", "adapter_sha256": V3_SHA256,
        "manifest_digest": v3_manifest["digest"],
        "registry_sha256": v3.REGISTRY_SHA256,
        "operation_schema": v3.core.OP_SCHEMA,
        "operation_count": expected_state["operation_count"],
        "operation_head": expected_state["head"],
    }, "historical v3 binding changed")
    require(document["successor"] == {
        "engine": v4.MODE, "adapter_sha256": V4_SHA256,
        "manifest_digest": v4_manifest["digest"],
        "registry_sha256": v4.REGISTRY_SHA256,
        "operation_schema": v4.OPERATION_SCHEMA,
        "first_sequence": expected_state["operation_count"],
        "previous_digest": expected_state["head"],
        "before_state_id": expected_boundary["before_state_id"],
    }, "successor v4 binding changed")
    require(v3_cache["cache_id"] != v4_cache["cache_id"],
            "v4 cache reused the v3 cache identity")
    require(v3_cache["factors"] == v4_cache["factors"]
            and v3_cache["classifications"] == v4_cache["classifications"],
            "v4 cache is not an exact boundary map clone")
    require(document["cache_bridge"] == {
        "v3_cache_id": v3_cache["cache_id"],
        "v4_cache_id": v4_cache["cache_id"],
        "v3_cache_sha256": digest(v3_cache),
        "v4_cache_sha256": digest(v4_cache),
        "factors_sha256": digest(v3_cache["factors"]),
        "classifications_sha256": digest(v3_cache["classifications"]),
    }, "bridge cache binding changed")
    require(bound3.path.resolve() != bound4.path.resolve(),
            "v4 cache reused the v3 cache path")
    return document


def replay_v4_suffix(state, bridge, operations, runtime):
    require(state["operation_count"] == bridge["successor"]["first_sequence"]
            and state["head"] == bridge["successor"]["previous_digest"]
            and state["work"][0]["state"]["id"]
            == bridge["successor"]["before_state_id"],
            "v4 suffix does not start at the bridged stable cursor")
    for operation in operations:
        v4.apply_operation(state, operation, runtime)
    return state


def replay_combined(v3_manifest, v3_operations, v3_runtime,
                    v4_manifest, v4_operations, v4_runtime,
                    v3_cache, v4_cache, bridge):
    validate_runtime_binding(v3_runtime, v3_manifest, "v3", v3_cache)
    validate_runtime_binding(v4_runtime, v4_manifest, "v4", v4_cache)
    state = replay_v3(v3_manifest, v3_operations, v3_runtime)
    validate_bridge(bridge, v3_manifest, v4_manifest,
                    v3_cache, v4_cache, state)
    return replay_v4_suffix(state, bridge, v4_operations, v4_runtime)


def validate_manifest_cache(manifest, document, label, *, exact_initial=False,
                            compare_live=False):
    """Validate immutable boundary evidence for one manifest-named cache."""
    descriptor = manifest["cache"]
    path = Path(descriptor["path"])
    require(path.is_absolute() and path.resolve() == path,
            f"{label} manifest cache path is not canonical")
    cache = v3.v2.base.make_cache(path, descriptor["cache_id"])
    cache._validate(document)
    if compare_live:
        require(cache.document == document,
                f"{label} supplied cache differs from live manifest cache")
    require(document["cache_id"] == descriptor["cache_id"],
            f"{label} cache identity differs from manifest")
    counts = (len(document["factors"]), len(document["classifications"]))
    initial = (descriptor["initial_factors"],
               descriptor["initial_classifications"])
    require(counts == initial if exact_initial else
            counts[0] >= initial[0] and counts[1] >= initial[1],
            f"{label} cache counts differ from manifest boundary")
    return cache


def cache_extends(current, genesis, label):
    require(current["cache_id"] == genesis["cache_id"],
            f"{label} live cache identity differs from boundary snapshot")
    for section in ("factors", "classifications"):
        require(all(current[section].get(key) == value
                    for key, value in genesis[section].items()),
                f"{label} live cache changed a boundary {section} entry")
    return True


def validate_runtime_binding(runtime, manifest, label, genesis=None):
    """Require replay code to use the exact manifest case and named cache."""
    require(runtime.case_document == manifest["case"],
            f"{label} runtime case differs from manifest")
    require(runtime.cache is not None, f"{label} runtime has no cache")
    descriptor = manifest["cache"]
    require(runtime.cache.path.resolve() == Path(descriptor["path"]).resolve(),
            f"{label} runtime cache path differs from manifest")
    require(runtime.cache.descriptor["cache_id"] == descriptor["cache_id"],
            f"{label} runtime cache identity differs from manifest")
    runtime.cache._validate(runtime.cache.document)
    live = v3.v2.base.make_cache(
        Path(descriptor["path"]), descriptor["cache_id"])
    require(runtime.cache.document == live.document,
            f"{label} runtime cache document differs from live manifest cache")
    if genesis is not None:
        validate_manifest_cache(
            manifest, genesis, label, exact_initial=(label == "v4"))
        cache_extends(runtime.cache.document, genesis, label)
    return runtime


def clone_cache(source, destination):
    target = v3.v2.base.make_cache(destination)
    target._validate(source)
    document = deepcopy(source)
    document["cache_id"] = target.document["cache_id"]
    v3.v2.base.cache_module.atomic_write(target.path, document)
    return v3.v2.base.make_cache(target.path, document["cache_id"])


def expect_error(function, fragment):
    try:
        function()
    except (BridgeError, v4.V4Error, ValueError) as error:
        require(fragment in str(error), f"wrong rejection: {error}", AssertionError)
    else:
        raise AssertionError(f"expected rejection containing {fragment!r}")


def selftest():
    v3.verify_inherited_registry()
    v4.verify_registry()
    snapshot = v3.source_snapshot()
    protected = (v3.v2.SOURCE_OUTER, snapshot["inner_path"],
                 snapshot["frontier_path"], snapshot["cache_path"])
    before = {path: path.read_bytes() for path in protected}

    with tempfile.TemporaryDirectory(prefix=".v3-v4-bridge-selftest-",
                                     dir=DIRECTORY) as name:
        root = Path(name)
        cache3 = clone_cache(snapshot["cache"].document, root / "v3-cache.json")
        manifest3 = v3.manifest_document(snapshot, cache3.path, cache3)
        v3.validate_manifest(manifest3, refresh_source=False)
        runtime3 = v3.v2.ProductionRuntime(manifest3["case"], cache3)

        state0 = initial_state(manifest3)
        before0 = state0["work"][0]
        result3 = v3.v2.derive_at(before0, runtime3, 0)
        operation3 = v3.core.operation_document(
            0, manifest3["digest"], before0, result3)
        v3.v2.validate_operation(
            operation3, 0, manifest3["digest"], before0, runtime3)
        replayed3 = replay_v3(
            manifest3, [operation3],
            v3.v2.ProductionRuntime(manifest3["case"], cache3))
        require(replayed3["operation_count"] == 1 and replayed3["work"],
                "v3 fixture did not produce a live boundary")

        cache4 = clone_cache(cache3.document, root / "v4-cache.json")
        manifest4 = v4.manifest_document(snapshot, cache4.path, cache4)
        v4.validate_manifest(manifest4, refresh_source=False)
        genesis3 = deepcopy(cache3.document)
        genesis4 = deepcopy(cache4.document)
        bridge = bridge_document(
            manifest3, manifest4, replayed3, genesis3, genesis4)
        validate_bridge(bridge, manifest3, manifest4,
                        genesis3, genesis4, replayed3)

        runtime4 = v4.ProductionRuntime(manifest4["case"], cache4)
        before1 = replayed3["work"][0]
        result4 = v4.derive_at(before1, runtime4, 1)
        operation4 = v4.operation_document(
            1, replayed3["head"], before1, result4)
        v4.validate_operation(
            operation4, 1, replayed3["head"], before1,
            v4.ProductionRuntime(manifest4["case"], cache4))

        # Legitimate suffix cache growth must not stale immutable genesis
        # evidence. Choose a deterministic absent composite and certify it via
        # the ordinary cache path.
        exponent = 10
        cache_value = 2**exponent * 3
        while str(cache_value) in cache4.document["factors"]:
            exponent += 1
            cache_value = 2**exponent * 3
        cache4.factors(cache_value)
        require(cache4.document != genesis4
                and cache_extends(cache4.document, genesis4, "v4"),
                "fixture did not grow the v4 cache monotonically")
        final = replay_combined(
            manifest3, [operation3],
            v3.v2.ProductionRuntime(manifest3["case"], cache3),
            manifest4, [operation4],
            v4.ProductionRuntime(manifest4["case"], cache4),
            genesis3, genesis4, bridge)
        require(final["operation_count"] == 2
                and final["head"] == operation4["digest"],
                "combined replay did not cross the v3/v4 boundary exactly once")

        changed = deepcopy(bridge)
        changed["boundary"]["operation_head"] = "0" * 64
        changed["boundary"]["digest"] = digest({
            key: value for key, value in changed["boundary"].items()
            if key != "digest"})
        changed["digest"] = digest({
            key: value for key, value in changed.items() if key != "digest"})
        expect_error(lambda: validate_bridge(
            changed, manifest3, manifest4, genesis3,
            genesis4, replayed3),
            "boundary differs from independent v3 replay")

        changed_cache = deepcopy(genesis4)
        changed_cache["factors"] = {}
        changed_cache["digest"] = v3.v2.base.cache_module.digest(changed_cache)
        expect_error(lambda: validate_bridge(
            bridge, manifest3, manifest4, genesis3,
            changed_cache, replayed3),
            "cache counts differ from manifest boundary")

        arbitrary = clone_cache(
            genesis3, root / "arbitrary-v3-cache.json")
        expect_error(lambda: validate_bridge(
            bridge, manifest3, manifest4, arbitrary.document,
            genesis4, replayed3),
            "cache identity differs from manifest")

        wrong_runtime_cache = clone_cache(
            genesis3, root / "wrong-runtime-cache.json")
        expect_error(lambda: replay_combined(
            manifest3, [operation3],
            v3.v2.ProductionRuntime(manifest3["case"], wrong_runtime_cache),
            manifest4, [operation4],
            v4.ProductionRuntime(manifest4["case"], cache4),
            genesis3, genesis4, bridge),
            "runtime cache path differs from manifest")

        tamper_cache = v3.v2.base.make_cache(
            cache4.path, manifest4["cache"]["cache_id"])
        tampered_runtime = v4.ProductionRuntime(manifest4["case"], tamper_cache)
        tampered_runtime.cache.document = deepcopy(cache4.document)
        section = next(name for name in ("factors", "classifications")
                       if tampered_runtime.cache.document[name])
        removed = next(iter(tampered_runtime.cache.document[section]))
        tampered_runtime.cache.document[section].pop(removed)
        tampered_runtime.cache.document["digest"] = \
            v3.v2.base.cache_module.digest(tampered_runtime.cache.document)
        expect_error(lambda: replay_combined(
            manifest3, [operation3],
            v3.v2.ProductionRuntime(manifest3["case"], cache3),
            manifest4, [operation4], tampered_runtime,
            genesis3, genesis4, bridge),
            "runtime cache document differs from live manifest cache")

        wrong_case = deepcopy(manifest3["case"])
        wrong_case["binary_exponent"] += 1
        expect_error(lambda: replay_combined(
            manifest3, [operation3],
            v3.v2.ProductionRuntime(wrong_case, cache3),
            manifest4, [operation4],
            v4.ProductionRuntime(manifest4["case"], cache4),
            genesis3, genesis4, bridge),
            "runtime case differs from manifest")

        wrong_operation = deepcopy(operation4)
        wrong_operation["previous_digest"] = manifest4["digest"]
        wrong_operation["digest"] = v4.digest({
            key: value for key, value in wrong_operation.items() if key != "digest"})
        expect_error(lambda: replay_combined(
            manifest3, [operation3],
            v3.v2.ProductionRuntime(manifest3["case"], cache3),
            manifest4, [wrong_operation],
            v4.ProductionRuntime(manifest4["case"], cache4),
            genesis3, genesis4, bridge),
            "chain predecessor changed")

        # A v4 document must remain invalid under the historical v3 schema.
        expect_error(lambda: v3.v2.validate_operation(
            operation4, 1, replayed3["head"], before1,
            v3.v2.ProductionRuntime(manifest3["case"], cache3)),
            "operation sequence/schema mismatch")

    require(all(path.read_bytes() == value for path, value in before.items()),
            "v3-v4 bridge fixture changed a source artefact")
    print("v3-to-v4 semantic bridge fixture self-test: ok")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest",))
    arguments = parser.parse_args()
    try:
        if arguments.action == "selftest":
            selftest()
    finally:
        v3.manager.support.PARI.close()


if __name__ == "__main__":
    main()
