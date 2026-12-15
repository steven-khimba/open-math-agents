"""Run the OpenAI multiplicity restrictions inside real #1052 graphs.

This is a non-invasive wrapper around the existing cascade: it does not
change its factorisation or capacity semantics.  It audits every surviving
unique-repeated row with the full-successor restriction and also audits the
complete graphs of the five known unitary perfect numbers, where binary
sources are present and valuation conservation can be checked exactly.

Usage:
  python3 -B openai_multiplicity_graph.py
  python3 -B openai_multiplicity_graph.py --h2-saved-replay --h2-max-exponent 18
  python3 -B openai_multiplicity_graph.py --h2-scan --h2-max-exponent 10
"""

from __future__ import annotations

import argparse
from hashlib import sha256
from pathlib import Path

import upn
from OpenAIMultiplicity import (
    exact_closed_graph_report,
    exact_successor_edges,
    successor_dichotomy_filter,
)
from h2_cascade import cascade_general, survivors_for_e


BASE_COMMIT = "ebfb046ebb92d34c4c9f702c217f55a0b21391ce"
BASE_FILE_HASHES = {
    "upn.py": "cb091da8e091a37af054a2c41b1c3509235b2613a938f530c5760d021921fd95",
    "h2_cascade.py": "9931f0e84770ec33c6fdf777af3d1650bc9053c9693a945c4f089e31a7e8b972",
}

# This is the asserted e=3..18 table in the hash-verified h2_cascade.py.
# It is used only to avoid repeating the expensive elimination factorisations;
# every listed survivor is re-run through cascade_general below.
SAVED_H2_SURVIVORS = {
    3: (3, 7, 13),
    4: (3, 5, 7, 11),
    5: (3,),
    6: (),
    7: (3,),
    8: (),
    9: (),
    10: (),
    11: (3,),
    12: (),
    13: (3,),
    14: (),
    15: (),
    16: (),
    17: (),
    18: (),
}


def verify_base_scripts() -> dict[str, str]:
    """Require the untouched cascade inputs verified at the fork base."""
    root = Path(__file__).resolve().parent
    observed = {
        name: sha256((root / name).read_bytes()).hexdigest()
        for name in BASE_FILE_HASHES
    }
    if observed != BASE_FILE_HASHES:
        raise AssertionError(
            f"cascade inputs differ from verified base {BASE_COMMIT}: {observed}"
        )
    return observed


def h2_source_graph_report(base: int, exponent: int) -> dict:
    """Audit one exact source row in the unique-repeated H2 cascade."""
    bad, demand, forced = cascade_general(base, exponent)
    source_edges = exact_successor_edges(base, exponent)

    incoming_sources: dict[int, set[int]] = {}
    for target in source_edges:
        incoming_sources.setdefault(target, set()).add(base)
    for source in forced:
        for target in exact_successor_edges(source, 1):
            incoming_sources.setdefault(target, set()).add(source)

    # This cascade stratum has one repeated odd base; every other odd target
    # is simple.  The binary exponent is intentionally left at zero because
    # target 2 is the structural exception for an odd source.
    target_exponents = {
        target: exponent if target == base else 1 for target in demand
    }
    target_exponents[2] = 0
    restriction = successor_dichotomy_filter(
        base,
        exponent,
        target_exponents,
        incoming_sources,
        successor_edges=source_edges,
    )
    return {
        "component": (base, exponent),
        "cascade_bad": bad,
        "forced_count": len(forced),
        "restriction": restriction,
    }


def audit_known_unitary_perfect_graphs() -> tuple[dict, ...]:
    reports = []
    for number in upn.KNOWN_UPNS:
        report = exact_closed_graph_report(upn.factorization(number))
        if not report["closed"] or not report["conservation_ok"]:
            raise AssertionError(f"known graph failed conservation: {number}")
        if report["excluded_by_multiplicity"]:
            raise AssertionError(f"known graph was falsely excluded: {number}")
        reports.append(report)
    return tuple(reports)


