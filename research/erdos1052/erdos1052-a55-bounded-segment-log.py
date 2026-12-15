#!/usr/bin/env python3
"""Space-bounded immutable event segments; not wired to the a=55 driver.

This module never opens, migrates, compacts, or removes a legacy operation log.
Its CLI exposes deterministic self-tests and read-only inspection only.
"""

from argparse import ArgumentParser
from contextlib import contextmanager
from copy import deepcopy
import gzip
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import stat
import tempfile
import zlib

from fcntl import LOCK_EX, LOCK_NB, LOCK_UN, flock


MANIFEST_SCHEMA = "erdos1052-bounded-segment-log-manifest-v1"
HEADER_SCHEMA = "erdos1052-bounded-segment-log-header-v1"
TRAILER_SCHEMA = "erdos1052-bounded-segment-log-trailer-v1"
ANCHOR_SCHEMA = "erdos1052-bounded-segment-log-anchor-v1"
FORMAT = "canonical-json-lines+gzip-rfc1952-single-member-v1"
# Fixed RFC 1952 header: deflate, no flags, mtime zero, maximum-compression hint,
# and unknown OS.  The raw DEFLATE payload may vary by writer implementation;
# readers validate framing/CRC/single-member structure rather than recompressing.
GZIP_HEADER = bytes.fromhex("1f8b08000000000002ff")
CONTROL_BYTES_LIMIT = 1024 * 1024
HEX64 = re.compile(r"[0-9a-f]{64}")
SEGMENT_NAME = re.compile(
    r"(?P<segment>[0-9]{16})-(?P<first>[0-9]{20})-"
    r"(?P<last>[0-9]{20})-(?P<digest>[0-9a-f]{64})\.jsonl\.gz"
)
PENDING_NAME = re.compile(r"\.pending-[0-9]{16}-[0-9a-f]{32}")
PENDING_ANCHOR = re.compile(r"\.pending-anchor-[0-9a-f]{32}")


class StoreError(ValueError):
    pass


class SpaceLimitError(StoreError):
    pass


def require(condition, message, error=StoreError):
    if not condition:
        raise error(message)


def canonical_bytes(value):
    try:
        return json.dumps(value, sort_keys=True, separators=(",", ":"),
                          ensure_ascii=True, allow_nan=False).encode("ascii")
    except (TypeError, ValueError) as exc:
        raise StoreError(f"value is not canonical JSON: {exc}") from exc


def document_digest(document):
    require(isinstance(document, dict) and "digest" not in document,
            "digest input must be an unsigned object")
    return sha256(canonical_bytes(document)).hexdigest()


def add_digest(document):
    result = deepcopy(document)
    result["digest"] = document_digest(result)
    return result


def exact_keys(value, keys, message):
    require(isinstance(value, dict) and set(value) == set(keys), message)


def valid_digest(value):
    return isinstance(value, str) and HEX64.fullmatch(value) is not None


def parse_canonical(line, description):
    def reject_constant(value):
        raise StoreError(f"{description} contains non-finite number {value}")
    try:
        value = json.loads(line.decode("ascii"), parse_constant=reject_constant)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise StoreError(f"invalid {description}: {exc}") from exc
    require(canonical_bytes(value) == line, f"{description} is not canonical JSON")
    return value


def directory_flags():
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    return flags


def open_directory_chain(path):
    """Open every absolute path component without following a symlink."""
    absolute = os.path.abspath(os.fspath(path))
    parts = Path(absolute).parts
    require(parts and parts[0] == os.path.sep, "store path is not absolute")
    descriptor = os.open(os.path.sep, directory_flags())
    try:
        for component in parts[1:]:
            next_descriptor = os.open(component, directory_flags(), dir_fd=descriptor)
            os.close(descriptor)
            descriptor = next_descriptor
        return descriptor
    except Exception:
        os.close(descriptor)
        raise


class StoreHandle:
    def __init__(self, path):
        self.path = Path(os.path.abspath(os.fspath(path)))
        try:
            self.store_fd = open_directory_chain(self.path)
            self.segments_fd = os.open("segments", directory_flags(),
                                       dir_fd=self.store_fd)
            store_info, segment_info = os.fstat(self.store_fd), os.fstat(self.segments_fd)
            self.store_identity = (store_info.st_dev, store_info.st_ino)
            self.segments_identity = (segment_info.st_dev, segment_info.st_ino)
        except OSError as exc:
            if hasattr(self, "store_fd"):
                os.close(self.store_fd)
            raise StoreError(f"cannot open anchored store: {exc}") from exc

    def verify_identity(self):
        """Require the requested pathname to still name these anchored inodes."""
        try:
            current_store = open_directory_chain(self.path)
        except OSError as exc:
            raise StoreError(f"store pathname identity changed: {exc}") from exc
        try:
            info = os.fstat(current_store)
            require((info.st_dev, info.st_ino) == self.store_identity,
                    "store pathname identity changed")
        finally:
            os.close(current_store)
        info = os.stat("segments", dir_fd=self.store_fd, follow_symlinks=False)
        require(stat.S_ISDIR(info.st_mode)
                and (info.st_dev, info.st_ino) == self.segments_identity,
                "segments directory identity changed")
        if hasattr(self, "lock_identity"):
            info = os.stat(".lock", dir_fd=self.store_fd, follow_symlinks=False)
            require(stat.S_ISREG(info.st_mode)
                    and (info.st_dev, info.st_ino) == self.lock_identity,
                    "store lock identity changed")

    def close(self):
        os.close(self.segments_fd)
        os.close(self.store_fd)


@contextmanager
def open_store(path):
    handle = StoreHandle(path)
    try:
        yield handle
    finally:
        handle.close()


def open_regular_at(directory_fd, name, description):
    flags = os.O_RDONLY | os.O_CLOEXEC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    try:
        descriptor = os.open(name, flags, dir_fd=directory_fd)
    except OSError as exc:
        raise StoreError(f"cannot open {description}: {exc}") from exc
    try:
        require(stat.S_ISREG(os.fstat(descriptor).st_mode),
                f"{description} is not a regular file")
        return descriptor
    except Exception:
        os.close(descriptor)
        raise


def read_bounded_at(directory_fd, name, limit, description):
    descriptor = open_regular_at(directory_fd, name, description)
    try:
        before = os.fstat(descriptor)
        require(before.st_size <= limit, f"{description} exceeds byte limit")
        chunks, total = [], 0
        while True:
            chunk = os.read(descriptor, min(65536, limit + 1 - total))
            if not chunk:
                break
            chunks.append(chunk)
            total += len(chunk)
            require(total <= limit, f"{description} exceeds byte limit")
        after = os.fstat(descriptor)
        require((before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns)
                == (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns),
                f"{description} changed during read")
        return b"".join(chunks)
    finally:
        os.close(descriptor)


