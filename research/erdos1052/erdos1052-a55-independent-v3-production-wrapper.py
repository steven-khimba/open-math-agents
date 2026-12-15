#!/usr/bin/env python3
"""Fixture-only hard-deadline wrapper for a full independent v3 branch.

Every batch requires a caller-retained canonical expected-head file outside
the bundle and runner. Derivation runs in a new process group; the parent
kills the entire group at the hard deadline, reconciles recognised pending
files, and performs a genuine prefix-plus-suffix semantic replay.
"""

from argparse import ArgumentParser
from contextlib import contextmanager
from copy import deepcopy
from fcntl import flock, LOCK_EX, LOCK_NB, LOCK_UN
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import re
import shutil
import signal
import stat
from subprocess import Popen, TimeoutExpired
import sys
import tempfile
from threading import RLock, Thread
from time import monotonic, sleep

DIRECTORY = Path(__file__).resolve().parent
FULL_PATH = DIRECTORY / "erdos1052-a55-full-independent-v3-branch.py"
FULL_SHA256 = "cdf0b3407efea2cf31bd767e6532f34ce1ecb2135e07d346a709c3f46a43a1a9"
RUNNER_PATH = DIRECTORY / "erdos1052-a55-independent-v3-suffix-runner.py"
RUNNER_SHA256 = "46ec6380b41d68af986a92a83f136c0d419aff2f27bc1298791db9a5e7456da7"
SCHEMA = "erdos1052-a55-independent-v3-hard-batch-v1"
AUTHORITY_SCHEMA = "erdos1052-a55-independent-v3-suffix-authority-v1"
MAX_REQUEST_BYTES = 64 * 1024
MIN_HARD_SECONDS = 2
MAX_HARD_SECONDS = 3600
AUTHORITY_TEMP_PREFIX = ".authority.json."
CACHE_TEMP_NAME = re.compile(r"\.cache\.json\.[a-z0-9_]{8}")
AUTHORITY_TEMP_NAME = re.compile(r"\.authority\.json\.[0-9a-f]{32}")
VALIDATION_LOCK = RLock()


class WrapperError(ValueError):
    pass


def require(condition, message, error=WrapperError):
    if not condition:
        raise error(message)


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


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


full = load_module("erdos1052_hard_wrapper_full", FULL_PATH, FULL_SHA256)
runner = load_module("erdos1052_hard_wrapper_runner", RUNNER_PATH, RUNNER_SHA256)


def read_anchor(path):
    path = Path(path).resolve()
    flags = os.O_RDONLY | os.O_CLOEXEC | getattr(os, "O_NOFOLLOW", 0)
    descriptor = os.open(path, flags)
    try:
        before = os.fstat(descriptor)
        require(stat.S_ISREG(before.st_mode)
                and before.st_size <= MAX_REQUEST_BYTES,
                "trusted anchor is unsafe or oversized")
        chunks, remaining = [], MAX_REQUEST_BYTES + 1
        while remaining:
            chunk = os.read(descriptor, remaining)
            if not chunk:
                break
            chunks.append(chunk)
            remaining -= len(chunk)
        data = b"".join(chunks)
        after = os.fstat(descriptor)
        path_info = os.stat(path, follow_symlinks=False)
        stable_fields = ("st_dev", "st_ino", "st_mode", "st_size",
                         "st_mtime_ns", "st_ctime_ns")
        require(all(getattr(before, field) == getattr(after, field)
                    for field in stable_fields)
                and path_info.st_dev == after.st_dev
                and path_info.st_ino == after.st_ino,
                "trusted anchor changed while being read")
        require(len(data) <= MAX_REQUEST_BYTES and data.endswith(b"\n")
                and data.count(b"\n") == 1,
                "trusted anchor framing is invalid")
        document = json.loads(data[:-1].decode("ascii"))
        require(canonical_bytes(document) + b"\n" == data,
                "trusted anchor is not canonical")
        return document, sha256(data).hexdigest(), (after.st_dev, after.st_ino)
    finally:
        os.close(descriptor)


def validate_prefix_authority(bundle_path, legacy_path, trusted_anchor_path):
    bundle_path = Path(bundle_path).resolve()
    anchor_path = Path(trusted_anchor_path).resolve()
    require(anchor_path not in bundle_path.parents
            and bundle_path not in anchor_path.parents,
            "trusted anchor must be outside bundle tree")
    anchor, raw_sha, identity = read_anchor(anchor_path)
    with VALIDATION_LOCK:
        result = full.validate_bundle(
            bundle_path, legacy_path, trusted_head_digest=anchor.get("digest"))
        require(anchor == result["head"],
                "trusted anchor differs from bundle head")
    return {"anchor": anchor, "anchor_raw_sha256": raw_sha,
            "anchor_identity": list(identity), "bundle": result,
            "bundle_path": bundle_path}


def validate_authority(bundle_path, legacy_path, trusted_anchor_path, runner_path):
    bundle_path, runner_path = Path(bundle_path).resolve(), Path(runner_path).resolve()
    anchor_path = Path(trusted_anchor_path).resolve()
    require(anchor_path not in runner_path.parents
            and runner_path not in anchor_path.parents,
            "trusted anchor must be outside runner tree")
    prefix = validate_prefix_authority(
        bundle_path, legacy_path, trusted_anchor_path)
    with VALIDATION_LOCK:
        validated = runner.validate_descriptor(runner_path)
    require(Path(validated["descriptor"]["branch_path"]).resolve()
            == bundle_path / "branch"
            and validated["descriptor"]["branch_digest"] ==
            prefix["bundle"]["branch"]["digest"],
            "runner is not bound to trusted bundle")
    prefix["runner"] = validated
    return prefix


