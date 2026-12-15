#!/usr/bin/env python3
"""Read-only bounded census of rigidity applicability beyond the saved head."""

if not __debug__:
    raise RuntimeError("other-continuations census refuses optimised Python")

from collections import Counter
from hashlib import sha256
from math import prod
from pathlib import Path
from runpy import run_path

from sympy import factorint


DIRECTORY = Path(__file__).resolve().parent
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"

EXPECTED_CONTINUATIONS = (
    (0, "b721430ba19a0990c80f2a4fa610047dea66254ea2b1df7327f02ac49a9aea53",
     "e4416f7070ddfe69463fa8e1a222d9324762f8c502b3259fb879d367fd215843",
     "smooth1", 19, 18, 19),
    (1, "05e48bee401a2527485e5430e383b31dfcc1218bd7c149a3b6adad2be9c5d2cb",
     "d19d8d239121667f3b1fda689f982b9d2f4ca62cbf2705e9d72a2b6f3c88fdc3",
     "direct", 20, 15, 20),
    (2, "c5724ec13d6fa98e9695e8bff04843ca1a59d0730997f78744640218ba21821f",
     "732fba85a26de3e2d3a808e60630bbbf5b436ce8786867939afb0a422f1c45ef",
     "direct", 23, 13, 23),
    (3, "7a4a137ddd42d3be087b742b598107642a3ed636da764c2d2be721810fd11d83",
     "09e87a0954ee5dd53053fb9312f978fc033cb692ff86bd4eba16ec899645bc45",
     "direct", 25, 9, 25),
    (4, "20353d3a6c391cc12389fad1507d87767ee7cac438bc0313c51589fe6bd51f89",
     "c6116a9c0289f8dd398607e8a146df78242835c231d1e81a12deb11375a1c42e",
     "direct", 26, 7, 26),
    (5, "9c921d38a66958c7050a0857994d8b0cb8f9b078503fef0faef739c9c57f6820",
     "fc202c06f758a31562f468411b25597c9bd65a98e709b3b9339835c96d201840",
     "direct", 27, 6, 27),
    (6, "f7cfb41718672d1d92e609b622410c403d0fd28d2a1158defa9954649c123fd2",
     "86f7b4d75a69860eab4e9432856f010077437c331998ee9e82de7cb6b4f3ae27",
     "direct", 28, 5, 28),
    (7, "c5a084477083e3ba8da93b36221deee2b9f3f434870669a8e0f68dade2024a6c",
     "cb4993e1d4f1ca04cad1cdd66e33a0444d41491884ffd6665d7d92566ced9945",
     "direct", 31, 5, 31),
)

