#!/usr/bin/env python3
"""Read-only qualification preflight for the disjoint low12 tranche."""

if not __debug__:
    raise RuntimeError("low12 preflight refuses optimised Python")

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
PLAN_PATH = DIRECTORY / "erdos1052-a55-low12-plan.json"
PLAN_SHA256 = "f981951b9c0072fcce7217b4cd2fa03bf56c042b507c86a033f0fd349aca71b8"
RUNNER_PATH = DIRECTORY / "erdos1052-a55-low12-runner.py"
RUNNER_SHA256 = "844e5855d04a8b64605ef2ded8106531116e09a1efc47991c3460ed0e30226c0"
UNION_PATH = DIRECTORY / "erdos1052-a55-cyclotomic-union-replay.py"
UNION_SHA256 = "d3a67584e4a0a435fc4c2437cd4264a9a625b978395d35b510bc4e2bf598cbe6"
DIAGNOSTIC_PATH = DIRECTORY / "erdos1052-a55-cyclotomic-divisor-diagnostic.py"
DIAGNOSTIC_SHA256 = "f790537ddb2ef4d250bbfeecb3a767c88ccf6dd49465d672c8d7738b1cd26c51"
UNIFORM_PATH = DIRECTORY / "erdos1052-a55-uniform-multilayer-sieve-replay.py"
UNIFORM_SHA256 = "ed960689714a178e58f4a56e5270be33d2997e0ad15c82d7f70ace41e079a293"
REPRESENTATIVE_PATH = DIRECTORY / "erdos1052-a55-representative-factor-artifact.json"
REPRESENTATIVE_SHA256 = "f8b728b7ab5e73796b700c1899fe56d1ae67b507a1f9febccd587e61bbae2fb6"
PRIME_PATH = DIRECTORY / "erdos1052-a55-prime-cofactor-sieve.py"
PRIME_SHA256 = "d04986b1d943768ed1c7eed2d1e17f77f5666bcdee73ba82f3b0b0f0f3a80915"
PRIOR_PLAN_PATH = DIRECTORY / "erdos1052-a55-tranche12-plan.json"
PRIOR_PLAN_SHA256 = "fd960d9b21a889ac354c39eb170e3c9f30a970529ee5a20450e7f9369f5c7956"
PRIOR_REPLAY_PATH = DIRECTORY / "erdos1052-a55-tranche12-results-replay.py"
PRIOR_REPLAY_SHA256 = "29d8b207130ca3b0d5aec81309ad9df5da88d59c44cf18bd222f07aed3a64dde"
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
SELECTION_INDICES = tuple(range(12))


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    pins = {
        PLAN_PATH: PLAN_SHA256, RUNNER_PATH: RUNNER_SHA256,
        UNION_PATH: UNION_SHA256, DIAGNOSTIC_PATH: DIAGNOSTIC_SHA256,
        UNIFORM_PATH: UNIFORM_SHA256, REPRESENTATIVE_PATH: REPRESENTATIVE_SHA256,
        PRIME_PATH: PRIME_SHA256, PRIOR_PLAN_PATH: PRIOR_PLAN_SHA256,
        PRIOR_REPLAY_PATH: PRIOR_REPLAY_SHA256, AUDIT_PATH: AUDIT_SHA256,
    }
    assert {path: file_sha(path) for path in pins} == pins
    plan = json.loads(PLAN_PATH.read_text())
    runner_wrapper = run_path(str(RUNNER_PATH))
    runner = runner_wrapper["implementation"]
    union = run_path(str(UNION_PATH))
    diagnostic = run_path(str(DIAGNOSTIC_PATH))
    uniform = run_path(str(UNIFORM_PATH))
    representative = json.loads(REPRESENTATIVE_PATH.read_text())
    prime = run_path(str(PRIME_PATH))
    prior_plan = json.loads(PRIOR_PLAN_PATH.read_text())
    prior = run_path(str(PRIOR_REPLAY_PATH))
    audit = run_path(str(AUDIT_PATH))
    before_pins = {path: file_sha(path) for path in audit["PINS"]}
    assert before_pins == audit["PINS"]
    before_bundle = audit["snapshot_bundle"](audit["BRANCH_ROOT"])

    # Replay the current aggregate certificate before deriving a new tranche.
    # It validates recorded rows only and launches no factorisation.
    union["main"]()
    module = audit["load_branch_module"]()
    branch, origin, store_manifest, state = audit["replay_head"](module)
    cache_path = audit["LIVE_ROOT"] / "cache.json"
    audit["validate_expected_head"](
        module, branch, origin, store_manifest, file_sha(cache_path)
    )
    work = state["work"][0]
    arguments = module.v3.core.decode_spec(work)
    residual = module.v3.core.decode_fraction(work["state"]["residual"])
    support = {prime_base for prime_base, _ in map(tuple, work["acceptance"]["required"])}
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
                    cofactor, _fixed = diagnostic["strip"](component, unavailable)
                    cofactor, _shared = diagnostic["strip"](
                        cofactor, diagnostic["SHARED_PRIMES"]
                    )
                    records.append({
                        "key": (base, exponent, half_order), "cofactor": cofactor,
                    })
            exponent += 1
            row *= base

    previous_complete = tuple(
        representative["summary"]["newly_eliminated_keys"][0]
    )
    baseline = [
        record for record in records
        if record["key"] not in diagnostic["SMALL_FACTORS"]
        and record["key"] != previous_complete
    ]
    eliminated = set(prime["PRIME_COFACTORS"]) | set(prior["EXPECTED_ELIMINATED"])
    final = [record for record in baseline if record["key"] not in eliminated]
    assert len(baseline) == 189 and len(final) == 180
    assert len({record["key"] for record in final}) == len(final)
    assert sum(record["cofactor"].bit_length() <= 512 for record in final) == 58
    assert sum(record["cofactor"].bit_length() - 1 for record in final) == 110507

    attempted = {tuple(case["key"]) for case in representative["cases"]}
    attempted |= {tuple(case["key"]) for case in prior_plan["cases"]}
    assert len(attempted) == 17
    eligible = sorted(
        (
            record for record in final
            if record["cofactor"].bit_length() <= 512
            and record["key"] not in attempted
        ),
        key=lambda record: (record["cofactor"].bit_length(), record["key"]),
    )
    assert len(eligible) == 48
    selected = [eligible[index] for index in SELECTION_INDICES]
    assert len({record["key"] for record in selected}) == len(selected)
    assert not ({record["key"] for record in selected} & attempted)
    assert not ({record["key"] for record in selected} & eliminated)

    assert plan["schema"] == "erdos1052-a55-cyclotomic-low12-plan-v1"
    assert plan["scope"] == "precommitted-not-run"
    assert plan["source_pins"] == {
        "union_replay_sha256": UNION_SHA256,
        "diagnostic_sha256": DIAGNOSTIC_SHA256,
        "uniform_sha256": UNIFORM_SHA256,
        "representative_artifact_sha256": REPRESENTATIVE_SHA256,
        "prior_tranche_plan_sha256": PRIOR_PLAN_SHA256,
        "prior_tranche_replay_sha256": PRIOR_REPLAY_SHA256,
        "saved_parent_state_id": work["state"]["id"],
    }
    assert plan["population"] == {
        "union_unresolved_components": 180,
        "union_unresolved_at_most_512_bits": 58,
        "all_prior_attempted_keys": 17,
        "eligible_never_attempted_at_most_512_bits": 48,
        "selection_indices": list(SELECTION_INDICES),
        "order": "cofactor bit length then key",
        "method": "the twelve smallest surviving never-attempted cofactors",
    }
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
    assert limits == {
        "case_count": 12, "per_component_seconds": 5.0,
        "maximum_total_gp_seconds": 60.0,
        "maximum_runner_wall_seconds": 65.0,
        "maximum_supervised_wall_seconds": 70.0,
        "shell_datasize_mib": 384, "gp_stack_mib": 256,
        "minimum_free_bytes": 2147483648,
        "maximum_checkpoint_bytes": 1048576,
        "maximum_total_output_bytes": 4194304,
        "process_cleanup": "new session plus kill process group and wait on timeout",
        "checkpoint": "atomic canonical JSON after every case",
    }
    assert shutil.disk_usage(DIRECTORY).free >= \
        limits["minimum_free_bytes"] + limits["maximum_total_output_bytes"]
    assert plan["status"] == {
        "audit_required": True, "qualification_pending": True,
        "factor_processes_started": 0,
    }
    assert runner["PLAN_SHA256"] == PLAN_SHA256
    assert runner["PLAN_PATH"] == PLAN_PATH
    assert runner["OUTPUT_PATH"] == DIRECTORY / "checkpoints" / \
        "a55-cyclotomic-low12-v1"
    assert runner["MAX_ATOMIC_BYTES"] == limits["maximum_checkpoint_bytes"]
    assert runner["MAX_TOTAL_OUTPUT_BYTES"] == limits["maximum_total_output_bytes"]
    assert not runner["OUTPUT_PATH"].exists()

    # Exercise durable-write recovery and cleanup paths without invoking GP.
    with tempfile.TemporaryDirectory(prefix="a55-low12-preflight-") as temporary:
        root = Path(temporary)
        target, stale = root / "case.json", root / "case.json.tmp"
        value = {"schema": "harmless-stale-temp-selftest", "value": 1}
        stale.write_bytes(runner["canonical_bytes"](value))
        assert runner["recover_validated_temp"](stale, target, value)
        assert json.loads(target.read_text()) == value and not stale.exists()
        malformed = root / "malformed.json.tmp"
        malformed.write_bytes(b"{\"truncated\":")
        assert not runner["recover_validated_temp"](
            malformed, root / "malformed.json", value
        )
        assert not malformed.exists()

    refusal = subprocess.run(
        [sys.executable, str(RUNNER_PATH)], text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        timeout=2.0, check=False,
    )
    assert refusal.returncode != 0
    assert "explicit --run required" in refusal.stdout + refusal.stderr
    optimised = subprocess.run(
        [sys.executable, "-O", str(RUNNER_PATH), "--run"], text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        timeout=2.0, check=False,
    )
    assert optimised.returncode != 0
    assert "low12 runner refuses optimised Python" in optimised.stderr
    assert not runner["OUTPUT_PATH"].exists()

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
        "a55 low12 preflight: PASS "
        "(12 smallest disjoint cases; 60s GP/65s runner/70s alarm; not run)"
    )


if __name__ == "__main__":
    main()
