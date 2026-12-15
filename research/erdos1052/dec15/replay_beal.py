#!/usr/bin/env python3
"""Validate and compile the pinned OpenAI Beal dependency closure.

The caller supplies a clean sparse checkout and a Lean search path.  This
script refuses a non-empty output directory and compiles every OAI module from
source in dependency order; it never links or copies pre-existing OAI oleans.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import graphlib
import os
from pathlib import Path
import re
import subprocess


ROOT_MODULES = (
    "OAI.NumberTheory.Beal.SpectralBound.Inequality",
    "OAI.NumberTheory.Beal.Cyclic.LocalEstimate",
    "OAI.NumberTheory.Beal.Cyclic.Bridge",
    "OAI.NumberTheory.Beal.Cyclic.Rational",
)
IMPORT_RE = re.compile(
    r"^(?:public\s+|private\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w.\u00ab\u00bb]+)",
    re.MULTILINE,
)


def fail(message: str) -> "NoReturn":
    raise SystemExit(message)


def read_nonempty_lines(path: Path) -> list[str]:
    lines = [line.strip() for line in path.read_text().splitlines() if line.strip()]
    if len(lines) != len(set(lines)):
        fail(f"duplicate entries in {path}")
    return lines


def module_path(module: str) -> Path:
    return Path(*module.split(".")).with_suffix(".lean")


def imports(path: Path) -> list[str]:
    return IMPORT_RE.findall(path.read_text())


def validate_revision(source_root: Path, expected: str | None) -> None:
    if expected is None:
        return
    repository = source_root.parent
    try:
        actual = subprocess.check_output(
            ["git", "-C", str(repository), "rev-parse", "HEAD"], text=True
        ).strip()
    except subprocess.CalledProcessError as error:
        fail(f"cannot verify Git revision for {repository}: {error}")
    if actual != expected:
        fail(f"OpenAI source revision is {actual}, expected {expected}")
    dirty = subprocess.check_output(
        ["git", "-C", str(repository), "status", "--porcelain", "--untracked-files=no"],
        text=True,
    )
    if dirty:
        fail(f"tracked OpenAI sources are modified in {repository}")


def collect_openai_closure(source_root: Path) -> tuple[dict[str, list[str]], set[str]]:
    sources: dict[str, list[str]] = {}
    external: set[str] = set()
    missing: set[str] = set()
    todo = list(ROOT_MODULES)
    while todo:
        module = todo.pop()
        if module in sources:
            continue
        if not module.startswith("OAI."):
            external.add(module)
            continue
        path = source_root / module_path(module)
        if not path.is_file():
            missing.add(module)
            continue
        dependencies = imports(path)
        sources[module] = dependencies
        todo.extend(dependencies)
    if missing:
        fail("missing OAI sources:\n  " + "\n  ".join(sorted(missing)))
    return sources, external


def validate_lists(
    source_root: Path, module_list: Path, mathlib_list: Path
) -> tuple[dict[str, list[str]], set[str]]:
    listed_paths = read_nonempty_lines(module_list)
    for relative in listed_paths:
        path = Path(relative)
        if path.is_absolute() or ".." in path.parts or path.suffix != ".lean":
            fail(f"unsafe or non-Lean source path in {module_list}: {relative}")
        if not relative.startswith("lean/OAI/"):
            fail(f"source outside lean/OAI in {module_list}: {relative}")
        if not (source_root.parent / path).is_file():
            fail(f"listed OpenAI source is absent: {relative}")
    listed_modules = {
        relative.removeprefix("lean/").removesuffix(".lean").replace("/", ".")
        for relative in listed_paths
    }
    sources, external = collect_openai_closure(source_root)
    source_modules = set(sources)
    if source_modules != listed_modules:
        missing = sorted(source_modules - listed_modules)
        extra = sorted(listed_modules - source_modules)
        fail(
            "beal-modules.txt does not equal the imported OAI closure"
            f"\nmissing: {missing[:20]}\nextra: {extra[:20]}"
        )
    listed_mathlib = set(read_nonempty_lines(mathlib_list))
    imported_mathlib = {module for module in external if module.startswith("Mathlib.")}
    non_mathlib = external - imported_mathlib
    if listed_mathlib != imported_mathlib:
        missing = sorted(imported_mathlib - listed_mathlib)
        extra = sorted(listed_mathlib - imported_mathlib)
        fail(
            "beal-mathlib.txt does not equal the imported Mathlib boundary"
            f"\nmissing: {missing[:20]}\nextra: {extra[:20]}"
        )
    unexpected = sorted(
        module for module in non_mathlib if not module.startswith(("Lean.", "Std."))
    )
    if unexpected:
        fail("unexpected non-Mathlib imports: " + ", ".join(unexpected))
    return sources, external


def validate_local_closure(local_root: Path, finals: list[str]) -> None:
    local: dict[str, list[str]] = {}
    todo = list(finals)
    while todo:
        module = todo.pop()
        if module in local:
            continue
        path = local_root / module_path(module)
        if not path.is_file():
            fail(f"local final or dependency is absent: {path}")
        dependencies = imports(path)
        local[module] = []
        for dependency in dependencies:
            dependency_path = local_root / module_path(dependency)
            if dependency_path.is_file():
                local[module].append(dependency)
                todo.append(dependency)
            elif (
                not dependency.startswith(("OAI.", "Mathlib.", "Lean.", "Std."))
                and dependency != "Std"
            ):
                fail(f"missing local import {dependency}, required by {module}")
    try:
        tuple(graphlib.TopologicalSorter(local).static_order())
    except graphlib.CycleError as error:
        fail(f"cycle in local Lean imports: {error}")
    print(
        f"Validated local closure: {len(local)} modules; finals: {', '.join(finals)}",
        flush=True,
    )


def validate_external_oleans(external: set[str], lean_path: str) -> None:
    roots = [Path(entry) for entry in lean_path.split(os.pathsep) if entry]
    missing = []
    for module in sorted(external):
        if not module.startswith("Mathlib."):
            continue
        relative = module_path(module).with_suffix(".olean")
        if not any((root / relative).is_file() for root in roots):
            missing.append(module)
    if missing:
        fail("missing cached Mathlib oleans:\n  " + "\n  ".join(missing))


def compile_closure(
    sources: dict[str, list[str]],
    source_root: Path,
    output: Path,
    lean: str,
    lean_path: str,
    jobs: int,
    lean_threads: int,
) -> None:
    if output.exists() and any(output.iterdir()):
        fail(f"refusing to reuse non-empty OAI output directory: {output}")
    output.mkdir(parents=True, exist_ok=True)
    environment = dict(os.environ)
    environment["LEAN_PATH"] = str(output) + os.pathsep + lean_path
    environment["LEAN_NUM_THREADS"] = str(lean_threads)
    graph = graphlib.TopologicalSorter(
        {
            module: [dependency for dependency in dependencies if dependency in sources]
            for module, dependencies in sources.items()
        }
    )
    graph.prepare()

    def compile_one(module: str) -> str:
        relative = module_path(module)
        source = source_root / relative
        target = (output / relative).with_suffix(".olean")
        log = (output / relative).with_suffix(".log")
        target.parent.mkdir(parents=True, exist_ok=True)
        command = [
            lean,
            f"-j{lean_threads}",
            "-DautoImplicit=false",
            "-o",
            str(target),
            str(source),
        ]
        with log.open("w") as stream:
            result = subprocess.run(
                command,
                cwd=source_root,
                env=environment,
                stdout=stream,
                stderr=subprocess.STDOUT,
            )
        if result.returncode != 0:
            raise RuntimeError(f"Lean failed for {module}; see {log}")
        return module

    completed = 0
    waiting: list[str] = []
    running: dict[concurrent.futures.Future[str], str] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as pool:
        while graph.is_active():
            waiting.extend(graph.get_ready())
            while waiting and len(running) < jobs:
                module = waiting.pop()
                running[pool.submit(compile_one, module)] = module
            done, _ = concurrent.futures.wait(
                running, return_when=concurrent.futures.FIRST_COMPLETED
            )
            for future in done:
                module = running.pop(future)
                try:
                    future.result()
                except Exception:
                    for pending in running:
                        pending.cancel()
                    raise
                graph.done(module)
                completed += 1
                print(f"[{completed}/{len(sources)}] {module}", flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True, type=Path, help="OpenAI checkout's lean directory")
    parser.add_argument("--module-list", required=True, type=Path)
    parser.add_argument("--mathlib-list", required=True, type=Path)
    parser.add_argument("--expected-revision")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--lean")
    parser.add_argument("--lean-path", default="")
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--lean-threads", type=int, default=2)
    parser.add_argument("--check-only", action="store_true")
    parser.add_argument("--local-root", type=Path)
    parser.add_argument("--local-final", action="append", default=[])
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    source_root = args.source.resolve()
    validate_revision(source_root, args.expected_revision)
    sources, external = validate_lists(
        source_root, args.module_list.resolve(), args.mathlib_list.resolve()
    )
    print(
        f"Validated Beal closure: {len(sources)} OAI modules, "
        f"{sum(module.startswith('Mathlib.') for module in external)} Mathlib modules",
        flush=True,
    )
    if args.local_root is not None and args.local_final:
        validate_local_closure(args.local_root.resolve(), args.local_final)
    if args.check_only:
        return
    if args.output is None or args.lean is None or not args.lean_path:
        fail("--output, --lean and --lean-path are required unless --check-only is used")
    if args.jobs < 1 or args.lean_threads < 1:
        fail("job and thread counts must be positive")
    validate_external_oleans(external, args.lean_path)
    compile_closure(
        sources,
        source_root,
        args.output.resolve(),
        args.lean,
        args.lean_path,
        args.jobs,
        args.lean_threads,
    )


if __name__ == "__main__":
    main()
