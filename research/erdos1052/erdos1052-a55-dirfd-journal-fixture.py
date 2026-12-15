#!/usr/bin/env python3
"""Fixture-only descriptor-bound journal storage qualification.

This module cannot import or invoke an Erdős 1052 runner.  It demonstrates
component-by-component, no-symlink root opening and journal operations made
only relative to one retained directory descriptor.
"""

from fcntl import flock, LOCK_EX, LOCK_UN
from hashlib import sha256
import json
import os
from pathlib import Path
import stat
import sys
import tempfile


if sys.flags.optimize:
    raise RuntimeError("dirfd journal fixture refuses optimised Python")

SCHEMA = "erdos1052-a55-dirfd-journal-fixture-v1"
JOURNAL = "supervisor.json"
LOCK = ".lock"
MAX_JOURNAL = 64 * 1024
SCRIPT = Path(__file__).resolve()


class FixtureError(RuntimeError):
    pass


def require(condition, message):
    if not condition:
        raise FixtureError(message)


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def digest_document(value):
    document = dict(value)
    document["digest"] = sha256(canonical_bytes(document)).hexdigest()
    return document


class BoundRoot:
    """An absolute directory opened without following any symlink component."""

    def __init__(self, supplied_path):
        supplied = Path(supplied_path)
        require(supplied.is_absolute(), "journal root must be absolute")
        require(".." not in supplied.parts, "journal root contains parent step")
        flags = os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC
        descriptor = os.open("/", flags)
        try:
            for component in supplied.parts[1:]:
                require(component not in {"", ".", ".."},
                        "unsafe journal root component")
                following = os.open(
                    component, flags | os.O_NOFOLLOW, dir_fd=descriptor)
                os.close(descriptor)
                descriptor = following
            info = os.fstat(descriptor)
            require(stat.S_ISDIR(info.st_mode), "journal root is not a directory")
        except Exception:
            os.close(descriptor)
            raise
        self.fd = descriptor
        self.identity = (info.st_dev, info.st_ino)
        self.closed = False

    def close(self):
        if not self.closed:
            os.close(self.fd)
            self.closed = True

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    def require_open(self):
        require(not self.closed, "bound root is closed")
        info = os.fstat(self.fd)
        require(stat.S_ISDIR(info.st_mode)
                and (info.st_dev, info.st_ino) == self.identity,
                "bound root identity changed")

    def identity_json(self):
        return {"device": self.identity[0], "inode": self.identity[1]}

    def stat_name(self, name):
        self.require_open()
        return os.stat(name, dir_fd=self.fd, follow_symlinks=False)

    def exists(self, name):
        try:
            self.stat_name(name)
            return True
        except FileNotFoundError:
            return False


class BoundLock:
    def __init__(self, root):
        self.root = root
        self.fd = None

    def __enter__(self):
        self.root.require_open()
        try:
            self.fd = os.open(
                LOCK, os.O_RDWR | os.O_CREAT | os.O_CLOEXEC | os.O_NOFOLLOW,
                0o600, dir_fd=self.root.fd)
            info = os.fstat(self.fd)
            require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
                    "unsafe journal lock")
            flock(self.fd, LOCK_EX)
            self.root.require_open()
            return self
        except Exception:
            if self.fd is not None:
                os.close(self.fd)
                self.fd = None
            raise

    def __exit__(self, *_):
        flock(self.fd, LOCK_UN)
        os.close(self.fd)
        self.fd = None


def validate(root, document):
    require(isinstance(document, dict)
            and set(document) == {"schema", "sequence", "root_identity",
                                  "payload", "digest"},
            "journal fields mismatch")
    require(document["schema"] == SCHEMA, "journal schema mismatch")
    require(type(document["sequence"]) is int and document["sequence"] >= 0,
            "journal sequence mismatch")
    require(document["root_identity"] == root.identity_json(),
            "journal root identity mismatch")
    supplied = document["digest"]
    unsigned = {key: value for key, value in document.items()
                if key != "digest"}
    require(isinstance(supplied, str)
            and supplied == sha256(canonical_bytes(unsigned)).hexdigest(),
            "journal digest mismatch")
    return document


def make_document(root, sequence, payload):
    return digest_document({"schema": SCHEMA, "sequence": sequence,
                            "root_identity": root.identity_json(),
                            "payload": payload})


def replace_journal(root, document):
    root.require_open()
    validate(root, document)
    data = canonical_bytes(document) + b"\n"
    require(len(data) <= MAX_JOURNAL, "journal too large")
    temporary = f".supervisor.json.{os.urandom(16).hex()}"
    descriptor = os.open(
        temporary,
        os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_CLOEXEC | os.O_NOFOLLOW,
        0o600, dir_fd=root.fd)
    published = False
    try:
        view = memoryview(data)
        while view:
            written = os.write(descriptor, view)
            require(written > 0, "short journal write")
            view = view[written:]
        os.fsync(descriptor)
        info = os.fstat(descriptor)
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
                "unsafe journal temporary")
        os.close(descriptor)
        descriptor = -1
        os.replace(temporary, JOURNAL,
                   src_dir_fd=root.fd, dst_dir_fd=root.fd)
        published = True
        os.fsync(root.fd)
    finally:
        if descriptor >= 0:
            os.close(descriptor)
        if not published:
            try:
                os.unlink(temporary, dir_fd=root.fd)
            except FileNotFoundError:
                pass