def authenticate_runner_before_cleanup(runner_path, retained, prefix):
    root = Path(runner_path).resolve()
    require(stat.S_ISDIR(os.lstat(root).st_mode)
            and stat.S_ISREG(os.lstat(root / "runner.json").st_mode),
            "runner identity path is unsafe")
    descriptor = runner.branch.semantic.read_canonical(
        root / "runner.json", "runner identity descriptor")
    supplied = descriptor.get("digest")
    require(isinstance(supplied, str)
            and supplied == runner.digest({key: value for key, value
                                           in descriptor.items()
                                           if key != "digest"}),
            "runner identity descriptor digest mismatch")
    binding = retained["binding"]
    trusted_control = (retained["control"] if retained["state"] == "committed"
                       else retained["prior"]["control"])
    store_binding = trusted_control["binding"]
    store_path = root / "store"
    store_info = os.lstat(store_path)
    segments_info = os.lstat(store_path / "segments")
    require(descriptor.get("runner_id") == binding["runner_id"]
            and supplied == binding["runner_descriptor_digest"]
            and descriptor.get("branch_digest") == binding["branch_digest"]
            and binding["prefix_anchor_raw_sha256"] ==
            prefix["anchor_raw_sha256"]
            and Path(descriptor.get("branch_path", "")).resolve() ==
            Path(prefix["bundle_path"]).resolve() / "branch"
            and Path(store_binding["path"]).resolve() == store_path
            and [store_info.st_dev, store_info.st_ino] ==
            store_binding["identities"]["store"]
            and [segments_info.st_dev, segments_info.st_ino] ==
            store_binding["identities"]["segments"],
            "runner identity does not match retained suffix authority")


def request_document(authority, runner_path, bundle_path, legacy_path,
                     trusted_anchor_path, suffix_authority_path,
                     suffix_authority_digest, max_operations, expected_generation,
                     expected_control_digest, memory_mib, wall_seconds,
                     transition_id, test_stall_phase=None,
                     test_stall_seconds=0, test_marker_path=None):
    document = {"schema": SCHEMA, "runner_path": str(Path(runner_path).resolve()),
                "bundle_path": str(Path(bundle_path).resolve()),
                "legacy_path": str(Path(legacy_path).resolve()),
                "trusted_anchor_path": str(Path(trusted_anchor_path).resolve()),
                "suffix_authority_path":
                str(Path(suffix_authority_path).resolve()),
                "suffix_authority_digest": suffix_authority_digest,
                "trusted_anchor_raw_sha256": authority["anchor_raw_sha256"],
                "trusted_anchor_identity": authority["anchor_identity"],
                "max_operations": max_operations,
                "expected_generation": expected_generation,
                "expected_control_digest": expected_control_digest,
                "memory_mib": memory_mib, "wall_seconds": wall_seconds,
                "transition_id": transition_id,
                "test_stall_phase": test_stall_phase,
                "test_stall_seconds": test_stall_seconds,
                "test_marker_path": (None if test_marker_path is None else
                                     str(Path(test_marker_path).resolve()))}
    document["digest"] = sha256(canonical_bytes(document)).hexdigest()
    return document


def write_request(path, document):
    data = canonical_bytes(document) + b"\n"
    require(len(data) <= MAX_REQUEST_BYTES, "batch request is oversized")
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        view = memoryview(data)
        while view:
            written = os.write(descriptor, view)
            require(written > 0, "short batch request write")
            view = view[written:]
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def read_request(path):
    path = Path(path).resolve()
    flags = os.O_RDONLY | os.O_CLOEXEC | getattr(os, "O_NOFOLLOW", 0)
    descriptor = os.open(path, flags)
    try:
        before = os.fstat(descriptor)
        require(stat.S_ISREG(before.st_mode)
                and before.st_size <= MAX_REQUEST_BYTES,
                "batch request is unsafe or oversized")
        chunks, remaining = [], MAX_REQUEST_BYTES + 1
        while remaining:
            chunk = os.read(descriptor, remaining)
            if not chunk:
                break
            chunks.append(chunk)
            remaining -= len(chunk)
        data = b"".join(chunks)
        after = os.fstat(descriptor)
        path_info = os.stat(path, follow_symlinks=False)
        stable_fields = ("st_dev", "st_ino", "st_mode", "st_size",
                         "st_mtime_ns", "st_ctime_ns")
        require(all(getattr(before, field) == getattr(after, field)
                    for field in stable_fields)
                and path_info.st_dev == after.st_dev
                and path_info.st_ino == after.st_ino,
                "batch request changed while being read")
    finally:
        os.close(descriptor)
    require(len(data) <= MAX_REQUEST_BYTES and data.endswith(b"\n")
            and data.count(b"\n") == 1, "batch request framing is invalid")
    document = json.loads(data[:-1].decode("ascii"))
    require(canonical_bytes(document) + b"\n" == data,
            "batch request is not canonical")
    supplied = document.pop("digest")
    require(supplied == sha256(canonical_bytes(document)).hexdigest(),
            "batch request digest mismatch")
    document["digest"] = supplied
    return document


def with_digest(document):
    result = deepcopy(document)
    result["digest"] = sha256(canonical_bytes(result)).hexdigest()
    return result


def authority_binding(bundle_authority):
    descriptor = bundle_authority["runner"]["descriptor"]
    return {"prefix_anchor_raw_sha256":
            bundle_authority["anchor_raw_sha256"],
            "runner_id": descriptor["runner_id"],
            "runner_descriptor_digest": descriptor["digest"],
            "branch_digest": descriptor["branch_digest"]}


def committed_authority(binding, control, *, previous_digest=None,
                        transition_id=None):
    require(control["state"] == "committed",
            "suffix authority cannot retain a prepared local control")
    runner.handoff.validate_control(control)
    return with_digest({"schema": AUTHORITY_SCHEMA, "state": "committed",
                        "binding": deepcopy(binding),
                        "control": deepcopy(control),
                        "previous_authority_digest": previous_digest,
                        "transition_id": transition_id})


def prepared_authority(binding, prior, batch):
    return with_digest({"schema": AUTHORITY_SCHEMA, "state": "prepared",
                        "binding": deepcopy(binding),
                        "prior": deepcopy(prior), "batch": deepcopy(batch)})