def write_exclusive_at(directory_fd, name, content):
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_CLOEXEC
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    descriptor = os.open(name, flags, 0o600, dir_fd=directory_fd)
    try:
        view = memoryview(content)
        while view:
            written = os.write(descriptor, view)
            require(written > 0, "short store write", OSError)
            view = view[written:]
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def fsync_fd(directory_fd):
    os.fsync(directory_fd)


@contextmanager
def exclusive(store):
    with open_store(store) as handle:
        flags = os.O_RDWR | os.O_CLOEXEC
        if hasattr(os, "O_NOFOLLOW"):
            flags |= os.O_NOFOLLOW
        try:
            descriptor = os.open(".lock", flags, dir_fd=handle.store_fd)
        except OSError as exc:
            raise StoreError(f"cannot open safe store lock: {exc}") from exc
        try:
            require(stat.S_ISREG(os.fstat(descriptor).st_mode),
                    "store lock is not a regular file")
            lock_info = os.fstat(descriptor)
            handle.lock_identity = (lock_info.st_dev, lock_info.st_ino)
            try:
                flock(descriptor, LOCK_EX | LOCK_NB)
            except BlockingIOError as exc:
                raise StoreError("another segment writer holds the store lock") from exc
            handle.verify_identity()
            yield handle
        finally:
            try:
                flock(descriptor, LOCK_UN)
            finally:
                os.close(descriptor)


def manifest_document(*, scope, operation_schema, first_sequence,
                      previous_operation_digest, max_store_bytes, min_free_bytes,
                      max_segment_uncompressed_bytes, max_segment_compressed_bytes,
                      max_operations_per_segment, predecessor):
    require(isinstance(scope, str) and scope, "scope must be non-empty")
    require(isinstance(operation_schema, str) and operation_schema,
            "operation schema must be non-empty")
    require(type(first_sequence) is int and first_sequence >= 0,
            "first sequence must be non-negative")
    require(valid_digest(previous_operation_digest), "invalid predecessor digest")
    limits = {
        "max_store_bytes": max_store_bytes,
        "min_free_bytes": min_free_bytes,
        "max_segment_uncompressed_bytes": max_segment_uncompressed_bytes,
        "max_segment_compressed_bytes": max_segment_compressed_bytes,
        "max_operations_per_segment": max_operations_per_segment,
    }
    require(all(type(value) is int and value > 0 for value in limits.values()),
            "all storage limits must be positive integers")
    require(max_segment_compressed_bytes <= max_store_bytes,
            "compressed segment limit exceeds store quota")
    require(max_operations_per_segment <= max_segment_uncompressed_bytes,
            "operation count limit exceeds byte limit")
    require(predecessor is None or isinstance(predecessor, dict),
            "predecessor binding must be an object or null")
    document = {
        "schema": MANIFEST_SCHEMA, "format": FORMAT, "scope": scope,
        "operation_schema": operation_schema,
        "genesis": {"first_sequence": first_sequence,
                    "previous_operation_digest": previous_operation_digest,
                    "predecessor": deepcopy(predecessor)},
        "limits": limits,
    }
    canonical_bytes(document)
    return add_digest(document)


def validate_manifest(document):
    exact_keys(document, {"schema", "format", "scope", "operation_schema",
                          "genesis", "limits", "digest"}, "manifest keys mismatch")
    require(document["schema"] == MANIFEST_SCHEMA, "manifest schema mismatch")
    require(document["format"] == FORMAT, "manifest format mismatch")
    exact_keys(document["genesis"], {"first_sequence", "previous_operation_digest",
                                      "predecessor"}, "genesis keys mismatch")
    exact_keys(document["limits"], {"max_store_bytes", "min_free_bytes",
                                    "max_segment_uncompressed_bytes",
                                    "max_segment_compressed_bytes",
                                    "max_operations_per_segment"},
               "limit keys mismatch")
    rebuilt = manifest_document(
        scope=document["scope"], operation_schema=document["operation_schema"],
        first_sequence=document["genesis"]["first_sequence"],
        previous_operation_digest=document["genesis"]["previous_operation_digest"],
        predecessor=document["genesis"]["predecessor"], **document["limits"])
    require(document == rebuilt, "manifest content or digest mismatch")


def create_store(path, **manifest_arguments):
    absolute = Path(os.path.abspath(os.fspath(path)))
    name = absolute.name
    require(name not in {"", ".", ".."} and os.path.sep not in name,
            "invalid store basename")
    parent_fd = open_directory_chain(absolute.parent)
    manifest = manifest_document(**manifest_arguments)
    manifest_bytes = canonical_bytes(manifest) + b"\n"
    initial_head = {
        "segment_count": 0, "operation_count": 0,
        "next_sequence": manifest["genesis"]["first_sequence"],
        "last_operation_digest": manifest["genesis"]["previous_operation_digest"],
        "last_segment_digest": manifest["digest"],
    }
    anchor_bytes = canonical_bytes(anchor_document(manifest, initial_head)) + b"\n"
    initial_size = len(manifest_bytes) + len(anchor_bytes)
    require(initial_size <= manifest["limits"]["max_store_bytes"],
            "manifest exceeds store quota", SpaceLimitError)
    free = os.fstatvfs(parent_fd).f_bavail * os.fstatvfs(parent_fd).f_frsize
    require(free - initial_size
            >= manifest["limits"]["min_free_bytes"],
            "store creation would cross free-space reserve", SpaceLimitError)
    try:
        os.stat(name, dir_fd=parent_fd, follow_symlinks=False)
    except FileNotFoundError:
        pass
    else:
        os.close(parent_fd)
        raise StoreError("store destination exists")
    temporary = f".{name}.init-{os.urandom(16).hex()}"
    temp_fd = segments_fd = None
    try:
        os.mkdir(temporary, 0o700, dir_fd=parent_fd)
        temp_fd = os.open(temporary, directory_flags(), dir_fd=parent_fd)
        os.mkdir("segments", 0o700, dir_fd=temp_fd)
        segments_fd = os.open("segments", directory_flags(), dir_fd=temp_fd)
        write_exclusive_at(temp_fd, "manifest.json", manifest_bytes)
        write_exclusive_at(temp_fd, "anchor.json", anchor_bytes)
        write_exclusive_at(temp_fd, ".lock", b"")
        fsync_fd(segments_fd)
        fsync_fd(temp_fd)
        free = os.fstatvfs(temp_fd).f_bavail * os.fstatvfs(temp_fd).f_frsize
        require(free
                >= manifest["limits"]["min_free_bytes"],
                "store creation crossed free-space reserve", SpaceLimitError)
        try:
            os.stat(name, dir_fd=parent_fd, follow_symlinks=False)
        except FileNotFoundError:
            pass
        else:
            raise StoreError("store destination appeared during creation")
        os.rename(temporary, name, src_dir_fd=parent_fd, dst_dir_fd=parent_fd)
        temporary = None
        fsync_fd(parent_fd)
    finally:
        if segments_fd is not None:
            os.close(segments_fd)
        if temp_fd is not None:
            if temporary is not None:
                for child in ("manifest.json", "anchor.json", ".lock"):
                    try:
                        os.unlink(child, dir_fd=temp_fd)
                    except FileNotFoundError:
                        pass
                try:
                    os.rmdir("segments", dir_fd=temp_fd)
                except OSError:
                    pass
            os.close(temp_fd)
        if temporary is not None:
            try:
                os.rmdir(temporary, dir_fd=parent_fd)
            except OSError:
                pass
        os.close(parent_fd)
    return scan_store(absolute)


