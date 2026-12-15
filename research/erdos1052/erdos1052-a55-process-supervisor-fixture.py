#!/usr/bin/env python3
"""Fixture-only durable process-group supervisor qualification.

This module cannot import or invoke an Erdős 1052 runner.  It qualifies the
missing process-lifecycle layer in isolation: a stopped exec shim, a durable
PID/PGID/request record before release, hard group deadlines, owned-leader
reaping, and identity-bound orphan recovery.
"""

from argparse import ArgumentParser
from fcntl import flock, LOCK_EX, LOCK_UN
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import select
import signal
import stat
import subprocess
import sys
import tempfile
from time import monotonic, sleep


if sys.flags.optimize:
    raise RuntimeError("process supervisor fixture refuses optimised Python")

SCHEMA = "erdos1052-a55-process-supervisor-fixture-v1"
JOURNAL = "supervisor.json"
LOCK = ".lock"
TEMP = re.compile(r"\.supervisor\.json\.[0-9a-f]{32}")
MAX_JOURNAL = 64 * 1024
MAX_MEMBERS = 64
SCRIPT = Path(__file__).resolve()


class SupervisorError(RuntimeError):
    pass


def require(condition, message):
    if not condition:
        raise SupervisorError(message)


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def signed(value):
    result = dict(value)
    result["digest"] = sha256(canonical_bytes(result)).hexdigest()
    return result


def validate(document):
    require(isinstance(document, dict) and document.get("schema") == SCHEMA,
            "journal schema mismatch")
    require(set(document) == {"schema", "state", "request_token",
                              "request_digest", "process", "result", "digest"},
            "journal fields mismatch")
    supplied = document.get("digest")
    unsigned = {key: value for key, value in document.items()
                if key != "digest"}
    require(isinstance(supplied, str)
            and supplied == sha256(canonical_bytes(unsigned)).hexdigest(),
            "journal digest mismatch")
    require(document.get("state") in
            {"prepared", "running", "finished", "recovered"},
            "journal state mismatch")
    require(isinstance(document.get("request_token"), str)
            and re.fullmatch(r"[0-9a-f]{32}", document["request_token"]),
            "request token mismatch")
    require(isinstance(document.get("request_digest"), str)
            and re.fullmatch(r"[0-9a-f]{64}", document["request_digest"]),
            "request digest mismatch")
    if document["state"] == "running":
        process = document.get("process")
        require(isinstance(process, dict)
                and set(process) == {"pid", "pgid", "start_identity",
                                     "command_binding"}
                and type(process["pid"]) is int and process["pid"] > 1
                and type(process["pgid"]) is int and process["pgid"] > 1
                and process["pid"] == process["pgid"]
                and isinstance(process["start_identity"], str)
                and process["start_identity"]
                and process["command_binding"] ==
                f"supervisor-token={document['request_token']}",
                "running process identity mismatch")
        require(document["result"] is None,
                "running journal result mismatch")
    elif document["state"] == "prepared":
        require(document["process"] is None and document["result"] is None,
                "prepared journal payload mismatch")
    elif document["state"] == "finished":
        result = document["result"]
        require(document["process"] is None and isinstance(result, dict)
                and set(result) == {"exit_code", "timed_out"}
                and type(result["exit_code"]) is int
                and isinstance(result["timed_out"], bool),
                "finished journal payload mismatch")
    else:
        result = document["result"]
        require(document["process"] is None and isinstance(result, dict)
                and set(result) == {"outcome"}
                and result["outcome"] in {"already-gone", "group-killed"},
                "recovered journal payload mismatch")
    return document


def fsync_dir(path):
    descriptor = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def replace_journal(root, document):
    validate(document)
    data = canonical_bytes(document) + b"\n"
    require(len(data) <= MAX_JOURNAL, "journal too large")
    name = f".supervisor.json.{os.urandom(16).hex()}"
    descriptor = os.open(root / name,
                         os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                         0o600)
    try:
        view = memoryview(data)
        while view:
            written = os.write(descriptor, view)
            require(written > 0, "short journal write")
            view = view[written:]
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
    os.replace(root / name, root / JOURNAL)
    fsync_dir(root)


