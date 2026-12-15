#!/usr/bin/env python3
"""Crash-safe external-head prototype for a semantically qualified segment mirror.

This module has no production conversion or search command.  It can initialise
an external handoff only after replaying an existing segment mirror with the
hash-pinned semantic qualifier.  Its append protocol is deliberately storage
only: production search continuation still needs a pinned semantic runner.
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

from fcntl import LOCK_EX, LOCK_NB, LOCK_SH, LOCK_UN, flock


DIRECTORY = Path(__file__).resolve().parent
SEMANTIC_PATH = DIRECTORY / "erdos1052-a55-semantic-segment-adapter.py"
SEMANTIC_SHA256 = "474ef812503b3574e1a6788267e93485b6d0a92b0280779feec18c1d31c575ea"
CONTROL_SCHEMA = "erdos1052-persistent-segment-handoff-v1"
SEMANTIC_BOUNDARY_SCHEMA = "erdos1052-semantic-boundary-v1"
MAX_CONTROL_BYTES = 64 * 1024 * 1024
HEX64 = frozenset("0123456789abcdef")


class HandoffError(ValueError):
    pass


def require(condition, message, error=HandoffError):
    if not condition:
        raise error(message)


def file_sha(path):
    descriptor = os.open(path, os.O_RDONLY | os.O_CLOEXEC)
    try:
        digest = sha256()
        while True:
            chunk = os.read(descriptor, 65536)
            if not chunk:
                break
            digest.update(chunk)
        return digest.hexdigest()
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


semantic = load_module("erdos1052_persistent_handoff_semantic",
                       SEMANTIC_PATH, SEMANTIC_SHA256)
segment = semantic.segment
production = semantic.production


def canonical_bytes(value):
    try:
        return json.dumps(value, sort_keys=True, separators=(",", ":"),
                          ensure_ascii=True, allow_nan=False).encode("ascii")
    except (TypeError, ValueError) as error:
        raise HandoffError(f"non-canonical control value: {error}") from error


def digest_document(document):
    require(isinstance(document, dict) and "digest" not in document,
            "control digest input is invalid")
    return sha256(canonical_bytes(document)).hexdigest()


def signed(document):
    result = deepcopy(document)
    result["digest"] = digest_document(result)
    return result


def valid_digest(value):
    return (isinstance(value, str) and len(value) == 64
            and all(character in HEX64 for character in value))


def exact_keys(document, keys, message):
    require(isinstance(document, dict) and set(document) == set(keys), message)


def pending_control_name(name):
    prefix = ".pending-control-"
    suffix = name[len(prefix):] if name.startswith(prefix) else ""
    return len(suffix) == 32 and all(character in HEX64 for character in suffix)


def identities(store_path):
    with segment.open_store(store_path) as handle:
        handle.verify_identity()
        return {
            "store": list(handle.store_identity),
            "segments": list(handle.segments_identity),
        }


def store_binding(store_path, store_manifest, semantic_boundary):
    return {
        "path": str(Path(store_path).resolve()),
        "identities": identities(store_path),
        "manifest_digest": store_manifest["digest"],
        "predecessor_sha256": sha256(canonical_bytes(
            store_manifest["genesis"]["predecessor"])).hexdigest(),
        "semantic_boundary": deepcopy(semantic_boundary),
    }


def validate_boundary(boundary):
    exact_keys(boundary, {"schema", "qualifier_sha256", "operation_count",
                          "operation_head", "state_sha256"},
               "semantic boundary keys mismatch")
    require(boundary["schema"] == SEMANTIC_BOUNDARY_SCHEMA,
            "semantic boundary schema mismatch")
    require(boundary["qualifier_sha256"] == SEMANTIC_SHA256,
            "semantic qualifier binding mismatch")
    require(type(boundary["operation_count"]) is int
            and boundary["operation_count"] >= 0,
            "semantic boundary operation count is invalid")
    require(valid_digest(boundary["operation_head"])
            and valid_digest(boundary["state_sha256"]),
            "semantic boundary digest is invalid")


def validate_binding(binding):
    exact_keys(binding, {"path", "identities", "manifest_digest",
                         "predecessor_sha256", "semantic_boundary"},
               "store binding keys mismatch")
    exact_keys(binding["identities"], {"store", "segments"},
               "store identity keys mismatch")
    require(isinstance(binding["path"], str)
            and Path(binding["path"]).is_absolute(), "store path is invalid")
    require(all(isinstance(value, list) and len(value) == 2
                and all(type(item) is int and item >= 0 for item in value)
                for value in binding["identities"].values()),
            "store identities are invalid")
    require(valid_digest(binding["manifest_digest"])
            and valid_digest(binding["predecessor_sha256"]),
            "store binding digest is invalid")
    validate_boundary(binding["semantic_boundary"])


def control_document(handoff_id, binding, generation, state, durable_head,
                     prepared, last_transition):
    document = {
        "schema": CONTROL_SCHEMA,
        "handoff_id": handoff_id,
        "binding": deepcopy(binding),
        "generation": generation,
        "state": state,
        "durable_head": deepcopy(durable_head),
        "prepared": deepcopy(prepared),
        "last_transition": deepcopy(last_transition),
    }
    return signed(document)


def validate_control(document):
    exact_keys(document, {"schema", "handoff_id", "binding", "generation",
                          "state", "durable_head", "prepared", "last_transition",
                          "digest"},
               "control keys mismatch")
    require(document["schema"] == CONTROL_SCHEMA, "control schema mismatch")
    require(isinstance(document["handoff_id"], str)
            and len(document["handoff_id"]) == 32
            and all(character in HEX64 for character in document["handoff_id"]),
            "handoff id is invalid")
    validate_binding(document["binding"])
    require(type(document["generation"]) is int
            and document["generation"] >= 0, "control generation is invalid")
    require(document["state"] in {"committed", "prepared"},
            "control state is invalid")
    segment.validate_head(document["durable_head"], "external durable head")
    boundary = document["binding"]["semantic_boundary"]
    require(boundary["operation_count"] <= document["durable_head"]["operation_count"],
            "semantic boundary lies beyond the durable head")
    if document["generation"] == 0:
        require(boundary["operation_count"]
                == document["durable_head"]["operation_count"]
                and boundary["operation_head"]
                == document["durable_head"]["last_operation_digest"],
                "initial durable head differs from semantic boundary")
    if document["last_transition"] is not None:
        transition = document["last_transition"]
        exact_keys(transition, {"transition_id", "operations_sha256",
                                "from_generation", "from_control_digest",
                                "to_head"}, "last transition keys mismatch")
        require(valid_digest(transition["transition_id"])
                and valid_digest(transition["operations_sha256"])
                and valid_digest(transition["from_control_digest"]),
                "last transition digest is invalid")
        require(type(transition["from_generation"]) is int
                and transition["from_generation"] >= 0,
                "last transition generation is invalid")
        segment.validate_head(transition["to_head"], "last transition head")
    if document["generation"] == 0:
        require(document["last_transition"] is None,
                "initial control has a last transition")
    else:
        require(document["last_transition"] is not None
                and document["last_transition"]["from_generation"] + 1
                == document["generation"]
                and document["last_transition"]["to_head"]
                == document["durable_head"],
                "last transition does not establish the durable generation")
    if document["state"] == "committed":
        require(document["prepared"] is None,
                "committed control retains a prepared batch")
    else:
        prepared = document["prepared"]
        exact_keys(prepared, {"operations", "operations_sha256", "projected_head",
                              "transition_id", "from_generation",
                              "from_control_digest"},
                   "prepared batch keys mismatch")
        require(isinstance(prepared["operations"], list)
                and prepared["operations"], "prepared operations are invalid")
        require(valid_digest(prepared["operations_sha256"])
                and prepared["operations_sha256"]
                == sha256(canonical_bytes(prepared["operations"])).hexdigest(),
                "prepared operations digest mismatch")
        segment.validate_head(prepared["projected_head"], "projected head")
        require(valid_digest(prepared["transition_id"])
                and type(prepared["from_generation"]) is int
                and prepared["from_generation"] == document["generation"]
                and valid_digest(prepared["from_control_digest"]),
                "prepared transition identity is invalid")
        require(prepared["projected_head"]["segment_count"]
                == document["durable_head"]["segment_count"] + 1
                and prepared["projected_head"]["operation_count"]
                == document["durable_head"]["operation_count"]
                + len(prepared["operations"])
                and prepared["projected_head"]["next_sequence"]
                == document["durable_head"]["next_sequence"]
                + len(prepared["operations"])
                and prepared["projected_head"]["last_operation_digest"]
                == prepared["operations"][-1].get("digest"),
                "prepared projected counters are inconsistent")
        previous = control_document(
            document["handoff_id"], document["binding"], document["generation"],
            "committed", document["durable_head"], None,
            document["last_transition"])
        require(prepared["from_control_digest"] == previous["digest"],
                "prepared base control digest mismatch")
    unsigned = {key: value for key, value in document.items() if key != "digest"}
    require(valid_digest(document["digest"])
            and document["digest"] == digest_document(unsigned),
            "control content or digest mismatch")
    require(len(canonical_bytes(document)) + 1 <= MAX_CONTROL_BYTES,
            "control document exceeds byte limit")
    return document


class ControlHandle:
    def __init__(self, path):
        self.path = Path(os.path.abspath(os.fspath(path)))
        self.fd = segment.open_directory_chain(self.path)
        info = os.fstat(self.fd)
        self.identity = (info.st_dev, info.st_ino)

    def verify_identity(self):
        current = segment.open_directory_chain(self.path)
        try:
            info = os.fstat(current)
            require((info.st_dev, info.st_ino) == self.identity,
                    "control pathname identity changed")
        finally:
            os.close(current)
        if hasattr(self, "lock_identity"):
            info = os.stat(".lock", dir_fd=self.fd, follow_symlinks=False)
            require(stat.S_ISREG(info.st_mode)
                    and (info.st_dev, info.st_ino) == self.lock_identity,
                    "control lock identity changed")

    def close(self):
        os.close(self.fd)


@contextmanager
def exclusive_control(path):
    handle = ControlHandle(path)
    flags = os.O_RDWR | os.O_CLOEXEC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    lock = os.open(".lock", flags, dir_fd=handle.fd)
    try:
        info = os.fstat(lock)
        require(stat.S_ISREG(info.st_mode), "control lock is not regular")
        handle.lock_identity = (info.st_dev, info.st_ino)
        try:
            flock(lock, LOCK_EX | LOCK_NB)
        except BlockingIOError as error:
            raise HandoffError("another handoff writer holds the lock") from error
        handle.verify_identity()
        removed = False
        for name in os.listdir(handle.fd):
            if pending_control_name(name):
                info = os.stat(name, dir_fd=handle.fd, follow_symlinks=False)
                require(stat.S_ISREG(info.st_mode)
                        and info.st_size <= MAX_CONTROL_BYTES,
                        "unsafe pending control record")
                os.unlink(name, dir_fd=handle.fd)
                removed = True
        if removed:
            os.fsync(handle.fd)
            handle.verify_identity()
        yield handle
    finally:
        try:
            flock(lock, LOCK_UN)
        finally:
            os.close(lock)
            handle.close()


@contextmanager
def shared_control(path):
    handle = ControlHandle(path)
    flags = os.O_RDONLY | os.O_CLOEXEC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    lock = os.open(".lock", flags, dir_fd=handle.fd)
    try:
        info = os.fstat(lock)
        require(stat.S_ISREG(info.st_mode), "control lock is not regular")
        handle.lock_identity = (info.st_dev, info.st_ino)
        flock(lock, LOCK_SH)
        handle.verify_identity()
        yield handle
    finally:
        try:
            flock(lock, LOCK_UN)
        finally:
            os.close(lock)
            handle.close()


def read_control(handle):
    handle.verify_identity()
    names = set(os.listdir(handle.fd))
    pending = {name for name in names if pending_control_name(name)}
    require(names - pending == {"expected.json", ".lock"},
            "control directory entries mismatch")
    for name in names:
        info = os.stat(name, dir_fd=handle.fd, follow_symlinks=False)
        require(stat.S_ISREG(info.st_mode), f"unsafe control entry: {name}")
    data = segment.read_bounded_at(handle.fd, "expected.json", MAX_CONTROL_BYTES,
                                   "external handoff head")
    require(data.endswith(b"\n") and data.count(b"\n") == 1,
            "external handoff head is not one record")
    try:
        document = json.loads(data[:-1].decode("ascii"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise HandoffError(f"invalid external handoff head: {error}") from error
    require(canonical_bytes(document) + b"\n" == data,
            "external handoff head is not canonical")
    validate_control(document)
    handle.verify_identity()
    return document


def free_bytes(handle):
    info = os.fstatvfs(handle.fd)
    return info.f_bavail * info.f_frsize


def replace_control(handle, document, *, minimum_free_bytes, crash_at=None):
    require(crash_at in {None, "after_replace", "after_fsync"},
            "unknown control crash point")
    validate_control(document)
    content = canonical_bytes(document) + b"\n"
    require(free_bytes(handle) - len(content) >= minimum_free_bytes,
            "external control write would cross free-space reserve")
    temporary = ".pending-control-" + os.urandom(16).hex()
    segment.write_exclusive_at(handle.fd, temporary, content)
    handle.verify_identity()
    os.replace(temporary, "expected.json", src_dir_fd=handle.fd,
               dst_dir_fd=handle.fd)
    handle.verify_identity()
    if crash_at == "after_replace":
        raise OSError("injected crash after external-head replace")
    os.fsync(handle.fd)
    if crash_at == "after_fsync":
        raise OSError("injected crash after external-head fsync")


def verify_store_binding(document):
    binding = document["binding"]
    path = Path(binding["path"])
    with segment.open_store(path) as handle:
        require(list(handle.store_identity) == binding["identities"]["store"]
                and list(handle.segments_identity)
                == binding["identities"]["segments"],
                "bound store inode identity changed")
        manifest = segment.load_manifest_handle(handle)
    require(manifest["digest"] == binding["manifest_digest"],
            "bound store manifest changed")
    require(sha256(canonical_bytes(
        manifest["genesis"]["predecessor"])).hexdigest()
        == binding["predecessor_sha256"], "bound predecessor changed")
    return path, manifest


def require_bound_handle(handle, binding):
    require(list(handle.store_identity) == binding["identities"]["store"]
            and list(handle.segments_identity) == binding["identities"]["segments"],
            "bound store inode identity changed")
    handle.verify_identity()


def scan_bound(binding, *, expected_head=None):
    with segment.open_store(binding["path"]) as handle:
        require_bound_handle(handle, binding)
        state = segment.scan_handle(handle, expected_head=expected_head)
        require_bound_handle(handle, binding)
        return state


def append_bound(binding, operations, *, expected_head, crash_at=None):
    """The segment append protocol, kept on one externally bound store handle."""
    require(crash_at in {None, "after_temp_fsync", "after_publish",
                         "after_directory_fsync", "after_anchor_replace",
                         "after_anchor_fsync"}, "unknown segment crash point")
    supplied = list(operations)
    with segment.exclusive(binding["path"]) as handle:
        require_bound_handle(handle, binding)
        state = segment.scan_handle(handle)
        segment.validate_head(expected_head, "external expected head")
        if canonical_bytes(state["head"]) != canonical_bytes(expected_head):
            segment.encode_segment(state["manifest"], expected_head, supplied)
            candidate = {
                "segment_count": expected_head["segment_count"] + 1,
                "operation_count": expected_head["operation_count"] + len(supplied),
                "next_sequence": expected_head["next_sequence"] + len(supplied),
                "last_operation_digest": supplied[-1]["digest"],
            }
            require(state["anchor_lag"] == 0
                    and state["previous_physical_head"] is not None
                    and canonical_bytes(state["previous_physical_head"])
                    == canonical_bytes(expected_head)
                    and all(state["head"][key] == value
                            for key, value in candidate.items())
                    and canonical_bytes(state["last_segment_operations"])
                    == canonical_bytes(supplied),
                    "external head is neither current nor one exact transition behind")
            state["append_outcome"] = "already_committed"
            return state
        if state["anchor_lag"]:
            segment.encode_segment(state["manifest"], state["head"], supplied)
            require(canonical_bytes(supplied)
                    == canonical_bytes(state["orphan_operations"]),
                    "unanchored segment differs from recomputed retry")
            segment.fsync_fd(handle.segments_fd)
            segment.publish_anchor_handle(
                handle, state["manifest"], state["physical_head"],
                crash_at=(crash_at if crash_at and crash_at.startswith(
                    "after_anchor") else None))
            result = segment.scan_handle(handle)
            result["append_outcome"] = "recovered_orphan"
            return result

        filename, compressed = segment.encode_segment(
            state["manifest"], state["head"], supplied)
        match = segment.SEGMENT_NAME.fullmatch(filename)
        projected = {
            "segment_count": state["head"]["segment_count"] + 1,
            "operation_count": state["head"]["operation_count"] + len(supplied),
            "next_sequence": state["head"]["next_sequence"] + len(supplied),
            "last_operation_digest": supplied[-1]["digest"],
            "last_segment_digest": match.group("digest"),
        }
        anchor_size = len(segment.canonical_bytes(
            segment.anchor_document(state["manifest"], projected))) + 1
        segment.check_space(handle, state["manifest"],
                            len(compressed) + anchor_size)
        require_bound_handle(handle, binding)
        temporary = (f".pending-{state['head']['segment_count']:016d}-"
                     f"{os.urandom(16).hex()}")
        published = False
        try:
            segment.write_exclusive_at(handle.segments_fd, temporary, compressed)
            if crash_at == "after_temp_fsync":
                raise OSError("injected crash after temporary fsync")
            segment.check_space(handle, state["manifest"], anchor_size)
            require_bound_handle(handle, binding)
            os.link(temporary, filename, src_dir_fd=handle.segments_fd,
                    dst_dir_fd=handle.segments_fd, follow_symlinks=False)
            published = True
            require_bound_handle(handle, binding)
            if crash_at == "after_publish":
                raise OSError("injected crash after exclusive publication")
            segment.fsync_fd(handle.segments_fd)
            if crash_at == "after_directory_fsync":
                raise OSError("injected crash after segment directory fsync")
        finally:
            try:
                os.unlink(temporary, dir_fd=handle.segments_fd)
            except FileNotFoundError:
                pass
            if published:
                segment.fsync_fd(handle.segments_fd)
        segment.publish_anchor_handle(
            handle, state["manifest"], projected,
            crash_at=(crash_at if crash_at and crash_at.startswith(
                "after_anchor") else None))
        require_bound_handle(handle, binding)
        result = segment.scan_handle(handle)
        result["append_outcome"] = "committed"
        return result


def projected_head(manifest, head, operations):
    filename, compressed = segment.encode_segment(manifest, head, operations)
    match = segment.SEGMENT_NAME.fullmatch(filename)
    require(match is not None, "projected segment filename is invalid")
    return {
        "segment_count": head["segment_count"] + 1,
        "operation_count": head["operation_count"] + len(operations),
        "next_sequence": head["next_sequence"] + len(operations),
        "last_operation_digest": operations[-1]["digest"],
        "last_segment_digest": sha256(compressed).hexdigest(),
    }


def make_prepared(document, operations, new_head, transition_id):
    return control_document(
        document["handoff_id"], document["binding"], document["generation"],
        "prepared", document["durable_head"], {
            "operations": deepcopy(operations),
            "operations_sha256": sha256(canonical_bytes(operations)).hexdigest(),
            "projected_head": deepcopy(new_head),
            "transition_id": transition_id,
            "from_generation": document["generation"],
            "from_control_digest": document["digest"],
        }, document["last_transition"])


def make_committed(document, head):
    prepared = document["prepared"]
    transition = {
        "transition_id": prepared["transition_id"],
        "operations_sha256": prepared["operations_sha256"],
        "from_generation": prepared["from_generation"],
        "from_control_digest": prepared["from_control_digest"],
        "to_head": deepcopy(head),
    }
    return control_document(
        document["handoff_id"], document["binding"],
        document["generation"] + 1, "committed", head, None, transition)


def reconcile_locked(handle, document, *, crash_at=None):
    path, manifest = verify_store_binding(document)
    minimum_free = manifest["limits"]["min_free_bytes"]
    if document["state"] == "committed":
        state = scan_bound(document["binding"],
                           expected_head=document["durable_head"])
        require(state["anchor_lag"] == 0, "committed store has an orphan segment")
        return document

    operations = document["prepared"]["operations"]
    expected_new = document["prepared"]["projected_head"]
    require(projected_head(manifest, document["durable_head"], operations)
            == expected_new, "prepared projected head is not reproducible")
    state = scan_bound(document["binding"])
    if state["head"] == document["durable_head"]:
        result = append_bound(document["binding"], operations,
                              expected_head=document["durable_head"])
        require(result["head"] == expected_new,
                "recovered segment head differs from prepared head")
    elif state["head"] == expected_new:
        require(state["anchor_lag"] == 0
                and canonical_bytes(state["last_segment_operations"])
                == canonical_bytes(operations),
                "committed prepared segment does not contain the exact batch")
    else:
        raise HandoffError("store head is neither side of the prepared transition")
    committed = make_committed(document, expected_new)
    replace_control(handle, committed, minimum_free_bytes=minimum_free,
                    crash_at=crash_at)
    return committed


def reconcile(control_path):
    with exclusive_control(control_path) as handle:
        return reconcile_locked(handle, read_control(handle))


def append_storage_batch(control_path, operations, *, transition_id,
                         expected_generation, expected_control_digest,
                         crash_at=None):
    """Append a storage-validated batch; this is not a semantic search runner."""
    allowed = {None, "after_prepare_replace", "after_prepare_fsync",
               "after_segment", "after_commit_replace", "after_commit_fsync"}
    allowed |= {"segment:" + point for point in (
        "after_temp_fsync", "after_publish", "after_directory_fsync",
        "after_anchor_replace", "after_anchor_fsync")}
    require(crash_at in allowed, "unknown handoff crash point")
    require(valid_digest(transition_id), "transition id is invalid")
    require(type(expected_generation) is int and expected_generation >= 0,
            "expected generation is invalid")
    require(valid_digest(expected_control_digest),
            "expected control digest is invalid")
    supplied_digest = sha256(canonical_bytes(operations)).hexdigest()
    with exclusive_control(control_path) as handle:
        document = reconcile_locked(handle, read_control(handle))
        last = document["last_transition"]
        if last is not None and last == {
                "transition_id": transition_id,
                "operations_sha256": supplied_digest,
                "from_generation": expected_generation,
                "from_control_digest": expected_control_digest,
                "to_head": document["durable_head"]}:
            return {"document": document, "append_outcome": "already_committed"}
        require(document["generation"] == expected_generation
                and document["digest"] == expected_control_digest,
                "stale external control generation or digest")
        path, manifest = verify_store_binding(document)
        new_head = projected_head(manifest, document["durable_head"], operations)
        prepared = make_prepared(document, operations, new_head, transition_id)
        prepare_crash = ({"after_prepare_replace": "after_replace",
                          "after_prepare_fsync": "after_fsync"}.get(crash_at))
        replace_control(handle, prepared,
                        minimum_free_bytes=manifest["limits"]["min_free_bytes"],
                        crash_at=prepare_crash)
        segment_crash = (crash_at.split(":", 1)[1]
                         if crash_at and crash_at.startswith("segment:") else None)
        result = append_bound(document["binding"], operations,
                              expected_head=document["durable_head"],
                              crash_at=segment_crash)
        require(result["head"] == new_head,
                "segment append differs from prepared transition")
        if crash_at == "after_segment":
            raise OSError("injected crash after segment commit")
        committed = make_committed(prepared, new_head)
        commit_crash = ({"after_commit_replace": "after_replace",
                         "after_commit_fsync": "after_fsync"}.get(crash_at))
        replace_control(handle, committed,
                        minimum_free_bytes=manifest["limits"]["min_free_bytes"],
                        crash_at=commit_crash)
        return {"document": committed, "append_outcome": "committed"}


def create_control_directory(path, document, minimum_free_bytes):
    validate_control(document)
    absolute = Path(os.path.abspath(os.fspath(path)))
    parent_fd = segment.open_directory_chain(absolute.parent)
    temporary = f".{absolute.name}.init-{os.urandom(16).hex()}"
    temp_fd = None
    try:
        try:
            os.stat(absolute.name, dir_fd=parent_fd, follow_symlinks=False)
        except FileNotFoundError:
            pass
        else:
            raise HandoffError("external control destination exists")
        content = canonical_bytes(document) + b"\n"
        free = os.fstatvfs(parent_fd).f_bavail * os.fstatvfs(parent_fd).f_frsize
        require(free - len(content) >= minimum_free_bytes,
                "external control creation would cross free-space reserve")
        os.mkdir(temporary, 0o700, dir_fd=parent_fd)
        temp_fd = os.open(temporary, segment.directory_flags(), dir_fd=parent_fd)
        segment.write_exclusive_at(temp_fd, "expected.json", content)
        segment.write_exclusive_at(temp_fd, ".lock", b"")
        os.fsync(temp_fd)
        os.rename(temporary, absolute.name, src_dir_fd=parent_fd, dst_dir_fd=parent_fd)
        temporary = None
        os.fsync(parent_fd)
    finally:
        if temp_fd is not None:
            if temporary is not None:
                for child in ("expected.json", ".lock"):
                    try:
                        os.unlink(child, dir_fd=temp_fd)
                    except FileNotFoundError:
                        pass
            os.close(temp_fd)
        if temporary is not None:
            try:
                os.rmdir(temporary, dir_fd=parent_fd)
            except OSError:
                pass
        os.close(parent_fd)


def verify_semantic_mirror(store_path, legacy_path, operation_count, scratch):
    legacy_path = Path(legacy_path).resolve()
    with production.core.exclusive(legacy_path):
        handle = semantic.LegacyHandle(legacy_path)
        try:
            names = handle.operation_names()
            require(type(operation_count) is int
                    and 0 < operation_count <= len(names),
                    "semantic operation count is invalid")
            manifest = handle.read_manifest()
            production.validate_manifest(manifest)
            source_cache = semantic.read_canonical(
                manifest["cache"]["path"], "legacy production cache")
            require(source_cache["cache_id"] == manifest["cache"]["cache_id"],
                    "legacy cache identity differs from manifest")
            cache_sha = sha256(semantic.canonical_bytes(source_cache) + b"\n").hexdigest()
            head = semantic.prefix_head(handle, names, operation_count)
            predecessor = semantic.predecessor_document(
                legacy_path, manifest, operation_count, head, handle=handle,
                cache_sha256=cache_sha,
                manifest_sha256=sha256(
                    semantic.canonical_bytes(manifest) + b"\n").hexdigest())
            semantic.validate_store_binding(store_path, predecessor, manifest)
            expected = segment.scan_store(store_path)["head"]
            require(expected["operation_count"] == operation_count
                    and expected["last_operation_digest"] == head,
                    "segment mirror does not end at the requested legacy head")
            with tempfile.TemporaryDirectory(
                    prefix=".handoff-semantic-cache-", dir=Path(scratch)) as temp:
                cache_path = Path(temp) / "cache.json"
                state, metadata = semantic.replay_compressed(
                    store_path, manifest, predecessor, source_cache,
                    cache_path, expected)
            require(metadata["anchor_lag"] == 0,
                    "semantic mirror contains an unanchored segment")
            handle.verify_identity()
        finally:
            handle.close()
    return {
        "schema": SEMANTIC_BOUNDARY_SCHEMA,
        "qualifier_sha256": SEMANTIC_SHA256,
        "operation_count": operation_count,
        "operation_head": head,
        "state_sha256": sha256(canonical_bytes(state)).hexdigest(),
    }, expected


def initialise_verified_handoff(store_path, control_path, legacy_path,
                                operation_count, scratch):
    store_path, control_path = Path(store_path).resolve(), Path(control_path).resolve()
    legacy_path, scratch = Path(legacy_path).resolve(), Path(scratch).resolve()
    paths = {"store": store_path, "control": control_path,
             "legacy": legacy_path, "scratch": scratch}
    for left_name, left in paths.items():
        for right_name, right in paths.items():
            if left_name >= right_name:
                continue
            require(left != right and left not in right.parents and right not in left.parents,
                    f"{left_name} and {right_name} paths must be independent")
    scratch_fd = segment.open_directory_chain(scratch)
    os.close(scratch_fd)
    with segment.exclusive(store_path):
        boundary, head = verify_semantic_mirror(
            store_path, legacy_path, operation_count, scratch)
        manifest = segment.load_manifest(store_path)
        binding = store_binding(store_path, manifest, boundary)
        document = control_document(os.urandom(16).hex(), binding, 0,
                                    "committed", head, None, None)
        create_control_directory(
            control_path, document, manifest["limits"]["min_free_bytes"])
    return reconcile(control_path)


def make_operation(sequence, previous, payload):
    unsigned = {"schema": "handoff-test-operation-v1", "sequence": sequence,
                "previous_digest": previous, "payload": payload}
    return {**unsigned, "digest": segment.document_digest(unsigned)}


def generic_fixture(root):
    store = Path(root) / "store"
    control = Path(root) / "control"
    segment.create_store(
        store, scope="handoff-selftest", operation_schema="handoff-test-operation-v1",
        first_sequence=0, previous_operation_digest="0" * 64,
        max_store_bytes=8 * 1024 * 1024, min_free_bytes=1024,
        max_segment_uncompressed_bytes=1024 * 1024,
        max_segment_compressed_bytes=1024 * 1024,
        max_operations_per_segment=10, predecessor={"test": True})
    manifest = segment.load_manifest(store)
    first = make_operation(0, "0" * 64, {"value": 0})
    head = segment.append_segment(store, [first])["head"]
    boundary = {"schema": SEMANTIC_BOUNDARY_SCHEMA,
                "qualifier_sha256": SEMANTIC_SHA256, "operation_count": 1,
                "operation_head": first["digest"], "state_sha256": "2" * 64}
    document = control_document(os.urandom(16).hex(),
                                store_binding(store, manifest, boundary),
                                0, "committed", head, None, None)
    create_control_directory(control, document, 1024)
    operations = [make_operation(1, first["digest"], {"value": 1})]
    return store, control, operations


def expect_error(function, text):
    try:
        function()
    except (HandoffError, segment.StoreError, OSError, ValueError) as error:
        require(text in str(error), f"wrong error: {error}", AssertionError)
    else:
        raise AssertionError(f"expected error containing {text!r}")


def selftest():
    # Protocol crash points use synthetic operations and temporary stores only.
    points = ["after_prepare_replace", "after_prepare_fsync", "after_segment",
              "after_commit_replace", "after_commit_fsync"] + [
        "segment:" + point for point in (
            "after_temp_fsync", "after_publish", "after_directory_fsync",
            "after_anchor_replace", "after_anchor_fsync")]
    with tempfile.TemporaryDirectory(prefix=".handoff-selftest-", dir=DIRECTORY) as root:
        for index, point in enumerate(points):
            case = Path(root) / f"case-{index}"
            case.mkdir()
            store, control, operations = generic_fixture(case)
            initial = reconcile(control)
            transition_id = sha256(f"crash-{index}".encode()).hexdigest()
            try:
                append_storage_batch(
                    control, operations, transition_id=transition_id,
                    expected_generation=initial["generation"],
                    expected_control_digest=initial["digest"], crash_at=point)
            except OSError:
                pass
            recovered = reconcile(control)
            require(recovered["state"] == "committed"
                    and recovered["generation"] == 1
                    and recovered["durable_head"]["operation_count"] == 2,
                    f"failed crash recovery at {point}", AssertionError)
            segment.scan_store(store, expected_head=recovered["durable_head"])
            retried = append_storage_batch(
                control, operations, transition_id=transition_id,
                expected_generation=initial["generation"],
                expected_control_digest=initial["digest"])
            require(retried["append_outcome"] == "already_committed",
                    f"exact retry failed at {point}", AssertionError)
            different = [make_operation(
                operations[0]["sequence"], operations[0]["previous_digest"],
                {"value": 2})]
            expect_error(lambda: append_storage_batch(
                control, different, transition_id=transition_id,
                expected_generation=initial["generation"],
                expected_control_digest=initial["digest"]),
                "stale external control generation or digest")

        tamper = Path(root) / "tamper"
        tamper.mkdir()
        _, control, operations = generic_fixture(tamper)
        initial = reconcile(control)
        try:
            append_storage_batch(
                control, operations, transition_id="3" * 64,
                expected_generation=initial["generation"],
                expected_control_digest=initial["digest"],
                crash_at="after_prepare_fsync")
        except OSError:
            pass
        with exclusive_control(control) as handle:
            document = read_control(handle)
            document["prepared"]["operations"][0]["payload"]["value"] = 9
            document["prepared"]["operations_sha256"] = sha256(canonical_bytes(
                document["prepared"]["operations"])).hexdigest()
            document["digest"] = digest_document(
                {key: value for key, value in document.items() if key != "digest"})
            content = canonical_bytes(document) + b"\n"
            temporary = ".pending-control-" + os.urandom(16).hex()
            segment.write_exclusive_at(handle.fd, temporary, content)
            os.replace(temporary, "expected.json", src_dir_fd=handle.fd,
                       dst_dir_fd=handle.fd)
            os.fsync(handle.fd)
        expect_error(lambda: reconcile(control), "operation document digest mismatch")

        rollback = Path(root) / "rollback"
        rollback.mkdir()
        store, control, operations = generic_fixture(rollback)
        old = (control / "expected.json").read_bytes()
        initial = reconcile(control)
        append_storage_batch(
            control, operations, transition_id="4" * 64,
            expected_generation=initial["generation"],
            expected_control_digest=initial["digest"])
        (control / "expected.json").write_bytes(old)
        expect_error(lambda: reconcile(control), "external expected head mismatch")

        missing = Path(root) / "missing"
        missing.mkdir()
        store, control, operations = generic_fixture(missing)
        initial = reconcile(control)
        append_storage_batch(
            control, operations, transition_id="5" * 64,
            expected_generation=initial["generation"],
            expected_control_digest=initial["digest"])
        segment_file = next((store / "segments").glob("*.jsonl.gz"))
        segment_file.unlink()
        expect_error(lambda: reconcile(control), "durable anchor is not a prefix")

        pending_case = Path(root) / "pending"
        pending_case.mkdir()
        _, control, _ = generic_fixture(pending_case)
        pending = control / (".pending-control-" + "6" * 32)
        pending.write_bytes(b"abandoned")
        reconcile(control)
        require(not pending.exists(), "stale control temporary was not removed",
                AssertionError)

        path_case = Path(root) / "control-path"
        path_case.mkdir()
        _, control, _ = generic_fixture(path_case)
        displaced = path_case / "displaced"
        with exclusive_control(control) as handle:
            os.rename(control, displaced)
            os.mkdir(control)
            expect_error(handle.verify_identity, "control pathname identity changed")

        lock_case = Path(root) / "control-lock"
        lock_case.mkdir()
        _, control, _ = generic_fixture(lock_case)
        with exclusive_control(control) as handle:
            os.unlink(".lock", dir_fd=handle.fd)
            segment.write_exclusive_at(handle.fd, ".lock", b"")
            expect_error(handle.verify_identity, "control lock identity changed")

        store_swap = Path(root) / "store-swap"
        store_swap.mkdir()
        store, control, operations = generic_fixture(store_swap)
        initial = reconcile(control)
        replacement_root = Path(root) / "replacement-root"
        replacement_root.mkdir()
        replacement, _, _ = generic_fixture(replacement_root)
        original = store_swap / "original-store"
        os.rename(store, original)
        os.rename(replacement, store)
        expect_error(lambda: append_storage_batch(
            control, operations, transition_id="7" * 64,
            expected_generation=initial["generation"],
            expected_control_digest=initial["digest"]),
            "bound store inode identity changed")
        require(segment.scan_store(store)["head"]["operation_count"] == 1,
                "replacement store was mutated", AssertionError)

        # Exact semantic qualification uses a short read-only prefix and leaves
        # both legacy source and all temporary output untouched after cleanup.
        semantic_case = Path(root) / "semantic"
        semantic_case.mkdir()
        mirror_root = semantic_case / "mirror"
        mirror_root.mkdir()
        with production.core.exclusive(semantic.LEGACY_PATH):
            semantic.qualify_locked(semantic.LEGACY_PATH, mirror_root,
                                    operation_limit=17)
        control = semantic_case / "external"
        scratch = semantic_case / "scratch"
        scratch.mkdir()
        result = initialise_verified_handoff(
            mirror_root / "segments", control, semantic.LEGACY_PATH, 17, scratch)
        require(result["binding"]["semantic_boundary"]["operation_count"] == 17
                and result["durable_head"]["operation_count"] == 17,
                "semantic handoff boundary mismatch", AssertionError)
    print("persistent segment handoff self-test: ok")


def status(control_path):
    with shared_control(control_path) as handle:
        document = read_control(handle)
        path, _ = verify_store_binding(document)
        local = scan_bound(document["binding"])
    if document["state"] == "committed":
        recovery_needed = (local["head"] != document["durable_head"]
                           or local["anchor_lag"] != 0)
    else:
        recovery_needed = True
    print(json.dumps({
        "state": document["state"], "generation": document["generation"],
        "durable_head": document["durable_head"],
        "local_head": local["head"],
        "anchor_lag": local["anchor_lag"],
        "recovery_needed": recovery_needed,
        "control_digest": document["digest"],
        "semantic_boundary": document["binding"]["semantic_boundary"],
        "scope": "qualification-and-storage-handoff-only",
    }, sort_keys=True, indent=2))


def main():
    parser = ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("selftest")
    inspect = subparsers.add_parser("status")
    inspect.add_argument("control", type=Path)
    arguments = parser.parse_args()
    if arguments.command == "selftest":
        selftest()
    else:
        status(arguments.control)


if __name__ == "__main__":
    main()