def load_manifest_handle(handle):
    names = set(os.listdir(handle.store_fd))
    pending = {name for name in names if PENDING_ANCHOR.fullmatch(name)}
    require(names - pending == {"manifest.json", "anchor.json", ".lock", "segments"},
            "store root entries mismatch")
    for name in names:
        info = os.stat(name, dir_fd=handle.store_fd, follow_symlinks=False)
        if name == "segments":
            require(stat.S_ISDIR(info.st_mode), "segments is not a real directory")
        else:
            require(stat.S_ISREG(info.st_mode), f"store root file is unsafe: {name}")
    data = read_bounded_at(handle.store_fd, "manifest.json", CONTROL_BYTES_LIMIT,
                           "manifest")
    require(data.endswith(b"\n") and data.count(b"\n") == 1,
            "manifest must be one newline-terminated record")
    document = parse_canonical(data[:-1], "manifest")
    validate_manifest(document)
    return document


def load_manifest(path):
    with open_store(path) as handle:
        return load_manifest_handle(handle)


def anchor_document(manifest, head):
    content = {"schema": ANCHOR_SCHEMA, "manifest_digest": manifest["digest"],
               **{key: head[key] for key in (
                   "segment_count", "operation_count", "next_sequence",
                   "last_operation_digest", "last_segment_digest")}}
    return add_digest(content)


def validate_head(head, description="head"):
    keys = {"segment_count", "operation_count", "next_sequence",
            "last_operation_digest", "last_segment_digest"}
    exact_keys(head, keys, f"{description} keys mismatch")
    require(all(type(head[key]) is int and head[key] >= 0 for key in (
        "segment_count", "operation_count", "next_sequence")),
        f"{description} counters are invalid")
    require(valid_digest(head["last_operation_digest"])
            and valid_digest(head["last_segment_digest"]),
            f"{description} digests are invalid")
    return head


def load_anchor_handle(handle, manifest):
    data = read_bounded_at(handle.store_fd, "anchor.json", CONTROL_BYTES_LIMIT,
                           "anchor")
    require(data.endswith(b"\n") and data.count(b"\n") == 1,
            "anchor must be one newline-terminated record")
    document = parse_canonical(data[:-1], "anchor")
    exact_keys(document, {"schema", "manifest_digest", "segment_count",
                          "operation_count", "next_sequence", "last_operation_digest",
                          "last_segment_digest", "digest"}, "anchor keys mismatch")
    require(document["schema"] == ANCHOR_SCHEMA
            and document["manifest_digest"] == manifest["digest"],
            "anchor binding mismatch")
    head = {key: document[key] for key in (
        "segment_count", "operation_count", "next_sequence",
        "last_operation_digest", "last_segment_digest")}
    validate_head(head, "anchor")
    require(document == anchor_document(manifest, head),
            "anchor content or digest mismatch")
    return head


def validate_operation(operation, sequence, previous, schema):
    require(isinstance(operation, dict), "operation must be an object")
    for key in ("schema", "sequence", "previous_digest", "digest"):
        require(key in operation, f"operation missing {key}")
    require(operation["schema"] == schema, "operation schema mismatch")
    require(type(operation["sequence"]) is int and operation["sequence"] == sequence,
            "operation sequence mismatch")
    require(operation["previous_digest"] == previous, "operation chain mismatch")
    unsigned = {key: value for key, value in operation.items() if key != "digest"}
    require(valid_digest(operation["digest"])
            and operation["digest"] == document_digest(unsigned),
            "operation document digest mismatch")
    return operation["digest"]


def segment_header(manifest, head):
    return {
        "schema": HEADER_SCHEMA, "manifest_digest": manifest["digest"],
        "segment_sequence": head["segment_count"],
        "first_operation_sequence": head["next_sequence"],
        "previous_segment_digest": head["last_segment_digest"],
        "previous_operation_digest": head["last_operation_digest"],
    }


def encode_segment(manifest, head, operations):
    require(isinstance(operations, (list, tuple)) and operations,
            "a segment must contain operations")
    limits = manifest["limits"]
    require(len(operations) <= limits["max_operations_per_segment"],
            "too many operations for one segment", SpaceLimitError)
    lines = [canonical_bytes(segment_header(manifest, head)) + b"\n"]
    payload_hash = sha256()
    previous = head["last_operation_digest"]
    for offset, operation in enumerate(operations):
        previous = validate_operation(operation, head["next_sequence"] + offset,
                                      previous, manifest["operation_schema"])
        line = canonical_bytes(operation) + b"\n"
        payload_hash.update(line)
        lines.append(line)
    payload_bytes = sum(map(len, lines[1:]))
    last_sequence = head["next_sequence"] + len(operations) - 1
    trailer = {
        "schema": TRAILER_SCHEMA, "segment_sequence": head["segment_count"],
        "first_operation_sequence": head["next_sequence"],
        "last_operation_sequence": last_sequence,
        "operation_count": len(operations), "last_operation_digest": previous,
        "payload_sha256": payload_hash.hexdigest(), "payload_bytes": payload_bytes,
    }
    lines.append(canonical_bytes(trailer) + b"\n")
    uncompressed = b"".join(lines)
    require(len(uncompressed) <= limits["max_segment_uncompressed_bytes"],
            "decompressed segment limit would be crossed", SpaceLimitError)
    compressed = bytearray(gzip.compress(uncompressed, compresslevel=9, mtime=0))
    require(len(compressed) >= 18, "gzip writer produced a short member")
    compressed[:10] = GZIP_HEADER
    compressed = bytes(compressed)
    require(len(compressed) <= limits["max_segment_compressed_bytes"],
            "compressed segment limit would be crossed", SpaceLimitError)
    segment_digest = sha256(compressed).hexdigest()
    filename = (f"{head['segment_count']:016d}-{head['next_sequence']:020d}-"
                f"{last_sequence:020d}-{segment_digest}.jsonl.gz")
    return filename, compressed


