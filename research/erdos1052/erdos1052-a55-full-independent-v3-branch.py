#!/usr/bin/env python3
"""Qualification-only full-prefix independent-v3 branch creator.

Only ``selftest`` is exposed.  The callable creator holds the legacy lock,
requires an exact boundary, builds a new compressed lineage, and atomically
publishes a bundle containing the audited branch layout plus an external-to-
store expected-head record.  It never mutates or owns the legacy history.
"""

from argparse import ArgumentParser
from contextlib import contextmanager
from copy import deepcopy
import ctypes
import errno
from fcntl import LOCK_EX, LOCK_NB, LOCK_UN, flock
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import shutil
import stat
import tempfile

DIRECTORY = Path(__file__).resolve().parent
MODULE_PATH = Path(__file__).resolve()
BASE_PATH = DIRECTORY / "erdos1052-a55-independent-v3-branch.py"
BASE_SHA256 = "ef3f9064767a0e96cc6f0619bd3d8c7b98d99930bf9ae10625ccc1ca8d2f9774"
QUALIFIER_PATH = DIRECTORY / "erdos1052-a55-full-bridge-qualifier.py"
QUALIFIER_SHA256 = "df3cb37d50712042b943205b5a03837eb31033be364c25975c0254556afda664"
LEGACY_OPERATION_COUNT = 21_273
LEGACY_MANIFEST_SHA256 = "03d6e99ceab1a0d767c32576915e21a457fd95067439b3366b01d87ccc30a446"
LEGACY_HEAD_DIGEST = "d403f9e72dfa28444af397f81a75e9506fffff0b2db2ba28df72e9067167b5d5"
HEAD_SCHEMA = "erdos1052-a55-independent-v3-expected-head-v1"
MAX_BUNDLE_BYTES = 384 * 1024 * 1024
MAX_CACHE_BYTES = 64 * 1024 * 1024
MIN_FREE_BYTES = 1536 * 1024 * 1024


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def digest(value):
    return sha256(canonical_bytes(value)).hexdigest()


def file_sha(path):
    value = sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def load_module(name, path, expected):
    require(file_sha(path) == expected, f"pinned module changed: {path.name}")
    spec = spec_from_file_location(name, path)
    require(spec is not None and spec.loader is not None, f"cannot load {path}")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load_module("erdos1052_full_branch_base", BASE_PATH, BASE_SHA256)
qualifier = load_module("erdos1052_full_branch_qualifier", QUALIFIER_PATH,
                        QUALIFIER_SHA256)
semantic, v2, v3, segment = base.semantic, base.v2, base.v3, base.segment


def signed(document):
    result = deepcopy(document)
    result["digest"] = digest(result)
    return result


def tree_bytes(root):
    total = 0
    for path in Path(root).rglob("*"):
        require(not path.is_symlink(), "branch bundle contains a symlink")
        if path.is_file():
            total += path.stat().st_size
    return total


def check_resources(root, projected=0):
    require(type(projected) is int and projected >= 0,
            "invalid projected byte count")
    require(tree_bytes(root) + projected <= MAX_BUNDLE_BYTES,
            "branch bundle exceeds byte quota")
    require(shutil.disk_usage(root).free - projected >= MIN_FREE_BYTES,
            "branch bundle crosses free-space reserve")


def fsync_directory(path):
    descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def write_exclusive(path, document):
    data = canonical_bytes(document) + b"\n"
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        position = 0
        while position < len(data):
            written = os.write(descriptor, data[position:])
            require(written > 0, "short write while publishing branch document")
            position += written
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def read_regular(path, label):
    require(stat.S_ISREG(os.lstat(path).st_mode), f"{label} is unsafe")
    return semantic.read_canonical(path, label)


