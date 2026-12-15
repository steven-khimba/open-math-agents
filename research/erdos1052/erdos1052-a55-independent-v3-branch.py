#!/usr/bin/env python3
"""Fixture-only initializer for an independent v3 branch of the v2 prefix.

This module does not take ownership of, migrate, or append to the saved v2
log.  It has no production creation or search CLI.  Its self-test snapshots a
small prefix under the v2 lock into new temporary stores, with distinct cache
identities and explicit no-merge lineage.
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
import tempfile


DIRECTORY = Path(__file__).resolve().parent
SEMANTIC_PATH = DIRECTORY / "erdos1052-a55-semantic-segment-adapter.py"
SEMANTIC_SHA256 = "474ef812503b3574e1a6788267e93485b6d0a92b0280779feec18c1d31c575ea"
V3_PATH = DIRECTORY / "erdos1052-a55-event-dfs-production-v3.py"
V3_SHA256 = "fb9158863c101cfc9d0bf54dc6f6812dbfdffbd22d5b468cbb97e437c88eda8f"
LEGACY_PATH = (DIRECTORY / "checkpoints" /
               "a55-simple5-event-dfs-production-v2-log").resolve()
SCHEMA = "erdos1052-a55-independent-v3-branch-v1"
ORIGIN_SCHEMA = "erdos1052-a55-independent-origin-v1"
MAX_BRANCH_BYTES = 256 * 1024 * 1024
MIN_FREE_BYTES = 1024 * 1024 * 1024


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def digest(value):
    return sha256(canonical_bytes(value)).hexdigest()


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def valid_digest(value):
    return isinstance(value, str) and len(value) == 64 and all(
        character in "0123456789abcdef" for character in value)


def load_module(name, path, expected):
    require(file_sha(path) == expected, f"pinned module changed: {path.name}")
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


semantic = load_module("erdos1052_independent_branch_semantic",
                       SEMANTIC_PATH, SEMANTIC_SHA256)
v3 = load_module("erdos1052_independent_branch_v3", V3_PATH, V3_SHA256)
segment = semantic.segment
v2 = semantic.production
V3_VERIFIED = False


def verify_v3():
    global V3_VERIFIED
    if not V3_VERIFIED:
        v3.verify_inherited_registry()
        v3.verify_fourth_artifacts(v3.v2.source_snapshot())
        V3_VERIFIED = True


def fsync_directory(path):
    descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def signed(document):
    result = deepcopy(document)
    result["digest"] = digest(result)
    return result


def write_exclusive(path, document):
    data = canonical_bytes(document) + b"\n"
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(descriptor, "wb", closefd=False) as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
    finally:
        os.close(descriptor)


def tree_bytes(root):
    total = 0
    for path in Path(root).rglob("*"):
        require(not path.is_symlink(), "branch build contains a symlink")
        if path.is_file():
            total += path.stat().st_size
    return total


def check_resources(root):
    require(tree_bytes(root) <= MAX_BRANCH_BYTES,
            "branch build exceeds byte quota")
    require(shutil.disk_usage(root).free >= MIN_FREE_BYTES,
            "branch build crosses free-space reserve")


def clone_cache(source_document, destination):
    target = v3.v2.base.make_cache(destination)
    target._validate(source_document)
    document = deepcopy(source_document)
    document["cache_id"] = target.document["cache_id"]
    v3.v2.base.cache_module.atomic_write(target.path, document)
    result = v3.v2.base.make_cache(target.path, target.document["cache_id"])
    require(result.document["factors"] == source_document["factors"] and
            result.document["classifications"] == source_document["classifications"],
            "independent cache clone differs from source snapshot")
    require(result.document["cache_id"] != source_document["cache_id"],
            "independent branch reused the source cache identity")
    return result


def initial_state(manifest):
    return {"work": deepcopy(manifest["roots"]),
            "totals": deepcopy(manifest["baseline"]), "events": [],
            "head": manifest["digest"], "operation_count": 0}


def apply_operation(state, operation, runtime):
    require(state["work"], "operation follows exhausted branch")
    sequence = state["operation_count"]
    v3.v2.validate_operation(operation, sequence, state["head"],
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


def origin_document(branch_id, handle, manifest, source_cache, operation_count,
                    operation_head):
    return signed({
        "schema": ORIGIN_SCHEMA,
        "branch_id": branch_id,
        "lineage": "independent-no-merge",
        "coverage_claim": "this-branch-only",
        "origin_may_advance_independently": True,
        "legacy_path": str(LEGACY_PATH),
        "legacy_root_identity": list(handle.root_identity),
        "legacy_operations_identity": list(handle.operations_identity),
        "legacy_manifest_identity": list(handle.manifest_identity),
        "legacy_manifest_sha256": sha256(
            semantic.canonical_bytes(manifest) + b"\n").hexdigest(),
        "legacy_manifest_digest": manifest["digest"],
        "legacy_cache_id": source_cache["cache_id"],
        "legacy_cache_sha256": sha256(
            semantic.canonical_bytes(source_cache) + b"\n").hexdigest(),
        "legacy_cache_factors_digest": digest(source_cache["factors"]),
        "legacy_cache_classifications_digest": digest(
            source_cache["classifications"]),
        "case": deepcopy(manifest["case"]),
        "roots": deepcopy(manifest["roots"]),
        "baseline": deepcopy(manifest["baseline"]),
        "operation_count": operation_count,
        "operation_head": operation_head,
        "v2_adapter_sha256": semantic.PRODUCTION_SHA256,
        "v3_adapter_sha256": V3_SHA256,
    })


def branch_descriptor(branch_id, origin, cache, store_manifest, head, state):
    store_info = os.stat(store_manifest["_path"])
    cache_info = os.stat(cache.path)
    return signed({
        "schema": SCHEMA,
        "branch_id": branch_id,
        "lineage": "independent-no-merge",
        "coverage_claim": "this-branch-only",
        "origin_digest": origin["digest"],
        "store_manifest_digest": store_manifest["digest"],
        "store_identity": [store_info.st_dev, store_info.st_ino],
        "store_head": deepcopy(head),
        "cache_id": cache.descriptor["cache_id"],
        "cache_sha256": file_sha(cache.path),
        "cache_identity": [cache_info.st_dev, cache_info.st_ino],
        "semantic_state_sha256": digest(state),
        "pending_work_items": len(state["work"]),
        "totals": deepcopy(state["totals"]),
        "limits": {"max_branch_bytes": MAX_BRANCH_BYTES,
                   "min_free_bytes": MIN_FREE_BYTES},
        "continuation_runner": None,
        "merge_supported": False,
    })


def validate_branch(path):
    path = Path(os.path.abspath(path))
    path_info = os.lstat(path)
    require(stat.S_ISDIR(path_info.st_mode), "branch path is unsafe")
    require({item.name for item in path.iterdir()} ==
            {"branch.json", "origin.json", "cache.json", "cache.json.lock", "store"},
            "branch entries mismatch")
    cache_lock = os.lstat(path / "cache.json.lock")
    require(stat.S_ISREG(cache_lock.st_mode), "branch cache lock is unsafe")
    cache_info = os.lstat(path / "cache.json")
    store_info = os.lstat(path / "store")
    branch_info = os.lstat(path / "branch.json")
    origin_info = os.lstat(path / "origin.json")
    require(stat.S_ISREG(cache_info.st_mode) and stat.S_ISDIR(store_info.st_mode),
            "branch cache or store is unsafe")
    require(stat.S_ISREG(branch_info.st_mode) and stat.S_ISREG(origin_info.st_mode),
            "branch descriptor or origin is unsafe")
    branch = semantic.read_canonical(path / "branch.json", "branch descriptor")
    origin = semantic.read_canonical(path / "origin.json", "branch origin")
    require(set(branch) == {"schema", "branch_id", "lineage", "coverage_claim",
                            "origin_digest", "store_manifest_digest",
                            "store_identity", "store_head", "cache_id",
                            "cache_sha256", "cache_identity",
                            "semantic_state_sha256", "pending_work_items", "totals",
                            "limits", "continuation_runner", "merge_supported",
                            "digest"}, "branch descriptor keys mismatch")
    require(set(origin) == {"schema", "branch_id", "lineage", "coverage_claim",
                            "origin_may_advance_independently", "legacy_path",
                            "legacy_root_identity", "legacy_operations_identity",
                            "legacy_manifest_identity", "legacy_manifest_sha256",
                            "legacy_manifest_digest", "legacy_cache_id",
                            "legacy_cache_sha256", "legacy_cache_factors_digest",
                            "legacy_cache_classifications_digest", "case", "roots",
                            "baseline", "operation_count", "operation_head",
                            "v2_adapter_sha256", "v3_adapter_sha256", "digest"},
            "branch origin keys mismatch")
    require(branch["schema"] == SCHEMA and origin["schema"] == ORIGIN_SCHEMA,
            "branch schema mismatch")
    for document, label in ((branch, "branch"), (origin, "origin")):
        require(document["digest"] == digest({
            key: value for key, value in document.items() if key != "digest"
        }), f"{label} digest mismatch")
    require(branch["branch_id"] == origin["branch_id"] and
            branch["origin_digest"] == origin["digest"],
            "branch origin binding mismatch")
    require(isinstance(branch["branch_id"], str) and len(branch["branch_id"]) == 32
            and all(character in "0123456789abcdef"
                    for character in branch["branch_id"]),
            "branch identifier is invalid")
    require(branch["lineage"] == origin["lineage"] == "independent-no-merge"
            and not branch["merge_supported"], "branch lineage policy changed")
    require(branch["coverage_claim"] == origin["coverage_claim"] ==
            "this-branch-only" and origin["origin_may_advance_independently"] is True,
            "branch coverage policy changed")
    require(branch["continuation_runner"] is None,
            "unqualified branch continuation runner appeared")
    require(branch["limits"] == {"max_branch_bytes": MAX_BRANCH_BYTES,
                                 "min_free_bytes": MIN_FREE_BYTES},
            "branch limits changed")
    require(origin["v2_adapter_sha256"] == semantic.PRODUCTION_SHA256 and
            origin["v3_adapter_sha256"] == V3_SHA256,
            "branch engine binding changed")
    require(origin["legacy_path"] == str(LEGACY_PATH),
            "branch legacy path binding changed")
    for key in ("legacy_root_identity", "legacy_operations_identity",
                "legacy_manifest_identity"):
        require(isinstance(origin[key], list) and len(origin[key]) == 2
                and all(type(value) is int and value >= 0 for value in origin[key]),
                f"branch {key} is invalid")
    for key in ("legacy_manifest_sha256", "legacy_manifest_digest",
                "legacy_cache_sha256", "legacy_cache_factors_digest",
                "legacy_cache_classifications_digest"):
        require(valid_digest(origin[key]), f"branch {key} is invalid")
    require(isinstance(origin["legacy_cache_id"], str)
            and origin["legacy_cache_id"], "branch legacy cache id is invalid")
    v3.core.normalise_case(origin["case"])
    require(isinstance(origin["roots"], list) and origin["roots"],
            "branch roots are invalid")
    for work in origin["roots"]:
        v3.core.validate_work(work)
    require(set(origin["baseline"]) == {"visits", "prunes", "solutions"}
            and type(origin["baseline"]["visits"]) is int
            and type(origin["baseline"]["prunes"]) is int
            and isinstance(origin["baseline"]["solutions"], list),
            "branch baseline is invalid")
    require(type(origin["operation_count"]) is int and origin["operation_count"] > 0
            and valid_digest(origin["operation_head"]),
            "branch origin head is invalid")
    require(valid_digest(branch["store_manifest_digest"])
            and valid_digest(branch["cache_sha256"])
            and valid_digest(branch["semantic_state_sha256"]),
            "branch digest field is invalid")
    require(isinstance(branch["cache_id"], str) and branch["cache_id"],
            "branch cache id is invalid")
    for key in ("store_identity", "cache_identity"):
        require(isinstance(branch[key], list) and len(branch[key]) == 2
                and all(type(value) is int and value >= 0 for value in branch[key]),
                f"branch {key} is invalid")
    cache = v3.v2.base.make_cache(path / "cache.json", branch["cache_id"])
    require(file_sha(cache.path) == branch["cache_sha256"],
            "branch cache changed")
    require(branch["cache_identity"] == [cache_info.st_dev, cache_info.st_ino],
            "branch cache identity changed")
    require(digest(cache.document["factors"]) ==
            origin["legacy_cache_factors_digest"] and
            digest(cache.document["classifications"]) ==
            origin["legacy_cache_classifications_digest"],
            "branch cache maps differ from captured origin")
    manifest = segment.load_manifest(path / "store")
    require(manifest["digest"] == branch["store_manifest_digest"] and
            manifest["genesis"]["predecessor"] == origin,
            "branch store origin changed")
    require(branch["store_identity"] == [store_info.st_dev, store_info.st_ino],
            "branch store identity changed")
    require(manifest["scope"] == "erdos1052-a55-independent-v3-branch-v1"
            and manifest["operation_schema"] == v3.core.OP_SCHEMA,
            "branch store engine scope changed")
    metadata = segment.scan_store(path / "store", expected_head=branch["store_head"])
    require(metadata["anchor_lag"] == 0, "branch store has an orphan segment")
    require(metadata["head"]["operation_count"] == origin["operation_count"] and
            metadata["head"]["last_operation_digest"] == origin["operation_head"],
            "branch store head differs from captured origin")
    require(type(branch["pending_work_items"]) is int and
            branch["pending_work_items"] >= 0 and
            isinstance(branch["totals"], dict), "branch semantic summary is invalid")
    with tempfile.TemporaryDirectory(prefix=".branch-validation-", dir=path.parent) as temp:
        verification_cache = clone_cache(
            cache.document, Path(temp) / "verification-cache.json")
        runtime = v3.v2.ProductionRuntime(origin["case"], verification_cache)
        state = {"work": deepcopy(origin["roots"]),
                 "totals": deepcopy(origin["baseline"]), "events": [],
                 "head": origin["legacy_manifest_digest"], "operation_count": 0}

        def replay(current, operation):
            return apply_operation(current, operation, runtime)

        state, replay_metadata = segment.replay_store(
            path / "store", state, replay, expected_head=branch["store_head"])
        require(replay_metadata["anchor_lag"] == 0 and
                digest(state) == branch["semantic_state_sha256"] and
                len(state["work"]) == branch["pending_work_items"] and
                state["totals"] == branch["totals"],
                "branch semantic state does not replay")
    require(tree_bytes(path) <= branch["limits"]["max_branch_bytes"],
            "branch exceeds its size limit")
    return {"branch": branch, "origin": origin, "cache": cache,
            "manifest": manifest, "metadata": metadata}


def create_fixture_branch(final_path, operation_count, *, crash_at=None):
    """Create a temporary/test branch; no production path is accepted by the CLI."""
    verify_v3()
    require(crash_at in (None, "after_store", "after_descriptor", "after_publish"),
            "invalid branch crash point")
    final_path = Path(os.path.abspath(final_path))
    require(not final_path.exists(), "branch destination already exists")
    final_path.parent.mkdir(parents=True, exist_ok=True)
    parent_fd = segment.open_directory_chain(final_path.parent)
    os.close(parent_fd)
    temporary = Path(tempfile.mkdtemp(prefix=f".{final_path.name}.build-",
                                      dir=final_path.parent))
    published = False
    try:
        with v2.core.exclusive(LEGACY_PATH):
            handle = semantic.LegacyHandle(LEGACY_PATH)
            try:
                names = handle.operation_names()
                require(type(operation_count) is int and
                        0 < operation_count <= len(names),
                        "invalid branch prefix length")
                manifest = handle.read_manifest()
                v2.validate_manifest(manifest, refresh_source=False)
                source_cache = semantic.read_canonical(
                    manifest["cache"]["path"], "source cache")
                require(source_cache["cache_id"] == manifest["cache"]["cache_id"],
                        "source cache identity differs from manifest")
                projected_cache_bytes = len(semantic.canonical_bytes(source_cache)) + 1
                require(projected_cache_bytes + tree_bytes(temporary)
                        <= MAX_BRANCH_BYTES,
                        "source cache would cross branch byte quota")
                require(shutil.disk_usage(temporary).free - projected_cache_bytes
                        >= MIN_FREE_BYTES,
                        "source cache would cross free-space reserve")
                operation_head = semantic.prefix_head(handle, names, operation_count)
                branch_id = os.urandom(16).hex()
                origin = origin_document(branch_id, handle, manifest, source_cache,
                                         operation_count, operation_head)
                store_path = temporary / "store"
                segment.create_store(
                    store_path, scope="erdos1052-a55-independent-v3-branch-v1",
                    operation_schema=v3.core.OP_SCHEMA, first_sequence=0,
                    previous_operation_digest=manifest["digest"],
                    max_store_bytes=128 * 1024 * 1024,
                    min_free_bytes=MIN_FREE_BYTES,
                    max_segment_uncompressed_bytes=16 * 1024 * 1024,
                    max_segment_compressed_bytes=16 * 1024 * 1024,
                    max_operations_per_segment=512, predecessor=origin)
                cache = clone_cache(source_cache, temporary / "cache.json")
                check_resources(temporary)
                runtime = v3.v2.ProductionRuntime(manifest["case"], cache)
                state = initial_state(manifest)
                batch = []
                for sequence, name in enumerate(names[:operation_count]):
                    operation = handle.read_operation(name)
                    require(name == v3.core.op_name(sequence,
                                                    operation.get("digest", "")),
                            "origin operation filename mismatch")
                    apply_operation(state, operation, runtime)
                    batch.append(operation)
                    if len(batch) == 512 or sequence + 1 == operation_count:
                        segment.append_segment(store_path, batch)
                        check_resources(temporary)
                        batch = []
                require(state["head"] == operation_head,
                        "branch semantic head differs from origin")
                store_manifest = segment.load_manifest(store_path)
                store_manifest["_path"] = str(store_path)
                head = segment.scan_store(store_path)["head"]
                require(head["operation_count"] == operation_count and
                        head["last_operation_digest"] == operation_head,
                        "branch store head differs from origin")
                if crash_at == "after_store":
                    raise RuntimeError("injected crash after branch store")
                write_exclusive(temporary / "origin.json", origin)
                descriptor = branch_descriptor(
                    branch_id, origin, cache, store_manifest, head, state)
                write_exclusive(temporary / "branch.json", descriptor)
                require(semantic.read_canonical(
                    manifest["cache"]["path"], "source cache after branch build")
                    == source_cache, "source cache changed during branch build")
                handle.verify_identity()
            finally:
                handle.close()
            fsync_directory(temporary)
            check_resources(temporary)
            if crash_at == "after_descriptor":
                raise RuntimeError("injected crash after branch descriptor")
            os.replace(temporary, final_path)
            published = True
            if crash_at == "after_publish":
                raise RuntimeError("injected crash after branch publish")
            fsync_directory(final_path.parent)
        return validate_branch(final_path)
    finally:
        if not published and temporary.exists():
            shutil.rmtree(temporary)


def selftest():
    verify_v3()
    with tempfile.TemporaryDirectory(prefix=".independent-branch-selftest-",
                                     dir=DIRECTORY) as name:
        root = Path(name)
        first = create_fixture_branch(root / "branch-a", 17)
        second = create_fixture_branch(root / "branch-b", 17)
        require(first["branch"]["branch_id"] != second["branch"]["branch_id"] and
                first["branch"]["cache_id"] != second["branch"]["cache_id"],
                "independent branches reused identity")
        require(first["origin"]["operation_head"] ==
                second["origin"]["operation_head"] and
                first["branch"]["semantic_state_sha256"] ==
                second["branch"]["semantic_state_sha256"],
                "same-origin branches differ semantically")
        require(first["branch"]["origin_digest"] !=
                second["branch"]["origin_digest"],
                "unique branch identity was not included in origin")
        require(first["branch"]["store_identity"] !=
                second["branch"]["store_identity"] and
                first["branch"]["store_manifest_digest"] !=
                second["branch"]["store_manifest_digest"],
                "independent branches reused store identity")

        for crash_at in ("after_store", "after_descriptor"):
            destination = root / crash_at
            try:
                create_fixture_branch(destination, 17, crash_at=crash_at)
            except RuntimeError as error:
                require("injected crash" in str(error), "wrong branch crash failure")
            else:
                raise AssertionError("branch crash injection did not fire")
            require(not destination.exists(), "pre-publish crash exposed a branch")

        destination = root / "after-publish"
        try:
            create_fixture_branch(destination, 17, crash_at="after_publish")
        except RuntimeError as error:
            require("injected crash" in str(error), "wrong publish crash failure")
        else:
            raise AssertionError("publish crash injection did not fire")
        validate_branch(destination)
    print("independent v3 branch fixture self-test: ok")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest",))
    arguments = parser.parse_args()
    if arguments.action == "selftest":
        selftest()


if __name__ == "__main__":
    main()