def safe_segment_entries(handle):
    segments, pending = [], []
    for name in os.listdir(handle.segments_fd):
            info = os.stat(name, dir_fd=handle.segments_fd, follow_symlinks=False)
            require(stat.S_ISREG(info.st_mode), f"non-file in segments: {name}")
            if SEGMENT_NAME.fullmatch(name):
                segments.append(name)
            elif PENDING_NAME.fullmatch(name):
                pending.append(name)
            else:
                raise StoreError(f"unexpected file in segments: {name}")
    return sorted(segments), sorted(pending)


def bounded_gzip_read(handle, name, compressed_limit, uncompressed_limit,
                      expected_digest):
    descriptor = open_regular_at(handle.segments_fd, name, "segment")
    try:
        with os.fdopen(descriptor, "rb", closefd=False) as stream:
            before = os.fstat(descriptor)
            require(before.st_size <= compressed_limit,
                    "compressed segment exceeds limit")
            compressed_hash = sha256()
            compressed_chunks, compressed_bytes = [], 0
            while True:
                chunk = stream.read(min(65536, compressed_limit + 1 - compressed_bytes))
                if not chunk:
                    break
                compressed_bytes += len(chunk)
                require(compressed_bytes <= compressed_limit,
                        "compressed segment exceeds limit")
                compressed_hash.update(chunk)
                compressed_chunks.append(chunk)
            after = os.fstat(descriptor)
            require((before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns)
                    == (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns),
                    "segment changed during compressed read")
            actual_digest = compressed_hash.hexdigest()
            require(actual_digest == expected_digest,
                    "segment compressed digest mismatch")
    finally:
        os.close(descriptor)
    compressed = b"".join(compressed_chunks)
    require(compressed.startswith(GZIP_HEADER), "segment gzip framing mismatch")
    try:
        decompressor = zlib.decompressobj(wbits=31)
        content = decompressor.decompress(compressed, uncompressed_limit + 1)
        require(len(content) <= uncompressed_limit,
                "decompressed segment exceeds limit")
        content += decompressor.flush(uncompressed_limit + 1 - len(content))
    except zlib.error as exc:
        raise StoreError(f"invalid compressed segment {name}: {exc}") from exc
    require(len(content) <= uncompressed_limit,
            "decompressed segment exceeds limit")
    require(decompressor.eof and not decompressor.unused_data
            and not decompressor.unconsumed_tail,
            "segment must contain exactly one complete gzip member")
    return content, actual_digest


def decode_segment(handle, name, manifest, expected, visitor=None,
                   capture_operations=False):
    match = SEGMENT_NAME.fullmatch(name)
    require(match is not None, "invalid segment filename")
    limits = manifest["limits"]
    content, compressed_digest = bounded_gzip_read(
        handle, name, limits["max_segment_compressed_bytes"],
        limits["max_segment_uncompressed_bytes"], match.group("digest"))
    require(content.endswith(b"\n"), "segment is not newline terminated")
    raw_lines = content[:-1].split(b"\n")
    require(len(raw_lines) >= 3, "segment has no operation records")
    header = parse_canonical(raw_lines[0], "segment header")
    trailer = parse_canonical(raw_lines[-1], "segment trailer")
    operation_lines = raw_lines[1:-1]
    exact_keys(header, {"schema", "manifest_digest", "segment_sequence",
                        "first_operation_sequence", "previous_segment_digest",
                        "previous_operation_digest"}, "segment header keys mismatch")
    require(header == segment_header(manifest, expected),
            "segment header chain mismatch")
    require(int(match.group("segment")) == expected["segment_count"],
            "segment filename sequence mismatch")
    exact_keys(trailer, {"schema", "segment_sequence", "first_operation_sequence",
                         "last_operation_sequence", "operation_count",
                         "last_operation_digest", "payload_sha256", "payload_bytes"},
               "segment trailer keys mismatch")
    require(type(trailer["operation_count"]) is int
            and trailer["operation_count"] == len(operation_lines)
            and 0 < len(operation_lines) <= limits["max_operations_per_segment"],
            "segment operation count mismatch")
    payload = b"".join(line + b"\n" for line in operation_lines)
    require(trailer["payload_bytes"] == len(payload)
            and trailer["payload_sha256"] == sha256(payload).hexdigest(),
            "segment payload metadata mismatch")
    previous = expected["last_operation_digest"]
    captured = []
    for offset, line in enumerate(operation_lines):
        operation = parse_canonical(line, "operation")
        previous = validate_operation(operation, expected["next_sequence"] + offset,
                                      previous, manifest["operation_schema"])
        if visitor is not None:
            visitor(deepcopy(operation))
        if capture_operations:
            captured.append(operation)
    last_sequence = expected["next_sequence"] + len(operation_lines) - 1
    require(trailer == {
        "schema": TRAILER_SCHEMA, "segment_sequence": expected["segment_count"],
        "first_operation_sequence": expected["next_sequence"],
        "last_operation_sequence": last_sequence,
        "operation_count": len(operation_lines), "last_operation_digest": previous,
        "payload_sha256": sha256(payload).hexdigest(), "payload_bytes": len(payload),
    }, "segment trailer content mismatch")
    require(int(match.group("first")) == expected["next_sequence"]
            and int(match.group("last")) == last_sequence,
            "segment filename range mismatch")
    head = {
        "segment_count": expected["segment_count"] + 1,
        "operation_count": expected["operation_count"] + len(operation_lines),
        "next_sequence": last_sequence + 1,
        "last_operation_digest": previous,
        "last_segment_digest": compressed_digest,
    }
    return (head, captured) if capture_operations else head


def store_usage_handle(handle):
    total = 0
    for name in os.listdir(handle.store_fd):
        info = os.stat(name, dir_fd=handle.store_fd, follow_symlinks=False)
        if name == "segments":
            require(stat.S_ISDIR(info.st_mode), "segments is not a directory")
            continue
        require(stat.S_ISREG(info.st_mode), f"unsafe root entry: {name}")
        total += info.st_size
    for name in os.listdir(handle.segments_fd):
        info = os.stat(name, dir_fd=handle.segments_fd, follow_symlinks=False)
        require(stat.S_ISREG(info.st_mode), f"unsafe segment entry: {name}")
        total += info.st_size
    return total


def store_usage(path):
    with open_store(path) as handle:
        return store_usage_handle(handle)


