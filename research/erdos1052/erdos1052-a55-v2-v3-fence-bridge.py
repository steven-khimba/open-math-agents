#!/usr/bin/env python3
"""Read-only v2-to-v3 semantic bridge and rejected lock-only fence candidate.

This module cannot install a production fence, convert a log, or run the
search. ``selftest`` proves on temporary fixtures that replacing the lock
pathname blocks future opens but does *not* fence a process which pre-opened
the old inode. ``qualify`` replays the saved v2 operations through both pinned
v2 and v3 semantics under the existing cooperative v2 writer lock.
"""

from argparse import ArgumentParser
from contextlib import contextmanager
from copy import deepcopy
from fcntl import LOCK_EX, LOCK_NB, LOCK_UN, flock
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import stat
import tempfile


DIRECTORY = Path(__file__).resolve().parent
V2_PATH = DIRECTORY / "erdos1052-a55-event-dfs-production-v2.py"
V3_PATH = DIRECTORY / "erdos1052-a55-event-dfs-production-v3.py"
V2_SHA256 = "4ad0d7b5c165459623703db62156a2cc6ee7295767a64b5a976c7033af6d7cff"
V3_SHA256 = "fb9158863c101cfc9d0bf54dc6f6812dbfdffbd22d5b468cbb97e437c88eda8f"
LEGACY_PATH = (DIRECTORY / "checkpoints" /
               "a55-simple5-event-dfs-production-v2-log").resolve()
LEGACY_MANIFEST_SHA256 = "03d6e99ceab1a0d767c32576915e21a457fd95067439b3366b01d87ccc30a446"
LEGACY_OPERATION_COUNT = 21_273
LEGACY_HEAD_DIGEST = "d403f9e72dfa28444af397f81a75e9506fffff0b2db2ba28df72e9067167b5d5"
FENCE_SCHEMA = "erdos1052-a55-legacy-writer-fence-v1"
BRIDGE_SCHEMA = "erdos1052-a55-v2-v3-semantic-bridge-v1"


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


def load_module(name, path, expected):
    require(file_sha(path) == expected, f"pinned module changed: {path.name}")
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


v2 = load_module("erdos1052_fence_bridge_v2", V2_PATH, V2_SHA256)
v3 = load_module("erdos1052_fence_bridge_v3", V3_PATH, V3_SHA256)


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
        with os.fdopen(descriptor, "wb", closefd=False) as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
    finally:
        os.close(descriptor)


def fence_document(legacy_path, legacy_head, fence_id):
    document = {
        "schema": FENCE_SCHEMA,
        "fence_id": fence_id,
        "legacy_path": str(Path(legacy_path).resolve()),
        "legacy_head_digest": legacy_head,
        "v2_sha256": V2_SHA256,
        "v3_sha256": V3_SHA256,
    }
    document["digest"] = digest(document)
    return document


def validate_fence(legacy_path, expected_head=None):
    legacy_path = Path(legacy_path).resolve()
    lock_path = Path(f"{legacy_path}.lock")
    info = os.lstat(lock_path)
    require(stat.S_ISLNK(info.st_mode), "legacy lock path is not a fence symlink")
    target = os.readlink(lock_path)
    require(target == Path(target).name and target.startswith(".legacy-fence-"),
            "legacy fence target is unsafe")
    fence_path = lock_path.parent / target
    require(fence_path.is_dir() and not fence_path.is_symlink(),
            "legacy fence directory is unsafe")
    entries = {item.name for item in fence_path.iterdir()}
    require(entries == {"fence.json"}, "legacy fence entries mismatch")
    marker = fence_path / "fence.json"
    marker_info = os.lstat(marker)
    require(stat.S_ISREG(marker_info.st_mode), "legacy fence marker is unsafe")
    data = marker.read_bytes()
    require(data.endswith(b"\n") and data.count(b"\n") == 1,
            "legacy fence marker framing is invalid")
    document = json.loads(data[:-1].decode("ascii"))
    require(canonical_bytes(document) + b"\n" == data,
            "legacy fence marker is not canonical")
    require(set(document) == {"schema", "fence_id", "legacy_path",
                              "legacy_head_digest", "v2_sha256", "v3_sha256",
                              "digest"}, "legacy fence marker keys mismatch")
    payload = {key: value for key, value in document.items() if key != "digest"}
    require(document["schema"] == FENCE_SCHEMA and document["digest"] == digest(payload),
            "legacy fence marker digest mismatch")
    require(document["legacy_path"] == str(legacy_path),
            "legacy fence path binding mismatch")
    require(document["v2_sha256"] == V2_SHA256 and
            document["v3_sha256"] == V3_SHA256,
            "legacy fence engine binding mismatch")
    if expected_head is not None:
        require(document["legacy_head_digest"] == expected_head,
                "legacy fence head binding mismatch")
    require(document["fence_id"] == target.removeprefix(".legacy-fence-"),
            "legacy fence identifier mismatch")
    return document


