"""Conditional H2 cascade screen after the initial-Fermat binary-seed lemma.

The lemma used here is an external, proved input.  If a fixed H2 row ``z^e``
has already supplied the unique simple 3, ``z != 3``, and the repeated base
also occurs in the initial Fermat factor of the binary seed, then for
``z < 1269`` it leaves only ``z in {5, 17, 257, 641}``.  This programme does
not prove that hypothesis.  It runs the existing stronger partial cascade on
those four conditional cases for ``55 <= e <= 64``.

Each exclusion is rigorous because it comes from a locally checked forced
factor and an over-capacity demand or a partial abundance factor above two.
An incomplete result is retained as incomplete.  A complete result with no
local exclusion is deliberately labelled ``COMPLETE_NO_LOCAL_EXCLUSION``.

Run from experiments/:

    python3 h2_initial_fermat_screen_55_64.py reports/h2_initial_fermat_55_64.json
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

from sympy import divisors

from h2_gp_cascade import B, partial_one, sieve_primes


BASES = (5, 17, 257, 641)
FERMAT_STAGE = {5: 1, 17: 2, 257: 3, 641: 5}
MIN_EXPONENT = 55
MAX_EXPONENT = 64


def write_json(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2) + "\n")
    temporary.replace(path)


def data_for_exponent(exponent: int, primes: list[int], trial_successors: list[int]) -> dict:
    indices = [int(d) for d in divisors(2 * exponent) if exponent % int(d) != 0]
    residues = {
        str(d): [] if d == 2 else [prime for prime in primes if prime % d == 1]
        for d in indices
    }
    return {"residues": residues, "trial_succ": trial_successors}


def screen(output: Path) -> dict:
    primes = sieve_primes(B)
    trial_successors = [prime for prime in primes if prime < 100_000]
    results: dict[str, object] = {
        "method": "stronger partial cyclotomic cascade from h2_gp_cascade.partial_one",
        "assumption": (
            "The initial-Fermat binary-seed lemma applies, so the repeated base is one of "
            "5, 17, 257, 641. This screen proves only the resulting conditional exclusions."
        ),
        "base_fermat_stages": {str(base): FERMAT_STAGE[base] for base in BASES},
        "trial_bound": B,
        "exponents": {},
    }
    write_json(output, results)

    for exponent in range(MIN_EXPONENT, MAX_EXPONENT + 1):
        started = time.time()
        data = data_for_exponent(exponent, primes, trial_successors)
        rows = []
        for base in BASES:
            row = partial_one((base, exponent, data))
            status = row.pop("status")
            row["status"] = {
                "EXCLUDED": "EXCLUDED",
                "INCOMPLETE": "INCOMPLETE",
                "SURVIVOR": "COMPLETE_NO_LOCAL_EXCLUSION",
            }[status]
            row["initial_fermat_stage"] = FERMAT_STAGE[base]
            rows.append(row)
        summary = {
            "rows": rows,
            "seconds": round(time.time() - started, 1),
            "excluded": [row["z"] for row in rows if row["status"] == "EXCLUDED"],
            "incomplete": [row["z"] for row in rows if row["status"] == "INCOMPLETE"],
            "complete_no_local_exclusion": [
                row["z"] for row in rows if row["status"] == "COMPLETE_NO_LOCAL_EXCLUSION"
            ],
        }
        results["exponents"][str(exponent)] = summary
        write_json(output, results)
        print(
            f"e={exponent}: excluded {summary['excluded']}  incomplete {summary['incomplete']}  "
            f"complete-no-local-exclusion {summary['complete_no_local_exclusion']}  "
            f"({summary['seconds']}s)",
            flush=True,
        )
    return results


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) == 2 else Path("reports/h2_initial_fermat_55_64.json")
    if len(sys.argv) > 2:
        raise SystemExit("usage: h2_initial_fermat_screen_55_64.py [output.json]")
    target.parent.mkdir(parents=True, exist_ok=True)
    screen(target)