def read_anchored_canonical(path, label):
    """Capture one bounded no-follow document and bind its pathname inode."""
    path = Path(os.path.abspath(path))
    flags = os.O_RDONLY | os.O_CLOEXEC | getattr(os, "O_NOFOLLOW", 0)
    descriptor = os.open(path, flags)
    try:
        before = os.fstat(descriptor)
        require(stat.S_ISREG(before.st_mode), f"{label} is not regular")
        require(before.st_size <= semantic.MAX_DOCUMENT_BYTES,
                f"{label} exceeds document limit")
        chunks, total = [], 0
        while True:
            chunk = os.read(descriptor, min(1024 * 1024,
                                            semantic.MAX_DOCUMENT_BYTES + 1 - total))
            if not chunk:
                break
            chunks.append(chunk)
            total += len(chunk)
            require(total <= semantic.MAX_DOCUMENT_BYTES,
                    f"{label} exceeds document limit")
        after = os.fstat(descriptor)
        require((before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns,
                 before.st_ctime_ns) ==
                (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns,
                 after.st_ctime_ns), f"{label} changed while captured")
        current = os.stat(path, follow_symlinks=False)
        require(stat.S_ISREG(current.st_mode)
                and (current.st_dev, current.st_ino) == (after.st_dev, after.st_ino),
                f"{label} pathname identity changed")
        data = b"".join(chunks)
        return semantic.parse_canonical(data, label), {
            "sha256": sha256(data).hexdigest(),
            "identity": [after.st_dev, after.st_ino], "size": after.st_size}
    finally:
        os.close(descriptor)


def rename_noreplace(source, target):
    """Atomically publish a directory without replacing an existing target."""
    libc = ctypes.CDLL(None, use_errno=True)
    require(hasattr(libc, "renamex_np"),
            "atomic no-replace directory publication is unavailable")
    function = libc.renamex_np
    function.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_uint]
    function.restype = ctypes.c_int
    # Darwin renamex_np(2): RENAME_EXCL.
    result = function(os.fsencode(source), os.fsencode(target), 0x00000004)
    if result != 0:
        error = ctypes.get_errno()
        if error == errno.EEXIST:
            raise ValueError("branch bundle destination appeared during publication")
        raise OSError(error, os.strerror(error), os.fspath(target))


@contextmanager
def creation_lock(final_path):
    """Serialize cooperating creators of one named bundle."""
    lock_path = final_path.parent / f".{final_path.name}.create.lock"
    flags = os.O_RDWR | os.O_CREAT | os.O_CLOEXEC | getattr(os, "O_NOFOLLOW", 0)
    descriptor = os.open(lock_path, flags, 0o600)
    try:
        info = os.fstat(descriptor)
        require(stat.S_ISREG(info.st_mode), "branch creation lock is unsafe")
        try:
            flock(descriptor, LOCK_EX | LOCK_NB)
        except BlockingIOError as error:
            raise ValueError("branch creator is already active") from error
        current = os.stat(lock_path, follow_symlinks=False)
        require(stat.S_ISREG(current.st_mode)
                and (current.st_dev, current.st_ino) == (info.st_dev, info.st_ino),
                "branch creation lock identity changed")
        yield
    finally:
        try:
            flock(descriptor, LOCK_UN)
        finally:
            os.close(descriptor)


def origin_document(branch_id, legacy_path, handle, manifest, cache, count, head):
    return signed({
        "schema": base.ORIGIN_SCHEMA, "branch_id": branch_id,
        "lineage": "independent-no-merge", "coverage_claim": "this-branch-only",
        "origin_may_advance_independently": True,
        "legacy_path": str(Path(legacy_path).resolve()),
        "legacy_root_identity": list(handle.root_identity),
        "legacy_operations_identity": list(handle.operations_identity),
        "legacy_manifest_identity": list(handle.manifest_identity),
        "legacy_manifest_sha256": sha256(semantic.canonical_bytes(manifest) + b"\n").hexdigest(),
        "legacy_manifest_digest": manifest["digest"],
        "legacy_cache_id": cache["cache_id"],
        "legacy_cache_sha256": sha256(semantic.canonical_bytes(cache) + b"\n").hexdigest(),
        "legacy_cache_factors_digest": digest(cache["factors"]),
        "legacy_cache_classifications_digest": digest(cache["classifications"]),
        "case": deepcopy(manifest["case"]), "roots": deepcopy(manifest["roots"]),
        "baseline": deepcopy(manifest["baseline"]), "operation_count": count,
        "operation_head": head, "v2_adapter_sha256": semantic.PRODUCTION_SHA256,
        "v3_adapter_sha256": base.V3_SHA256,
    })


def expected_head_document(descriptor, origin, fingerprint):
    return signed({
        "schema": HEAD_SCHEMA, "branch_id": descriptor["branch_id"],
        "branch_descriptor_digest": descriptor["digest"],
        "origin_digest": origin["digest"],
        "origin_operation_count": origin["operation_count"],
        "origin_operation_head": origin["operation_head"],
        "store_manifest_digest": descriptor["store_manifest_digest"],
        "store_head": deepcopy(descriptor["store_head"]),
        "cache_id": descriptor["cache_id"], "cache_sha256": descriptor["cache_sha256"],
        "source_fingerprint": deepcopy(fingerprint),
        "base_module_sha256": BASE_SHA256,
        "qualifier_module_sha256": QUALIFIER_SHA256,
        "creator_module_sha256": file_sha(MODULE_PATH),
        "retention": "copy-outside-bundle-before-continuation",
    })


