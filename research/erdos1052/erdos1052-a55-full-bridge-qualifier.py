#!/usr/bin/env python3
"""Read-only full-history qualifier for the audited v2-to-v3 bridge.

This wrapper adds no migration or runner.  It holds the cooperating legacy-log
lock, replays a selected committed prefix through the pinned bridge in a
temporary directory, checks fixed disk limits, and proves the legacy log and
all externally bound source/cache files are byte-identical afterwards.
"""

from argparse import ArgumentParser
from contextlib import contextmanager
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import resource
import shutil
import stat
import tempfile


DIRECTORY = Path(__file__).resolve().parent
MODULE_PATH = Path(__file__).resolve()
BRIDGE_PATH = DIRECTORY / "erdos1052-a55-v2-v3-semantic-bridge.py"
BRIDGE_SHA256 = "9d3a99b2a40860c03ff86b8c8bc3fe594b4f163a8c9f89478e17ecd0ae0f7816"
MODULE_SHA256 = sha256(MODULE_PATH.read_bytes()).hexdigest()
LEGACY_OPERATION_COUNT = 21_273
LEGACY_MANIFEST_SHA256 = "03d6e99ceab1a0d767c32576915e21a457fd95067439b3366b01d87ccc30a446"
LEGACY_HEAD_DIGEST = "d403f9e72dfa28444af397f81a75e9506fffff0b2db2ba28df72e9067167b5d5"
SCRATCH_QUOTA_BYTES = 256 * 1024 * 1024
PER_FILE_LIMIT_BYTES = 64 * 1024 * 1024
MIN_FREE_BYTES = 1536 * 1024 * 1024
MAX_SIMULTANEOUS_SCRATCH_FILES = 3
require_quota = PER_FILE_LIMIT_BYTES * MAX_SIMULTANEOUS_SCRATCH_FILES
if require_quota > SCRATCH_QUOTA_BYTES:
    raise RuntimeError("per-file limits exceed the aggregate scratch quota")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def file_sha(path):
    value = sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def anchored_file_fingerprint(path):
    """Hash one no-follow regular file and bind its pathname inode."""
    path = Path(os.path.abspath(os.fspath(path)))
    flags = os.O_RDONLY | os.O_CLOEXEC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    descriptor = os.open(path, flags)
    try:
        before = os.fstat(descriptor)
        require(stat.S_ISREG(before.st_mode), f"bound file is not regular: {path}")
        value = sha256()
        while True:
            chunk = os.read(descriptor, 1024 * 1024)
            if not chunk:
                break
            value.update(chunk)
        after = os.fstat(descriptor)
        require((before.st_dev, before.st_ino, before.st_size,
                 before.st_mtime_ns, before.st_ctime_ns)
                == (after.st_dev, after.st_ino, after.st_size,
                    after.st_mtime_ns, after.st_ctime_ns),
                f"bound file changed while hashing: {path}")
        current = os.stat(path, follow_symlinks=False)
        require(stat.S_ISREG(current.st_mode)
                and (current.st_dev, current.st_ino) == (after.st_dev, after.st_ino),
                f"bound file pathname identity changed: {path}")
        return {"sha256": value.hexdigest(),
                "identity": [after.st_dev, after.st_ino], "size": after.st_size}
    finally:
        os.close(descriptor)


def load_module(name, path, expected):
    require(file_sha(path) == expected, f"pinned module changed: {path.name}")
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


bridge = load_module("erdos1052_full_bridge_qualifier_bridge",
                     BRIDGE_PATH, BRIDGE_SHA256)


def free_bytes(path):
    return shutil.disk_usage(path).free


def scratch_bytes(root):
    total = 0
    for path in Path(root).rglob("*"):
        require(not path.is_symlink(), "qualification scratch contains a symlink")
        if path.is_file():
            total += path.stat().st_size
    return total