def audit_h2_survivors(max_exponent: int) -> tuple[dict, ...]:
    reports = []
    for exponent in range(3, max_exponent + 1):
        for base, _, _ in survivors_for_e(exponent):
            report = h2_source_graph_report(base, exponent)
            if report["cascade_bad"]:
                raise AssertionError("survivor unexpectedly violates cascade capacity")
            if not report["restriction"]["allowed"]:
                raise AssertionError("survivor unexpectedly violates multiplicity")
            reports.append(report)
    return tuple(reports)


def audit_saved_h2_survivors(max_exponent: int) -> tuple[dict, ...]:
    """Replay every survivor from the verified base table through this filter."""
    if max_exponent > max(SAVED_H2_SURVIVORS):
        raise ValueError("saved exact cascade table ends at exponent 18")
    reports = []
    for exponent in range(3, max_exponent + 1):
        for base in SAVED_H2_SURVIVORS[exponent]:
            report = h2_source_graph_report(base, exponent)
            if report["cascade_bad"]:
                raise AssertionError("saved survivor now violates cascade capacity")
            if not report["restriction"]["allowed"]:
                raise AssertionError("saved survivor violates multiplicity")
            reports.append(report)
    return tuple(reports)


def print_h2_summary(reports: tuple[dict, ...], max_exponent: int, mode: str) -> None:
    certified = sum(row["restriction"]["certified"] for row in reports)
    quotient_certified = sum(
        any(
            obligation["result"].certified
            for obligation in row["restriction"]["quotient_obligations"]
        )
        for row in reports
    )
    for exponent in range(3, max_exponent + 1):
        exponent_rows = [
            row for row in reports if row["component"][1] == exponent
        ]
        print(
            f"e={exponent}: survivors="
            f"{[row['component'][0] for row in exponent_rows]}, "
            "full-certified="
            f"{sum(row['restriction']['certified'] for row in exponent_rows)}, "
            "quotient-certified="
            f"{sum(any(obligation['result'].certified for obligation in row['restriction']['quotient_obligations']) for row in exponent_rows)}"
        )
    print(
        f"H2 {mode} e=3..{max_exponent}: rows={len(reports)}, "
        f"full-certified rows={certified}, "
        f"quotient-certified rows={quotient_certified}, none excluded."
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--h2-scan", action="store_true")
    parser.add_argument("--h2-saved-replay", action="store_true")
    parser.add_argument("--h2-max-exponent", type=int, default=10)
    args = parser.parse_args()

    hashes = verify_base_scripts()
    print(
        f"Base scripts match {BASE_COMMIT}: "
        + ", ".join(f"{name}={digest}" for name, digest in hashes.items())
    )

    known = audit_known_unitary_perfect_graphs()
    binary_rows = [
        row
        for report in known
        for row in report["theorem_rows"]
        if row["component"][0] == 2
    ]
    print(
        f"Known UPN graphs: {len(known)} closed, conserved, none excluded; "
        f"certified binary rows={len(binary_rows)}."
    )

    core = h2_source_graph_report(3, 19)
    restriction = core["restriction"]
    if core["cascade_bad"] or not restriction["allowed"]:
        raise AssertionError("3^19 graph regression")
    print(
        "3^19: certified full successor; acceptable witnesses="
        f"{restriction['acceptable_witnesses']}; no new exclusion."
    )

    if args.h2_scan:
        reports = audit_h2_survivors(args.h2_max_exponent)
        print_h2_summary(reports, args.h2_max_exponent, "live full-cascade replay")
    if args.h2_saved_replay:
        reports = audit_saved_h2_survivors(args.h2_max_exponent)
        print_h2_summary(
            reports,
            args.h2_max_exponent,
            "verified-base saved-survivor replay",
        )


if __name__ == "__main__":
    main()