def validate_bundle(path, expected_legacy_path, *, trusted_head_digest=None):
    path = Path(os.path.abspath(path))
    require(stat.S_ISDIR(os.lstat(path).st_mode), "branch bundle path is unsafe")
    require({item.name for item in path.iterdir()} == {"branch", "expected-head.json"},
            "branch bundle entries mismatch")
    require(stat.S_ISDIR(os.lstat(path / "branch").st_mode)
            and stat.S_ISREG(os.lstat(path / "expected-head.json").st_mode),
            "branch bundle entry type mismatch")
    head = read_regular(path / "expected-head.json", "expected head")
    require(set(head) == {"schema", "branch_id", "branch_descriptor_digest",
                          "origin_digest", "origin_operation_count",
                          "origin_operation_head", "store_manifest_digest",
                          "store_head", "cache_id", "cache_sha256",
                          "source_fingerprint", "base_module_sha256",
                          "qualifier_module_sha256", "creator_module_sha256",
                          "retention", "digest"},
            "expected head keys mismatch")
    require(head.get("schema") == HEAD_SCHEMA and head.get("digest") == digest({
        key: value for key, value in head.items() if key != "digest"}),
        "expected head digest mismatch")
    if trusted_head_digest is not None:
        require(isinstance(trusted_head_digest, str)
                and head["digest"] == trusted_head_digest,
                "bundle differs from trusted external expected head")
    require(head.get("base_module_sha256") == BASE_SHA256
            and head.get("qualifier_module_sha256") == QUALIFIER_SHA256
            and head.get("creator_module_sha256") == file_sha(MODULE_PATH)
            and head.get("retention") == "copy-outside-bundle-before-continuation",
            "expected head provenance mismatch")
    origin = read_regular(path / "branch" / "origin.json", "bundle origin")
    require(origin.get("legacy_path") == str(Path(expected_legacy_path).resolve()),
            "bundle legacy path differs from expected source")
    old_path = base.LEGACY_PATH
    try:
        base.LEGACY_PATH = Path(expected_legacy_path).resolve()
        result = base.validate_branch(path / "branch")
    finally:
        base.LEGACY_PATH = old_path
    descriptor = result["branch"]
    require(head["branch_id"] == descriptor["branch_id"]
            and head["branch_descriptor_digest"] == descriptor["digest"]
            and head["origin_digest"] == result["origin"]["digest"]
            and head["origin_operation_count"] == result["origin"]["operation_count"]
            and head["origin_operation_head"] == result["origin"]["operation_head"]
            and head["store_manifest_digest"] == descriptor["store_manifest_digest"]
            and head["store_head"] == descriptor["store_head"]
            and head["cache_id"] == descriptor["cache_id"]
            and head["cache_sha256"] == descriptor["cache_sha256"],
            "expected head differs from branch authority")
    source = head.get("source_fingerprint")
    require(isinstance(source, dict)
            and source.get("operation_count") == head["origin_operation_count"]
            and source.get("head_digest") == head["origin_operation_head"],
            "expected head source fingerprint mismatch")
    require(tree_bytes(path) <= MAX_BUNDLE_BYTES, "published bundle exceeds quota")
    return {"head": head, **result}