def install_fixture_fence(legacy_path, legacy_head, *, crash_at=None):
    """Install the deliberately insufficient lock-path-only candidate."""
    require(crash_at in (None, "after_marker", "after_symlink", "after_replace"),
            "invalid fence crash point")
    legacy_path = Path(legacy_path).resolve()
    lock_path = Path(f"{legacy_path}.lock")
    require(legacy_path.exists(), "fixture legacy path is absent")
    lock_info = os.lstat(lock_path)
    require(stat.S_ISREG(lock_info.st_mode), "fixture legacy lock is not regular")
    descriptor = os.open(lock_path, os.O_RDWR | getattr(os, "O_NOFOLLOW", 0))
    pending = None
    try:
        flock(descriptor, LOCK_EX | LOCK_NB)
        opened = os.fstat(descriptor)
        current = os.lstat(lock_path)
        require((opened.st_dev, opened.st_ino) == (current.st_dev, current.st_ino),
                "fixture legacy lock identity changed")
        fence_id = sha256(os.urandom(32)).hexdigest()
        fence_name = f".legacy-fence-{fence_id}"
        fence_path = lock_path.parent / fence_name
        fence_path.mkdir(mode=0o700)
        write_exclusive(fence_path / "fence.json",
                        fence_document(legacy_path, legacy_head, fence_id))
        fsync_directory(fence_path)
        fsync_directory(lock_path.parent)
        if crash_at == "after_marker":
            raise RuntimeError("injected crash after fence marker")
        pending = lock_path.parent / f".pending-fence-{fence_id}"
        os.symlink(fence_name, pending)
        fsync_directory(lock_path.parent)
        if crash_at == "after_symlink":
            raise RuntimeError("injected crash after fence symlink")
        os.replace(pending, lock_path)
        pending = None
        if crash_at == "after_replace":
            raise RuntimeError("injected crash after fence replacement")
        fsync_directory(lock_path.parent)
        return validate_fence(legacy_path, legacy_head)
    finally:
        if pending is not None and pending.is_symlink():
            pending.unlink()
        try:
            flock(descriptor, LOCK_UN)
        finally:
            os.close(descriptor)


def clone_cache(module, source_document, destination):
    target = module.base.make_cache(destination)
    target._validate(source_document)
    document = deepcopy(source_document)
    document["cache_id"] = target.document["cache_id"]
    module.base.cache_module.atomic_write(target.path, document)
    cloned = module.base.make_cache(target.path, target.document["cache_id"])
    require(cloned.document["factors"] == source_document["factors"] and
            cloned.document["classifications"] == source_document["classifications"],
            "cache clone differs from source")
    return cloned


def operation_paths(path):
    entries = v2.core.operation_paths(path)
    require(len(entries) == LEGACY_OPERATION_COUNT,
            "legacy operation count changed")
    return entries


def apply(state, operation, core):
    state["work"] = core.apply_result(state["work"], operation)
    state["totals"]["visits"] += operation["visit_delta"]
    state["totals"]["prunes"] += operation["prune_delta"]
    state["totals"]["solutions"] = sorted(
        set(state["totals"]["solutions"]) | set(operation["solutions"]))
    state["events"].extend(deepcopy(operation["exact_events"]))
    state["head"] = operation["digest"]