def validate_authority_document(document, expected_binding=None):
    require(isinstance(document, dict)
            and document.get("schema") == AUTHORITY_SCHEMA,
            "suffix authority schema mismatch")
    supplied = document.get("digest")
    require(isinstance(supplied, str) and len(supplied) == 64,
            "suffix authority digest is invalid")
    unsigned = {key: value for key, value in document.items()
                if key != "digest"}
    require(set(document) == set(unsigned) | {"digest"}
            and supplied == sha256(canonical_bytes(unsigned)).hexdigest(),
            "suffix authority digest mismatch")
    binding = document.get("binding")
    require(isinstance(binding, dict)
            and set(binding) == {"prefix_anchor_raw_sha256", "runner_id",
                                 "runner_descriptor_digest", "branch_digest"}
            and isinstance(binding["runner_id"], str)
            and len(binding["runner_id"]) == 32
            and all(isinstance(binding[key], str)
                    and len(binding[key]) == 64
                    for key in ("prefix_anchor_raw_sha256",
                                "runner_descriptor_digest", "branch_digest")),
            "suffix authority binding is invalid")
    if expected_binding is not None:
        require(binding == expected_binding,
                "suffix authority does not bind this runner and prefix")
    state = document.get("state")
    if state == "committed":
        require(set(document) == {"schema", "state", "binding", "control",
                                  "previous_authority_digest", "transition_id",
                                  "digest"},
                "committed suffix authority fields mismatch")
        previous = document["previous_authority_digest"]
        transition = document["transition_id"]
        require((previous is None and transition is None)
                or (isinstance(previous, str) and len(previous) == 64
                    and isinstance(transition, str) and len(transition) == 64),
                "committed suffix authority ancestry is invalid")
        runner.handoff.validate_control(document["control"])
        require(document["control"]["state"] == "committed",
                "committed suffix authority has prepared control")
    elif state == "prepared":
        require(set(document) == {"schema", "state", "binding", "prior",
                                  "batch", "digest"},
                "prepared suffix authority fields mismatch")
        validate_authority_document(document["prior"], binding)
        require(document["prior"]["state"] == "committed",
                "prepared suffix authority prior is not committed")
        batch = document["batch"]
        require(isinstance(batch, dict)
                and set(batch) == {"transition_id", "max_operations",
                                   "expected_generation",
                                   "expected_control_digest", "memory_mib",
                                   "wall_seconds"},
                "prepared suffix authority batch fields mismatch")
        prior_control = document["prior"]["control"]
        require(type(batch["max_operations"]) is int
                and 0 < batch["max_operations"] <= runner.MAX_BATCH_OPERATIONS
                and type(batch["memory_mib"]) is int
                and 64 <= batch["memory_mib"] <= 4096
                and isinstance(batch["wall_seconds"], (int, float))
                and batch["wall_seconds"] > 0
                and isinstance(batch["transition_id"], str)
                and len(batch["transition_id"]) == 64
                and isinstance(batch["expected_control_digest"], str)
                and len(batch["expected_control_digest"]) == 64
                and batch["expected_generation"] == prior_control["generation"]
                and batch["expected_control_digest"] == prior_control["digest"]
                and batch["transition_id"] == runner.requested_transition_id(
                    {"runner_id": binding["runner_id"]},
                    batch["expected_generation"],
                    batch["expected_control_digest"], batch["max_operations"]),
                "prepared suffix authority does not bind its prior control")
    else:
        raise WrapperError("suffix authority state is invalid")
    return document


def read_authority_file(root):
    root = Path(root).resolve()
    document, raw_sha, _ = read_anchor(root / "authority.json")
    validate_authority_document(document)
    return document, raw_sha


@contextmanager
def suffix_authority_lock(root, prefix, runner_path):
    root = Path(root).resolve()
    require(stat.S_ISDIR(os.lstat(root).st_mode),
            "suffix authority path is unsafe")
    flags = os.O_RDONLY | os.O_CLOEXEC | getattr(os, "O_NOFOLLOW", 0)
    descriptor = os.open(root / ".lock", flags)
    try:
        require(stat.S_ISREG(os.fstat(descriptor).st_mode),
                "suffix authority lock is unsafe")
        try:
            flock(descriptor, LOCK_EX | LOCK_NB)
        except BlockingIOError as error:
            raise WrapperError("another suffix authority writer holds the lock") \
                from error
        retained, _ = read_authority_file(root)
        trusted_control = (retained["control"]
                           if retained["state"] == "committed"
                           else retained["prior"]["control"])
        require(retained["binding"]["prefix_anchor_raw_sha256"] ==
                prefix["anchor_raw_sha256"]
                and Path(trusted_control["binding"]["path"]).resolve() ==
                Path(runner_path).resolve() / "store",
                "suffix authority does not identify this prefix and runner")
        removed = False
        for path in root.iterdir():
            if AUTHORITY_TEMP_NAME.fullmatch(path.name):
                info = os.lstat(path)
                require(stat.S_ISREG(info.st_mode)
                        and info.st_size <= MAX_REQUEST_BYTES,
                        "unsafe suffix authority temporary file")
                path.unlink()
                removed = True
        if removed:
            root_fd = os.open(root, os.O_RDONLY | os.O_CLOEXEC |
                              getattr(os, "O_DIRECTORY", 0) |
                              getattr(os, "O_NOFOLLOW", 0))
            try:
                os.fsync(root_fd)
            finally:
                os.close(root_fd)
        require({path.name for path in root.iterdir()} ==
                {".lock", "authority.json"},
                "suffix authority entries mismatch")
        checked, _ = read_authority_file(root)
        require(checked == retained,
                "suffix authority changed during pending cleanup")
        yield root, retained
    finally:
        flock(descriptor, LOCK_UN)
        os.close(descriptor)