def scan_handle(handle, visitor=None, expected_head=None):
    handle.verify_identity()
    manifest = load_manifest_handle(handle)
    anchor = load_anchor_handle(handle, manifest)
    segment_names, pending_names = safe_segment_entries(handle)
    head = {
        "segment_count": 0, "operation_count": 0,
        "next_sequence": manifest["genesis"]["first_sequence"],
        "last_operation_digest": manifest["genesis"]["previous_operation_digest"],
        "last_segment_digest": manifest["digest"],
    }
    heads, orphan_operations, last_segment_operations = [deepcopy(head)], [], []
    for index, segment_name in enumerate(segment_names):
        capture = (index >= anchor["segment_count"]
                   or index == len(segment_names) - 1)
        result = decode_segment(handle, segment_name, manifest, head,
                                visitor=visitor if index < anchor["segment_count"] else None,
                                capture_operations=capture)
        if capture:
            head, captured = result
            if index >= anchor["segment_count"]:
                orphan_operations.extend(captured)
            if index == len(segment_names) - 1:
                last_segment_operations = captured
        else:
            head = result
        heads.append(deepcopy(head))
    require(anchor in heads, "durable anchor is not a prefix of physical segments")
    require(heads.index(anchor) == anchor["segment_count"],
            "durable anchor segment count mismatch")
    lag = head["segment_count"] - anchor["segment_count"]
    require(lag in (0, 1), "more than one unanchored segment is present")
    if expected_head is not None:
        validate_head(expected_head, "external expected head")
        require(canonical_bytes(anchor) == canonical_bytes(expected_head),
                "external expected head mismatch")
    usage = store_usage_handle(handle)
    require(usage <= manifest["limits"]["max_store_bytes"],
            "existing store exceeds configured quota")
    handle.verify_identity()
    return {"path": handle.path, "manifest": manifest, "head": anchor,
            "physical_head": head, "anchor_lag": lag,
            "orphan_operations": orphan_operations,
            "last_segment_operations": last_segment_operations,
            "previous_physical_head": (heads[-2] if len(heads) > 1 else None),
            "store_bytes": usage, "pending_files": len(pending_names)}


def scan_store(path, visitor=None, expected_head=None):
    with open_store(path) as handle:
        return scan_handle(handle, visitor=visitor, expected_head=expected_head)


def available_bytes(handle):
    info = os.fstatvfs(handle.store_fd)
    return info.f_bavail * info.f_frsize


def check_space(handle, manifest, additional_bytes, *, free_bytes=None):
    require(type(additional_bytes) is int and additional_bytes >= 0,
            "invalid additional byte count")
    usage = store_usage_handle(handle)
    require(usage + additional_bytes <= manifest["limits"]["max_store_bytes"],
            "store quota would be crossed", SpaceLimitError)
    available = (available_bytes(handle) if free_bytes is None
                 else free_bytes(handle.path))
    require(type(available) is int and available >= 0,
            "free-space probe returned invalid value")
    require(available - additional_bytes >= manifest["limits"]["min_free_bytes"],
            "free-space reserve would be crossed", SpaceLimitError)


def publish_anchor_handle(handle, manifest, head, *, free_bytes=None, crash_at=None):
    require(crash_at in {None, "after_anchor_replace", "after_anchor_fsync"},
            "unknown anchor crash point")
    content = canonical_bytes(anchor_document(manifest, head)) + b"\n"
    check_space(handle, manifest, len(content), free_bytes=free_bytes)
    handle.verify_identity()
    temporary = ".pending-anchor-" + os.urandom(16).hex()
    try:
        write_exclusive_at(handle.store_fd, temporary, content)
        check_space(handle, manifest, 0, free_bytes=free_bytes)
        handle.verify_identity()
        os.replace(temporary, "anchor.json", src_dir_fd=handle.store_fd,
                   dst_dir_fd=handle.store_fd)
        handle.verify_identity()
        if crash_at == "after_anchor_replace":
            raise OSError("injected crash after anchor replace")
        fsync_fd(handle.store_fd)
        handle.verify_identity()
        if crash_at == "after_anchor_fsync":
            raise OSError("injected crash after anchor fsync")
    finally:
        try:
            os.unlink(temporary, dir_fd=handle.store_fd)
        except FileNotFoundError:
            pass


def append_segment(path, operations, *, crash_at=None, free_bytes=None,
                   expected_head=None):
    """Publish one segment; on an uncertain exception, rescan before retrying."""
    require(crash_at in {None, "after_temp_fsync", "after_publish",
                         "after_directory_fsync", "after_anchor_replace",
                         "after_anchor_fsync"}, "unknown crash point")
    supplied = list(operations)
    with exclusive(path) as handle:
        state = scan_handle(handle)
        if expected_head is not None:
            validate_head(expected_head, "external expected head")
            if canonical_bytes(state["head"]) != canonical_bytes(expected_head):
                # The local append may have become durable before the caller
                # persisted its external head.  Accept exactly one already-
                # committed deterministic transition from the supplied old head.
                encode_segment(state["manifest"], expected_head, supplied)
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
                result = dict(state)
                result["append_outcome"] = "already_committed"
                return result
        if state["anchor_lag"]:
            # Re-encoding validates schema, exact sequences and document digests.
            # Compare canonical bytes, not Python equality (where True == 1).
            encode_segment(state["manifest"], state["head"], supplied)
            require(canonical_bytes(supplied)
                    == canonical_bytes(state["orphan_operations"]),
                    "unanchored segment differs from recomputed retry")
            fsync_fd(handle.segments_fd)
            publish_anchor_handle(handle, state["manifest"], state["physical_head"],
                                  free_bytes=free_bytes,
                                  crash_at=(crash_at if crash_at and crash_at.startswith(
                                      "after_anchor") else None))
            result = scan_handle(handle)
            result["append_outcome"] = "recovered_orphan"
            return result
        filename, compressed = encode_segment(
            state["manifest"], state["head"], supplied)
        match = SEGMENT_NAME.fullmatch(filename)
        projected = {
            "segment_count": state["head"]["segment_count"] + 1,
            "operation_count": state["head"]["operation_count"] + len(supplied),
            "next_sequence": state["head"]["next_sequence"] + len(supplied),
            "last_operation_digest": supplied[-1]["digest"],
            "last_segment_digest": match.group("digest"),
        }
        anchor_size = len(canonical_bytes(
            anchor_document(state["manifest"], projected))) + 1
        check_space(handle, state["manifest"], len(compressed) + anchor_size,
                    free_bytes=free_bytes)
        handle.verify_identity()
        token = os.urandom(16).hex()
        temporary = f".pending-{state['head']['segment_count']:016d}-{token}"
        published = False
        try:
            write_exclusive_at(handle.segments_fd, temporary, compressed)
            if crash_at == "after_temp_fsync":
                raise OSError("injected crash after temporary fsync")
            check_space(handle, state["manifest"], anchor_size,
                        free_bytes=free_bytes)
            handle.verify_identity()
            try:
                os.link(temporary, filename, src_dir_fd=handle.segments_fd,
                        dst_dir_fd=handle.segments_fd, follow_symlinks=False)
            except FileExistsError as exc:
                raise StoreError("segment final name already exists") from exc
            published = True
            handle.verify_identity()
            if crash_at == "after_publish":
                raise OSError("injected crash after exclusive publication")
            fsync_fd(handle.segments_fd)
            handle.verify_identity()
            if crash_at == "after_directory_fsync":
                raise OSError("injected crash after segment directory fsync")
        finally:
            try:
                os.unlink(temporary, dir_fd=handle.segments_fd)
            except FileNotFoundError:
                pass
            if published:
                fsync_fd(handle.segments_fd)
        publish_anchor_handle(handle, state["manifest"], projected,
                              free_bytes=free_bytes,
                              crash_at=(crash_at if crash_at and crash_at.startswith(
                                  "after_anchor") else None))
        result = scan_handle(handle)
        result["append_outcome"] = "committed"
        return result