def read_journal(root):
    path = root / JOURNAL
    descriptor = os.open(path, os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW)
    try:
        before = os.fstat(descriptor)
        require(stat.S_ISREG(before.st_mode) and before.st_size <= MAX_JOURNAL,
                "unsafe journal")
        chunks, remaining = [], MAX_JOURNAL + 1
        while remaining:
            chunk = os.read(descriptor, remaining)
            if not chunk:
                break
            chunks.append(chunk)
            remaining -= len(chunk)
        data = b"".join(chunks)
        after = os.fstat(descriptor)
    finally:
        os.close(descriptor)
    path_info = os.lstat(path)
    require((before.st_dev, before.st_ino, before.st_size,
             before.st_mtime_ns, before.st_ctime_ns) ==
            (after.st_dev, after.st_ino, after.st_size,
             after.st_mtime_ns, after.st_ctime_ns)
            and (path_info.st_dev, path_info.st_ino) ==
            (after.st_dev, after.st_ino),
            "journal changed while reading")
    require(data.endswith(b"\n") and data.count(b"\n") == 1,
            "journal framing mismatch")
    document = json.loads(data[:-1].decode("ascii"))
    require(canonical_bytes(document) + b"\n" == data,
            "journal is not canonical")
    return validate(document)


class journal_lock:
    def __init__(self, root):
        self.supplied_root = Path(root).absolute()
        self.root = None
        self.descriptor = None

    def __enter__(self):
        self.root = bind_root(self.supplied_root)
        self.descriptor = os.open(self.root / LOCK,
                                  os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
        require(stat.S_ISREG(os.fstat(self.descriptor).st_mode),
                "unsafe journal lock")
        flock(self.descriptor, LOCK_EX)
        for entry in self.root.iterdir():
            if TEMP.fullmatch(entry.name):
                require(stat.S_ISREG(os.lstat(entry).st_mode)
                        and not entry.is_symlink(),
                        "unsafe journal temporary")
                entry.unlink()
        fsync_dir(self.root)
        return self

    def __exit__(self, *_):
        flock(self.descriptor, LOCK_UN)
        os.close(self.descriptor)


def bind_root(root):
    """Reject symlink components before resolving and bind the final inode."""
    supplied = Path(root).absolute()
    current = Path(supplied.anchor)
    try:
        for component in supplied.parts[1:]:
            current /= component
            info = os.lstat(current)
            require(not stat.S_ISLNK(info.st_mode),
                    "unsafe journal root symlink component")
        before = os.lstat(supplied)
        require(stat.S_ISDIR(before.st_mode), "unsafe journal root")
        resolved = supplied.resolve(strict=True)
        after = os.lstat(resolved)
    except (OSError, SupervisorError) as error:
        if isinstance(error, SupervisorError):
            raise
        raise SupervisorError("unsafe journal root") from error
    require(stat.S_ISDIR(after.st_mode)
            and (before.st_dev, before.st_ino) == (after.st_dev, after.st_ino),
            "journal root identity changed during resolution")
    return resolved


def process_rows():
    result = subprocess.run(
        ["ps", "-axo", "pid=,pgid=,lstart=,command="],
        capture_output=True, text=True, timeout=5, check=True)
    rows = []
    for line in result.stdout.splitlines():
        fields = line.strip().split(None, 7)
        if len(fields) != 8:
            continue
        try:
            pid, pgid = int(fields[0]), int(fields[1])
        except ValueError:
            continue
        rows.append({"pid": pid, "pgid": pgid,
                     "start_identity": " ".join(fields[2:7]),
                     "command": fields[7]})
    return rows


def process_row(pid):
    matches = [row for row in process_rows() if row["pid"] == pid]
    return None if not matches else matches[0]


def group_rows(pgid):
    rows = [row for row in process_rows() if row["pgid"] == pgid]
    require(len(rows) <= MAX_MEMBERS, "process group member bound exceeded")
    return rows


def wait_group_gone(pgid, seconds=5):
    deadline = monotonic() + seconds
    while monotonic() < deadline:
        if not group_rows(pgid):
            return
        sleep(0.02)
    raise SupervisorError("process group did not disappear")


def kill_owned_group(process):
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    try:
        code = process.wait(timeout=5)
    except subprocess.TimeoutExpired as error:
        raise SupervisorError("owned process leader was not reaped") from error
    wait_group_gone(process.pid)
    return code


def kill_bound_group(process, binding):
    rows = group_rows(process.pid)
    require(all(row["pgid"] == process.pid
                and binding in row["command"]
                and str(SCRIPT) in row["command"] for row in rows),
            "owned process group identity changed")
    return kill_owned_group(process)


def prepare(root, token, request_digest):
    root = bind_root(root)
    document = signed({"schema": SCHEMA, "state": "prepared",
                       "request_token": token,
                       "request_digest": request_digest,
                       "process": None, "result": None})
    with journal_lock(root):
        if (root / JOURNAL).exists():
            current = read_journal(root)
            require(current["request_token"] == token
                    and current["request_digest"] == request_digest,
                    "journal binds a different request")
            return current
        replace_journal(root, document)
    return document


def _read_ready(descriptor, process, timeout):
    ready, _, _ = select.select([descriptor], [], [], timeout)
    if not ready:
        kill_owned_group(process)
        raise SupervisorError("shim readiness timed out")
    data = os.read(descriptor, 4096)
    require(data.endswith(b"\n") and data.count(b"\n") == 1,
            "shim readiness framing mismatch")
    message = json.loads(data.decode("ascii"))
    require(set(message) == {"pid", "pgid"}
            and message["pid"] == process.pid
            and message["pgid"] == process.pid,
            "shim readiness identity mismatch")


def launch(root, token, request_digest, worker_mode, hard_seconds,
           *, shim_failure="none", stop_before_release=False):
    require(worker_mode in
            {"success", "sleep", "exit-with-descendant", "exec-fail"},
            "unsupported fixture worker")
    require(shim_failure in {"none", "before-ready"},
            "unsupported shim failure")
    require(0.05 <= hard_seconds <= 10, "fixture hard deadline invalid")
    root = bind_root(root)
    retained = prepare(root, token, request_digest)
    if retained["state"] in {"finished", "recovered"}:
        return {"outcome": f"already-{retained['state']}",
                "journal": retained}
    require(retained["state"] == "prepared",
            "running request requires recovery before retry")
    ready_r, ready_w = os.pipe()
    gate_r, gate_w = os.pipe()
    binding = f"supervisor-token={token}"
    argv = [sys.executable, str(SCRIPT), "_shim", str(ready_w), str(gate_r),
            worker_mode, binding, shim_failure]
    process = None
    released = False
    try:
        process = subprocess.Popen(argv, pass_fds=(ready_w, gate_r),
                                   start_new_session=True,
                                   stdin=subprocess.DEVNULL,
                                   stdout=subprocess.DEVNULL,
                                   stderr=subprocess.DEVNULL)
        os.close(ready_w)
        ready_w = -1
        os.close(gate_r)
        gate_r = -1
        _read_ready(ready_r, process, 3)
        row = process_row(process.pid)
        require(row is not None and row["pgid"] == process.pid
                and binding in row["command"] and str(SCRIPT) in row["command"],
                "shim command identity mismatch")
        running = signed({"schema": SCHEMA, "state": "running",
                          "request_token": token,
                          "request_digest": request_digest,
                          "process": {"pid": process.pid, "pgid": process.pid,
                                      "start_identity": row["start_identity"],
                                      "command_binding": binding},
                          "result": None})
        with journal_lock(root):
            current = read_journal(root)
            require(current["state"] == "prepared"
                    and current["request_token"] == token
                    and current["request_digest"] == request_digest,
                    "prepared journal changed before launch")
            replace_journal(root, running)
        if stop_before_release:
            kill_owned_group(process)
            return {"outcome": "stopped-before-release", "journal": running}
        hard_deadline = monotonic() + hard_seconds
        os.write(gate_w, b"G")
        os.close(gate_w)
        gate_w = -1
        released = True
        if worker_mode in {"sleep", "exit-with-descendant"}:
            descendant_deadline = min(monotonic() + 1.0, hard_deadline)
            while (len(group_rows(process.pid)) < 2
                   and process.poll() is None
                   and monotonic() < descendant_deadline):
                sleep(0.01)
            require(len(group_rows(process.pid)) >= 2,
                    "fixture descendant did not join the supervised group")
        timed_out = False
        try:
            code = process.wait(timeout=max(0, hard_deadline - monotonic()))
            if group_rows(process.pid):
                kill_bound_group(process, binding)
            else:
                wait_group_gone(process.pid)
        except subprocess.TimeoutExpired:
            timed_out = True
            code = kill_owned_group(process)
        finished = signed({"schema": SCHEMA, "state": "finished",
                           "request_token": token,
                           "request_digest": request_digest,
                           "process": None,
                           "result": {"exit_code": code,
                                      "timed_out": timed_out}})
        with journal_lock(root):
            current = read_journal(root)
            require(current == running, "running journal changed")
            replace_journal(root, finished)
        return {"outcome": "finished", "journal": finished,
                "former_pgid": process.pid}
    finally:
        for descriptor in (ready_r, ready_w, gate_r, gate_w):
            if descriptor >= 0:
                try:
                    os.close(descriptor)
                except OSError:
                    pass
        if process is not None:
            if released and group_rows(process.pid):
                kill_bound_group(process, binding)
            elif not released and process.poll() is None:
                kill_owned_group(process)
            if group_rows(process.pid):
                raise SupervisorError("fixture process group escaped ownership")


def recover(root):
    root = bind_root(root)
    with journal_lock(root):
        current = read_journal(root)
        if current["state"] != "running":
            return {"outcome": "no-running-child", "journal": current}
        identity = current["process"]
        token = current["request_token"]
        binding = identity["command_binding"]
        rows = group_rows(identity["pgid"])
        if not rows:
            recovered = signed({"schema": SCHEMA, "state": "recovered",
                                "request_token": token,
                                "request_digest": current["request_digest"],
                                "process": None,
                                "result": {"outcome": "already-gone"}})
            replace_journal(root, recovered)
            return {"outcome": "already-gone", "journal": recovered}
        leader = next((row for row in rows
                       if row["pid"] == identity["pid"]), None)
        if leader is not None:
            require(leader["start_identity"] == identity["start_identity"]
                    and leader["pgid"] == identity["pgid"]
                    and binding in leader["command"]
                    and str(SCRIPT) in leader["command"],
                    "recorded leader identity mismatch")
        require(all(row["pgid"] == identity["pgid"]
                    and binding in row["command"]
                    and str(SCRIPT) in row["command"] for row in rows),
                "recorded group contains an unauthenticated member")
        try:
            os.killpg(identity["pgid"], signal.SIGKILL)
        except ProcessLookupError:
            pass
        wait_group_gone(identity["pgid"])
        recovered = signed({"schema": SCHEMA, "state": "recovered",
                            "request_token": token,
                            "request_digest": current["request_digest"],
                            "process": None,
                            "result": {"outcome": "group-killed"}})
        replace_journal(root, recovered)
        return {"outcome": "group-killed", "journal": recovered}


def shim(ready_fd, gate_fd, mode, binding, failure):
    if failure == "before-ready":
        os._exit(73)
    message = canonical_bytes({"pid": os.getpid(), "pgid": os.getpgrp()}) + b"\n"
    os.write(ready_fd, message)
    os.close(ready_fd)
    gate = os.read(gate_fd, 1)
    os.close(gate_fd)
    if gate != b"G":
        os._exit(74)
    if mode == "exec-fail":
        os.execv("/definitely/not/a/real/executable", [binding])
    os.execv(sys.executable,
             [sys.executable, str(SCRIPT), "_worker", mode, binding])


def worker(mode, binding):
    if mode == "success":
        return 0
    descendant = subprocess.Popen(
        [sys.executable, str(SCRIPT), "_descendant", binding],
        stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL)
    del descendant
    if mode == "exit-with-descendant":
        sleep(0.1)
        return 0
    sleep(30)
    return 0


def descendant(_binding):
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    sleep(30)


def crash_supervisor(root, token, request_digest, notify_fd):
    root = bind_root(root)
    prepare(root, token, request_digest)
    ready_r, ready_w = os.pipe()
    gate_r, gate_w = os.pipe()
    binding = f"supervisor-token={token}"
    process = subprocess.Popen(
        [sys.executable, str(SCRIPT), "_shim", str(ready_w), str(gate_r),
         "sleep", binding, "none"], pass_fds=(ready_w, gate_r),
        start_new_session=True, stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.close(ready_w)
    os.close(gate_r)
    _read_ready(ready_r, process, 3)
    row = process_row(process.pid)
    require(row is not None and binding in row["command"],
            "crash fixture shim identity mismatch")
    running = signed({"schema": SCHEMA, "state": "running",
                      "request_token": token, "request_digest": request_digest,
                      "process": {"pid": process.pid, "pgid": process.pid,
                                  "start_identity": row["start_identity"],
                                  "command_binding": binding}, "result": None})
    with journal_lock(root):
        replace_journal(root, running)
    os.write(gate_w, b"G")
    os.close(gate_w)
    deadline = monotonic() + 2
    while len(group_rows(process.pid)) < 2 and monotonic() < deadline:
        sleep(0.01)
    require(len(group_rows(process.pid)) >= 2,
            "crash fixture descendant did not join the group")
    os.write(notify_fd, b"R")
    os.close(notify_fd)
    os.kill(os.getpid(), signal.SIGKILL)


def make_root(parent, name):
    root = parent / name
    root.mkdir()
    (root / LOCK).touch(mode=0o600)
    return root


def token(number):
    return f"{number:032x}"


def request_digest(number):
    return sha256(f"fixture-request-{number}".encode()).hexdigest()


def selftest():
    with tempfile.TemporaryDirectory(
            prefix=".a55-supervisor-fixture-", dir=SCRIPT.parent) as temporary:
        parent = Path(temporary)

        real_root = make_root(parent, "real-root")
        root_link = parent / "root-link"
        root_link.symlink_to(real_root, target_is_directory=True)
        try:
            prepare(root_link, token(11), request_digest(11))
        except SupervisorError as error:
            require("symlink" in str(error), "wrong root-symlink rejection")
        else:
            raise SupervisorError("symlinked journal root was accepted")
        real_parent = parent / "real-parent"
        real_parent.mkdir()
        parent_child = make_root(real_parent, "child")
        parent_link = parent / "parent-link"
        parent_link.symlink_to(real_parent, target_is_directory=True)
        try:
            prepare(parent_link / "child", token(12), request_digest(12))
        except SupervisorError as error:
            require("symlink" in str(error), "wrong parent-symlink rejection")
        else:
            raise SupervisorError("symlinked journal parent was accepted")
        require(parent_child.exists(), "parent symlink test changed real root")

        zero = make_root(parent, "zero-child")
        prepared = prepare(zero, token(1), request_digest(1))
        require(prepared["state"] == "prepared"
                and recover(zero)["outcome"] == "no-running-child",
                "zero-child prepared recovery failed")

        success = make_root(parent, "success")
        result = launch(success, token(2), request_digest(2), "success", 3)
        require(result["journal"]["result"] ==
                {"exit_code": 0, "timed_out": False},
                "successful fixture result mismatch")
        require(launch(success, token(2), request_digest(2), "success", 3)
                ["outcome"] == "already-finished",
                "finished retry unexpectedly launched a child")

        exited = make_root(parent, "leader-exits-with-descendant")
        result = launch(exited, token(13), request_digest(13),
                        "exit-with-descendant", 3)
        require(result["journal"]["result"] ==
                {"exit_code": 0, "timed_out": False}
                and not group_rows(result["former_pgid"]),
                "normal leader exit did not clean its descendant group")

        timeout = make_root(parent, "timeout")
        result = launch(timeout, token(3), request_digest(3), "sleep", 0.2)
        require(result["journal"]["result"]["timed_out"] is True
                and result["journal"]["result"]["exit_code"] == -signal.SIGKILL,
                "hard timeout did not kill and reap group")

        stopped = make_root(parent, "stopped")
        result = launch(stopped, token(4), request_digest(4), "sleep", 3,
                        stop_before_release=True)
        require(result["outcome"] == "stopped-before-release"
                and recover(stopped)["outcome"] == "already-gone",
                "pre-release recovery mismatch")

        before_ready = make_root(parent, "before-ready")
        try:
            launch(before_ready, token(5), request_digest(5), "success", 3,
                   shim_failure="before-ready")
        except SupervisorError as error:
            require("readiness" in str(error), "wrong pre-ready error")
        else:
            raise SupervisorError("pre-ready death was accepted")
        require(read_journal(before_ready)["state"] == "prepared",
                "pre-ready death changed prepared intent")

        exec_fail = make_root(parent, "exec-fail")
        result = launch(exec_fail, token(6), request_digest(6), "exec-fail", 3)
        require(result["journal"]["result"]["exit_code"] != 0
                and result["journal"]["result"]["timed_out"] is False,
                "exec failure result mismatch")

        malformed = make_root(parent, "malformed-finished")
        bad_finished = signed({
            "schema": SCHEMA, "state": "finished",
            "request_token": token(14),
            "request_digest": request_digest(14), "process": None,
            "result": {"exit_code": 0, "timed_out": False,
                       "unexpected": "accepted-before-fix"}})
        (malformed / JOURNAL).write_bytes(canonical_bytes(bad_finished) + b"\n")
        try:
            read_journal(malformed)
        except SupervisorError as error:
            require("finished journal payload mismatch" in str(error),
                    "wrong malformed-finished rejection")
        else:
            raise SupervisorError("malformed finished journal was accepted")

        residue = make_root(parent, "residue")
        prepare(residue, token(7), request_digest(7))
        exact = residue / ".supervisor.json.0123456789abcdef0123456789abcdef"
        near = residue / ".supervisor.json.0123456789abcdef0123456789abcdeg"
        exact.write_bytes(b"bounded residue")
        near.write_bytes(b"preserve")
        with journal_lock(residue):
            pass
        require(not exact.exists() and near.read_bytes() == b"preserve",
                "exact journal temporary cleanup mismatch")

        crash = make_root(parent, "crash")
        read_fd, write_fd = os.pipe()
        supervisor = subprocess.Popen(
            [sys.executable, str(SCRIPT), "_crash_supervisor", str(crash),
             token(8), request_digest(8), str(write_fd)], pass_fds=(write_fd,),
            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL)
        os.close(write_fd)
        ready, _, _ = select.select([read_fd], [], [], 5)
        require(ready and os.read(read_fd, 1) == b"R",
                "crash supervisor did not release worker")
        os.close(read_fd)
        require(supervisor.wait(timeout=5) == -signal.SIGKILL,
                "crash supervisor did not die by SIGKILL")
        running = read_journal(crash)
        require(running["state"] == "running"
                and group_rows(running["process"]["pgid"]),
                "orphan fixture group missing")
        require(recover(crash)["outcome"] == "group-killed",
                "orphan group recovery failed")

        leader_gone = make_root(parent, "leader-gone")
        prepare(leader_gone, token(10), request_digest(10))
        ready_r, ready_w = os.pipe()
        gate_r, gate_w = os.pipe()
        binding = f"supervisor-token={token(10)}"
        process = subprocess.Popen(
            [sys.executable, str(SCRIPT), "_shim", str(ready_w), str(gate_r),
             "sleep", binding, "none"], pass_fds=(ready_w, gate_r),
            start_new_session=True, stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        os.close(ready_w)
        os.close(gate_r)
        _read_ready(ready_r, process, 3)
        os.close(ready_r)
        row = process_row(process.pid)
        running = signed({"schema": SCHEMA, "state": "running",
                          "request_token": token(10),
                          "request_digest": request_digest(10),
                          "process": {"pid": process.pid,
                                      "pgid": process.pid,
                                      "start_identity": row["start_identity"],
                                      "command_binding": binding},
                          "result": None})
        with journal_lock(leader_gone):
            replace_journal(leader_gone, running)
        os.write(gate_w, b"G")
        os.close(gate_w)
        deadline = monotonic() + 2
        while len(group_rows(process.pid)) < 2 and monotonic() < deadline:
            sleep(0.01)
        require(len(group_rows(process.pid)) >= 2,
                "leader-gone descendant did not start")
        os.kill(process.pid, signal.SIGKILL)
        require(process.wait(timeout=5) == -signal.SIGKILL,
                "leader-gone leader was not reaped by owner")
        require(group_rows(process.pid)
                and all(row_["pid"] != process.pid
                        for row_ in group_rows(process.pid)),
                "leader-gone fixture did not retain only descendants")
        require(recover(leader_gone)["outcome"] == "group-killed",
                "leader-gone group recovery failed")

        mismatch = make_root(parent, "pid-reuse")
        prepare(mismatch, token(9), request_digest(9))
        ready_r, ready_w = os.pipe()
        gate_r, gate_w = os.pipe()
        binding = f"supervisor-token={token(9)}"
        process = subprocess.Popen(
            [sys.executable, str(SCRIPT), "_shim", str(ready_w), str(gate_r),
             "sleep", binding, "none"], pass_fds=(ready_w, gate_r),
            start_new_session=True, stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        os.close(ready_w)
        os.close(gate_r)
        _read_ready(ready_r, process, 3)
        os.close(ready_r)
        row = process_row(process.pid)
        bad = signed({"schema": SCHEMA, "state": "running",
                      "request_token": token(9),
                      "request_digest": request_digest(9),
                      "process": {"pid": process.pid, "pgid": process.pid,
                                  "start_identity": row["start_identity"] + " bad",
                                  "command_binding": binding}, "result": None})
        with journal_lock(mismatch):
            replace_journal(mismatch, bad)
        try:
            recover(mismatch)
        except SupervisorError as error:
            require("identity mismatch" in str(error),
                    "wrong PID-reuse rejection")
        else:
            raise SupervisorError("PID/start identity mismatch was accepted")
        require(process.poll() is None, "identity mismatch killed untrusted process")
        kill_owned_group(process)
        os.close(gate_w)

    print("a55 process supervisor fixture self-test: ok")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest", "_shim", "_worker",
                                           "_descendant", "_crash_supervisor"))
    parser.add_argument("arguments", nargs="*")
    options = parser.parse_args()
    if options.action == "selftest":
        require(not options.arguments, "selftest takes no arguments")
        selftest()
    elif options.action == "_shim":
        require(len(options.arguments) == 5, "shim arguments mismatch")
        shim(int(options.arguments[0]), int(options.arguments[1]),
             options.arguments[2], options.arguments[3], options.arguments[4])
    elif options.action == "_worker":
        require(len(options.arguments) == 2, "worker arguments mismatch")
        raise SystemExit(worker(*options.arguments))
    elif options.action == "_descendant":
        require(len(options.arguments) == 1, "descendant arguments mismatch")
        descendant(options.arguments[0])
    else:
        require(len(options.arguments) == 4,
                "crash supervisor arguments mismatch")
        crash_supervisor(Path(options.arguments[0]), options.arguments[1],
                         options.arguments[2], int(options.arguments[3]))


if __name__ == "__main__":
    main()