def replace_authority(root, document):
    validate_authority_document(document)
    data = canonical_bytes(document) + b"\n"
    require(len(data) <= MAX_REQUEST_BYTES,
            "suffix authority is oversized")
    root = Path(root).resolve()
    directory_fd = os.open(root, os.O_RDONLY | os.O_CLOEXEC |
                           getattr(os, "O_DIRECTORY", 0) |
                           getattr(os, "O_NOFOLLOW", 0))
    name = AUTHORITY_TEMP_PREFIX + os.urandom(16).hex()
    descriptor = None
    try:
        descriptor = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                             os.O_CLOEXEC, 0o600, dir_fd=directory_fd)
        view = memoryview(data)
        while view:
            written = os.write(descriptor, view)
            require(written > 0, "short suffix authority write")
            view = view[written:]
        os.fsync(descriptor)
        os.close(descriptor)
        descriptor = None
        os.rename(name, "authority.json", src_dir_fd=directory_fd,
                  dst_dir_fd=directory_fd)
        name = None
        os.fsync(directory_fd)
    finally:
        if descriptor is not None:
            os.close(descriptor)
        if name is not None:
            try:
                os.unlink(name, dir_fd=directory_fd)
            except FileNotFoundError:
                pass
        os.close(directory_fd)


def create_fixture_suffix_authority(root, bundle_authority, control):
    """Fixture-only initializer; a production caller supplies this authority."""
    root = Path(root).resolve()
    root.mkdir(mode=0o700)
    (root / ".lock").touch(mode=0o600)
    document = committed_authority(
        authority_binding(bundle_authority), control)
    write_request(root / "authority.json", document)
    descriptor = os.open(root, os.O_RDONLY | os.O_CLOEXEC |
                         getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
    return document


def child_run(request_path):
    full.base.verify_v3()
    runner.branch.verify_v3()
    request = read_request(request_path)
    require(request.get("schema") == SCHEMA, "batch request schema mismatch")
    authority = validate_authority(
        request["bundle_path"], request["legacy_path"],
        request["trusted_anchor_path"], request["runner_path"])
    require(authority["anchor_raw_sha256"] ==
            request["trusted_anchor_raw_sha256"]
            and authority["anchor_identity"] == request["trusted_anchor_identity"],
            "trusted anchor changed after request publication")
    suffix, _ = read_authority_file(request["suffix_authority_path"])
    require(suffix["digest"] == request["suffix_authority_digest"]
            and suffix["state"] == "prepared",
            "suffix authority changed after request publication")
    phase = request["test_stall_phase"]
    if phase is not None:
        require(phase in {"before_local", "prepared", "segment", "committed"}
                and request["test_stall_seconds"] > 0,
                "invalid test-only stall")
        marker = Path(request["test_marker_path"])
        def mark_and_stall():
            descriptor = os.open(marker, os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                                 os.O_CLOEXEC, 0o600)
            try:
                os.write(descriptor, b"ready\n")
                os.fsync(descriptor)
            finally:
                os.close(descriptor)
            sleep(request["test_stall_seconds"])
        if phase == "before_local":
            with runner.runner_lock(request["runner_path"]):
                mark_and_stall()
            return
        if phase in {"prepared", "committed"}:
            original = runner.handoff.replace_control
            def stalling_replace(handle, document, **keywords):
                result = original(handle, document, **keywords)
                if document["state"] == phase:
                    mark_and_stall()
                return result
            runner.handoff.replace_control = stalling_replace
        else:
            original = runner.handoff.append_bound
            def stalling_append(*arguments, **keywords):
                result = original(*arguments, **keywords)
                mark_and_stall()
                return result
            runner.handoff.append_bound = stalling_append
    result = runner.advance_fixture_runner(
        request["runner_path"], request["max_operations"],
        transition_id=request["transition_id"],
        expected_generation=request["expected_generation"],
        expected_control_digest=request["expected_control_digest"],
        memory_mib=request["memory_mib"], wall_seconds=request["wall_seconds"])
    print(json.dumps({"outcome": result["outcome"],
                      "generation": result["control"]["generation"],
                      "head": result["control"]["durable_head"]},
                     sort_keys=True), flush=True)


def validate_prepared_semantics(validated, prior, prepared, batch):
    actual = prepared["operations"]
    require(0 < len(actual) <= batch["max_operations"],
            "local prepared batch crossed its trusted operation quota")
    runner.v3.manager.install_memory_guard(batch["memory_mib"])
    cache = runner.install_cache_limits(validated["cache"], validated["path"])
    origin = validated["branch"]["origin"]
    runtime = runner.v3.v2.ProductionRuntime(origin["case"], cache)
    state = runner.initial_state(origin)
    def apply(current, operation):
        return runner.branch.apply_operation(current, operation, runtime)
    state, _ = runner.segment.replay_store(
        Path(validated["descriptor"]["branch_path"]) / "store", state, apply,
        expected_head=validated["branch"]["branch"]["store_head"])
    suffix_operations = []
    runner.segment.scan_store(validated["path"] / "store",
                              visitor=suffix_operations.append)
    prior_count = prior["durable_head"]["operation_count"]
    require(len(suffix_operations) >= prior_count,
            "local store is behind the retained prior control")
    for operation in suffix_operations[:prior_count]:
        state = apply(state, operation)
    require(state["head"] == prior["durable_head"]["last_operation_digest"],
            "retained prior semantic head is not reproducible")
    for operation in actual:
        require(state["work"], "prepared operation has no semantic work item")
        sequence = state["operation_count"]
        result = runner.v3.v2.derive_at(state["work"][0], runtime, sequence)
        expected = runner.v3.core.operation_document(
            sequence, state["head"], state["work"][0], result)
        require(operation == expected,
                "local prepared operation differs from deterministic v3")
        state = apply(state, operation)


def authorize_local_control(retained, local, validated):
    if retained["state"] == "committed":
        require(local == retained["control"],
                "trusted suffix authority control differs from runner")
        return "prior"
    prior, batch = retained["prior"]["control"], retained["batch"]
    if local == prior:
        return "prior"
    if local["state"] == "committed":
        return classify_control(local, retained)
    previous = runner.handoff.control_document(
        local["handoff_id"], local["binding"], local["generation"],
        "committed", local["durable_head"], None, local["last_transition"])
    prepared = local["prepared"]
    require(previous == prior
            and prepared["transition_id"] == batch["transition_id"]
            and prepared["from_generation"] == batch["expected_generation"]
            and prepared["from_control_digest"] ==
            batch["expected_control_digest"],
            "local prepared control is not the trusted transition")
    validate_prepared_semantics(validated, prior, prepared, batch)
    return "prepared"


def cleanup_pending(runner_path, retained):
    """Authenticate, delete bounded temps, then reconcile only trusted intent."""
    root = Path(runner_path).resolve()
    with runner.runner_lock(root):
        removed = False
        for path in root.iterdir():
            if CACHE_TEMP_NAME.fullmatch(path.name):
                info = os.lstat(path)
                require(stat.S_ISREG(info.st_mode)
                        and info.st_size <= runner.MAX_CACHE_BYTES,
                        "unsafe pending cache file")
                path.unlink()
                removed = True
        if removed:
            root_fd = os.open(root, os.O_RDONLY | os.O_CLOEXEC |
                              getattr(os, "O_DIRECTORY", 0) |
                              getattr(os, "O_NOFOLLOW", 0))
            try:
                os.fsync(root_fd)
            finally:
                os.close(root_fd)
        with runner.segment.open_store(root / "store") as handle:
            for name in os.listdir(handle.segments_fd):
                if runner.segment.PENDING_NAME.fullmatch(name):
                    info = os.stat(name, dir_fd=handle.segments_fd,
                                   follow_symlinks=False)
                    require(stat.S_ISREG(info.st_mode), "unsafe pending segment")
                    os.unlink(name, dir_fd=handle.segments_fd)
                    removed = True
            for name in os.listdir(handle.store_fd):
                if runner.segment.PENDING_ANCHOR.fullmatch(name):
                    info = os.stat(name, dir_fd=handle.store_fd,
                                   follow_symlinks=False)
                    require(stat.S_ISREG(info.st_mode), "unsafe pending anchor")
                    os.unlink(name, dir_fd=handle.store_fd)
                    removed = True
            if removed:
                os.fsync(handle.segments_fd)
                os.fsync(handle.store_fd)
        # Exclusive open removes only exact bounded pending control records;
        # it does not reconcile the durable prepared state.
        with runner.handoff.exclusive_control(root / "control") as handle:
            local = runner.handoff.read_control(handle)
        validated = runner.validate_descriptor(root)
        require(validated["control"] == local,
                "runner control changed during authorised inspection")
        side = authorize_local_control(retained, local, validated)
        if side == "prepared":
            runner.handoff.reconcile(root / "control")
        replayed = runner.replay_runner(root, reconcile=False)
        return replayed


def batch_binding(max_operations, expected_generation, expected_control_digest,
                  memory_mib, wall_seconds, transition_id):
    return {"transition_id": transition_id,
            "max_operations": max_operations,
            "expected_generation": expected_generation,
            "expected_control_digest": expected_control_digest,
            "memory_mib": memory_mib, "wall_seconds": wall_seconds}


def classify_control(local_control, prepared):
    prior = prepared["prior"]["control"]
    batch = prepared["batch"]
    if local_control == prior:
        return "prior"
    require(local_control["state"] == "committed"
            and local_control["generation"] == prior["generation"] + 1
            and runner.transition_matches(
                local_control, batch["transition_id"],
                prior["generation"], prior["digest"]),
            "local suffix is neither exact side of trusted transition")
    old_count = prior["durable_head"]["operation_count"]
    new_count = local_control["durable_head"]["operation_count"]
    require(0 < new_count - old_count <= batch["max_operations"],
            "trusted transition crossed its operation quota")
    return "next"


def result_document(outcome, timed_out, code, control, state, metadata,
                    authority):
    return {"outcome": outcome, "timed_out": timed_out, "exit_code": code,
            "generation": control["generation"],
            "suffix_operations": metadata["head"]["operation_count"],
            "total_operations": state["operation_count"],
            "pending_work_items": len(state["work"]),
            "head": control["durable_head"],
            "suffix_authority_state": authority["state"],
            "suffix_authority_digest": authority["digest"]}


def kill_process_group(process):
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    if process.poll() is None:
        return process.wait(timeout=10)
    return process.returncode


def hard_advance(bundle_path, legacy_path, trusted_anchor_path,
                 suffix_authority_path, runner_path, max_operations, *,
                 expected_generation, expected_control_digest, memory_mib,
                 wall_seconds, transition_id, hard_seconds,
                 test_stall_phase=None, test_stall_seconds=0):
    require(isinstance(hard_seconds, (int, float))
            and MIN_HARD_SECONDS <= hard_seconds <= MAX_HARD_SECONDS,
            "invalid hard deadline")
    require(type(max_operations) is int
            and 0 < max_operations <= runner.MAX_BATCH_OPERATIONS,
            "invalid operation limit")
    require(type(memory_mib) is int and 64 <= memory_mib <= 4096,
            "invalid memory limit")
    require(isinstance(wall_seconds, (int, float)) and wall_seconds > 0,
            "invalid wall-clock limit")
    require(type(expected_generation) is int and expected_generation >= 0
            and isinstance(expected_control_digest, str)
            and len(expected_control_digest) == 64
            and isinstance(transition_id, str) and len(transition_id) == 64,
            "invalid caller suffix expectation")
    require((test_stall_phase is None and test_stall_seconds == 0)
            or (test_stall_phase in {"before_local", "prepared", "segment",
                                     "committed"}
                and isinstance(test_stall_seconds, (int, float))
                and test_stall_seconds > hard_seconds),
            "invalid test-only stall")
    require(hard_seconds > wall_seconds or test_stall_phase,
            "hard deadline must exceed child wall deadline")
    full.base.verify_v3()
    runner.branch.verify_v3()
    prefix = validate_prefix_authority(
        bundle_path, legacy_path, trusted_anchor_path)
    suffix_root = Path(suffix_authority_path).resolve()
    bundle_root, runner_root = Path(bundle_path).resolve(), Path(runner_path).resolve()
    require(suffix_root not in bundle_root.parents
            and bundle_root not in suffix_root.parents
            and suffix_root not in runner_root.parents
            and runner_root not in suffix_root.parents,
            "suffix authority must be outside bundle and runner trees")
    with suffix_authority_lock(
            suffix_root, prefix, runner_path) as (_, retained):
        authenticate_runner_before_cleanup(runner_path, retained, prefix)
        validated, control, _, state, metadata = cleanup_pending(
            runner_path, retained)
        authority = validate_authority(
            bundle_path, legacy_path, trusted_anchor_path, runner_path)
        binding = authority_binding(authority)
        validate_authority_document(retained, binding)
        require(transition_id == runner.requested_transition_id(
            authority["runner"]["descriptor"], expected_generation,
            expected_control_digest, max_operations),
            "transition id does not bind the trusted batch")
        supplied_batch = batch_binding(
            max_operations, expected_generation, expected_control_digest,
            memory_mib, wall_seconds, transition_id)
        runner.check_resources(validated["path"])
        if retained["state"] == "committed":
            if runner.transition_matches(
                    control, transition_id, expected_generation,
                    expected_control_digest):
                require(retained["control"] == control,
                        "trusted suffix authority is behind local committed retry")
                return result_document("already_committed", False, 0, control,
                                       state, metadata, retained)
            require(retained["control"] == control,
                    "trusted suffix authority control differs from runner")
            require(control["generation"] == expected_generation
                    and control["digest"] == expected_control_digest,
                    "caller suffix expectation is stale")
            retained = prepared_authority(binding, retained, supplied_batch)
            replace_authority(suffix_root, retained)
        else:
            require(retained["batch"] == supplied_batch,
                    "uncertain suffix transition requires exact retry")
        side = classify_control(control, retained)
        if side == "next":
            next_authority = committed_authority(
                binding, control,
                previous_digest=retained["prior"]["digest"],
                transition_id=retained["batch"]["transition_id"])
            replace_authority(suffix_root, next_authority)
            return result_document("recovered_committed", False, 0, control,
                                   state, metadata, next_authority)

        with tempfile.TemporaryDirectory(prefix=".hard-v3-request-",
                                         dir=DIRECTORY) as temporary:
            request_path = Path(temporary) / "request.json"
            marker_path = Path(temporary) / "phase-ready"
            request = request_document(
                authority, runner_path, bundle_path, legacy_path,
                trusted_anchor_path, suffix_root, retained["digest"],
                max_operations, expected_generation, expected_control_digest,
                memory_mib, wall_seconds, transition_id,
                test_stall_phase=test_stall_phase,
                test_stall_seconds=test_stall_seconds,
                test_marker_path=(marker_path if test_stall_phase else None))
            write_request(request_path, request)
            process = Popen([sys.executable, str(Path(__file__).resolve()),
                             "_child", str(request_path)],
                            start_new_session=True)
            timed_out = False
            try:
                try:
                    if test_stall_phase:
                        deadline = monotonic() + hard_seconds
                        while (not marker_path.exists()
                               and process.poll() is None
                               and monotonic() < deadline):
                            sleep(0.05)
                        if not marker_path.exists():
                            kill_process_group(process)
                            raise WrapperError(
                                "test child did not reach requested durable phase")
                        timed_out = True
                        code = kill_process_group(process)
                    else:
                        code = process.wait(timeout=hard_seconds)
                except TimeoutExpired:
                    timed_out = True
                    code = kill_process_group(process)
            finally:
                kill_process_group(process)
        validated, control, _, state, metadata = cleanup_pending(
            runner_path, retained)
        final_prefix = validate_authority(
            bundle_path, legacy_path, trusted_anchor_path, runner_path)
        require(final_prefix["anchor_raw_sha256"] ==
                authority["anchor_raw_sha256"],
                "trusted prefix anchor changed during batch")
        current_authority, _ = read_authority_file(suffix_root)
        require(current_authority == retained,
                "suffix authority changed while its lock was held")
        runner.check_resources(validated["path"])
        side = classify_control(control, retained)
        if side == "next":
            next_authority = committed_authority(
                binding, control,
                previous_digest=retained["prior"]["digest"],
                transition_id=retained["batch"]["transition_id"])
            replace_authority(suffix_root, next_authority)
            outcome = "committed_after_hard_kill" if timed_out else "committed"
            return result_document(outcome, timed_out, code, control, state,
                                   metadata, next_authority)
        require(timed_out or code != 0,
                "successful child left the trusted transition uncommitted")
        return result_document("pending_exact_retry", timed_out, code, control,
                               state, metadata, retained)


def expect_error(function, text):
    try:
        function()
    except (WrapperError, ValueError, RuntimeError) as error:
        require(text in str(error), f"wrong error: {error}", AssertionError)
    else:
        raise AssertionError(f"expected error containing {text!r}")


def test_wrapper_validation_lock(bundle, anchor, runner_path, validated, root):
    original_validator, original_legacy = (
        full.validate_bundle, full.base.LEGACY_PATH)
    observed, failures = {}, []
    saved = {"head": deepcopy(validated["bundle"]["head"]),
             "branch": deepcopy(validated["bundle"]["branch"])}
    paths = [(root / "wrapper-race-1").resolve(),
             (root / "wrapper-race-2").resolve()]
    def controlled(_bundle, legacy, **_keywords):
        old = full.base.LEGACY_PATH
        try:
            full.base.LEGACY_PATH = Path(legacy).resolve()
            sleep(0.05)
            observed[Path(legacy).resolve()] = full.base.LEGACY_PATH
            return deepcopy(saved)
        finally:
            full.base.LEGACY_PATH = old
    def invoke(legacy):
        try:
            validate_authority(bundle, legacy, anchor, runner_path)
        except Exception as error:  # pragma: no cover - assertion evidence
            failures.append(error)
    try:
        full.validate_bundle = controlled
        threads = [Thread(target=invoke, args=(path,)) for path in paths]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        require(not failures
                and observed == {path: path for path in paths},
                "wrapper validation lock did not isolate legacy origins")
        require(full.base.LEGACY_PATH == original_legacy,
                "wrapper validation lock leaked the legacy origin")
    finally:
        full.validate_bundle = original_validator
        full.base.LEGACY_PATH = original_legacy


def restore_runner_snapshot_in_place(snapshot, root):
    snapshot, root = Path(snapshot).resolve(), Path(root).resolve()
    directories = (root, root / "store", root / "store" / "segments",
                   root / "control")
    identities = [(os.lstat(path).st_dev, os.lstat(path).st_ino)
                  for path in directories]
    for relative in (Path("cache.json"), Path("store/anchor.json"),
                     Path("control/expected.json")):
        data = (snapshot / relative).read_bytes()
        descriptor = os.open(root / relative, os.O_WRONLY | os.O_TRUNC |
                             os.O_CLOEXEC | getattr(os, "O_NOFOLLOW", 0))
        try:
            view = memoryview(data)
            while view:
                written = os.write(descriptor, view)
                require(written > 0, "short rollback fixture write")
                view = view[written:]
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
    snapshot_segments = {path.name: path.read_bytes()
                         for path in (snapshot / "store/segments").iterdir()}
    current_segments = root / "store/segments"
    for path in current_segments.iterdir():
        if path.name not in snapshot_segments:
            path.unlink()
        else:
            require(path.read_bytes() == snapshot_segments[path.name],
                    "rollback fixture changed an immutable old segment")
    for directory in (root / "control", root / "store", current_segments):
        descriptor = os.open(directory, os.O_RDONLY | os.O_CLOEXEC |
                             getattr(os, "O_DIRECTORY", 0) |
                             getattr(os, "O_NOFOLLOW", 0))
        try:
            os.fsync(descriptor)
        finally:
            os.close(descriptor)
    require(identities == [(os.lstat(path).st_dev, os.lstat(path).st_ino)
                           for path in directories],
            "rollback fixture replaced a bound directory")


def selftest():
    with tempfile.TemporaryDirectory(prefix=".hard-v3-wrapper-selftest-",
                                     dir=DIRECTORY) as name:
        root = Path(name)
        legacy = root / "legacy"
        full.copy_prefix_fixture(legacy, 17)
        with full.v2.core.exclusive(legacy):
            fingerprint = full.qualifier.immutable_fingerprint(legacy)
        keywords = {"expected_operation_count": 17,
                    "expected_head_digest": fingerprint["head_digest"],
                    "expected_manifest_sha256": fingerprint["manifest_sha256"]}
        bundle = root / "bundle"
        created = full.create_full_bundle(bundle, legacy, **keywords)
        anchor_dir = root / "trusted-authority"
        anchor_dir.mkdir()
        anchor = anchor_dir / "expected-head.json"
        shutil.copy2(bundle / "expected-head.json", anchor)
        runner_path = root / "runner"
        runner.create_fixture_runner(bundle / "branch", runner_path)
        authority = validate_authority(bundle, legacy, anchor, runner_path)
        test_wrapper_validation_lock(
            bundle, anchor, runner_path, authority, root)
        control = runner.read_control(runner_path / "control")
        suffix_authority = root / "trusted-suffix-authority"
        create_fixture_suffix_authority(
            suffix_authority, authority, control)
        cache_temp = runner_path / ".cache.json.abc123_x"
        authority_temp = suffix_authority / (
            AUTHORITY_TEMP_PREFIX + "a" * 32)
        cache_temp.write_bytes(b"bounded interrupted cache temp\n")
        authority_temp.write_bytes(b"bounded interrupted authority temp\n")
        token = runner.requested_transition_id(
            authority["runner"]["descriptor"], control["generation"],
            control["digest"], 1)
        result = hard_advance(
            bundle, legacy, anchor, suffix_authority, runner_path, 1,
            expected_generation=control["generation"],
            expected_control_digest=control["digest"], memory_mib=512,
            wall_seconds=240, transition_id=token, hard_seconds=300)
        require(not result["timed_out"] and result["suffix_operations"] == 1
                and result["total_operations"] == 18
                and result["suffix_authority_state"] == "committed",
                "hard wrapper did not commit exactly one operation")
        require(not cache_temp.exists() and not authority_temp.exists(),
                "recognised interrupted temporary files were not cleaned")

        probe = runner.read_control(runner_path / "control")
        probe_token = runner.requested_transition_id(
            authority["runner"]["descriptor"], probe["generation"],
            probe["digest"], 1)
        near_cache = runner_path / ".cache.json.ABCDEFGH"
        near_cache.write_bytes(b"do not delete\n")
        expect_error(lambda: hard_advance(
            bundle, legacy, anchor, suffix_authority, runner_path, 1,
            expected_generation=probe["generation"],
            expected_control_digest=probe["digest"], memory_mib=512,
            wall_seconds=240, transition_id=probe_token, hard_seconds=300),
            "runner entries mismatch")
        require(near_cache.read_bytes() == b"do not delete\n",
                "near-match cache file was deleted")
        near_cache.unlink()
        near_authority = suffix_authority / (
            AUTHORITY_TEMP_PREFIX + "g" * 32)
        near_authority.write_bytes(b"do not delete\n")
        expect_error(lambda: hard_advance(
            bundle, legacy, anchor, suffix_authority, runner_path, 1,
            expected_generation=probe["generation"],
            expected_control_digest=probe["digest"], memory_mib=512,
            wall_seconds=240, transition_id=probe_token, hard_seconds=300),
            "suffix authority entries mismatch")
        require(near_authority.read_bytes() == b"do not delete\n",
                "near-match authority file was deleted")
        near_authority.unlink()

        # A valid but externally unauthorised local prepared transition must
        # be rejected without reconciliation or a durable store/control write.
        try:
            runner.advance_fixture_runner(
                runner_path, 1, transition_id=probe_token,
                expected_generation=probe["generation"],
                expected_control_digest=probe["digest"], memory_mib=512,
                wall_seconds=240, crash_at="after_prepare_fsync")
        except OSError:
            pass
        else:
            raise AssertionError("hostile prepared fixture did not interrupt")
        hostile_control_path = runner_path / "control/expected.json"
        hostile_control = hostile_control_path.read_bytes()
        hostile_store = runner.segment.scan_store(runner_path / "store")["head"]
        hostile_segments = sorted(
            path.name for path in (runner_path / "store/segments").iterdir())
        expect_error(lambda: hard_advance(
            bundle, legacy, anchor, suffix_authority, runner_path, 1,
            expected_generation=probe["generation"],
            expected_control_digest=probe["digest"], memory_mib=512,
            wall_seconds=240, transition_id=probe_token, hard_seconds=300),
            "trusted suffix authority control differs from runner")
        require(hostile_control_path.read_bytes() == hostile_control
                and runner.segment.scan_store(
                    runner_path / "store")["head"] == hostile_store
                and sorted(path.name for path in
                           (runner_path / "store/segments").iterdir()) ==
                hostile_segments,
                "unauthorised prepared control was mutated or reconciled")
        with runner.handoff.exclusive_control(
                runner_path / "control") as handle:
            runner.handoff.replace_control(
                handle, probe, minimum_free_bytes=runner.MIN_FREE_BYTES)
        require(runner.replay_runner(runner_path)[1] == probe,
                "hostile prepared fixture was not restored")

        snapshot, rollback_control = None, None
        for phase in ("before_local", "prepared", "segment", "committed"):
            before = runner.read_control(runner_path / "control")
            if phase == "committed":
                snapshot = root / f"runner-generation-{before['generation']}"
                shutil.copytree(runner_path, snapshot)
                rollback_control = deepcopy(before)
            stall_token = runner.requested_transition_id(
                authority["runner"]["descriptor"], before["generation"],
                before["digest"], 1)
            killed = hard_advance(
                bundle, legacy, anchor, suffix_authority, runner_path, 1,
                expected_generation=before["generation"],
                expected_control_digest=before["digest"], memory_mib=512,
                wall_seconds=240, transition_id=stall_token, hard_seconds=300,
                test_stall_phase=phase, test_stall_seconds=600)
            if phase == "before_local":
                require(killed["timed_out"]
                        and killed["outcome"] == "pending_exact_retry"
                        and killed["generation"] == before["generation"]
                        and killed["head"] == before["durable_head"]
                        and killed["suffix_authority_state"] == "prepared",
                        "pre-local hard kill did not retain an exact retry")
                retry = hard_advance(
                    bundle, legacy, anchor, suffix_authority, runner_path, 1,
                    expected_generation=before["generation"],
                    expected_control_digest=before["digest"], memory_mib=512,
                    wall_seconds=240, transition_id=stall_token,
                    hard_seconds=300)
                require(retry["outcome"] == "committed"
                        and retry["generation"] == before["generation"] + 1,
                        "pre-local exact retry did not commit once")
            else:
                require(killed["timed_out"]
                        and killed["outcome"] == "committed_after_hard_kill"
                        and killed["generation"] == before["generation"] + 1,
                        f"{phase} hard kill did not reconcile exactly once")
                retry = hard_advance(
                    bundle, legacy, anchor, suffix_authority, runner_path, 1,
                    expected_generation=before["generation"],
                    expected_control_digest=before["digest"], memory_mib=512,
                    wall_seconds=240, transition_id=stall_token,
                    hard_seconds=300)
                require(retry["outcome"] == "already_committed"
                        and retry["generation"] == killed["generation"]
                        and retry["head"] == killed["head"],
                        f"{phase} retry double-advanced the runner")
        # A caller-retained authority is mandatory and exact.
        wrong = anchor_dir / "wrong.json"
        changed = deepcopy(created["head"])
        changed["branch_id"] = "0" * 32
        changed["digest"] = full.digest({key: value for key, value in changed.items()
                                         if key != "digest"})
        wrong.write_bytes(canonical_bytes(changed) + b"\n")
        expect_error(lambda: validate_authority(
            bundle, legacy, wrong, runner_path), "trusted external expected head")
        # A coordinated rollback of all local suffix files is rejected by the
        # independently retained suffix authority.
        latest = runner.read_control(runner_path / "control")
        require(snapshot is not None and rollback_control is not None,
                "rollback fixture snapshot is missing")
        restore_runner_snapshot_in_place(snapshot, runner_path)
        _, rolled_control, _, _, _ = runner.replay_runner(
            runner_path, reconcile=True)
        require(rolled_control == rollback_control
                and rolled_control["generation"] == latest["generation"] - 1,
                "in-place local rollback fixture is not independently valid")
        next_token = runner.requested_transition_id(
            authority["runner"]["descriptor"], latest["generation"],
            latest["digest"], 1)
        expect_error(lambda: hard_advance(
            bundle, legacy, anchor, suffix_authority, runner_path, 1,
            expected_generation=latest["generation"],
            expected_control_digest=latest["digest"], memory_mib=512,
            wall_seconds=240, transition_id=next_token, hard_seconds=300),
            "trusted suffix authority control differs from runner")
    print("independent v3 production wrapper fixture self-test: ok")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest", "_child"))
    parser.add_argument("request", nargs="?", type=Path)
    arguments = parser.parse_args()
    if arguments.action == "selftest":
        selftest()
    else:
        require(arguments.request is not None, "child request path is missing")
        child_run(arguments.request)
    runner.v3.manager.support.PARI.close()


if __name__ == "__main__":
    main()

