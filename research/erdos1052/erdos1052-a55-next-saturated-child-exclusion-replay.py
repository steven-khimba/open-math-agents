#!/usr/bin/env python3
"""Exclude one further explicit saturated child of the saved a=55 frontier."""

if not __debug__:
    raise RuntimeError("next saturated-child replay refuses optimised Python")

from copy import deepcopy
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path


DIRECTORY = Path(__file__).resolve().parent
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
UNIFORM_PATH = DIRECTORY / "erdos1052-a55-uniform-multilayer-sieve-replay.py"
UNIFORM_SHA256 = "ed960689714a178e58f4a56e5270be33d2997e0ad15c82d7f70ace41e079a293"

PARENT_INDEX = 1
PARENT_STATE_ID = "05e48bee401a2527485e5430e383b31dfcc1218bd7c149a3b6adad2be9c5d2cb"
PARENT_CURSOR_DIGEST = "d19d8d239121667f3b1fda689f982b9d2f4ca62cbf2705e9d72a2b6f3c88fdc3"
ROW = int(
    "31821683207738780445140143019160707736408722977920688323798563"
)
ROW_OFFSET = 94
ROW_PLUS_ONE_FACTORS = (
    (2, 2),
    (3, 1),
    (233, 1),
    (19427222261, 1),
    (585834942663888452058903674175094893476106446719, 1),
)
CHILD_STATE_ID = "b21eab293d2e73f474f69ef628d5ea0fa5bb10259b0971cad7058fc81c576953"
CHILD_CURSOR_DIGEST = "53b57794f07e72aec7c3d3852e95a951bafa5396633bd957f8eadd95779c7414"
EXPECTED_REQUIRED = (
    (3, 12), (11, 4), (29, 1), (59, 2), (227, 1), (233, 1),
    (331, 1), (683, 1), (2971, 1), (4999, 1), (5393, 1),
    (25391, 1), (49391, 1), (41275621, 1), (48912491, 1),
    (19427222261, 1), (43566774524335144948371487, 1),
    (585834942663888452058903674175094893476106446719, 1),
)
EXPECTED_MINIMUM = int(
    "1035753913419682831648321159393391347564923448612868690343672440573029862"
    "121734525050382880154866632192556575264295769987"
)
EXPECTED_MAXIMUM = int(
    "1716153733051169540307898602341497569311343837142335036933392894197976205"
    "305758468407429248816168018787798340006776536241"
)
ROW_3 = 3**252
ROW_227 = 227**51
EXPECTED_ITEMS = ((ROW_3, 3), (ROW_227, 227))
EXPECTED_MISSING = (4, 12, 28, 36, 84, 252)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
    assert file_sha(UNIFORM_PATH) == UNIFORM_SHA256
    audit = run_path(str(AUDIT_PATH))
    uniform = run_path(str(UNIFORM_PATH))
    before_pins = {path: file_sha(path) for path in audit["PINS"]}
    assert before_pins == audit["PINS"]
    before_bundle = audit["snapshot_bundle"](audit["BRANCH_ROOT"])

    module = audit["load_branch_module"]()
    branch, origin, store_manifest, state = audit["replay_head"](module)
    cache_path = audit["LIVE_ROOT"] / "cache.json"
    audit["validate_expected_head"](
        module, branch, origin, store_manifest, file_sha(cache_path)
    )

    parent = deepcopy(state["work"][PARENT_INDEX])
    assert parent["kind"] == "candidate_continuation"
    assert parent["state"]["id"] == PARENT_STATE_ID
    assert parent["cursor"]["digest"] == PARENT_CURSOR_DIGEST
    arguments = module.v3.core.decode_spec(parent)
    start = parent["cursor"]["position"]["next_row"]
    assert parent["cursor"]["position"]["phase"] == "direct"
    assert ROW == start + 2 * ROW_OFFSET
    assert arguments["minimum"] <= start < ROW <= arguments["maximum"]
    assert prod(prime**exponent for prime, exponent in ROW_PLUS_ONE_FACTORS) == ROW + 1
    audit["gp_certify_primes"](
        {ROW} | {prime for prime, _exponent in ROW_PLUS_ONE_FACTORS}
    )

    # Select this explicit future branch of the still-live direct cursor.
    # This does not claim that the 94 preceding odd rows have been removed.
    inputs = module.v3.core.cursor.candidate_inputs(**arguments)
    parent["cursor"] = module.v3.core.cursor.envelope(
        "candidate_rows", inputs, {"phase": "direct", "next_row": ROW}
    )

    factor_map = {ROW: ((ROW, 1),)}

    def exact_factors(value):
        assert value in factor_map, f"unexpected factor request: {value}"
        return factor_map[value]

    functions = dict(module.v3.core.GENERIC)
    functions["certified_factors"] = exact_factors
    helper_globals = functions["upper_bound"].__globals__
    supplier = getattr(functions["supplier_congruence"], "__wrapped__",
                       functions["supplier_congruence"])
    assert helper_globals is supplier.__globals__
    old_callback = helper_globals.get("certified_factors")
    helper_globals["certified_factors"] = exact_factors
    runtime = module.v3.core.Runtime(origin["case"], functions=functions)
    try:
        accepted = module.v3.core.process_candidate(parent, runtime)
        assert accepted["outcome"] == {
            "kind": "candidate_child", "row": ROW, "base": ROW,
            "child": CHILD_STATE_ID,
        }
        child = accepted["replacement"][0]
        assert child["kind"] == "state"
        assert child["state"]["id"] == CHILD_STATE_ID
        child_residual = module.v3.core.decode_fraction(child["state"]["residual"])
        assert child["state"]["budget"] == 18

        # The only odd numerator base introduced by this row is ROW itself.
        # This is the one outside recipient available to any missing primitive
        # layer after the old parent bases and fixed future support are used.
        numerator_remainder = child_residual.numerator
        while numerator_remainder % 2 == 0:
            numerator_remainder //= 2
        odd_numerator_support = set()
        for prime in sorted(set(parent["state"]["bases"]) | {ROW}):
            if numerator_remainder % prime == 0:
                odd_numerator_support.add(prime)
            while numerator_remainder % prime == 0:
                numerator_remainder //= prime
        assert numerator_remainder == 1
        assert ROW in odd_numerator_support
        assert odd_numerator_support <= set(parent["state"]["bases"]) | {ROW}

        # Derive the reduced denominator factorisation only from the pinned
        # parent support and the displayed complete factorisation of ROW+1.
        possible_primes = (
            {prime for prime, _exponent in map(tuple, parent["acceptance"]["required"])}
            | {prime for prime, _exponent in ROW_PLUS_ONE_FACTORS}
        )
        unfactored = child_residual.denominator
        child_factors = []
        for prime in sorted(possible_primes):
            exponent = 0
            while unfactored % prime == 0:
                unfactored //= prime
                exponent += 1
            if exponent:
                child_factors.append((prime, exponent))
        assert unfactored == 1
        assert tuple(child_factors) == EXPECTED_REQUIRED
        assert prod(prime**exponent for prime, exponent in child_factors) \
            == child_residual.denominator
        factor_map[child_residual.denominator] = tuple(child_factors)
        audit["gp_certify_primes"](
            {prime for prime, _exponent in child_factors}
        )

        prepared = module.v3.core.prepare_state(child, runtime)
        assert prepared["outcome"] == {"kind": "prepared_candidate"}
        assert len(prepared["replacement"]) == 1
        continuation = prepared["replacement"][0]
        assert continuation["kind"] == "candidate_continuation"
        assert continuation["state"]["id"] == CHILD_STATE_ID
        assert continuation["cursor"]["digest"] == CHILD_CURSOR_DIGEST
        child_arguments = module.v3.core.decode_spec(continuation)
        assert tuple(map(tuple, continuation["acceptance"]["required"])) \
            == EXPECTED_REQUIRED
        assert child_arguments["budget"] == child_arguments["row_limit"] \
            == len(child_arguments["required"]) == 18
        assert child_arguments["minimum"] == EXPECTED_MINIMUM
        assert child_arguments["maximum"] == EXPECTED_MAXIMUM
        assert continuation["cursor"]["position"] == {
            "phase": "required", "index": 0, "row": None,
        }

        # Exhaust the exact immutable cursor.  With no optional row slots,
        # terminal required phase is terminal for the whole child.
        cursor = continuation["cursor"]
        items = []
        item_cursors = {}
        transitions = 0
        while cursor is not None:
            before_cursor = cursor
            item, cursor = module.v3.core.cursor.next_candidate(
                cursor, **child_arguments
            )
            transitions += 1
            if item is not None:
                items.append(item)
                item_cursors[item[0]] = before_cursor
            assert transitions <= 32
        assert transitions == 21
        assert tuple(items) == EXPECTED_ITEMS

        # The adapter first rejects the 227-row because its successor overlaps
        # a forbidden old base.  Independently, it consumes two dyadic units,
        # so it could not fit once all 18 physical base slots are compulsory.
        assert module.v3.core.GENERIC["dyadic_cost"](ROW_227) == 2
        assert len(child_arguments["required"]) == child_arguments["budget"]
        assert gcd(ROW_227 + 1, continuation["acceptance"]["forbidden"]) == 133
        cost_work = deepcopy(continuation)
        cost_work["cursor"] = item_cursors[ROW_227]
        cost_result = module.v3.core.process_candidate(cost_work, runtime)
        assert cost_result["outcome"] == {
            "kind": "candidate_closed", "reason": "gcd",
        }

        # The sole cost-one row is 3^252.  Six different cyclotomic layers
        # have no recipient among the old bases or the 18 fixed future bases.
        # The one outside numerator base ROW can have only one multiplicative
        # order modulo 3, and in fact has none of these six orders.
        assert ROW_3 == EXPECTED_MAXIMUM
        assert module.v3.core.GENERIC["dyadic_cost"](ROW_3) == 1
        fixed_recipients = set(parent["state"]["bases"]) | {
            prime for prime, _exponent in EXPECTED_REQUIRED
        }
        layers = tuple(
            divisor for divisor in uniform["divisors"](252)
            if divisor >= 2 and (252 // divisor) % 2 == 1
        )
        missing = tuple(
            divisor for divisor in layers
            if not any(
                uniform["has_exact_order"](3, recipient, divisor)
                for recipient in fixed_recipients
            )
        )
        assert missing == EXPECTED_MISSING
        assert all(
            not uniform["has_exact_order"](3, ROW, divisor)
            for divisor in missing
        )
        assert len(missing) > 1
    finally:
        if old_callback is None:
            helper_globals.pop("certified_factors", None)
        else:
            helper_globals["certified_factors"] = old_callback

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print(
        "a55 next saturated child exclusion: PASS "
        "(21 cursor transitions, 2 candidate rows; gcd/cost 2 and 6 missing layers)"
    )


if __name__ == "__main__":
    main()