def build_branch(branch_path, legacy_path, handle, names, manifest, source_cache,
                 fingerprint):
    count, head_digest = len(names), fingerprint["head_digest"]
    branch_id = os.urandom(16).hex()
    origin = origin_document(branch_id, legacy_path, handle, manifest, source_cache,
                             count, head_digest)
    store_path = branch_path / "store"
    segment.create_store(
        store_path, scope="erdos1052-a55-independent-v3-branch-v1",
        operation_schema=v3.core.OP_SCHEMA, first_sequence=0,
        previous_operation_digest=manifest["digest"], max_store_bytes=128*1024*1024,
        min_free_bytes=MIN_FREE_BYTES, max_segment_uncompressed_bytes=16*1024*1024,
        max_segment_compressed_bytes=16*1024*1024,
        max_operations_per_segment=512, predecessor=origin)
    cache = base.clone_cache(source_cache, branch_path / "cache.json")
    runtime = v3.v2.ProductionRuntime(manifest["case"], cache)
    state, batch = base.initial_state(manifest), []
    for sequence, name in enumerate(names):
        operation = handle.read_operation(name)
        require(name == v3.core.op_name(sequence, operation.get("digest", "")),
                "origin operation filename mismatch")
        base.apply_operation(state, operation, runtime)
        batch.append(operation)
        if len(batch) == 512 or sequence + 1 == count:
            segment.append_segment(store_path, batch)
            check_resources(branch_path.parent)
            batch = []
    require(state["head"] == head_digest, "branch semantic head differs from origin")
    store_manifest = segment.load_manifest(store_path)
    store_manifest["_path"] = str(store_path)
    store_head = segment.scan_store(store_path)["head"]
    require(store_head["operation_count"] == count
            and store_head["last_operation_digest"] == head_digest,
            "branch store head differs from origin")
    write_exclusive(branch_path / "origin.json", origin)
    descriptor = base.branch_descriptor(branch_id, origin, cache, store_manifest,
                                        store_head, state)
    write_exclusive(branch_path / "branch.json", descriptor)
    fsync_directory(branch_path)
    return descriptor, origin


def _create_full_bundle_locked(final_path, legacy_path, *, expected_operation_count,
                               expected_head_digest, expected_manifest_sha256,
                               crash_at=None):
    """Create an exact independent bundle; deliberately absent from the CLI."""
    base.verify_v3()
    require(crash_at in (None, "after_branch", "after_head", "after_publish"),
            "invalid full-branch crash point")
    final_path, legacy_path = Path(os.path.abspath(final_path)), Path(legacy_path).resolve()
    require(not final_path.exists(), "branch bundle destination already exists")
    require(type(expected_operation_count) is int and expected_operation_count > 0,
            "invalid expected operation count")
    final_path.parent.mkdir(parents=True, exist_ok=True)
    parent_fd = segment.open_directory_chain(final_path.parent)
    os.close(parent_fd)
    temporary = Path(tempfile.mkdtemp(prefix=f".{final_path.name}.build-",
                                      dir=final_path.parent))
    published = False
    try:
        with v2.core.exclusive(legacy_path):
            before = qualifier.immutable_fingerprint(legacy_path)
            require(before["operation_count"] == expected_operation_count,
                    "locked legacy operation count differs from expected boundary")
            require(before["head_digest"] == expected_head_digest,
                    "locked legacy head differs from expected boundary")
            require(before["manifest_sha256"] == expected_manifest_sha256,
                    "locked legacy manifest differs from expected boundary")
            check_resources(temporary)
            handle = semantic.LegacyHandle(legacy_path)
            try:
                names, manifest = handle.operation_names(), handle.read_manifest()
                require(len(names) == expected_operation_count,
                        "legacy operation count changed after fingerprint")
                v2.validate_manifest(manifest, refresh_source=False)
                source_cache, cache_fingerprint = read_anchored_canonical(
                    manifest["cache"]["path"], "source cache")
                require(source_cache["cache_id"] == manifest["cache"]["cache_id"],
                        "source cache identity differs from manifest")
                expected_cache = before["external"].get(
                    str(Path(manifest["cache"]["path"]).resolve()))
                require(cache_fingerprint == expected_cache,
                        "captured source cache differs from locked fingerprint")
                cache_bytes = len(semantic.canonical_bytes(source_cache)) + 1
                require(cache_bytes <= MAX_CACHE_BYTES,
                        "source cache exceeds clone limit")
                check_resources(temporary, cache_bytes)
                branch_path = temporary / "branch"
                branch_path.mkdir()
                descriptor, origin = build_branch(
                    branch_path, legacy_path, handle, names, manifest, source_cache, before)
                if crash_at == "after_branch":
                    raise RuntimeError("injected crash after full branch")
                write_exclusive(temporary / "expected-head.json",
                                expected_head_document(descriptor, origin, before))
                fsync_directory(temporary)
                check_resources(temporary)
                handle.verify_identity()
            finally:
                handle.close()
            require(qualifier.immutable_fingerprint(legacy_path) == before,
                    "branch construction changed a bound source artefact")
            if crash_at == "after_head":
                raise RuntimeError("injected crash after expected head")
            validate_bundle(temporary, legacy_path)
            rename_noreplace(temporary, final_path)
            published = True
            if crash_at == "after_publish":
                raise RuntimeError("injected crash after bundle publication")
            fsync_directory(final_path.parent)
        return validate_bundle(final_path, legacy_path)
    finally:
        if not published and temporary.exists():
            shutil.rmtree(temporary)


