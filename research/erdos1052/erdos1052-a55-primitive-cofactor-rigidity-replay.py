#!/usr/bin/env python3
"""Non-factorisation prime-power rigidity sieve for the a55 cyclotomic union."""

if not __debug__:
    raise RuntimeError("primitive cofactor rigidity replay refuses optimised Python")

from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
UNION_PATH = DIRECTORY / "erdos1052-a55-cyclotomic-union-replay.py"
UNION_SHA256 = "d3a67584e4a0a435fc4c2437cd4264a9a625b978395d35b510bc4e2bf598cbe6"
EXPECTED_STATE_ID = "b721430ba19a0990c80f2a4fa610047dea66254ea2b1df7327f02ac49a9aea53"
EXPECTED_CURSOR_DIGEST = "e4416f7070ddfe69463fa8e1a222d9324762f8c502b3259fb879d367fd215843"
EXPECTED_SAVED_WORK_ITEMS = 193
REPRESENTATIVE_REPLAY_PATH = DIRECTORY / "erdos1052-a55-representative-factor-replay.py"
REPRESENTATIVE_REPLAY_SHA256 = (
    "447b60d915a21e2f3289308dc8c7f305eaac180fb46fb3604b1f674e19b85f40"
)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def prime_divisors(value):
    result = []
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            result.append(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        result.append(value)
    return tuple(result)


def primes_through(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    if limit >= 0:
        sieve[0] = 0
    if limit >= 1:
        sieve[1] = 0
    for prime in range(2, int(limit**0.5) + 1):
        if sieve[prime]:
            sieve[prime * prime:limit + 1:prime] = b"\x00" * (
                (limit - prime * prime) // prime + 1
            )
    return tuple(index for index, flag in enumerate(sieve) if flag)


def floor_nth_root(value, exponent):
    """Exact floor(value**(1/exponent)), with checked integer invariants."""
    assert value >= 2 and exponent >= 2
    low = 1
    high = 1 << ((value.bit_length() + exponent - 1) // exponent)
    assert low**exponent <= value < high**exponent
    while high - low > 1:
        middle = (low + high) // 2
        if middle**exponent <= value:
            low = middle
        else:
            high = middle
    assert low**exponent <= value < (low + 1)**exponent
    return low


def strong_composite_witness(value, maximum_base=1000):
    """Find a checked gcd or strong probable-prime witness."""
    assert value > 2 and value % 2 == 1
    odd_part = value - 1
    twos = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        twos += 1
    assert value - 1 == odd_part * 2**twos and odd_part % 2 == 1
    for base in range(2, min(value - 1, maximum_base + 1)):
        common = gcd(base, value)
        if common > 1:
            assert common < value and value % common == 0
            return ("gcd", base, common)
        residue = pow(base, odd_part, value)
        residues = [residue]
        for _step in range(1, twos):
            residue = residue * residue % value
            residues.append(residue)
        if residues[0] != 1 and all(item != value - 1 for item in residues):
            # Every odd prime passes this strong probable-prime test.  The
            # displayed modular chain is therefore an exact compositeness
            # witness, without finding a factor.
            assert residues[0] == pow(base, odd_part, value)
            assert all(
                residues[index] == residues[index - 1]**2 % value
                for index in range(1, len(residues))
            )
            return ("strong", base, tuple(residues))
    raise AssertionError("no bounded compositeness witness found")


def main():
    assert file_sha(UNION_PATH) == UNION_SHA256
    assert file_sha(REPRESENTATIVE_REPLAY_PATH) == REPRESENTATIVE_REPLAY_SHA256
    union = run_path(str(UNION_PATH))
    diagnostic = run_path(str(union["DIAGNOSTIC_PATH"]))
    uniform = run_path(str(union["UNIFORM_PATH"]))
    representative_replay = run_path(str(REPRESENTATIVE_REPLAY_PATH))
    representative = __import__("json").loads(union["REPRESENTATIVE_PATH"].read_text())
    prime = run_path(str(union["PRIME_PATH"]))
    tranche = run_path(str(union["TRANCHE_PATH"]))
    audit = run_path(str(union["AUDIT_PATH"]))

    # Execute every predecessor proof needed to compose a closure of this one
    # saved parent, rather than merely importing its constants.
    uniform["main"]()
    diagnostic["main"]()
    representative_replay["main"]()
    union["main"]()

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
    assert len(state["work"]) == EXPECTED_SAVED_WORK_ITEMS
    assert work["kind"] == "candidate_continuation"
    assert work["state"]["id"] == EXPECTED_STATE_ID
    assert work["cursor"]["digest"] == EXPECTED_CURSOR_DIGEST
    arguments = module.v3.core.decode_spec(work)
    residual = module.v3.core.decode_fraction(work["state"]["residual"])
    support = {prime for prime, _ in map(tuple, work["acceptance"]["required"])}
    fixed_odd = set(work["state"]["bases"]) | support
    row_min, row_max = arguments["minimum"], arguments["maximum"]
    row_bound = (2**18 - 1) * residual.denominator * (row_max + 1)

    # The replayed work item is already in its unconsumed smooth1 suffix.  It
    # has exactly one optional row/cost slot, so smooth2 is unavailable and a
    # terminal smooth1 vector ends this candidate cursor.
    cursor_module = module.v3.core.cursor
    cursor_inputs = cursor_module.candidate_inputs(**arguments)
    cursor_module.validate(work["cursor"], "candidate_rows", cursor_inputs)
    assert work["cursor"]["position"]["phase"] == "smooth1"
    assert work["cursor"]["position"]["cost"] == 1
    assert arguments["budget"] - len(arguments["required"]) == 1
    assert arguments["row_limit"] - len(arguments["required"]) == 1
    assert cursor_inputs["repeated_only"] is False
    terminal_cursor = cursor_module.envelope(
        "candidate_rows", cursor_inputs,
        {"phase": "smooth1", "smooth": None, "cost": 1},
    )
    assert cursor_module.next_candidate(terminal_cursor, **arguments) == (None, None)
    records = []
    for source in sorted(support):
        row, exponent = source * source, 2
        while row <= row_bound:
            if row > row_min and module.v3.core.GENERIC["dyadic_cost"](row) == 1:
                layers = tuple(
                    divisor for divisor in uniform["divisors"](exponent)
                    if divisor >= 2 and (exponent // divisor) % 2 == 1
                )
                missing = tuple(
                    divisor for divisor in layers
                    if not any(
                        uniform["has_exact_order"](source, recipient, divisor)
                        for recipient in fixed_odd
                    )
                )
                if len(missing) == 1:
                    half_order = missing[0]
                    component = diagnostic["cyclotomic_value"](source, half_order)
                    primitive_cofactor, removed_fixed = diagnostic["strip"](
                        component, fixed_odd | {2}
                    )
                    primitive_cofactor, removed_index = diagnostic["strip"](
                        primitive_cofactor, set(prime_divisors(2 * half_order))
                    )
                    records.append({
                        "key": (source, exponent, half_order),
                        "component": component,
                        "primitive_cofactor": primitive_cofactor,
                        "removed_fixed": removed_fixed,
                        "removed_index": removed_index,
                    })
            exponent += 1
            row *= source

    all_keys = {record["key"] for record in records}
    assert len(records) == len(all_keys) == 196
    small_keys = set(diagnostic["SMALL_FACTORS"])
    representative_key = representative_replay["ELIMINATED_KEY"]
    assert representative_key == tuple(
        representative["summary"]["newly_eliminated_keys"][0]
    )
    assert len(small_keys) == 6 and representative_key not in small_keys
    baseline_excluded = small_keys | {representative_key}
    assert baseline_excluded <= all_keys and len(baseline_excluded) == 7
    baseline = [record for record in records if record["key"] not in baseline_excluded]
    assert len(baseline) == union["EXPECTED"]["baseline_components"]
    excluded = set(prime["PRIME_COFACTORS"]) | set(tranche["EXPECTED_ELIMINATED"])
    baseline_keys = {record["key"] for record in baseline}
    assert excluded <= baseline_keys and len(excluded) == 9
    assert baseline_excluded.isdisjoint(excluded)
    final = [record for record in baseline if record["key"] not in excluded]
    assert len(final) == union["EXPECTED"]["final_components"]
    assert len({record["key"] for record in final}) == len(final)
    assert all(record["key"][1] == record["key"][2] for record in final)
    assert all(record["primitive_cofactor"] > 1 for record in final)

    # For every surviving record the unique missing layer is the top layer.
    # The component Phi_(2e)(s) divides s^e+1.  Fixed bases are either already
    # in the prefix numerator or are the only saturated future recipients.
    # After removing those bases and every prime dividing the index 2e, every
    # prime divisor of primitive_cofactor has exact order 2e modulo s by the
    # standard cyclotomic-divisor lemma.
    for record in final:
        source, exponent, half_order = record["key"]
        assert exponent == half_order >= 2
        assert (source**exponent + 1) % record["component"] == 0
        assert gcd(record["component"], source) == 1
        assert record["component"] == record["primitive_cofactor"] * prod(
            prime**valuation
            for prime, valuation in record["removed_fixed"] + record["removed_index"]
        )
        assert all(prime in fixed_odd | {2}
                   for prime, _valuation in record["removed_fixed"])
        assert all((2 * half_order) % prime == 0
                   for prime, _valuation in record["removed_index"])
        assert gcd(record["primitive_cofactor"], 2 * half_order) == 1
        assert all(
            not uniform["has_exact_order"](source, recipient, half_order)
            for recipient in fixed_odd
        )

    values = [record["primitive_cofactor"] for record in final]
    exponent_primes = primes_through(max(value.bit_length() - 1 for value in values))
    non_prime_powers = []
    composite_witnesses = []
    for record in final:
        value = record["primitive_cofactor"]
        witness = strong_composite_witness(value)
        composite_witnesses.append(witness)
        # If a composite integer were a power of one prime, its prime
        # exponent would divide the total exponent.  It would therefore be
        # an exact p-th power for some prime p <= floor(log_2(value)).
        for exponent_prime in exponent_primes:
            if exponent_prime > value.bit_length() - 1:
                break
            root = floor_nth_root(value, exponent_prime)
            assert root**exponent_prime != value
        non_prime_powers.append(record)

    # At the saturated child the only numerator base outside fixed_odd is the
    # parent candidate base b, even when its accepted row is b^f with f>1.
    # Hence every exact-order divisor above would have to equal b.  The whole
    # primitive cofactor would then be a power of that one prime.  The exact
    # certificates above disprove this necessary condition in every record.
    assert len(non_prime_powers) == len(final) == 180
    assert len(composite_witnesses) == 180
    witness_types = {
        kind: sum(witness[0] == kind for witness in composite_witnesses)
        for kind in ("gcd", "strong")
    }
    maximum_witness_base = max(witness[1] for witness in composite_witnesses)
    assert witness_types == {"gcd": 0, "strong": 180}
    assert maximum_witness_base == 2
    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print(
        "a55 primitive cofactor rigidity replay: "
        f"non_prime_power={len(non_prime_powers)}, "
        f"witness_types={witness_types}, max_base={maximum_witness_base}"
    )


if __name__ == "__main__":
    main()