EXPECTED_CANDIDATE_COUNTS = {
    ("candidate_child", None): 118,
    ("candidate_closed", "gcd"): 243,
    ("candidate_closed", "required_exponent"): 3,
    ("candidate_closed", "sieve"): 287,
    ("candidate_closed", "used_base"): 4,
    ("candidate_no_item", None): 1,
}
EXPECTED_PREPARE_COUNTS = {
    ("closed", "base_overlap"): 3,
    ("closed", "upper_bound"): 4,
    ("prepared_candidate", None): 111,
}


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def main():
    assert file_sha(AUDIT_PATH) == AUDIT_SHA256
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

    actual = []
    for index, work in enumerate(state["work"]):
        if work["kind"] != "candidate_continuation":
            continue
        arguments = module.v3.core.decode_spec(work)
        actual.append((
            index, work["state"]["id"], work["cursor"]["digest"],
            work["cursor"]["position"]["phase"], arguments["budget"],
            len(arguments["required"]), arguments["row_limit"],
        ))
    assert tuple(actual) == EXPECTED_CONTINUATIONS

    # The rigidity proof at index zero uses both equalities below: accepting
    # its sole optional row leaves a child whose budget equals its entire
    # fixed denominator support.  Every other saved continuation has at least
    # five optional budget and row slots before any row is accepted.
    assert actual[0][4] - actual[0][5] == actual[0][6] - actual[0][5] == 1
    spare = tuple((index, budget - required, row_limit - required)
                  for index, _state, _cursor, _phase, budget, required, row_limit
                  in actual[1:])
    assert spare == (
        (1, 5, 5), (2, 10, 10), (3, 16, 16), (4, 19, 19),
        (5, 21, 21), (6, 23, 23), (7, 26, 26),
    )

    # Exhaust the smallest remaining direct interval exactly.  The custom
    # factor callback is in-memory only.  Every factorisation is checked by
    # multiplication, and all prime factors are batch-certified by PARI/GP.
    work = state["work"][7]
    arguments = module.v3.core.decode_spec(work)
    assert arguments["minimum"] == 69 and arguments["maximum"] == 1381
    assert work["cursor"]["position"] == {"phase": "direct", "next_row": 73}

    certified = set()
    maximum_factor_input_bits = 0

    def exact_factors(value):
        nonlocal maximum_factor_input_bits
        maximum_factor_input_bits = max(maximum_factor_input_bits,
                                        value.bit_length())
        factors = tuple(sorted(
            (int(prime), int(exponent))
            for prime, exponent in factorint(value).items()
        ))
        assert prod(prime**exponent for prime, exponent in factors) == value
        certified.update(prime for prime, _exponent in factors)
        return factors

    functions = dict(module.v3.core.GENERIC)
    functions["certified_factors"] = exact_factors
    helper_globals = functions["upper_bound"].__globals__
    supplier = getattr(functions["supplier_congruence"], "__wrapped__",
                       functions["supplier_congruence"])
    assert helper_globals is supplier.__globals__
    old_callback = helper_globals.get("certified_factors")
    helper_globals["certified_factors"] = exact_factors
    runtime = module.v3.core.Runtime(origin["case"], functions=functions)

    candidate_counts = Counter()
    prepare_counts = Counter()
    prepared_shapes = Counter()
    transitions = 0
    continuation = work
    try:
        while continuation is not None:
            result = module.v3.core.process_candidate(continuation, runtime)
            transitions += 1
            outcome = result["outcome"]
            candidate_counts[(outcome["kind"], outcome.get("reason"))] += 1
            replacement = result["replacement"]
            if outcome["kind"] == "candidate_child":
                child = replacement[0]
                prepared = module.v3.core.prepare_state(child, runtime)
                prepared_outcome = prepared["outcome"]
                prepare_counts[(prepared_outcome["kind"],
                                prepared_outcome.get("reason"))] += 1
                if prepared["replacement"]:
                    successor = prepared["replacement"][0]
                    successor_arguments = module.v3.core.decode_spec(successor)
                    prepared_shapes[(
                        child["state"]["budget"],
                        len(successor["acceptance"]["required"]),
                        successor_arguments["row_limit"],
                        successor["cursor"]["position"]["phase"],
                    )] += 1
                continuation = replacement[1] if len(replacement) > 1 else None
            else:
                continuation = replacement[0] if replacement else None
    finally:
        if old_callback is None:
            helper_globals.pop("certified_factors", None)
        else:
            helper_globals["certified_factors"] = old_callback

    assert transitions == 656
    assert dict(candidate_counts) == EXPECTED_CANDIDATE_COUNTS
    assert dict(prepare_counts) == EXPECTED_PREPARE_COUNTS
    assert sum(prepared_shapes.values()) == 111
    assert all(24 <= budget <= 30 and 4 <= required <= 6
               and row_limit == budget and phase == "direct"
               for (budget, required, row_limit, phase) in prepared_shapes)
    assert maximum_factor_input_bits == 81
    audit["gp_certify_primes"](certified)

    assert {path: file_sha(path) for path in audit["PINS"]} == before_pins
    assert audit["snapshot_bundle"](audit["BRANCH_ROOT"]) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print(
        "a55 other-continuations rigidity census: PASS "
        "(seven direct continuations have 5,10,16,19,21,23,26 spare slots; "
        "index 7: 655 rows -> 118 children -> 111 prepared descendants, "
        f"max factor input {maximum_factor_input_bits} bits)"
    )


if __name__ == "__main__":
    main()
