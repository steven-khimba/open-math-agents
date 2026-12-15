#!/usr/bin/env python3
"""Aggregate the pinned prime-cofactor and tranche12 a55 certificates."""

if not __debug__:
    raise RuntimeError("cyclotomic union replay refuses optimised Python")

from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
PRIME_PATH = DIRECTORY / "erdos1052-a55-prime-cofactor-sieve.py"
PRIME_SHA256 = "d04986b1d943768ed1c7eed2d1e17f77f5666bcdee73ba82f3b0b0f0f3a80915"
TRANCHE_PATH = DIRECTORY / "erdos1052-a55-tranche12-results-replay.py"
TRANCHE_SHA256 = "29d8b207130ca3b0d5aec81309ad9df5da88d59c44cf18bd222f07aed3a64dde"
DIAGNOSTIC_PATH = DIRECTORY / "erdos1052-a55-cyclotomic-divisor-diagnostic.py"
DIAGNOSTIC_SHA256 = "f790537ddb2ef4d250bbfeecb3a767c88ccf6dd49465d672c8d7738b1cd26c51"
UNIFORM_PATH = DIRECTORY / "erdos1052-a55-uniform-multilayer-sieve-replay.py"
UNIFORM_SHA256 = "ed960689714a178e58f4a56e5270be33d2997e0ad15c82d7f70ace41e079a293"
REPRESENTATIVE_PATH = DIRECTORY / "erdos1052-a55-representative-factor-artifact.json"
REPRESENTATIVE_SHA256 = "f8b728b7ab5e73796b700c1899fe56d1ae67b507a1f9febccd587e61bbae2fb6"
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"

EXPECTED_OVERLAP = {(25391, 32, 32)}
EXPECTED = {
    "baseline_components": 189,
    "baseline_at_most_512_bits": 65,
    "baseline_prime_power_bound": 114815,
    "prime_keys": 4,
    "tranche_keys": 6,
    "union_keys": 9,
    "final_components": 180,
    "final_at_most_512_bits": 58,
    "final_prime_power_bound": 110507,
    "final_prime_row_bound": 360,
}


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    assert file_sha(PRIME_PATH) == PRIME_SHA256
    assert file_sha(TRANCHE_PATH) == TRANCHE_SHA256
    assert file_sha(DIAGNOSTIC_PATH) == DIAGNOSTIC_SHA256
    assert file_sha(UNIFORM_PATH) == UNIFORM_SHA256
    assert file_sha(REPRESENTATIVE_PATH) == REPRESENTATIVE_SHA256
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256

    prime = run_path(str(PRIME_PATH))
    tranche = run_path(str(TRANCHE_PATH))
    diagnostic = run_path(str(DIAGNOSTIC_PATH))
    uniform = run_path(str(UNIFORM_PATH))
    representative = json.loads(REPRESENTATIVE_PATH.read_text())
    audit = run_path(str(AUDIT_PATH))

    # Execute both independent proof replays.  The tranche replay validates
    # only already-recorded factor rows and never launches factorisation.
    prime["main"]()
    tranche["main"]()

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
    support = {value for value, _ in map(tuple, work["acceptance"]["required"])}
    fixed_odd = set(work["state"]["bases"]) | support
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
                    key = (base, exponent, missing[0])
                    component = diagnostic["cyclotomic_value"](base, missing[0])
                    cofactor, _fixed = diagnostic["strip"](
                        component, fixed_odd | {2}
                    )
                    cofactor, _shared = diagnostic["strip"](
                        cofactor, diagnostic["SHARED_PRIMES"]
                    )
                    records.append({
                        "key": key,
                        "component": component,
                        "cofactor": cofactor,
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
    assert len(baseline) == EXPECTED["baseline_components"]
    assert sum(record["cofactor"].bit_length() - 1 for record in baseline) \
        == EXPECTED["baseline_prime_power_bound"]
    assert sum(record["cofactor"].bit_length() <= 512 for record in baseline) \
        == EXPECTED["baseline_at_most_512_bits"]
    assert 2 * len(baseline) == 378

    baseline_keys = {record["key"] for record in baseline}
    assert len(baseline_keys) == len(baseline)
    prime_keys = set(prime["PRIME_COFACTORS"])
    tranche_keys = set(tranche["EXPECTED_ELIMINATED"])
    assert len(prime_keys) == EXPECTED["prime_keys"]
    assert len(tranche_keys) == EXPECTED["tranche_keys"]
    assert prime_keys <= baseline_keys and tranche_keys <= baseline_keys
    assert prime_keys & tranche_keys == EXPECTED_OVERLAP
    union = prime_keys | tranche_keys
    assert len(union) == EXPECTED["union_keys"]

    final = [record for record in baseline if record["key"] not in union]
    assert len(final) == EXPECTED["final_components"]
    assert sum(record["cofactor"].bit_length() <= 512 for record in final) \
        == EXPECTED["final_at_most_512_bits"]
    assert sum(record["cofactor"].bit_length() - 1 for record in final) \
        == EXPECTED["final_prime_power_bound"]
    assert row_max < 3 * row_min
    assert all(record["component"] < row_min**3 for record in final)
    assert 2 * len(final) == EXPECTED["final_prime_row_bound"]

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print(
        "a55 cyclotomic union replay: PASS "
        "(4 + 6 certificates, one-key overlap, 9-key union; "
        "180 remain, 58 <=512 bits, bounds 110507 and 360)"
    )


if __name__ == "__main__":
    main()
