"""Emit compositional Boolean checks from a direct-search frontier JSON file."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def lean_list(values: list[int]) -> str:
    return "[" + ", ".join(map(str, values)) + "]"


def task_expression(state: list) -> str:
    roots, remaining, numerator, denominator, lower = state
    return (f".state {lean_list(roots)} {remaining} {numerator} "
            f"{denominator} {lower}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("frontier", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--import-module", default="Direct5GroupedBooleanBenchmark")
    parser.add_argument("--divisor", default="Direct5BooleanBenchmark.groupedDivisor")
    parser.add_argument("--namespace", default="Direct5Full")
    parser.add_argument("--count", type=int,
                        help="emit only this dependency-first prefix for benchmarking")
    args = parser.parse_args()

    payload = json.loads(args.frontier.read_text())
    conditional = "required" in payload or "forbidden" in payload
    required = payload.get("required", [])
    forbidden = payload.get("forbidden", [])
    components = payload["components"]
    if args.count is not None:
        if not 1 <= args.count <= len(components):
            raise ValueError("--count must select a nonempty component prefix")
        components = components[:args.count]
    index = {component["number"]: i for i, component in enumerate(components)}
    if any(child not in index for component in components
           for child in component["boundaries"]):
        raise ValueError("frontier contains a boundary that is not a component root")
    for i, component in enumerate(components):
        if any(index[child] >= i for child in component["boundaries"]):
            raise ValueError("components are not in dependency-first order")

    lines = [
        *(["import DirectSearchConditional"] if conditional else []),
        "import DirectSearchBoolean",
        f"import {args.import_module}",
        "",
        f"namespace {args.namespace}",
        "",
        "open Row6 (Params)",
        "open DirectSearch",
        "",
        "def P : Params := ⟨5, 2, 2 ^ 80⟩",
        "",
    ]
    if conditional:
        lines.extend([
            f"def required : List Nat := {lean_list(required)}",
            f"def forbidden : List Nat := {lean_list(forbidden)}",
            "theorem hz : P.z.Prime := by decide",
            "theorem hz2 : P.z ≠ 2 := by decide",
            "theorem hN : 0 < P.N := by decide",
            "",
        ])
    for i, component in enumerate(components):
        children = "[" + ", ".join(
            f"c{index[child]}" for child in component["boundaries"]) + "]"
        lines.append(f"def t{i} : Task := {task_expression(component['state'])}")
        lines.append("")
        lines.append("set_option maxHeartbeats 0 in")
        lines.append("set_option maxRecDepth 1000000 in")
        if conditional:
            lines.extend([
                f"theorem h{i} : canCloseUnder {args.divisor} [13] P required forbidden",
                f"    (branchOracle (P := P) (required := required) (forbidden := forbidden) {children})",
                f"    {component['fuel']} t{i} = true := by",
                "  decide +kernel",
                "",
                f"def c{i} : ClosedBranchTask P required forbidden :=",
                f"  closeBranchTask {args.divisor} [13] P required forbidden hz hz2 hN",
                f"    {children} {component['fuel']} t{i} h{i}",
                "",
            ])
        else:
            lines.extend([
                f"theorem h{i} : canClose {args.divisor} [13] P",
                f"    (closedOracle (P := P) {children}) {component['fuel']} t{i} = true := by",
                "  decide +kernel",
                "",
                f"def c{i} : ClosedTask P := closeTask {args.divisor} [13] P",
                f"  {children} {component['fuel']} t{i} h{i}",
                "",
            ])
    root_number = payload["root"] if args.count is None else components[-1]["number"]
    root_index = index[root_number]
    root_type = ("ClosedBranchTask P required forbidden" if conditional
                 else "ClosedTask P")
    lines.extend([
        f"def root : {root_type} := c{root_index}",
        "",
        f"end {args.namespace}",
        "",
    ])
    args.output.write_text("\n".join(lines))
    print(f"wrote {args.output} with {len(components)} components "
          f"({args.output.stat().st_size} bytes), root c{root_index}")


if __name__ == "__main__":
    main()
