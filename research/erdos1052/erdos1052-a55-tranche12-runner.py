#!/usr/bin/env python3
"""Precommitted bounded runner for twelve cyclotomic cofactors.

This program has not been run.  It refuses to start without ``--run`` and
writes only to its dedicated checkpoint directory.
"""

if not __debug__:
    raise RuntimeError("tranche12 runner refuses optimised Python")

from hashlib import sha256
import json
from math import prod
import os
from pathlib import Path
import signal
import shutil
import subprocess
import sys
import time


DIRECTORY = Path(__file__).resolve().parent
PLAN_PATH = DIRECTORY / "erdos1052-a55-tranche12-plan.json"
PLAN_SHA256 = "fd960d9b21a889ac354c39eb170e3c9f30a970529ee5a20450e7f9369f5c7956"
OUTPUT_PATH = DIRECTORY / "checkpoints" / "a55-cyclotomic-tranche12-v1"
EXPECTED_GP_VERSION = "GP/PARI CALCULATOR Version 2.19.1 (released)"
MAX_ATOMIC_BYTES = 1_048_576
MAX_TOTAL_OUTPUT_BYTES = 4_194_304


class SupervisorStop(BaseException):
    pass


def stop_handler(signum, _frame):
    raise SupervisorStop(f"supervisor signal {signum}")


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def canonical_bytes(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True, allow_nan=False) + "\n").encode("ascii")


def fsync_directory(path):
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def atomic_write(path, value):
    path = Path(path)
    payload = canonical_bytes(value)
    assert len(payload) <= MAX_ATOMIC_BYTES
    existing = sum(
        item.stat().st_size for item in path.parent.iterdir()
        if item.is_file() and not item.is_symlink() and item != path
    )
    assert existing + len(payload) <= MAX_TOTAL_OUTPUT_BYTES
    temporary = path.with_name(path.name + ".tmp")
    assert not temporary.exists()
    with temporary.open("xb") as stream:
        stream.write(payload)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)
    fsync_directory(path.parent)


def recover_validated_temp(temporary, target, value):
    try:
        assert not temporary.is_symlink()
        assert temporary.stat().st_size <= MAX_ATOMIC_BYTES
        assert json.loads(temporary.read_text()) == value
    except (AssertionError, KeyError, OSError, TypeError, UnicodeError, ValueError):
        temporary.unlink(missing_ok=True)
        fsync_directory(target.parent)
        return False
    if target.exists():
        assert not target.is_symlink()
        assert json.loads(target.read_text()) == value
        temporary.unlink()
        fsync_directory(target.parent)
    else:
        os.replace(temporary, target)
        fsync_directory(target.parent)
    return True


def recover_case_temp(temporary, target, case, plan):
    try:
        assert not temporary.is_symlink()
        assert temporary.stat().st_size <= MAX_ATOMIC_BYTES
        candidate = json.loads(temporary.read_text())
        validate_record(candidate, case, plan)
    except (AssertionError, KeyError, OSError, TypeError, UnicodeError, ValueError):
        temporary.unlink(missing_ok=True)
        fsync_directory(target.parent)
        return False
    return recover_validated_temp(temporary, target, candidate)


def discard_checkpoint_temp(temporary):
    if not temporary.exists():
        return
    try:
        assert not temporary.is_symlink()
        assert temporary.stat().st_size <= MAX_ATOMIC_BYTES
        stale = json.loads(temporary.read_text())
        assert stale["schema"] == "erdos1052-a55-cyclotomic-tranche12-checkpoint-v1"
        assert stale["plan_sha256"] == PLAN_SHA256
    except (AssertionError, OSError, UnicodeError, json.JSONDecodeError, KeyError):
        pass
    temporary.unlink(missing_ok=True)
    fsync_directory(temporary.parent)


def gp_program(value):
    return (
        f"n={value};f=factor(n);print(\"ROWS \",matsize(f)[1]);"
        "for(i=1,matsize(f)[1],print(f[i,1],\" \",f[i,2]));"
        "print(\"DONE\")\n"
    )


def command(plan):
    limits = plan["limits"]
    return [
        "zsh", "-c",
        f"limit datasize {limits['shell_datasize_mib']}m || exit 97; "
        f"exec gp -q -f -s {limits['gp_stack_mib']}M",
    ]


def parse_complete(stdout):
    try:
        lines = stdout.splitlines()
        if len(lines) < 2 or not lines[0].startswith("ROWS ") \
                or lines[-1] != "DONE":
            return None
        count = int(lines[0].split()[1])
        factors = [list(map(int, line.split())) for line in lines[1:-1]]
    except (IndexError, TypeError, ValueError):
        return None
    if len(factors) != count or any(
        len(pair) != 2 or pair[0] < 2 or pair[1] <= 0 for pair in factors
    ):
        return None
    if factors != sorted(factors) or len({pair[0] for pair in factors}) != len(factors):
        return None
    return factors