def read_journal(root):
    root.require_open()
    descriptor = os.open(
        JOURNAL, os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW, dir_fd=root.fd)
    try:
        before = os.fstat(descriptor)
        require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1
                and before.st_size <= MAX_JOURNAL,
                "unsafe journal")
        remaining = MAX_JOURNAL + 1
        chunks = []
        while remaining:
            chunk = os.read(descriptor, remaining)
            if not chunk:
                break
            chunks.append(chunk)
            remaining -= len(chunk)
        after = os.fstat(descriptor)
    finally:
        os.close(descriptor)
    current = root.stat_name(JOURNAL)
    require((before.st_dev, before.st_ino, before.st_size,
             before.st_mtime_ns, before.st_ctime_ns) ==
            (after.st_dev, after.st_ino, after.st_size,
             after.st_mtime_ns, after.st_ctime_ns)
            and (current.st_dev, current.st_ino) ==
            (after.st_dev, after.st_ino),
            "journal changed while reading")
    data = b"".join(chunks)
    require(len(data) <= MAX_JOURNAL
            and data.endswith(b"\n") and data.count(b"\n") == 1,
            "journal framing mismatch")
    document = json.loads(data[:-1].decode("ascii"))
    require(canonical_bytes(document) + b"\n" == data,
            "journal is not canonical")
    return validate(root, document)


def read_path(path):
    return json.loads(Path(path).read_text(encoding="ascii"))


def open_fd_count():
    return len(os.listdir("/dev/fd"))


def selftest():
    with tempfile.TemporaryDirectory(
            prefix=".a55-dirfd-journal-", dir=SCRIPT.parent) as temporary:
        parent = Path(temporary)
        root = parent / "root"
        root.mkdir()

        with BoundRoot(root) as bound:
            with BoundLock(bound):
                first = make_document(bound, 1, {"state": "prepared"})
                replace_journal(bound, first)
                require(read_journal(bound) == first,
                        "basic descriptor-bound round trip failed")

                moved = parent / "moved-root"
                root.rename(moved)
                root.mkdir()
                attacker = {"attacker": True}
                (root / JOURNAL).write_text(
                    json.dumps(attacker) + "\n", encoding="ascii")

                second = make_document(bound, 2, {"state": "running"})
                replace_journal(bound, second)
                require(read_journal(bound) == second,
                        "retained descriptor lost its original root")
                require(read_path(moved / JOURNAL) == second,
                        "descriptor write did not reach moved original root")
                require(read_path(root / JOURNAL) == attacker,
                        "descriptor write followed replacement path")

            root_link = parent / "root-link"
            root_link.symlink_to(moved, target_is_directory=True)
            try:
                BoundRoot(root_link)
            except OSError:
                pass
            else:
                raise FixtureError("symlinked root was accepted")

            real_parent = parent / "real-parent"
            real_parent.mkdir()
            child = real_parent / "child"
            child.mkdir()
            parent_link = parent / "parent-link"
            parent_link.symlink_to(real_parent, target_is_directory=True)
            try:
                BoundRoot(parent_link / "child")
            except OSError:
                pass
            else:
                raise FixtureError("symlinked parent component was accepted")

        symlink_root = parent / "symlink-journal-root"
        symlink_root.mkdir()
        outside = parent / "outside"
        outside.write_text("unchanged\n", encoding="ascii")
        (symlink_root / JOURNAL).symlink_to(outside)
        with BoundRoot(symlink_root) as bound:
            try:
                read_journal(bound)
            except OSError:
                pass
            else:
                raise FixtureError("symlinked journal was read")
            replacement = make_document(bound, 3, {"state": "finished"})
            replace_journal(bound, replacement)
            require(read_journal(bound) == replacement
                    and outside.read_text(encoding="ascii") == "unchanged\n",
                    "journal publication followed a symlink target")

        unsafe_lock_root = parent / "unsafe-lock"
        unsafe_lock_root.mkdir()
        (unsafe_lock_root / LOCK).write_bytes(b"")
        os.link(unsafe_lock_root / LOCK, unsafe_lock_root / "lock-alias")
        with BoundRoot(unsafe_lock_root) as bound:
            before = open_fd_count()
            for _ in range(32):
                try:
                    with BoundLock(bound):
                        raise FixtureError("multiply-linked lock was accepted")
                except FixtureError as error:
                    require("unsafe journal lock" in str(error),
                            "wrong multiply-linked-lock rejection")
            require(open_fd_count() == before,
                    "rejected unsafe locks leaked file descriptors")

        oversized_root = parent / "oversized"
        oversized_root.mkdir()
        with BoundRoot(oversized_root) as bound:
            document = make_document(bound, 4, {"data": "x" * MAX_JOURNAL})
            try:
                replace_journal(bound, document)
            except FixtureError as error:
                require("too large" in str(error),
                        "wrong oversized-journal rejection")
            else:
                raise FixtureError("oversized journal was accepted")
            require(not bound.exists(JOURNAL),
                    "failed oversized publication left a journal")

    print("a55 descriptor-bound journal fixture self-test: ok")


def main(argv):
    require(argv == ["selftest"], "usage: fixture.py selftest")
    selftest()


if __name__ == "__main__":
    main(sys.argv[1:])
