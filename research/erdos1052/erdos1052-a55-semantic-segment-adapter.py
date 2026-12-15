#!/usr/bin/env python3
"""Read-only semantic qualification of compressed production-v2 event logs.

This module cannot migrate or advance a search.  It mirrors a locked legacy
event-log prefix into a temporary bounded segment store, verifies every legacy
operation with the pinned production ``derive_at`` implementation, and then
performs the same semantic replay from the compressed store with a second
isolated cache clone.  Its CLI creates no persistent output.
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
ADAPTER_PATH = Path(__file__).resolve()
PRODUCTION_PATH = DIRECTORY / "erdos1052-a55-event-dfs-production-v2.py"
PRODUCTION_SHA256 = "4ad0d7b5c165459623703db62156a2cc6ee7295767a64b5a976c7033af6d7cff"
SEGMENT_PATH = DIRECTORY / "erdos1052-a55-bounded-segment-log.py"
SEGMENT_SHA256 = "9e6c341031708ab229251198c6278b5de1b19e63fc7fee71deaef7f0356ee472"
LEGACY_PATH = (DIRECTORY / "checkpoints" /
               "a55-simple5-event-dfs-production-v2-log").resolve()
LEGACY_MANIFEST_SHA256 = "03d6e99ceab1a0d767c32576915e21a457fd95067439b3366b01d87ccc30a446"
LEGACY_OPERATION_COUNT = 21_273
LEGACY_HEAD_DIGEST = "d403f9e72dfa28444af397f81a75e9506fffff0b2db2ba28df72e9067167b5d5"
SCOPE = "erdos1052-a55-production-v2-semantic-mirror-v1"
PREDECESSOR_SCHEMA = "erdos1052-a55-legacy-predecessor-v1"
ADAPTER_SHA256 = sha256(ADAPTER_PATH.read_bytes()).hexdigest()
MAX_DOCUMENT_BYTES = 64 * 1024 * 1024
SEGMENT_OPERATIONS = 512
MAX_QUALIFICATION_BYTES = 520 * 1024 * 1024
MIN_FREE_BYTES = 1024 * 1024 * 1024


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


production = load_module("erdos1052_semantic_segment_production",
                         PRODUCTION_PATH, PRODUCTION_SHA256)
segment = load_module("erdos1052_semantic_segment_store",
                      SEGMENT_PATH, SEGMENT_SHA256)


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def parse_canonical(data, description):
    require(data.endswith(b"\n") and data.count(b"\n") == 1,
            f"{description} is not one newline-terminated record")
    try:
        document = json.loads(data[:-1].decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ValueError(f"invalid {description}: {error}") from error
    require(canonical_bytes(document) + b"\n" == data,
            f"{description} is not canonical JSON")
    return document


def read_canonical_at(directory_fd, name, description):
    return parse_canonical(segment.read_bounded_at(
        directory_fd, name, MAX_DOCUMENT_BYTES, description), description)


def read_canonical(path, description):
    path = Path(path).resolve()
    descriptor = segment.open_directory_chain(path.parent)
    try:
        return read_canonical_at(descriptor, path.name, description)
    finally:
        os.close(descriptor)


class LegacyHandle:
    """Inode-anchored, no-follow view of a cooperatively locked legacy log."""

    def __init__(self, path):
        self.path = Path(path).resolve()
        self.root_fd = segment.open_directory_chain(self.path)
        try:
            self.operations_fd = os.open("operations", segment.directory_flags(),
                                         dir_fd=self.root_fd)
            root, operations = os.fstat(self.root_fd), os.fstat(self.operations_fd)
            manifest = os.stat("manifest.json", dir_fd=self.root_fd,
                               follow_symlinks=False)
            require(stat.S_ISREG(manifest.st_mode),
                    "legacy manifest is not a regular file")
            self.root_identity = (root.st_dev, root.st_ino)
            self.operations_identity = (operations.st_dev, operations.st_ino)
            self.manifest_identity = (manifest.st_dev, manifest.st_ino)
        except Exception:
            os.close(self.root_fd)
            raise

    def verify_identity(self):
        current = segment.open_directory_chain(self.path)
        try:
            info = os.fstat(current)
            require((info.st_dev, info.st_ino) == self.root_identity,
                    "legacy log pathname identity changed")
        finally:
            os.close(current)
        operations = os.stat("operations", dir_fd=self.root_fd,
                             follow_symlinks=False)
        manifest = os.stat("manifest.json", dir_fd=self.root_fd,
                           follow_symlinks=False)
        require(stat.S_ISDIR(operations.st_mode) and
                (operations.st_dev, operations.st_ino) == self.operations_identity,
                "legacy operations identity changed")
        require(stat.S_ISREG(manifest.st_mode) and
                (manifest.st_dev, manifest.st_ino) == self.manifest_identity,
                "legacy manifest identity changed")

    def operation_names(self):
        self.verify_identity()
        names = []
        for name in os.listdir(self.operations_fd):
            info = os.stat(name, dir_fd=self.operations_fd, follow_symlinks=False)
            require(stat.S_ISREG(info.st_mode), "unsafe legacy operation entry")
            if name.startswith(".pending-"):
                continue
            require(name.endswith(".json"), "bad legacy operation artifact")
            names.append(name)
        return sorted(names)

    def read_manifest(self):
        self.verify_identity()
        document = read_canonical_at(self.root_fd, "manifest.json", "legacy manifest")
        self.verify_identity()
        return document

    def read_operation(self, name, description="legacy operation"):
        self.verify_identity()
        document = read_canonical_at(self.operations_fd, name, description)
        self.verify_identity()
        return document

    def close(self):
        os.close(self.operations_fd)
        os.close(self.root_fd)


def legacy_paths(path):
    path = Path(path).resolve()
    handle = LegacyHandle(path)
    try:
        return path, [path / "operations" / name for name in handle.operation_names()]
    finally:
        handle.close()


def prefix_head(handle, names, limit):
    require(type(limit) is int and 0 < limit <= len(names), "invalid prefix length")
    last = handle.read_operation(names[limit - 1], "legacy final operation")
    require(last.get("sequence") == limit - 1,
            "legacy final operation sequence mismatch")
    require(names[limit - 1] == production.core.op_name(
        limit - 1, last.get("digest", "")), "legacy final operation filename mismatch")
    return last["digest"]


def predecessor_document(path, manifest, operation_count, head_digest, *,
                         handle=None, cache_sha256=None, manifest_sha256=None):
    return {
        "schema": PREDECESSOR_SCHEMA,
        "semantic_adapter_sha256": ADAPTER_SHA256,
        "production_adapter_sha256": PRODUCTION_SHA256,
        "segment_store_sha256": SEGMENT_SHA256,
        "legacy_path": str(Path(path).resolve()),
        "legacy_manifest_sha256": (manifest_sha256 or
                                    file_sha(Path(path) / "manifest.json")),
        "legacy_manifest_digest": manifest["digest"],
        "legacy_operation_count": operation_count,
        "legacy_head_digest": head_digest,
        "legacy_cache_id": manifest["cache"]["cache_id"],
        "legacy_cache_sha256": (cache_sha256 or
                                 file_sha(manifest["cache"]["path"])),
        "legacy_source_digest": production.digest(manifest["source"]),
        "legacy_root_identity": (list(handle.root_identity) if handle else None),
        "legacy_operations_identity": (
            list(handle.operations_identity) if handle else None),
        "legacy_manifest_identity": (
            list(handle.manifest_identity) if handle else None),
    }


def store_arguments(predecessor, manifest_digest):
    return {
        "scope": SCOPE,
        "operation_schema": production.core.OP_SCHEMA,
        "first_sequence": 0,
        "previous_operation_digest": manifest_digest,
        "max_store_bytes": 512 * 1024 * 1024,
        "min_free_bytes": MIN_FREE_BYTES,
        "max_segment_uncompressed_bytes": 32 * 1024 * 1024,
        "max_segment_compressed_bytes": 32 * 1024 * 1024,
        "max_operations_per_segment": SEGMENT_OPERATIONS,
        "predecessor": predecessor,
    }


def clone_cache(manifest, source_document, destination):
    target = production.base.make_cache(destination)
    target._validate(source_document)
    target_document = deepcopy(source_document)
    target_document["cache_id"] = target.document["cache_id"]
    production.base.cache_module.atomic_write(target.path, target_document)
    cloned = production.base.make_cache(target.path, target.document["cache_id"])
    require(cloned.descriptor["cache_id"] != source_document["cache_id"],
            "semantic replay reused the production cache identity")
    require(cloned.document["factors"] == source_document["factors"] and
            cloned.document["classifications"] == source_document["classifications"],
            "semantic cache clone differs from production cache")
    return cloned


def initial_semantic_state(manifest):
    return {
        "work": deepcopy(manifest["roots"]),
        "totals": deepcopy(manifest["baseline"]),
        "exact_events": [],
        "head_digest": manifest["digest"],
        "operation_count": 0,
    }


def apply_semantic(state, operation, runtime):
    require(state["work"], "operation follows exhausted search")
    sequence = state["operation_count"]
    production.validate_operation(operation, sequence, state["head_digest"],
                                  state["work"][0], runtime)
    result = deepcopy(state)
    result["work"] = production.core.apply_result(result["work"], operation)
    result["totals"]["visits"] += operation["visit_delta"]
    result["totals"]["prunes"] += operation["prune_delta"]
    result["totals"]["solutions"] = sorted(
        set(result["totals"]["solutions"]) | set(operation["solutions"]))
    result["exact_events"].extend(deepcopy(operation["exact_events"]))
    result["head_digest"] = operation["digest"]
    result["operation_count"] += 1
    return result


def validate_store_binding(store_path, predecessor, manifest):
    store_manifest = segment.load_manifest(store_path)
    require(store_manifest["scope"] == SCOPE, "segment scope mismatch")
    require(store_manifest["operation_schema"] == production.core.OP_SCHEMA,
            "segment operation schema mismatch")
    require(store_manifest["genesis"] == {
        "first_sequence": 0,
        "previous_operation_digest": manifest["digest"],
        "predecessor": predecessor,
    }, "segment predecessor binding mismatch")
    return store_manifest


def scratch_usage(root):
    total = 0
    for path in Path(root).rglob("*"):
        require(not path.is_symlink(), "qualification scratch contains a symlink")
        if path.is_file():
            total += path.stat().st_size
    return total


def check_scratch(root):
    usage = scratch_usage(root)
    require(usage <= MAX_QUALIFICATION_BYTES,
            "qualification scratch quota would be crossed")
    require(shutil.disk_usage(root).free >= MIN_FREE_BYTES,
            "qualification free-space reserve would be crossed")
    return usage


def replay_compressed(store_path, manifest, predecessor, source_cache, cache_path,
                      expected_head):
    validate_store_binding(store_path, predecessor, manifest)
    cache = clone_cache(manifest, source_cache, cache_path)
    runtime = production.ProductionRuntime(manifest["case"], cache)

    def apply(state, operation):
        return apply_semantic(state, operation, runtime)

    state, metadata = segment.replay_store(
        store_path, initial_semantic_state(manifest), apply,
        expected_head=expected_head)
    require(state["operation_count"] == predecessor["legacy_operation_count"],
            "compressed replay operation count mismatch")
    require(state["head_digest"] == predecessor["legacy_head_digest"],
            "compressed replay head mismatch")
    require(metadata["head"]["operation_count"] == state["operation_count"] and
            metadata["head"]["next_sequence"] == state["operation_count"] and
            metadata["head"]["last_operation_digest"] == state["head_digest"],
            "compressed store head does not match semantic replay")
    return state, metadata


def qualify_locked(legacy_path, work_root, *, operation_limit=None):
    legacy_path, work_root = Path(legacy_path).resolve(), Path(work_root)
    handle = LegacyHandle(legacy_path)
    try:
        names = handle.operation_names()
        manifest = handle.read_manifest()
        production.validate_manifest(manifest)
        source_cache = read_canonical(manifest["cache"]["path"],
                                      "legacy production cache")
        require(source_cache["cache_id"] == manifest["cache"]["cache_id"],
                "legacy cache identity differs from manifest")
        cache_bytes = canonical_bytes(source_cache) + b"\n"
        cache_sha256 = sha256(cache_bytes).hexdigest()
        count = len(names) if operation_limit is None else operation_limit
        head_digest = prefix_head(handle, names, count)
        predecessor = predecessor_document(
            legacy_path, manifest, count, head_digest, handle=handle,
            cache_sha256=cache_sha256,
            manifest_sha256=sha256(canonical_bytes(manifest) + b"\n").hexdigest())
        store_path = work_root / "segments"
        first_cache_path = work_root / "legacy-replay-cache.json"
        second_cache_path = work_root / "segment-replay-cache.json"
        check_scratch(work_root)
        segment.create_store(
            store_path, **store_arguments(predecessor, manifest["digest"]))
        validate_store_binding(store_path, predecessor, manifest)

        first_cache = clone_cache(manifest, source_cache, first_cache_path)
        runtime = production.ProductionRuntime(manifest["case"], first_cache)
        legacy_state = initial_semantic_state(manifest)
        batch = []
        expected_head = segment.scan_store(store_path)["head"]
        for sequence, operation_name in enumerate(names[:count]):
            operation = handle.read_operation(operation_name)
            require(operation_name == production.core.op_name(
                sequence, operation.get("digest", "")),
                "legacy operation filename mismatch")
            legacy_state = apply_semantic(legacy_state, operation, runtime)
            batch.append(operation)
            if len(batch) == SEGMENT_OPERATIONS or sequence + 1 == count:
                metadata = segment.append_segment(
                    store_path, batch, expected_head=expected_head)
                expected_head = metadata["head"]
                batch = []
                check_scratch(work_root)
        require(legacy_state["operation_count"] == count and
                legacy_state["head_digest"] == head_digest,
                "legacy semantic replay did not reach bound head")
        handle.verify_identity()
    finally:
        handle.close()

    compressed_state, metadata = replay_compressed(
        store_path, manifest, predecessor, source_cache,
        second_cache_path, expected_head)
    require(compressed_state == legacy_state,
            "compressed replay differs from legacy semantic replay")
    require(metadata["anchor_lag"] == 0 and metadata["pending_files"] == 0,
            "qualified segment store is not fully anchored")
    total_scratch = check_scratch(work_root)
    return {
        "legacy_manifest_sha256": predecessor["legacy_manifest_sha256"],
        "legacy_manifest_digest": manifest["digest"],
        "operations": count,
        "head_digest": head_digest,
        "segment_count": metadata["head"]["segment_count"],
        "segment_head": deepcopy(metadata["head"]),
        "segment_store_bytes": metadata["store_bytes"],
        "qualification_scratch_bytes": total_scratch,
        "work_items": len(compressed_state["work"]),
        "totals": deepcopy(compressed_state["totals"]),
        "exact_events": len(compressed_state["exact_events"]),
    }


def qualify(legacy_path, *, operation_limit=None):
    legacy_path = Path(legacy_path).resolve()
    manifest_before = file_sha(legacy_path / "manifest.json")
    _, paths_before = legacy_paths(legacy_path)
    names_before = [path.name for path in paths_before]
    with production.core.exclusive(legacy_path):
        # The audited store rejects symlinks in every parent path component;
        # macOS /var is a symlink, so keep qualification scratch space beside
        # this module rather than under tempfile's default /var location.
        with tempfile.TemporaryDirectory(
                prefix=".erdos1052-semantic-segments-", dir=DIRECTORY) as name:
            report = qualify_locked(legacy_path, Path(name),
                                    operation_limit=operation_limit)
    require(file_sha(legacy_path / "manifest.json") == manifest_before,
            "qualification changed the legacy manifest")
    _, paths_after = legacy_paths(legacy_path)
    require([path.name for path in paths_after] == names_before,
            "qualification changed the legacy operation set")
    return report


def expect_error(function, text):
    try:
        function()
    except (ValueError, segment.StoreError) as error:
        require(text in str(error), f"wrong error: {error}")
    else:
        raise AssertionError(f"expected failure: {text}")


def selftest():
    # Use a read-only copy of an already committed prefix; derive no new search
    # operations and publish nothing outside the temporary directory.
    with tempfile.TemporaryDirectory(
            prefix=".erdos1052-semantic-selftest-", dir=DIRECTORY) as name:
        root = Path(name)
        fixture = root / "legacy-prefix"
        fixture.mkdir()
        (fixture / "operations").mkdir()
        shutil.copy2(LEGACY_PATH / "manifest.json", fixture / "manifest.json")
        _, source_paths = legacy_paths(LEGACY_PATH)
        for path in source_paths[:17]:
            shutil.copy2(path, fixture / "operations" / path.name)
        report = qualify(fixture, operation_limit=17)
        require(report["operations"] == 17 and report["segment_count"] == 1,
                "prefix qualification report mismatch")

        manifest = read_canonical(fixture / "manifest.json", "fixture manifest")
        first = read_canonical(fixture / "operations" / source_paths[0].name,
                               "fixture first operation")
        predecessor = predecessor_document(fixture, manifest, 1, first["digest"])
        source_cache = read_canonical(manifest["cache"]["path"],
                                      "legacy production cache")

        bad_binding = root / "bad-binding"
        changed = deepcopy(predecessor)
        changed["legacy_head_digest"] = "0" * 64
        segment.create_store(bad_binding,
                             **store_arguments(changed, manifest["digest"]))
        expect_error(lambda: validate_store_binding(
            bad_binding, predecessor, manifest), "predecessor binding mismatch")

        bad_semantics = root / "bad-semantics"
        segment.create_store(bad_semantics,
                             **store_arguments(predecessor, manifest["digest"]))
        forged = deepcopy(first)
        forged["outcome"] = {"kind": "forged"}
        forged["digest"] = production.digest(
            {key: value for key, value in forged.items() if key != "digest"})
        bad_head = segment.append_segment(bad_semantics, [forged])["head"]
        expect_error(lambda: replay_compressed(
            bad_semantics, manifest, predecessor, source_cache,
            root / "bad-semantic-cache.json", bad_head),
            "operation replay mismatch: outcome")

        swap = root / "legacy-swap"
        moved = root / "legacy-swap-moved"
        shutil.copytree(fixture, swap)
        anchored = LegacyHandle(swap)
        swap.rename(moved)
        shutil.copytree(fixture, swap)
        try:
            expect_error(anchored.verify_identity,
                         "legacy log pathname identity changed")
        finally:
            anchored.close()
    print("semantic segment adapter self-test: ok")


def production_qualification():
    require(file_sha(LEGACY_PATH / "manifest.json") == LEGACY_MANIFEST_SHA256,
            "production legacy manifest changed")
    report = qualify(LEGACY_PATH)
    require(report["operations"] == LEGACY_OPERATION_COUNT,
            "production legacy operation count changed")
    require(report["head_digest"] == LEGACY_HEAD_DIGEST,
            "production legacy head changed")
    return report


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest", "qualify"))
    arguments = parser.parse_args()
    if arguments.action == "selftest":
        selftest()
    else:
        print(json.dumps(production_qualification(), sort_keys=True))


if __name__ == "__main__":
    main()