def kill_and_reap(process):
    cleanup_confirmed = False
    try:
        os.killpg(process.pid, signal.SIGKILL)
        cleanup_confirmed = True
    except ProcessLookupError:
        cleanup_confirmed = True
    stdout, stderr = process.communicate()
    assert process.returncode is not None
    return stdout, stderr, cleanup_confirmed


def run_case(plan, case, timeout):
    process = subprocess.Popen(
        command(plan), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, text=True, start_new_session=True,
    )
    started = time.monotonic()
    timed_out = False
    killed_group = False
    try:
        stdout, stderr = process.communicate(
            gp_program(case["cofactor"]), timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        timed_out = True
        stdout, stderr, killed_group = kill_and_reap(process)
    except BaseException:
        kill_and_reap(process)
        raise
    elapsed = time.monotonic() - started
    factors = None if timed_out or process.returncode != 0 \
        else parse_complete(stdout.strip())
    status = "timeout" if timed_out else "complete" if factors is not None else "error"
    record = {
        "schema": "erdos1052-a55-cyclotomic-tranche12-case-v1",
        "sequence": case["sequence"], "key": case["key"],
        "bits": case["bits"],
        "cofactor_sha256": sha256(str(case["cofactor"]).encode("ascii")).hexdigest(),
        "program_sha256": case["program_sha256"],
        "status": status, "elapsed_seconds": round(elapsed, 6),
        "timeout_seconds": timeout, "timed_out": timed_out,
        "killed_process_group": killed_group,
        "returncode": process.returncode,
        "stdout": stdout.strip(), "stderr": stderr.strip(),
    }
    if factors is not None:
        record["factors"] = factors
    return record


def validate_record(record, case, plan):
    base_keys = {
        "schema", "sequence", "key", "bits", "cofactor_sha256",
        "program_sha256", "status", "elapsed_seconds", "timeout_seconds",
        "timed_out", "killed_process_group", "returncode", "stdout", "stderr",
    }
    assert record["schema"] == "erdos1052-a55-cyclotomic-tranche12-case-v1"
    assert record["sequence"] == case["sequence"] and record["key"] == case["key"]
    assert record["bits"] == case["bits"]
    assert record["cofactor_sha256"] \
        == sha256(str(case["cofactor"]).encode("ascii")).hexdigest()
    assert record["program_sha256"] == case["program_sha256"]
    assert record["status"] in {"complete", "timeout", "error"}
    assert 0 < record["timeout_seconds"] <= plan["limits"]["per_component_seconds"]
    assert record["elapsed_seconds"] >= 0
    if record["status"] == "complete":
        assert set(record) == base_keys | {"factors"}
        factors = parse_complete(record["stdout"])
        assert factors == record["factors"]
        assert record["returncode"] == 0 and not record["timed_out"] \
            and not record["killed_process_group"]
        assert prod(prime**exponent for prime, exponent in factors) == case["cofactor"]
    elif record["status"] == "timeout":
        assert set(record) == base_keys
        assert record["timed_out"] and record["killed_process_group"]
        assert record["returncode"] is not None and record["returncode"] < 0
    else:
        assert set(record) == base_keys
        assert not record["timed_out"] and not record["killed_process_group"]
        assert isinstance(record["returncode"], int)
    return record


def checkpoint(plan, completed):
    value = {
        "schema": "erdos1052-a55-cyclotomic-tranche12-checkpoint-v1",
        "plan_sha256": PLAN_SHA256,
        "completed_sequences": sorted(completed),
        "counts": {
            status: sum(record["status"] == status for record in completed.values())
            for status in ("complete", "timeout", "error")
        },
        "remaining_sequences": [
            case["sequence"] for case in plan["cases"]
            if case["sequence"] not in completed
        ],
    }
    target = OUTPUT_PATH / "checkpoint.json"
    atomic_write(target, value)


def main():
    if sys.argv[1:] != ["--run"]:
        raise SystemExit("precommitted tranche not run; explicit --run required")
    main_started = time.monotonic()
    for supervisor_signal in (signal.SIGTERM, signal.SIGHUP, signal.SIGALRM):
        signal.signal(supervisor_signal, stop_handler)
    signal.setitimer(signal.ITIMER_REAL, 70.0)
    assert file_sha(PLAN_PATH) == PLAN_SHA256
    plan = json.loads(PLAN_PATH.read_text())
    assert plan["status"]["audit_required"] is True
    assert plan["status"]["qualification_pending"] is True
    assert plan["status"]["factor_processes_started"] == 0
    assert len(plan["cases"]) == plan["limits"]["case_count"] == 12
    assert MAX_ATOMIC_BYTES == plan["limits"]["maximum_checkpoint_bytes"]
    assert MAX_TOTAL_OUTPUT_BYTES == plan["limits"]["maximum_total_output_bytes"]
    assert shutil.disk_usage(DIRECTORY).free >= \
        plan["limits"]["minimum_free_bytes"] + MAX_TOTAL_OUTPUT_BYTES
    assert OUTPUT_PATH == DIRECTORY / plan["output"]["directory"].split(
        "research/erdos1052/", 1)[1]
    assert not OUTPUT_PATH.is_symlink()
    OUTPUT_PATH.mkdir(mode=0o700, parents=False, exist_ok=True)
    assert OUTPUT_PATH.is_dir() and not OUTPUT_PATH.is_symlink()
    base_names = {"run.json", "checkpoint.json"} | {
        f"case-{case['sequence']:03d}.json" for case in plan["cases"]
    }
    allowed_names = base_names | {name + ".tmp" for name in base_names}
    assert all(not path.is_symlink() and path.name in allowed_names
               for path in OUTPUT_PATH.iterdir())

    version = subprocess.run(
        ["gp", "--version"], text=True, capture_output=True,
        timeout=2.0, check=False,
    )
    assert version.returncode == 0
    assert EXPECTED_GP_VERSION in version.stdout + version.stderr
    run_metadata = {
        "schema": "erdos1052-a55-cyclotomic-tranche12-run-v1",
        "plan_sha256": PLAN_SHA256, "plan": str(PLAN_PATH),
        "runner_sha256": file_sha(Path(__file__)),
        "output": str(OUTPUT_PATH), "command": command(plan),
        "gp_version": EXPECTED_GP_VERSION, "limits": plan["limits"],
    }
    run_path = OUTPUT_PATH / "run.json"
    run_temporary = OUTPUT_PATH / "run.json.tmp"
    if run_temporary.exists():
        recover_validated_temp(run_temporary, run_path, run_metadata)
    if run_path.exists():
        assert json.loads(run_path.read_text()) == run_metadata
    else:
        atomic_write(run_path, run_metadata)

    by_sequence = {case["sequence"]: case for case in plan["cases"]}
    for sequence, case in by_sequence.items():
        target = OUTPUT_PATH / f"case-{sequence:03d}.json"
        temporary = OUTPUT_PATH / f"case-{sequence:03d}.json.tmp"
        if not temporary.exists():
            continue
        recover_case_temp(temporary, target, case, plan)
    checkpoint_temporary = OUTPUT_PATH / "checkpoint.json.tmp"
    discard_checkpoint_temp(checkpoint_temporary)
    assert not any(path.name.endswith(".tmp") for path in OUTPUT_PATH.iterdir())

    completed = {}
    for case in plan["cases"]:
        path = OUTPUT_PATH / f"case-{case['sequence']:03d}.json"
        if not path.exists():
            continue
        assert not path.is_symlink() and path.stat().st_size <= MAX_ATOMIC_BYTES
        record = json.loads(path.read_text())
        completed[case["sequence"]] = validate_record(record, case, plan)
    checkpoint(plan, completed)

    deadline = main_started + plan["limits"]["maximum_runner_wall_seconds"]
    for case in plan["cases"]:
        sequence = case["sequence"]
        if sequence in completed:
            continue
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        timeout = min(plan["limits"]["per_component_seconds"], remaining)
        assert sha256(gp_program(case["cofactor"]).encode()).hexdigest() \
            == case["program_sha256"]
        record = run_case(plan, case, timeout)
        validate_record(record, case, plan)
        atomic_write(OUTPUT_PATH / f"case-{sequence:03d}.json", record)
        completed[sequence] = record
        checkpoint(plan, completed)
        assert shutil.disk_usage(DIRECTORY).free >= \
            plan["limits"]["minimum_free_bytes"]
        assert sum(path.stat().st_size for path in OUTPUT_PATH.iterdir()) \
            <= MAX_TOTAL_OUTPUT_BYTES

    checkpoint(plan, completed)
    assert time.monotonic() - main_started \
        <= plan["limits"]["maximum_supervised_wall_seconds"]
    signal.setitimer(signal.ITIMER_REAL, 0.0)
    print(json.dumps({
        "completed": len(completed),
        "remaining": len(plan["cases"]) - len(completed),
        "checkpoint": str(OUTPUT_PATH / "checkpoint.json"),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