def qualify_bridge():
    require(file_sha(LEGACY_PATH / "manifest.json") == LEGACY_MANIFEST_SHA256,
            "legacy manifest changed")
    v2.multi.verify_certificates()
    v3.verify_inherited_registry()
    v3.verify_fourth_artifacts(v3.v2.source_snapshot())
    cache_path = None
    cache_before = None
    with v2.core.exclusive(LEGACY_PATH):
        manifest = json.loads((LEGACY_PATH / "manifest.json").read_text("ascii"))
        v2.validate_manifest(manifest, refresh_source=False)
        paths = operation_paths(LEGACY_PATH)
        source_cache = v2.base.make_cache(
            manifest["cache"]["path"], manifest["cache"]["cache_id"])
        source_document = deepcopy(source_cache.document)
        cache_path = Path(manifest["cache"]["path"])
        cache_before = file_sha(cache_path)
        with tempfile.TemporaryDirectory(prefix=".v2-v3-bridge-", dir=DIRECTORY) as name:
            root = Path(name)
            cache2 = clone_cache(v2, source_document, root / "v2-cache.json")
            cache3 = clone_cache(v3.v2, source_document, root / "v3-cache.json")
            runtime2 = v2.ProductionRuntime(manifest["case"], cache2)
            runtime3 = v3.v2.ProductionRuntime(manifest["case"], cache3)
            initial = {
                "work": deepcopy(manifest["roots"]),
                "totals": deepcopy(manifest["baseline"]),
                "events": [], "head": manifest["digest"],
            }
            state2, state3 = deepcopy(initial), deepcopy(initial)
            for sequence, path in enumerate(paths):
                operation = json.loads(path.read_text("ascii"))
                require(path.name == v2.core.op_name(sequence, operation.get("digest", "")),
                        "legacy operation filename mismatch")
                require(state2["work"] == state3["work"] and
                        state2["head"] == state3["head"],
                        "v2/v3 states diverged before validation")
                v2.validate_operation(operation, sequence, state2["head"],
                                      state2["work"][0], runtime2)
                v3.v2.validate_operation(operation, sequence, state3["head"],
                                         state3["work"][0], runtime3)
                apply(state2, operation, v2.core)
                apply(state3, operation, v3.core)
            require(state2 == state3, "v2/v3 final semantic states differ")
            require(state3["head"] == LEGACY_HEAD_DIGEST,
                    "legacy final head changed")
            bridge = {
                "schema": BRIDGE_SCHEMA,
                "v2_adapter_sha256": V2_SHA256,
                "v3_adapter_sha256": V3_SHA256,
                "v2_manifest_sha256": LEGACY_MANIFEST_SHA256,
                "v2_manifest_digest": manifest["digest"],
                "operation_count": len(paths),
                "operation_head_digest": state3["head"],
                "work_digest": digest(state3["work"]),
                "totals": state3["totals"],
                "exact_events_digest": digest(state3["events"]),
                "pending_work_items": len(state3["work"]),
            }
            bridge["digest"] = digest(bridge)
    require(cache_path is not None and file_sha(cache_path) == cache_before,
            "bridge qualification changed the production cache")
    return bridge


def selftest():
    with tempfile.TemporaryDirectory(prefix=".fence-bridge-selftest-",
                                     dir=DIRECTORY) as name:
        root = Path(name)
        legacy = root / "events"
        legacy.mkdir()
        lock = Path(f"{legacy.resolve()}.lock")
        lock.touch()
        with v2.core.exclusive(legacy):
            pass
        # This models a v2 process between open(lock_path) and flock(). The
        # pinned core performs no pathname/inode recheck after flock.
        stale = os.open(lock, os.O_RDWR)
        marker = install_fixture_fence(legacy, "1" * 64)
        require(marker["legacy_head_digest"] == "1" * 64,
                "fixture fence head changed")
        try:
            with v2.core.exclusive(legacy):
                pass
        except OSError:
            pass
        else:
            raise AssertionError("unmodified v2 writer ignored persistent fence")
        try:
            flock(stale, LOCK_EX | LOCK_NB)
        except BlockingIOError as error:
            raise AssertionError("stale pre-open race was not reproduced") from error
        else:
            # Acquiring this unlinked inode is exactly why this candidate is
            # not a production ownership fence.
            flock(stale, LOCK_UN)
        finally:
            os.close(stale)
        require(validate_fence(legacy, "1" * 64) == marker,
                "fixture fence validation is unstable")

        for crash_at in ("after_marker", "after_symlink"):
            case = root / crash_at
            case.mkdir()
            Path(f"{case.resolve()}.lock").touch()
            try:
                install_fixture_fence(case, "2" * 64, crash_at=crash_at)
            except RuntimeError as error:
                require("injected crash" in str(error), "wrong fence crash failure")
            else:
                raise AssertionError("fence crash injection did not fire")
            with v2.core.exclusive(case):
                pass

        replaced = root / "after_replace"
        replaced.mkdir()
        Path(f"{replaced.resolve()}.lock").touch()
        try:
            install_fixture_fence(replaced, "3" * 64, crash_at="after_replace")
        except RuntimeError as error:
            require("injected crash" in str(error), "wrong replacement crash failure")
        else:
            raise AssertionError("replacement crash injection did not fire")
        require(validate_fence(replaced, "3" * 64)["legacy_head_digest"] == "3" * 64,
                "post-replacement fence did not recover")
        try:
            with v2.core.exclusive(replaced):
                pass
        except OSError:
            pass
        else:
            raise AssertionError("post-crash fence did not block v2")
    print("v2-v3 bridge fixture tests: lock-only fence rejected as racy")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest", "qualify"))
    arguments = parser.parse_args()
    if arguments.action == "selftest":
        selftest()
    else:
        print(json.dumps(qualify_bridge(), sort_keys=True))


if __name__ == "__main__":
    main()