def replay_store(path, initial_state, apply_operation, *, expected_head=None):
    # Validate physical chain and durable anchor before invoking caller logic.
    scan_store(path, expected_head=expected_head)
    state = deepcopy(initial_state)

    def visitor(operation):
        nonlocal state
        state = apply_operation(state, operation)

    metadata = scan_store(path, visitor=visitor, expected_head=expected_head)
    return state, metadata


def operation_document(schema, sequence, previous_digest, **payload):
    reserved = {"digest", "schema", "sequence", "previous_digest"}
    require(not reserved.intersection(payload), "operation payload uses reserved key")
    return add_digest({"schema": schema, "sequence": sequence,
                       "previous_digest": previous_digest, **deepcopy(payload)})


def _arguments(**overrides):
    values = {
        "scope": "bounded-segment-selftest",
        "operation_schema": "bounded-segment-selftest-operation-v1",
        "first_sequence": 7, "previous_operation_digest": "1" * 64,
        "max_store_bytes": 1_000_000, "min_free_bytes": 1000,
        "max_segment_uncompressed_bytes": 100_000,
        "max_segment_compressed_bytes": 100_000,
        "max_operations_per_segment": 16,
        "predecessor": {"kind": "synthetic", "head": "1" * 64},
    }
    values.update(overrides)
    return values


def _operations(start, previous, count):
    result = []
    for sequence in range(start, start + count):
        operation = operation_document(
            "bounded-segment-selftest-operation-v1", sequence, previous,
            delta=(sequence % 5) - 2, witness=[sequence, sequence * sequence])
        result.append(operation)
        previous = operation["digest"]
    return result


def _expect_error(function, text, error=StoreError):
    try:
        function()
    except error as exc:
        require(text in str(exc), f"wrong error: {exc}", AssertionError)
    else:
        raise AssertionError(f"expected {error.__name__}: {text}")


def _clone(source, destination):
    shutil.copytree(source, destination)
    return destination


def _segment_paths(store):
    with open_store(store) as handle:
        names, _pending = safe_segment_entries(handle)
    return [Path(store) / "segments" / name for name in names]


def _compositions(total):
    if total == 0:
        yield ()
    for first in range(1, total + 1):
        for rest in _compositions(total - first):
            yield (first, *rest)