@contextmanager
def bounded_file_size(limit):
    old_soft, old_hard = resource.getrlimit(resource.RLIMIT_FSIZE)
    soft = limit if old_soft == resource.RLIM_INFINITY else min(old_soft, limit)
    resource.setrlimit(resource.RLIMIT_FSIZE, (soft, old_hard))
    try:
        yield
    finally:
        resource.setrlimit(resource.RLIMIT_FSIZE, (old_soft, old_hard))


def external_paths(manifest):
    source = manifest["source"]
    return {
        Path(manifest["cache"]["path"]),
        *(Path(source[f"{name}_path"])
          for name in ("outer", "inner", "frontier", "cache")),
    }


def immutable_fingerprint(path):
    """Hash the raw log records plus every manifest-bound external file."""
    handle = bridge.semantic.LegacyHandle(path)
    try:
        names = handle.operation_names()
        manifest_data = bridge.semantic.segment.read_bounded_at(
            handle.root_fd, "manifest.json", bridge.semantic.MAX_DOCUMENT_BYTES,
            "legacy manifest fingerprint")
        manifest = bridge.semantic.parse_canonical(
            manifest_data, "legacy manifest fingerprint")
        operation_hash = sha256()
        for name in names:
            data = bridge.semantic.segment.read_bounded_at(
                handle.operations_fd, name, bridge.semantic.MAX_DOCUMENT_BYTES,
                "legacy operation fingerprint")
            operation_hash.update(len(name).to_bytes(4, "big"))
            operation_hash.update(name.encode("ascii"))
            operation_hash.update(sha256(data).digest())
        last = handle.read_operation(names[-1], "legacy final operation fingerprint")
        handle.verify_identity()
    finally:
        handle.close()
    return {
        "manifest_sha256": sha256(manifest_data).hexdigest(),
        "operation_count": len(names),
        "head_digest": last["digest"],
        "operations_sha256": operation_hash.hexdigest(),
        "external": {str(item.resolve()): anchored_file_fingerprint(item)
                     for item in sorted(external_paths(manifest), key=str)},
    }


def qualify_locked(path, operation_limit, scratch_root, *,
                   expected_operation_count=None, expected_head_digest=None,
                   expected_manifest_sha256=None):
    require(type(operation_limit) is int and operation_limit > 0,
            "operation limit must be positive")
    before = immutable_fingerprint(path)
    require(operation_limit <= before["operation_count"],
            "requested prefix exceeds the committed log")
    if expected_operation_count is not None:
        require(type(expected_operation_count) is int
                and operation_limit == expected_operation_count
                == before["operation_count"],
                "locked legacy operation count differs from the full boundary")
    if expected_head_digest is not None:
        require(before["head_digest"] == expected_head_digest,
                "locked legacy head differs from the full boundary")
    if expected_manifest_sha256 is not None:
        require(before["manifest_sha256"] == expected_manifest_sha256,
                "locked legacy manifest differs from the full boundary")
    initial_free = free_bytes(DIRECTORY)
    require(initial_free >= MIN_FREE_BYTES + SCRATCH_QUOTA_BYTES,
            "insufficient space for qualification quota and reserve")
    with bounded_file_size(PER_FILE_LIMIT_BYTES):
        result = bridge.qualify_fixture(
            path, Path(scratch_root) / "bridge-work",
            operation_limit=operation_limit)
    bridge_record, successor_manifest, v2_cache, v3_cache, first_operation = result
    used = scratch_bytes(scratch_root)
    require(used <= SCRATCH_QUOTA_BYTES,
            "qualification scratch quota exceeded")
    require(free_bytes(DIRECTORY) >= MIN_FREE_BYTES,
            "qualification crossed the free-space reserve")
    after = immutable_fingerprint(path)
    require(after == before, "qualification changed a bound source artefact")
    boundary = bridge_record["boundary"]
    require(boundary["operation_count"] == operation_limit
            and first_operation["sequence"] == operation_limit
            and first_operation["previous_digest"] == boundary["operation_head"],
            "bridge boundary and first v3 operation do not join")
    return {
        "bridge_module_sha256": BRIDGE_SHA256,
        "qualifier_module_sha256": MODULE_SHA256,
        "operations": operation_limit,
        "head_digest": boundary["operation_head"],
        "bridge_digest": bridge_record["digest"],
        "boundary_sha256": bridge_record["boundary_sha256"],
        "work_items": len(boundary["work"]),
        "totals": boundary["totals"],
        "exact_events": len(boundary["exact_events"]),
        "successor_manifest_digest": successor_manifest["digest"],
        "successor_registry_sha256": successor_manifest["registry_sha256"],
        "captured_v2_cache_sha256": bridge.digest(v2_cache),
        "initial_v3_cache_sha256": bridge.digest(v3_cache),
        "first_v3_operation_digest": first_operation["digest"],
        "first_v3_outcome": first_operation["outcome"],
        "scratch_bytes": used,
        "free_bytes_before": initial_free,
        "free_bytes_after": free_bytes(DIRECTORY),
        "source_fingerprint": before,
    }


