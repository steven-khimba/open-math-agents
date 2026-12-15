#!/usr/bin/env python3
"""Proof replay for the audited 12-case bounded cyclotomic tranche.

This never reruns factorisation.  It pins and validates the checkpointed output,
proof-certifies every returned factor with PARI ``isprime``, and replays the
order, interval, smoothness, and global counting arguments from the saved a55
parent state.
"""

if not __debug__:
    raise RuntimeError("tranche12 results replay refuses optimised Python")

from hashlib import sha256
import json
from math import prod
from pathlib import Path
from runpy import run_path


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
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
OUTPUT_PATH = DIRECTORY / "checkpoints" / "a55-cyclotomic-tranche12-v1"
OUTPUT_SHAS = {
    "case-000.json": "a8e3c80c6aa8e2c6eaed9c9dcb64c2873920d499dccae4d850c28d5cfbef76e7",
    "case-001.json": "fd1b7911e7a5fe8e1f268387a137b1768556dc85ee506c46a17f06c4504d3c27",
    "case-002.json": "236094bf81a823c16df8eaa8895a32c7d64f66bb33c598b69656c0783a80ac17",
    "case-003.json": "815db15417a8c7f69fd69bb5773a1dde4e2141c820d02281a07ae8e46760cec3",
    "case-004.json": "a3182700a8dbc3d4c60a25cc9b9ccaf595436932f1361c5670afc5680a3cba06",
    "case-005.json": "0bb83af248d28466754be77a34db5ee642bc99c43a3ec8557b944e36bba45d43",
    "case-006.json": "6757d7fe9ba2e1128d74b917574580e564eec6605edd78526701abb0cd20aa55",
    "case-007.json": "e0a4496a4acdd1b8e2ef63441d66f19d64a8cfe9654156ed9d553aae81bafdff",
    "case-008.json": "6fe320a3ae66f68e7b9f20d1665fb7b4b92b7565020434e43bc8420a8e164535",
    "case-009.json": "283887a4c01284fb29026d088cb5b1499cd4c3e339701ef7c52481a15ada65f9",
    "case-010.json": "0ff5469083340965471c26eee208004c03598f304eb2a0e5d345ad90a4aab14c",
    "case-011.json": "154d1bb9f1c4057e9788e29afffcd2c7e7f421bf3e8c685de92da525f4edd6b8",
    "checkpoint.json": "380075837e557271cf6dd35a87e04f4b34a1ae4df153770e7665fd9c09ee48b3",
    "run.json": "33dfd91de0027085986716d38293f7308403548f8f9aa44b6818338736152641",
}
EXPECTED_ELIMINATED = {
    (5393, 39, 39),
    (41275621, 16, 16),
    (683, 46, 46),
    (29, 89, 89),
    (25391, 32, 32),
    (11, 152, 152),
}
EXPECTED_INTERVAL_HIT = (1077214649569, 10)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    assert file_sha(PLAN_PATH) == PLAN_SHA256
    assert file_sha(RUNNER_PATH) == RUNNER_SHA256
    assert file_sha(DIAGNOSTIC_PATH) == DIAGNOSTIC_SHA256
    assert file_sha(UNIFORM_PATH) == UNIFORM_SHA256
    assert file_sha(REPRESENTATIVE_PATH) == REPRESENTATIVE_SHA256
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
    assert {path.name for path in OUTPUT_PATH.iterdir()} == set(OUTPUT_SHAS)
    assert {name: file_sha(OUTPUT_PATH / name) for name in OUTPUT_SHAS} \
        == OUTPUT_SHAS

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
                        "component": component,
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
    assert sum(record["cofactor"].bit_length() - 1 for record in remaining) == 114815
    assert sum(record["cofactor"].bit_length() <= 512 for record in remaining) == 65

    run = json.loads((OUTPUT_PATH / "run.json").read_text())
    assert run["schema"] == "erdos1052-a55-cyclotomic-tranche12-run-v1"
    assert run["plan_sha256"] == PLAN_SHA256
    assert run["runner_sha256"] == RUNNER_SHA256
    assert run["limits"] == plan["limits"]
    assert run["command"] == runner["command"](plan)
    assert run["gp_version"] == runner["EXPECTED_GP_VERSION"]
    checkpoint = json.loads((OUTPUT_PATH / "checkpoint.json").read_text())
    assert checkpoint == {
        "schema": "erdos1052-a55-cyclotomic-tranche12-checkpoint-v1",
        "plan_sha256": PLAN_SHA256,
        "completed_sequences": list(range(12)),
        "counts": {"complete": 6, "error": 0, "timeout": 6},
        "remaining_sequences": [],
    }
    assert sum((OUTPUT_PATH / name).stat().st_size for name in OUTPUT_SHAS) \
        <= plan["limits"]["maximum_total_output_bytes"]

    factors_to_certify = set()
    complete = []
    timeouts = []
    for case in plan["cases"]:
        record = json.loads(
            (OUTPUT_PATH / f"case-{case['sequence']:03d}.json").read_text()
        )
        runner["validate_record"](record, case, plan)
        if record["status"] == "complete":
            complete.append((case, record))
            factors_to_certify.update(prime for prime, _exponent in record["factors"])
            assert record["elapsed_seconds"] < plan["limits"]["per_component_seconds"]
        else:
            assert record["status"] == "timeout"
            timeouts.append((case, record))
            assert record["timeout_seconds"] \
                == plan["limits"]["per_component_seconds"] == 5.0
            assert record["elapsed_seconds"] >= plan["limits"]["per_component_seconds"]
            assert record["stdout"] == "" and record["stderr"] == ""
    assert len(complete) == len(timeouts) == 6
    audit["gp_certify_primes"](factors_to_certify | fixed_odd)

    cursor_inputs = module.v3.core.cursor.candidate_inputs(**arguments)
    allowed = tuple(sorted(module.v3.core.cursor._allowed(cursor_inputs).items()))
    assert len(allowed) == 31
    eliminated = set()
    interval_hits = []
    by_key = {record["key"]: record for record in remaining}
    for case, result in complete:
        key = tuple(case["key"])
        source = by_key[key]
        factors = tuple(map(tuple, result["factors"]))
        assert prod(prime**exponent for prime, exponent in factors) \
            == case["cofactor"] == source["cofactor"]
        base, _exponent, half_order = key
        assert all(prime not in unavailable for prime, _factor_exponent in factors)
        assert all(
            uniform["has_exact_order"](base, prime, half_order)
            for prime, _factor_exponent in factors
        )
        possible = []
        for prime, _factor_exponent in factors:
            power = diagnostic["interval_power"](prime, row_min, row_max)
            if power is None:
                continue
            exponent, candidate_row = power
            remainder, smooth = uniform["smooth_factorisation"](
                (candidate_row + 1) // 2, allowed
            )
            possible.append((prime, exponent, remainder, smooth))
            interval_hits.append((key, prime, exponent, remainder, smooth))
        assert not possible or all(hit[2] > 1 for hit in possible)
        eliminated.add(key)

    assert eliminated == EXPECTED_ELIMINATED
    assert len(interval_hits) == 1
    hit_key, hit_prime, hit_exponent, hit_remainder, hit_smooth = interval_hits[0]
    assert hit_key == (11, 152, 152)
    assert (hit_prime, hit_exponent) == EXPECTED_INTERVAL_HIT
    assert hit_smooth == () and hit_remainder > 1

    final = [record for record in remaining if record["key"] not in eliminated]
    assert len(final) == 183
    assert row_max < 3 * row_min
    assert all(record["component"] < row_min**3 for record in final)
    assert sum(record["cofactor"].bit_length() - 1 for record in final) == 112335
    assert sum(record["cofactor"].bit_length() <= 512 for record in final) == 59
    assert 2 * len(final) == 366

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print(
        "a55 tranche12 results replay: PASS "
        "(6 complete/eliminated, 6 timeout/unknown; "
        "183 remain, bounds 112335 and 366)"
    )


if __name__ == "__main__":
    main()