def selftest():
    """Exhaustive small segmentings plus hostile storage/crash boundaries."""
    # macOS /var is itself a symlink; use the real current-workspace ancestry so
    # the self-test exercises the same no-ancestor-symlink policy as production.
    with tempfile.TemporaryDirectory(dir=Path.cwd()) as temporary_name:
        root = Path(temporary_name)

        # All 33 ordered segmentings of zero through six operations replay to
        # the same state and exact head, independent of segment boundaries.
        for count in range(7):
            all_operations = _operations(7, "1" * 64, count)
            expected_sum = sum(operation["delta"] for operation in all_operations)
            for case, composition in enumerate(_compositions(count)):
                store = root / f"partition-{count}-{case}"
                create_store(store, **_arguments())
                offset, previous = 0, "1" * 64
                for size in composition:
                    batch = all_operations[offset:offset + size]
                    append_segment(store, batch,
                                   free_bytes=lambda _path: 10_000_000)
                    offset += size
                    previous = batch[-1]["digest"]
                replayed, metadata = replay_store(
                    store, 0, lambda total, operation: total + operation["delta"])
                require(replayed == expected_sum, "partition replay mismatch",
                        AssertionError)
                require(metadata["head"]["operation_count"] == count
                        and metadata["head"]["next_sequence"] == 7 + count
                        and metadata["head"]["last_operation_digest"] == previous,
                        "partition head mismatch", AssertionError)
                require(scan_store(store)["head"] == metadata["head"],
                        "repeated scan changed head", AssertionError)

        source = root / "source"
        create_store(source, **_arguments())
        first = _operations(7, "1" * 64, 3)
        first_state = append_segment(source, first,
                                     free_bytes=lambda _path: 10_000_000)
        second = _operations(10, first[-1]["digest"], 4)
        source_state = append_segment(source, second,
                                      free_bytes=lambda _path: 10_000_000)
        source_head = source_state["head"]

        # Only an anchor update commits durable coverage.  A visible/fsynced
        # segment before that point is a recoverable one-segment orphan.
        for size in range(1, 4):
            for crash_at, physical, durable in (
                    ("after_temp_fsync", False, False),
                    ("after_publish", True, False),
                    ("after_directory_fsync", True, False),
                    ("after_anchor_replace", True, True),
                    ("after_anchor_fsync", True, True)):
                store = root / f"crash-{size}-{crash_at}"
                create_store(store, **_arguments())
                operations = _operations(7, "1" * 64, size)
                _expect_error(lambda: append_segment(
                    store, operations, crash_at=crash_at,
                    free_bytes=lambda _path: 10_000_000), "injected crash", OSError)
                recovered = scan_store(store)
                require(recovered["physical_head"]["operation_count"] ==
                        (size if physical else 0), "wrong physical crash recovery",
                        AssertionError)
                require(recovered["head"]["operation_count"] ==
                        (size if durable else 0), "wrong durable crash recovery",
                        AssertionError)
                require(recovered["anchor_lag"] ==
                        (1 if physical and not durable else 0),
                        "wrong anchor lag", AssertionError)
                require(recovered["pending_files"] == 0,
                        "handled crash left pending link", AssertionError)

        # A caller retaining the old external head can reconcile every uncertain
        # crash window by retrying the exact deterministic batch.
        expected_outcomes = {
            "after_temp_fsync": "committed",
            "after_publish": "recovered_orphan",
            "after_directory_fsync": "recovered_orphan",
            "after_anchor_replace": "already_committed",
            "after_anchor_fsync": "already_committed",
        }
        for crash_at, outcome in expected_outcomes.items():
            store = root / f"external-{crash_at}"
            initial = create_store(store, **_arguments())
            old_head = initial["head"]
            operations = _operations(7, "1" * 64, 2)
            _expect_error(lambda: append_segment(
                store, operations, crash_at=crash_at, expected_head=old_head,
                free_bytes=lambda _path: 10_000_000), "injected crash", OSError)
            reconciled = append_segment(
                store, operations, expected_head=old_head,
                free_bytes=lambda _path: 10_000_000)
            require(reconciled["append_outcome"] == outcome
                    and reconciled["head"]["operation_count"] == 2
                    and reconciled["head"]["segment_count"] == 1,
                    "external transition reconciliation failed", AssertionError)

        # Live reserve refusal and a reserve race at the second check publish no
        # operation and clean only the scratch link owned by the invocation.
        reserve = root / "reserve"
        create_store(reserve, **_arguments())
        one = _operations(7, "1" * 64, 1)
        _expect_error(lambda: append_segment(
            reserve, one, free_bytes=lambda _path: 1000),
            "free-space reserve", SpaceLimitError)
        calls = iter((10_000_000, 999))
        _expect_error(lambda: append_segment(
            reserve, one, free_bytes=lambda _path: next(calls)),
            "free-space reserve", SpaceLimitError)
        require(scan_store(reserve)["head"]["operation_count"] == 0,
                "reserve refusal published data", AssertionError)
        _expect_error(lambda: encode_segment(
            load_manifest(reserve), scan_store(reserve)["head"],
            _operations(7, "1" * 64, 17)),
            "too many operations", SpaceLimitError)

        # Choose a quota that admits the manifest but not the next encoded
        # segment, then create an equivalent store with that immutable policy.
        probe = root / "quota-probe"
        create_store(probe, **_arguments())
        probe_state = scan_store(probe)
        _name, encoded = encode_segment(
            probe_state["manifest"], probe_state["head"], one)
        # Leave room for either the empty store or segment by itself, but not
        # both.  The margin absorbs the policy number's own digit-length change.
        quota = max(probe_state["store_bytes"], len(encoded)) + 64
        quota_store = root / "quota"
        create_store(quota_store, **_arguments(
            max_store_bytes=quota,
            max_segment_compressed_bytes=min(100_000, quota)))
        _expect_error(lambda: append_segment(
            quota_store, one, free_bytes=lambda _path: 10_000_000),
            "store quota", SpaceLimitError)
        require(scan_store(quota_store)["head"]["operation_count"] == 0,
                "quota refusal published data", AssertionError)

        with exclusive(source):
            _expect_error(lambda: append_segment(
                source, _operations(14, second[-1]["digest"], 1)),
                "holds the store lock")

        # Disposable copies: corruption, truncation, deletion, duplication,
        # reorder, and symlink substitution all fail closed.
        corrupt = _clone(source, root / "corrupt")
        segment = _segment_paths(corrupt)[0]
        data = segment.read_bytes()
        segment.write_bytes(data[:-1] + bytes([data[-1] ^ 1]))
        _expect_error(lambda: scan_store(corrupt), "compressed digest mismatch")

        truncated = _clone(source, root / "truncated")
        segment = _segment_paths(truncated)[0]
        data = segment.read_bytes()
        segment.write_bytes(data[:len(data) // 2])
        _expect_error(lambda: scan_store(truncated), "compressed digest mismatch")

        deleted = _clone(source, root / "deleted")
        _segment_paths(deleted)[0].unlink()
        _expect_error(lambda: scan_store(deleted), "segment header chain mismatch")

        duplicate = _clone(source, root / "duplicate")
        segments = _segment_paths(duplicate)
        copy_name = "0000000000000000" + segments[1].name[16:]
        shutil.copy2(segments[1], duplicate / "segments" / copy_name)
        _expect_error(lambda: scan_store(duplicate), "segment filename sequence mismatch")

        reordered = _clone(source, root / "reordered")
        segments = _segment_paths(reordered)
        first_name, second_name = segments[0].name, segments[1].name
        temporary_name = ".pending-0000000000000002-" + "f" * 32
        os.rename(segments[0], reordered / "segments" / temporary_name)
        os.rename(segments[1], reordered / "segments" / first_name)
        os.rename(reordered / "segments" / temporary_name,
                  reordered / "segments" / second_name)
        _expect_error(lambda: scan_store(reordered), "compressed digest mismatch")

        linked = _clone(source, root / "linked")
        os.symlink("missing", linked / "segments" /
                   (".pending-0000000000000002-" + "0" * 32))
        _expect_error(lambda: scan_store(linked), "non-file in segments")

        # A durable anchor detects final-suffix deletion and disguising the
        # final segment as a pending file, the critical first audit finding.
        tail_deleted = _clone(source, root / "tail-deleted")
        _segment_paths(tail_deleted)[-1].unlink()
        _expect_error(lambda: scan_store(tail_deleted),
                      "durable anchor is not a prefix")
        tail_pending = _clone(source, root / "tail-pending")
        tail = _segment_paths(tail_pending)[-1]
        tail.rename(tail.parent / (".pending-0000000000000001-" + "b" * 32))
        _expect_error(lambda: scan_store(tail_pending),
                      "durable anchor is not a prefix")

        # A coordinated rollback of both local segment and local anchor is only
        # detectable when the caller supplies its separately retained head.
        rolled_back = _clone(source, root / "coordinated-rollback")
        _segment_paths(rolled_back)[-1].unlink()
        manifest = load_manifest(rolled_back)
        (rolled_back / "anchor.json").write_bytes(
            canonical_bytes(anchor_document(manifest, first_state["head"])) + b"\n")
        require(scan_store(rolled_back)["head"] == first_state["head"],
                "local rollback setup failed", AssertionError)
        _expect_error(lambda: scan_store(rolled_back, expected_head=source_head),
                      "external expected head mismatch")

        # A pre-anchor crash is recovered only by exact recomputation of the
        # orphan batch; differing retry bytes fail closed.
        orphan = root / "orphan-recovery"
        create_store(orphan, **_arguments())
        _expect_error(lambda: append_segment(
            orphan, first, crash_at="after_directory_fsync",
            free_bytes=lambda _path: 10_000_000), "injected crash", OSError)
        _expect_error(lambda: append_segment(
            orphan, _operations(7, "1" * 64, 2),
            free_bytes=lambda _path: 10_000_000), "differs from recomputed retry")
        invalid_retry = deepcopy(first)
        invalid_retry[0]["delta"] = True  # Python considers True == 1.
        _expect_error(lambda: append_segment(
            orphan, invalid_retry, free_bytes=lambda _path: 10_000_000),
            "operation document digest mismatch")
        recovered = append_segment(orphan, first,
                                   free_bytes=lambda _path: 10_000_000)
        require(recovered["anchor_lag"] == 0
                and recovered["head"]["operation_count"] == 3,
                "exact orphan recovery failed", AssertionError)
        bool_head = deepcopy(recovered["head"])
        bool_head["segment_count"] = True
        _expect_error(lambda: scan_store(orphan, expected_head=bool_head),
                      "external expected head counters are invalid")

        ancestor_target = _clone(source, root / "ancestor-target")
        os.symlink(ancestor_target.name, root / "ancestor-link")
        _expect_error(lambda: scan_store(root / "ancestor-link"),
                      "cannot open anchored store")

        # Anchored fds cannot redirect writes, and identity checks also prevent
        # falsely reporting success after the requested pathname is replaced.
        swap_store = root / "swap-store"
        create_store(swap_store, **_arguments())
        replacement = _clone(swap_store, root / "swap-replacement")
        moved = root / "swap-moved"
        swapped = False

        def swap_during_space_check(_path):
            nonlocal swapped
            if not swapped:
                os.rename(swap_store, moved)
                os.rename(replacement, swap_store)
                swapped = True
            return 10_000_000

        _expect_error(lambda: append_segment(
            swap_store, first, free_bytes=swap_during_space_check),
            "store pathname identity changed")
        require(scan_store(swap_store)["head"]["operation_count"] == 0
                and scan_store(moved)["head"]["operation_count"] == 0,
                "pathname swap changed durable coverage", AssertionError)

        # Replacing the advisory-lock inode cannot create two apparent owners.
        lock_store = root / "lock-swap"
        create_store(lock_store, **_arguments())
        lock_swapped = False

        def replace_lock_and_run_inner(_path):
            nonlocal lock_swapped
            if not lock_swapped:
                os.rename(lock_store / ".lock", root / "old-lock-inode")
                (lock_store / ".lock").write_bytes(b"")
                inner = append_segment(
                    lock_store, first, free_bytes=lambda _ignored: 10_000_000)
                require(inner["head"]["operation_count"] == 3,
                        "nested replacement-lock writer failed", AssertionError)
                lock_swapped = True
            return 10_000_000

        _expect_error(lambda: append_segment(
            lock_store, first, free_bytes=replace_lock_and_run_inner),
            "store lock identity changed")
        require(scan_store(lock_store)["head"]["operation_count"] == 3
                and scan_store(lock_store)["head"]["segment_count"] == 1,
                "lock replacement left competing publications", AssertionError)

        # Lowering the immutable read cap in a disposable, correctly re-digested
        # manifest proves decompression is bounded before parsing any payload.
        bomb = _clone(source, root / "bomb")
        old = load_manifest(bomb)
        old_head = scan_store(bomb)["head"]
        arguments = {
            "scope": old["scope"], "operation_schema": old["operation_schema"],
            "first_sequence": old["genesis"]["first_sequence"],
            "previous_operation_digest": old["genesis"]["previous_operation_digest"],
            "predecessor": old["genesis"]["predecessor"], **old["limits"],
        }
        arguments["max_segment_uncompressed_bytes"] = 100
        changed = manifest_document(**arguments)
        (bomb / "manifest.json").write_bytes(canonical_bytes(changed) + b"\n")
        (bomb / "anchor.json").write_bytes(
            canonical_bytes(anchor_document(changed, old_head)) + b"\n")
        _expect_error(lambda: scan_store(bomb), "decompressed segment exceeds limit")

        # Recompressing a modified operation and updating only the filename hash
        # still cannot forge the operation's own digest or surrounding chain.
        changed_store = _clone(source, root / "changed-operation")
        segment = _segment_paths(changed_store)[0]
        with gzip.open(segment, "rb") as stream:
            lines = stream.read().splitlines()
        operation = json.loads(lines[1])
        operation["delta"] += 1
        lines[1] = canonical_bytes(operation)
        rebuilt = bytearray(gzip.compress(b"\n".join(lines) + b"\n", mtime=0))
        rebuilt[:10] = GZIP_HEADER
        rebuilt = bytes(rebuilt)
        match = SEGMENT_NAME.fullmatch(segment.name)
        name = (f"{match.group('segment')}-{match.group('first')}-"
                f"{match.group('last')}-{sha256(rebuilt).hexdigest()}.jsonl.gz")
        segment.unlink()
        (segment.parent / name).write_bytes(rebuilt)
        _expect_error(lambda: scan_store(changed_store),
                      "payload metadata mismatch")

        concatenated = _clone(source, root / "concatenated-gzip")
        segment = _segment_paths(concatenated)[-1]
        extra = bytearray(gzip.compress(b"", compresslevel=9, mtime=0))
        extra[:10] = GZIP_HEADER
        rebuilt = segment.read_bytes() + bytes(extra)
        match = SEGMENT_NAME.fullmatch(segment.name)
        name = (f"{match.group('segment')}-{match.group('first')}-"
                f"{match.group('last')}-{sha256(rebuilt).hexdigest()}.jsonl.gz")
        segment.unlink()
        (segment.parent / name).write_bytes(rebuilt)
        _expect_error(lambda: scan_store(concatenated),
                      "exactly one complete gzip member")

        # A stale regular pending file is ignored for replay, counted against
        # quota, and never removed by a reader.
        pending = source / "segments" / (
            ".pending-0000000000000002-" + "a" * 32)
        pending.write_bytes(b"stale")
        before = pending.read_bytes()
        state = scan_store(source)
        require(state["pending_files"] == 1 and pending.read_bytes() == before,
                "reader changed stale pending file", AssertionError)

    print("bounded segment log self-test: ok")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest", "inspect"))
    parser.add_argument("path", nargs="?")
    arguments = parser.parse_args()
    if arguments.action == "selftest":
        require(arguments.path is None, "selftest takes no path")
        selftest()
    else:
        require(arguments.path is not None, "inspect requires a store path")
        state = scan_store(arguments.path)
        print(json.dumps({
            "schema": state["manifest"]["schema"],
            "scope": state["manifest"]["scope"], "head": state["head"],
            "physical_head": state["physical_head"],
            "anchor_lag": state["anchor_lag"],
            "store_bytes": state["store_bytes"],
            "pending_files": state["pending_files"],
        }, sort_keys=True))


if __name__ == "__main__":
    main()
