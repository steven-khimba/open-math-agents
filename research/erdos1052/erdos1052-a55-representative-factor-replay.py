#!/usr/bin/env python3
"""Verify the bounded five-component factor diagnostic artifact."""

if not __debug__:
    raise RuntimeError("representative factor replay refuses optimised Python")

from hashlib import sha256
import json
from math import prod
from pathlib import Path
from runpy import run_path
import subprocess


DIRECTORY = Path(__file__).resolve().parent
ARTIFACT_PATH = DIRECTORY / "erdos1052-a55-representative-factor-artifact.json"
ARTIFACT_SHA256 = "f8b728b7ab5e73796b700c1899fe56d1ae67b507a1f9febccd587e61bbae2fb6"
RUNNER_PATH = DIRECTORY / "erdos1052-a55-representative-factor-runner.py"
RUNNER_SHA256 = "d68f0ea09ad7d8dd44a44d05fc319d2fd5453db8925dbf7c77e886c16b67a6df"
DIAGNOSTIC_PATH = DIRECTORY / "erdos1052-a55-cyclotomic-divisor-diagnostic.py"
DIAGNOSTIC_SHA256 = "f790537ddb2ef4d250bbfeecb3a767c88ccf6dd49465d672c8d7738b1cd26c51"
UNIFORM_PATH = DIRECTORY / "erdos1052-a55-uniform-multilayer-sieve-replay.py"
UNIFORM_SHA256 = "ed960689714a178e58f4a56e5270be33d2997e0ad15c82d7f70ace41e079a293"
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
SELECTED_INDICES = (0, 16, 32, 49, 65)
ELIMINATED_KEY = (41275621, 17, 17)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    assert file_sha(ARTIFACT_PATH) == ARTIFACT_SHA256
    assert file_sha(RUNNER_PATH) == RUNNER_SHA256
    assert file_sha(DIAGNOSTIC_PATH) == DIAGNOSTIC_SHA256
    assert file_sha(UNIFORM_PATH) == UNIFORM_SHA256
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
    artifact = json.loads(ARTIFACT_PATH.read_text())
    runner = run_path(str(RUNNER_PATH))
    diagnostic = run_path(str(DIAGNOSTIC_PATH))
    uniform = run_path(str(UNIFORM_PATH))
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
    audit["gp_certify_primes"](fixed_odd)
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
                        "component": component,
                        "cofactor": cofactor,
                    })
            exponent += 1
            row *= base

    remaining = [
        record for record in records
        if record["key"] not in diagnostic["SMALL_FACTORS"]
    ]
    assert len(remaining) == 190
    assert sum(record["cofactor"].bit_length() - 1 for record in remaining) == 115219
    tranche = sorted(
        (record for record in remaining if record["cofactor"].bit_length() <= 512),
        key=lambda record: (record["cofactor"].bit_length(), record["key"]),
    )
    assert len(tranche) == 66
    selected = [tranche[index] for index in SELECTED_INDICES]

    assert artifact["schema"] == "erdos1052-a55-representative-factor-v1"
    assert tuple(artifact["selection"]["ordered_indices"]) == SELECTED_INDICES
    assert artifact["selection"]["population_count"] == len(tranche)
    assert artifact["selection"]["population"] \
        == "remaining stripped cyclotomic cofactors at most 512 bits"
    assert artifact["selection"]["method"] == "bit-length ordered quantiles"
    assert artifact["limits"] == {
        "per_component_seconds": 5.0,
        "shell_datasize_mib": 384,
        "gp_stack_mib": 256,
        "subprocesses": 5,
    }
    assert artifact["provenance"] == {
        "runner_sha256": RUNNER_SHA256,
        "runner_status": "post-run exact transcription of executed interactive heredoc",
        "working_directory": "/Users/stevenkearney/dev/lefttosolve-work/erdos1052-research",
        "python_version": "3.12.0",
        "zsh_version": "5.9 (arm64-apple-darwin25.0)",
        "gp_version": runner["EXPECTED_GP_VERSION"],
        "command": runner["command"](),
        "timeout_mechanism":
            "subprocess.run timeout=5.0; TimeoutExpired; zsh exec makes GP the direct child",
        "source_pins": {
            "diagnostic_sha256": DIAGNOSTIC_SHA256,
            "uniform_sha256": UNIFORM_SHA256,
            "saved_audit_sha256": AUDIT_SHA256,
            "saved_parent_state_id": work["state"]["id"],
        },
    }
    version = subprocess.run(
        ["gp", "--version"], text=True, capture_output=True,
        timeout=2.0, check=False,
    )
    assert version.returncode == 0
    assert runner["EXPECTED_GP_VERSION"] in version.stdout + version.stderr
    assert len(artifact["cases"]) == len(selected) == 5
    for case, record in zip(artifact["cases"], selected):
        assert tuple(case["key"]) == record["key"]
        assert case["bits"] == record["cofactor"].bit_length()
        assert case["cofactor"] == record["cofactor"]
        assert case["stderr"] == ""
        assert case["program_sha256"] == sha256(
            runner["gp_program"](record["cofactor"]).encode()
        ).hexdigest()

    timeouts = [case for case in artifact["cases"] if case["status"] == "timeout"]
    complete = [case for case in artifact["cases"] if case["status"] == "complete"]
    assert len(timeouts) == 4 and len(complete) == 1
    assert all(case["elapsed_seconds"] >= 5.0 and case["stdout"] == ""
               and "factors" not in case and case["returncode"] is None
               and case["timeout_exception"] is True for case in timeouts)
    case = complete[0]
    assert tuple(case["key"]) == ELIMINATED_KEY and case["elapsed_seconds"] < 5.0
    assert case["returncode"] == 0 and case["timeout_exception"] is False
    factors = tuple((prime, exponent) for prime, exponent in case["factors"])
    output_lines = case["stdout"].splitlines()
    assert output_lines[0] == f"ROWS {len(factors)}" and output_lines[-1] == "DONE"
    assert tuple(tuple(map(int, line.split())) for line in output_lines[1:-1]) == factors
    audit["gp_certify_primes"](prime for prime, _exponent in factors)
    assert prod(prime**exponent for prime, exponent in factors) == case["cofactor"]
    base, _exponent, half_order = ELIMINATED_KEY
    assert all(exponent == 1 for _prime, exponent in factors)
    assert all(uniform["has_exact_order"](base, prime, half_order)
               for prime, _exponent in factors)

    interval_hits = []
    for prime, _exponent in factors:
        power = diagnostic["interval_power"](prime, row_min, row_max)
        if power is not None:
            interval_hits.append((prime, power))
    assert interval_hits == [(11848729, (17, 11848729**17))]
    cursor_inputs = module.v3.core.cursor.candidate_inputs(**arguments)
    allowed = tuple(sorted(module.v3.core.cursor._allowed(cursor_inputs).items()))
    assert len(allowed) == 31
    candidate_row = interval_hits[0][1][1]
    smooth_remainder, smooth_factors = uniform["smooth_factorisation"](
        (candidate_row + 1) // 2, allowed
    )
    assert smooth_factors == () and smooth_remainder.bit_length() == 399

    final = [record for record in remaining if record["key"] != ELIMINATED_KEY]
    assert len(final) == artifact["summary"]["remaining_components"] == 189
    assert row_max < 3 * row_min
    assert all(record["component"] < row_min**3 for record in final)
    assert sum(record["cofactor"].bit_length() - 1 for record in final) \
        == artifact["summary"]["candidate_prime_power_bound"] == 114815
    assert 2 * len(final) == artifact["summary"]["candidate_prime_row_bound"] == 378
    assert sum(record["cofactor"].bit_length() <= 512 for record in final) \
        == artifact["summary"]["remaining_at_most_512_bits"] == 65
    assert artifact["summary"]["complete"] == 1
    assert artifact["summary"]["timeout"] == 4
    assert artifact["summary"]["error"] == 0
    assert artifact["summary"]["newly_eliminated_keys"] == [list(ELIMINATED_KEY)]
    assert artifact["scope"] == {
        "saved_state_mutated": False,
        "timeouts_are_unknown": True,
        "full_tranche_run": False,
    }

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print(
        "a55 representative factor replay: PASS "
        "(1 complete/eliminated, 4 timeout/unknown; "
        "189 remain, bounds 114815 and 378)"
    )


if __name__ == "__main__":
    main()
