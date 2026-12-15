#!/usr/bin/env python3
"""Proof-certify prime stripped cofactors among the 189 a55 components."""

if not __debug__:
    raise RuntimeError("prime cofactor sieve refuses optimised Python")

from hashlib import sha256
from math import prod
from pathlib import Path
from runpy import run_path
import subprocess


DIRECTORY = Path(__file__).resolve().parent
REPRESENTATIVE_PATH = DIRECTORY / "erdos1052-a55-representative-factor-replay.py"
REPRESENTATIVE_SHA256 = "447b60d915a21e2f3289308dc8c7f305eaac180fb46fb3604b1f674e19b85f40"
DIAGNOSTIC_PATH = DIRECTORY / "erdos1052-a55-cyclotomic-divisor-diagnostic.py"
DIAGNOSTIC_SHA256 = "f790537ddb2ef4d250bbfeecb3a767c88ccf6dd49465d672c8d7738b1cd26c51"
UNIFORM_PATH = DIRECTORY / "erdos1052-a55-uniform-multilayer-sieve-replay.py"
UNIFORM_SHA256 = "ed960689714a178e58f4a56e5270be33d2997e0ad15c82d7f70ace41e079a293"
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"

PRIME_COFACTORS = {
    (3, 446, 446):
        62528729569265336728585639569860334038433942216362071059812536379719010172830381925200980058081908890187681487361609533009971860382370688342606300430813007209688437799918532178192529754859147522007760069622884793,
    (11, 194, 194):
        87866047329168847122508566560656751008996328245600767712641399035484443518048657891083296197271851959363881767467079186139987944724167607171255918878563448212572368475814142074172455482352477420447361,
    (227, 62, 62):
        6163596100149841540431361485287072869944866510461632411550560664771965820214459723294858595121445722254372293824500329006480942471268417397,
    (25391, 32, 32):
        445372891863407956297659219343685131797185093677216984237591081557183971457567352962756953889192013413755417407262339051919697505561344247041,
}
EXPECTED = {
    "initial_components": 189,
    "initial_at_most_512_bits": 65,
    "initial_prime_power_bound": 114815,
    "initial_prime_row_bound": 378,
    "eliminated_components": 4,
    "final_components": 185,
    "final_at_most_512_bits": 63,
    "final_prime_power_bound": 112520,
    "final_prime_row_bound": 370,
}


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def probable_prime_indices(values):
    """Use PARI's deterministic-for-this-input screening only for selection."""
    assert values and len(values) <= 256
    program = "v=[" + ",".join(map(str, values)) + "];" \
        "for(i=1,#v,if(ispseudoprime(v[i]),print(i)))\n"
    result = subprocess.run(
        ["gp", "-q", "-f", "-s", "256M"], input=program, text=True,
        capture_output=True, timeout=30.0, check=False,
    )
    assert result.returncode == 0 and result.stderr == ""
    return tuple(int(line) - 1 for line in result.stdout.splitlines())


def main():
    assert file_sha(REPRESENTATIVE_PATH) == REPRESENTATIVE_SHA256
    assert file_sha(DIAGNOSTIC_PATH) == DIAGNOSTIC_SHA256
    assert file_sha(UNIFORM_PATH) == UNIFORM_SHA256
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
    representative = run_path(str(REPRESENTATIVE_PATH))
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
    row_min, row_max = arguments["minimum"], arguments["maximum"]
    row_bound = (2**18 - 1) * residual.denominator * (row_max + 1)
    cursor_inputs = module.v3.core.cursor.candidate_inputs(**arguments)
    allowed = tuple(sorted(module.v3.core.cursor._allowed(cursor_inputs).items()))
    assert len(allowed) == 31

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
                    cofactor, removed_fixed = diagnostic["strip"](
                        component, unavailable
                    )
                    cofactor, removed_shared = diagnostic["strip"](
                        cofactor, diagnostic["SHARED_PRIMES"]
                    )
                    records.append({
                        "key": key,
                        "component": component,
                        "cofactor": cofactor,
                        "removed_fixed": removed_fixed,
                        "removed_shared": removed_shared,
                    })
            exponent += 1
            row *= base

    remaining = [
        record for record in records
        if record["key"] not in diagnostic["SMALL_FACTORS"]
        and record["key"] != representative["ELIMINATED_KEY"]
    ]
    assert len(remaining) == EXPECTED["initial_components"]
    assert sum(record["cofactor"].bit_length() - 1 for record in remaining) \
        == EXPECTED["initial_prime_power_bound"]
    assert 2 * len(remaining) == EXPECTED["initial_prime_row_bound"]
    assert sum(record["cofactor"].bit_length() <= 512 for record in remaining) \
        == EXPECTED["initial_at_most_512_bits"]

    # The pseudoprime pass chooses candidates but proves nothing about the
    # others.  Every selected candidate is then independently proof-certified.
    indices = probable_prime_indices([record["cofactor"] for record in remaining])
    selected = {remaining[index]["key"]: remaining[index]["cofactor"]
                for index in indices}
    assert selected == PRIME_COFACTORS
    audit["gp_certify_primes"](PRIME_COFACTORS.values())
    removed_shared_primes = {
        prime
        for record in remaining if record["key"] in PRIME_COFACTORS
        for prime, _exponent in record["removed_shared"]
    }
    if removed_shared_primes:
        audit["gp_certify_primes"](removed_shared_primes)

    eliminated = []
    for record in remaining:
        if record["key"] not in PRIME_COFACTORS:
            continue
        assert record["cofactor"] == PRIME_COFACTORS[record["key"]]
        assert record["cofactor"] > row_max
        # Fixed factors cannot be the new base.  Every shared factor was
        # already certified and excluded by the predecessor-smoothness test.
        assert all(prime in unavailable for prime, _ in record["removed_fixed"])
        assert all(prime in diagnostic["SHARED_PRIMES"]
                   for prime, _ in record["removed_shared"])
        assert record["component"] == record["cofactor"] * prod(
            prime**exponent
            for prime, exponent in record["removed_fixed"] + record["removed_shared"]
        )
        for prime, _exponent in record["removed_shared"]:
            power = diagnostic["interval_power"](prime, row_min, row_max)
            if power is None:
                continue
            _parent_exponent, candidate_row = power
            smooth_remainder, _smooth_factors = uniform["smooth_factorisation"](
                (candidate_row + 1) // 2, allowed
            )
            assert smooth_remainder > 1
        eliminated.append(record)
    assert len(eliminated) == EXPECTED["eliminated_components"]

    final = [record for record in remaining if record not in eliminated]
    assert len(final) == EXPECTED["final_components"]
    assert sum(record["cofactor"].bit_length() - 1 for record in final) \
        == EXPECTED["final_prime_power_bound"]
    assert 2 * len(final) == EXPECTED["final_prime_row_bound"]
    assert sum(record["cofactor"].bit_length() <= 512 for record in final) \
        == EXPECTED["final_at_most_512_bits"]

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print(
        "a55 prime cofactor sieve: PASS "
        "(4 records eliminated without factorisation; "
        "185 remain, bounds 112520 and 370)"
    )


if __name__ == "__main__":
    main()