def create_full_bundle(final_path, legacy_path, **arguments):
    final_path = Path(os.path.abspath(final_path))
    final_path.parent.mkdir(parents=True, exist_ok=True)
    parent = os.stat(final_path.parent, follow_symlinks=False)
    require(stat.S_ISDIR(parent.st_mode), "branch bundle parent is unsafe")
    with creation_lock(final_path):
        require(not final_path.exists(), "branch bundle destination already exists")
        result = _create_full_bundle_locked(final_path, legacy_path, **arguments)
        current = os.stat(final_path.parent, follow_symlinks=False)
        require((current.st_dev, current.st_ino) == (parent.st_dev, parent.st_ino),
                "branch bundle parent identity changed")
        return result


def create_production_bundle(final_path):
    """Pinned full-boundary entry point; intentionally not exposed by the CLI."""
    return create_full_bundle(
        final_path, base.LEGACY_PATH,
        expected_operation_count=LEGACY_OPERATION_COUNT,
        expected_head_digest=LEGACY_HEAD_DIGEST,
        expected_manifest_sha256=LEGACY_MANIFEST_SHA256)


def expect_error(function, text):
    try:
        function()
    except (ValueError, RuntimeError) as error:
        require(text in str(error), f"wrong rejection: {error}")
    else:
        raise AssertionError(f"expected rejection containing: {text}")


def copy_prefix_fixture(destination, count):
    source = semantic.LegacyHandle(base.LEGACY_PATH)
    try:
        names = source.operation_names()[:count]
    finally:
        source.close()
    (destination / "operations").mkdir(parents=True)
    shutil.copy2(base.LEGACY_PATH / "manifest.json", destination / "manifest.json")
    for name in names:
        shutil.copy2(base.LEGACY_PATH / "operations" / name,
                     destination / "operations" / name)


def selftest():
    base.verify_v3()
    with tempfile.TemporaryDirectory(prefix=".full-independent-branch-selftest-",
                                     dir=DIRECTORY) as name:
        root, fixture = Path(name), Path(name) / "legacy"
        copy_prefix_fixture(fixture, 17)
        with v2.core.exclusive(fixture):
            fingerprint = qualifier.immutable_fingerprint(fixture)
        keywords = dict(expected_operation_count=17,
                        expected_head_digest=fingerprint["head_digest"],
                        expected_manifest_sha256=fingerprint["manifest_sha256"])
        result = create_full_bundle(root / "bundle", fixture, **keywords)
        require(result["origin"]["operation_count"] == 17
                and result["head"]["source_fingerprint"] == fingerprint,
                "full branch fixture boundary mismatch")
        require(result["branch"]["cache_id"] != result["origin"]["legacy_cache_id"],
                "full branch reused source cache identity")
        validate_bundle(root / "bundle", fixture,
                        trusted_head_digest=result["head"]["digest"])
        expect_error(lambda: validate_bundle(
            root / "bundle", fixture, trusted_head_digest="0" * 64),
            "trusted external expected head")
        suffix = root / "legacy-with-suffix"
        copy_prefix_fixture(suffix, 18)
        expect_error(lambda: create_full_bundle(root / "suffix-bundle", suffix,
                                                **keywords),
                     "operation count differs")
        for crash_at in ("after_branch", "after_head"):
            destination = root / crash_at
            expect_error(lambda destination=destination, crash_at=crash_at:
                         create_full_bundle(destination, fixture,
                                            crash_at=crash_at, **keywords),
                         "injected crash")
            require(not destination.exists(), "pre-publication crash exposed a bundle")
        destination = root / "after-publish"
        expect_error(lambda: create_full_bundle(destination, fixture,
                                                crash_at="after_publish", **keywords),
                     "injected crash")
        validate_bundle(destination, fixture)
        descriptor_path = destination / "branch" / "branch.json"
        changed = read_regular(descriptor_path, "test descriptor")
        changed["pending_work_items"] += 1
        changed["digest"] = digest({key: value for key, value in changed.items()
                                    if key != "digest"})
        descriptor_path.write_bytes(canonical_bytes(changed) + b"\n")
        expect_error(lambda: validate_bundle(destination, fixture),
                     "branch")
    print("full independent v3 branch creator self-test: ok")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest",))
    if parser.parse_args().action == "selftest":
        selftest()


if __name__ == "__main__":
    main()
