#!/usr/bin/env python3
"""Read-only qualification preflight for the precommitted 12-case tranche."""

if not __debug__:
    raise RuntimeError("tranche12 preflight refuses optimised Python")

from hashlib import sha256
import json
import os
from pathlib import Path
from runpy import run_path
import shutil
import signal
import subprocess
import sys
import tempfile


DIRECTORY = Path(__file__).resolve().parent
PLAN_PATH = DIRECTORY / "erdos1052-a55-tranche12-plan.json"
PLAN_SHA256 = "fd960d9b21a889ac354c39eb170e3c9f30a970529ee5a20450e7f9369f5c7956"
RUNNER_PATH = DIRECTORY / "erdos1052-a55-tranche12-runner.py"
RUNNER_SHA256 = "a25f366cd8c2532cbee29c79ebc53326087bb33e1ba2d767f1095a297b1016fa"
DIAGNOSTIC_PATH = DIRECTORY / "erdos1052-a55-cyclotomic-divisor-diagnostic.py"
DIAGNOSTIC_SHA256 = "f790537ddb2ef4d250bbfeecb3a767c88ccf6dd49465d672c8d7738b1cd26c51"
UNIFORM_PATH = DIRECTORY / "erdos1052-a55-uniform-multilayer-sieve-replay.py"
UNIFORM_SHA256 = "ed960689714a178e58f4a56e5270be33d2997e0ad15c82d7f70ace41e079a293"
REPRESENTATIVE_PATH = DIRECTORY / "erdos1052-a55-representative-factor-artifact.json"
REPRESENTATIVE_SHA256 = "f8b728b7ab5e73796b700c1899fe56d1ae67b507a1f9febccd587e61bbae2fb6"
REPRESENTATIVE_REPLAY_PATH = DIRECTORY / "erdos1052-a55-representative-factor-replay.py"
REPRESENTATIVE_REPLAY_SHA256 = "447b60d915a21e2f3289308dc8c7f305eaac180fb46fb3604b1f674e19b85f40"
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
SELECTION_INDICES = (0, 5, 11, 16, 22, 27, 33, 38, 44, 49, 55, 60)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    assert file_sha(PLAN_PATH) == PLAN_SHA256
    assert file_sha(RUNNER_PATH) == RUNNER_SHA256
    assert file_sha(DIAGNOSTIC_PATH) == DIAGNOSTIC_SHA256
    assert file_sha(UNIFORM_PATH) == UNIFORM_SHA256
    assert file_sha(REPRESENTATIVE_PATH) == REPRESENTATIVE_SHA256
    assert file_sha(REPRESENTATIVE_REPLAY_PATH) == REPRESENTATIVE_REPLAY_SHA256
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
    plan = json.loads(PLAN_PATH.read_text())
    runner = run_path(str(RUNNER_PATH))
    diagnostic = run_path(str(DIAGNOSTIC_PATH))
    uniform = run_path(str(UNIFORM_PATH))
    representative = json.loads(REPRESENTATIVE_PATH.read_text())
    audit = run_path(str(AUDIT_PATH))
    before_pins = {path: file_sha(path) for path in audit["PINS"]}
    assert before_pins == audit["PINS"]
    before_bundle = audit["snapshot_bundle"](audit["BRANCH_ROOT"])

    module = audit["load_branch_module"]()
    branch, origin, store_manifest, state = audit["replay_head"](module)
    cache_path = audit["LIVE_ROOT"] / "cache.json"
    audit["validate_expected_head"](
        module, branch, origin, store_manifest, file_sha(cache_path)
    )
    work = state["work"][0]
    arguments = module.v3.core.decode_spec(work)
    residual = module.v3.core.decode_fraction(work["state"]["residual"])
    support = {prime for prime, _ in map(tuple, work["acceptance"]["required"])}
    fixed_odd = set(work["state"]["bases"]) | support
    unavailable = fixed_odd | {2}
    row_min, row_max = arguments["minimum"], arguments["maximum"]
    row_bound = (2**18 - 1) * residual.denominator * (row_max + 1)

    records = []
    for base in sorted(support):
        row, exponent = base * base, 2
        while row <= row_bound:
            if row > row_min and module.v3.core.GENERIC["dyadic_cost"](row) == 1:
                layers = tuple(
                    divisor for divisor in uniform["divisors"](exponent)
                    if divisor >= 2 and (exponent // divisor) % 2 == 1
                )
                missing = tuple(
                    divisor for divisor in layers
                    if not any(
                        uniform["has_exact_order"](base, recipient, divisor)
                        for recipient in fixed_odd
                    )
                )
                if len(missing) == 1:
                    half_order = missing[0]
                    component = diagnostic["cyclotomic_value"](base, half_order)
                    cofactor, _removed = diagnostic["strip"](component, unavailable)
                    cofactor, _shared = diagnostic["strip"](
                        cofactor, diagnostic["SHARED_PRIMES"]
                    )
                    records.append({
                        "key": (base, exponent, half_order),
                        "cofactor": cofactor,
                    })
            exponent += 1
            row *= base

    previous_complete = tuple(representative["summary"]["newly_eliminated_keys"][0])
    remaining = [
        record for record in records
        if record["key"] not in diagnostic["SMALL_FACTORS"]
        and record["key"] != previous_complete
    ]
    assert len(remaining) == 189
    frontier = sorted(
        (record for record in remaining if record["cofactor"].bit_length() <= 512),
        key=lambda record: (record["cofactor"].bit_length(), record["key"]),
    )
    assert len(frontier) == 65
    attempted = {tuple(case["key"]) for case in representative["cases"]}
    never_attempted = [record for record in frontier if record["key"] not in attempted]
    assert len(never_attempted) == 61
    selected = [never_attempted[index] for index in SELECTION_INDICES]

    assert plan["schema"] == "erdos1052-a55-cyclotomic-tranche12-plan-v1"
    assert plan["scope"] == "precommitted-not-run"
    assert plan["source_pins"] == {
        "diagnostic_sha256": DIAGNOSTIC_SHA256,
        "uniform_sha256": UNIFORM_SHA256,
        "representative_artifact_sha256": REPRESENTATIVE_SHA256,
        "representative_replay_sha256":
            REPRESENTATIVE_REPLAY_SHA256,
        "saved_parent_state_id": work["state"]["id"],
    }
    assert tuple(plan["population"]["selection_indices"]) == SELECTION_INDICES
    assert plan["population"]["unresolved_at_most_512_bits"] == len(frontier)
    assert plan["population"]["previously_attempted_excluded"] == 4
    assert plan["population"]["never_attempted_population"] == len(never_attempted)
    assert len(plan["cases"]) == len(selected) == 12
    for sequence, (case, record) in enumerate(zip(plan["cases"], selected)):
        assert case["sequence"] == sequence
        assert tuple(case["key"]) == record["key"]
        assert case["bits"] == record["cofactor"].bit_length()
        assert case["cofactor"] == record["cofactor"]
        assert case["program_sha256"] == sha256(
            runner["gp_program"](record["cofactor"]).encode()
        ).hexdigest()

    limits = plan["limits"]
    assert limits["case_count"] == len(selected)
    assert limits["per_component_seconds"] * len(selected) \
        == limits["maximum_total_gp_seconds"] == 60.0
    assert limits["maximum_runner_wall_seconds"] == 65.0
    assert limits["maximum_supervised_wall_seconds"] == 70.0
    assert limits["shell_datasize_mib"] == 384
    assert limits["gp_stack_mib"] == 256
    assert limits["minimum_free_bytes"] == 2147483648
    assert limits["maximum_checkpoint_bytes"] == 1048576
    assert limits["maximum_total_output_bytes"] == 4194304
    assert shutil.disk_usage(DIRECTORY).free >= \
        limits["minimum_free_bytes"] + limits["maximum_total_output_bytes"]
    assert plan["status"] == {
        "audit_required": True,
        "qualification_pending": True,
        "factor_processes_started": 0,
    }
    assert runner["PLAN_SHA256"] == PLAN_SHA256
    assert runner["MAX_ATOMIC_BYTES"] == limits["maximum_checkpoint_bytes"]
    assert runner["MAX_TOTAL_OUTPUT_BYTES"] == limits["maximum_total_output_bytes"]
    assert runner["OUTPUT_PATH"] == DIRECTORY / "checkpoints" / \
        "a55-cyclotomic-tranche12-v1"
    assert not runner["OUTPUT_PATH"].exists()

    with tempfile.TemporaryDirectory(prefix="a55-tranche12-preflight-") as temporary:
        temporary_root = Path(temporary)
        target = temporary_root / "case.json"
        stale = temporary_root / "case.json.tmp"
        value = {"schema": "harmless-stale-temp-selftest", "value": 1}
        stale.write_bytes(runner["canonical_bytes"](value))
        runner["recover_validated_temp"](stale, target, value)
        assert json.loads(target.read_text()) == value and not stale.exists()
        malformed_run = temporary_root / "run.json.tmp"
        malformed_run.write_bytes(b"{\"truncated\":")
        assert not runner["recover_validated_temp"](
            malformed_run, temporary_root / "run.json", value
        )
        assert not malformed_run.exists()
        malformed_case = temporary_root / "case-000.json.tmp"
        malformed_case.write_bytes(b"{")
        assert not runner["recover_case_temp"](
            malformed_case, temporary_root / "case-000.json", {}, {}
        )
        assert not malformed_case.exists()
        invalid_case = temporary_root / "case-001.json.tmp"
        invalid_case.write_text("{}")
        assert not runner["recover_case_temp"](
            invalid_case, temporary_root / "case-001.json", {}, {}
        )
        assert not invalid_case.exists()
        malformed_checkpoint = temporary_root / "checkpoint.json.tmp"
        malformed_checkpoint.write_bytes(b"[")
        runner["discard_checkpoint_temp"](malformed_checkpoint)
        assert not malformed_checkpoint.exists()
        stale.write_bytes(runner["canonical_bytes"](value))
        runner["recover_validated_temp"](stale, target, value)
        assert json.loads(target.read_text()) == value and not stale.exists()

    assert runner["parse_complete"]("ROWS") is None
    assert runner["parse_complete"]("ROWS x\nDONE") is None
    assert runner["parse_complete"]("ROWS 1\nnot-an-integer 1\nDONE") is None

    refusal = subprocess.run(
        [sys.executable, str(RUNNER_PATH)], text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        timeout=2.0, check=False,
    )
    assert refusal.returncode != 0
    assert "explicit --run required" in refusal.stdout + refusal.stderr
    assert not runner["OUTPUT_PATH"].exists()
    optimised = subprocess.run(
        [sys.executable, "-O", str(RUNNER_PATH), "--run"], text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        timeout=2.0, check=False,
    )
    assert optimised.returncode != 0
    assert "tranche12 runner refuses optimised Python" in optimised.stderr
    assert not runner["OUTPUT_PATH"].exists()

    # Harmlessly exercise the same new-session, timeout, group-kill and reap
    # pattern without invoking GP or touching the checkpoint directory.
    sleeper = subprocess.Popen(
        ["zsh", "-c", "exec sleep 5"], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, text=True, start_new_session=True,
    )
    try:
        sleeper.communicate(timeout=0.05)
        raise AssertionError("harmless cleanup probe unexpectedly completed")
    except subprocess.TimeoutExpired:
        _stdout, _stderr, cleanup = runner["kill_and_reap"](sleeper)
    assert cleanup and sleeper.returncode is not None and sleeper.returncode < 0
    try:
        os.killpg(sleeper.pid, 0)
    except ProcessLookupError:
        pass
    else:
        raise AssertionError("harmless cleanup probe left a process group")
    for supervisor_signal in (signal.SIGTERM, signal.SIGHUP, signal.SIGALRM):
        try:
            runner["stop_handler"](supervisor_signal, None)
        except runner["SupervisorStop"] as error:
            assert str(supervisor_signal) in str(error)
        else:
            raise AssertionError("supervisor signal handler did not stop")

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print(
        "a55 tranche12 preflight: PASS "
        "(12 precommitted new cases, 60s GP/65s runner/70s supervised; not run)"
    )


if __name__ == "__main__":
    main()