def qualify(path, operation_limit, **expected):
    path = Path(path).resolve()
    with bridge.v2.core.exclusive(path):
        with tempfile.TemporaryDirectory(
                prefix=".erdos1052-full-bridge-", dir=DIRECTORY) as name:
            return qualify_locked(path, operation_limit, Path(name), **expected)


def expect_error(function, text):
    try:
        function()
    except ValueError as error:
        require(text in str(error), f"wrong rejection: {error}")
    else:
        raise AssertionError(f"expected rejection containing: {text}")


def selftest():
    source_paths = bridge.v2.core.operation_paths(bridge.semantic.LEGACY_PATH)
    require(len(source_paths) >= 17, "production prefix is unexpectedly short")
    with tempfile.TemporaryDirectory(
            prefix=".erdos1052-full-bridge-selftest-", dir=DIRECTORY) as name:
        root = Path(name)
        fixture = root / "legacy"
        (fixture / "operations").mkdir(parents=True)
        shutil.copy2(bridge.semantic.LEGACY_PATH / "manifest.json",
                     fixture / "manifest.json")
        for source in source_paths[:17]:
            shutil.copy2(source, fixture / "operations" / source.name)
        report = qualify(fixture, 17)
        require(report["operations"] == 17
                and report["head_digest"] != LEGACY_HEAD_DIGEST
                and report["scratch_bytes"] <= SCRATCH_QUOTA_BYTES,
                "full-bridge wrapper prefix report mismatch")
        expect_error(lambda: qualify(
            fixture, 16, expected_operation_count=16,
            expected_head_digest=report["head_digest"],
            expected_manifest_sha256=report["source_fingerprint"]["manifest_sha256"]),
            "locked legacy operation count differs")
    print("full bridge qualifier self-test: ok")


def full_qualification():
    path = bridge.semantic.LEGACY_PATH
    require(file_sha(path / "manifest.json") == LEGACY_MANIFEST_SHA256,
            "production legacy manifest changed")
    report = qualify(
        path, LEGACY_OPERATION_COUNT,
        expected_operation_count=LEGACY_OPERATION_COUNT,
        expected_head_digest=LEGACY_HEAD_DIGEST,
        expected_manifest_sha256=LEGACY_MANIFEST_SHA256)
    require(report["operations"] == LEGACY_OPERATION_COUNT
            and report["head_digest"] == LEGACY_HEAD_DIGEST,
            "full bridge boundary differs from the committed legacy head")
    require(report["work_items"] == 193
            and report["totals"] == {"visits": 210, "prunes": 2, "solutions": []}
            and report["exact_events"] == 0,
            "full bridge terminal state differs from the audited legacy replay")
    return report


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest", "qualify"))
    arguments = parser.parse_args()
    if arguments.action == "selftest":
        selftest()
    else:
        print(json.dumps(full_qualification(), sort_keys=True))
    bridge.v3.manager.support.PARI.close()
    bridge.v2.manager.support.PARI.close()


if __name__ == "__main__":
    main()
