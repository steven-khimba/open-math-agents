#!/usr/bin/env python3
"""Cached continuation with one exact, independently replayed support prune."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, prod
from pathlib import Path
from subprocess import PIPE, run
import sys
from tempfile import TemporaryDirectory


DIRECTORY = Path(__file__).resolve().parent
DRIVER_PATH = Path(__file__).resolve()
DRIVER_SHA256 = sha256(DRIVER_PATH.read_bytes()).hexdigest()
SCHEMA = "erdos1052-a55-cached-timeout-prune-run-v1"
BASE_PATH = DIRECTORY / "erdos1052-a55-cached-checkpoint-driver.py"
CERTIFICATE_PATH = DIRECTORY / "erdos1052-a55-simple5-timeout-support-exclusion.py"
PROVENANCE_PATH = DIRECTORY / "erdos1052-a55-simple5-timeout-provenance-replay.py"
# Audited dependency pins are literals rather than values learned from whatever
# bytes happen to be present during a later initialisation.
BASE_SHA256 = "44cbbcda23e4c93db9bb8c255c8ed676d4216b3934cb031a0e37eda44e274d3c"
CERTIFICATE_SHA256 = "b9259ad400ccb6b195881bda63480d0ca3c7c31dd85e0b2c914e1c144410f9de"
PROVENANCE_SHA256 = "afdcc55148c527687d2f4ef6db4ee24c503cbf704969c14bcfde9d05db11af75"
MANAGER_SHA256 = "88c7b6bbc9f785f888b7c2964f7df9fe703232db89240d3dec620bb48262a507"


def load_module(name, path):
    specification = spec_from_file_location(name, path)
    if specification is None or specification.loader is None:
        raise RuntimeError(f"cannot load module: {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


base = load_module("erdos1052_a55_cached_driver", BASE_PATH)
certificate = load_module("erdos1052_a55_timeout_certificate", CERTIFICATE_PATH)
manager = base.manager
BASE_SUPPORT_PRUNER = manager.support.SupportPruner
CERTIFICATE_OUTPUT = (
    "timed state prefix rows=21, budget=17\n"
    "pairwise-coprime blocks=17\n"
    "certified future-base lower bound=19 > 17\n"
    "timed simple-5 state excluded without factoring its denominator\n"
)
PROVENANCE_OUTPUT = "timed-denominator provenance replay passed before target factorisation\n"
VERIFIED_CERTIFICATE = None


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run_isolated_replay(path, expected_output, timeout):
    result = run(
        [sys.executable, "-I", str(path)], text=True,
        stdout=PIPE, stderr=PIPE, timeout=timeout,
    )
    if result.returncode != 0:
        raise ArithmeticError(
            f"isolated replay failed ({result.returncode}): {result.stderr.strip()}"
        )
    require(not result.stderr.strip(), f"isolated replay stderr: {result.stderr.strip()}")
    require(result.stdout == expected_output, "isolated replay output mismatch")


def verify_certificate():
    """Replay, then explicitly recheck the exact data consumed by the prune."""
    global VERIFIED_CERTIFICATE
    require(sha256(BASE_PATH.read_bytes()).hexdigest() == BASE_SHA256,
            "cached base driver changed")
    require(manager.MANAGER_SHA256 == MANAGER_SHA256,
            "checkpoint manager changed")
    require(sha256(CERTIFICATE_PATH.read_bytes()).hexdigest() == CERTIFICATE_SHA256,
            "timeout certificate changed")
    run_isolated_replay(CERTIFICATE_PATH, CERTIFICATE_OUTPUT, 30)
    require(certificate.BINARY_EXPONENT == 55, "certificate exponent mismatch")
    require(len(certificate.SUPPORT_BLOCKS) == 17, "certificate block count mismatch")
    require(prod(certificate.SUPPORT_BLOCKS) == certificate.RESIDUAL_DENOMINATOR,
            "certificate blocks do not recompose")
    require(
        all(
            gcd(left, right) == 1
            for index, left in enumerate(certificate.SUPPORT_BLOCKS)
            for right in certificate.SUPPORT_BLOCKS[index + 1:]
        ),
        "certificate blocks are not pairwise coprime",
    )
    require(
        certificate.COMPOSITE_NONPOWERS
        == (certificate.SUPPORT_BLOCKS[14], certificate.SUPPORT_BLOCKS[15]),
        "certificate nonpower witnesses changed",
    )
    require(len(certificate.SUPPORT_BLOCKS) + len(certificate.COMPOSITE_NONPOWERS) == 19,
            "certificate support lower bound changed")
    require(
        certificate.support_blocks(
            certificate.RESIDUAL_DENOMINATOR, certificate.PREFIX,
        ) == certificate.SUPPORT_BLOCKS,
        "certificate gcd split does not replay",
    )
    VERIFIED_CERTIFICATE = CERTIFICATE_SHA256


def verify_provenance():
    require(sha256(PROVENANCE_PATH.read_bytes()).hexdigest() == PROVENANCE_SHA256,
            "timeout provenance replay changed")
    run_isolated_replay(PROVENANCE_PATH, PROVENANCE_OUTPUT, 60)


class AuditedTimeoutPruner(BASE_SUPPORT_PRUNER):
    """Add only the exact 19-base certificate at remaining budget at most 17."""

    certificate_prunes_total = 0

    def __init__(self, *arguments, **keywords):
        require(VERIFIED_CERTIFICATE == CERTIFICATE_SHA256,
                "timeout certificate was not replayed")
        super().__init__(*arguments, **keywords)
        self.certificate_prunes = 0

    def __call__(self, denominator, budget, accepted_rows):
        if denominator != certificate.RESIDUAL_DENOMINATOR or budget > 17:
            return super().__call__(denominator, budget, accepted_rows)
        require(type(budget) is int and 0 <= budget <= 17,
                "invalid budget at certified timeout denominator")
        # The pinned manager calls support pruning only after verifying that no
        # used base divides this denominator. Hence the 19 certified support
        # primes require 19 new rows/dyadic units.
        self.calls += 1
        self.prunes += 1
        self.certificate_prunes += 1
        type(self).certificate_prunes_total += 1
        print(
            f"audited timeout support prune: 19 bases > budget {budget}; "
            f"denominator={denominator}", flush=True,
        )
        return True


def install_audited_prune():
    require(VERIFIED_CERTIFICATE == CERTIFICATE_SHA256,
            "refusing to install an unreplayed certificate")
    manager.support.SupportPruner = AuditedTimeoutPruner
    cached_factors = manager.ENUMERATE.__globals__["certified_factors"]
    if getattr(cached_factors, "_timeout_target_guard", None) \
            == certificate.RESIDUAL_DENOMINATOR:
        return

    def guarded_factors(value):
        if value == certificate.RESIDUAL_DENOMINATOR:
            raise ArithmeticError(
                "attempted to factor denominator reserved for audited support prune"
            )
        return cached_factors(value)

    guarded_factors._timeout_target_guard = certificate.RESIDUAL_DENOMINATOR
    manager.ENUMERATE.__globals__["certified_factors"] = guarded_factors
    manager.support.MODULE["certified_factors"] = guarded_factors
    base.GENERIC_GLOBALS["certified_factors"] = guarded_factors


def outer_digest(document):
    payload = {key: value for key, value in document.items() if key != "digest"}
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return sha256(encoded).hexdigest()


def validate_outer(document):
    require(document.get("schema") == SCHEMA, "timeout-prune schema mismatch")
    require(document.get("driver_sha256") == DRIVER_SHA256, "timeout-prune driver mismatch")
    require(document.get("base_driver_sha256") == BASE_SHA256, "cached base driver mismatch")
    require(document.get("manager_sha256") == MANAGER_SHA256,
            "checkpoint manager mismatch")
    require(document.get("certificate_sha256") == CERTIFICATE_SHA256,
            "timeout certificate mismatch")
    require(document.get("provenance_sha256") == PROVENANCE_SHA256,
            "timeout provenance mismatch")
    require(document.get("target_denominator") == str(certificate.RESIDUAL_DENOMINATOR),
            "target denominator mismatch")
    require(document.get("maximum_budget") == 17, "certified budget mismatch")
    for key in ("inner_descriptor_path", "source_run_descriptor_path"):
        require(isinstance(document.get(key), str) and Path(document[key]).is_absolute(),
                f"{key} must be absolute")
    for key in ("inner_descriptor_sha256", "source_run_descriptor_sha256"):
        require(isinstance(document.get(key), str) and len(document[key]) == 64,
                f"{key} missing")
    require(document.get("digest") == outer_digest(document),
            "timeout-prune descriptor digest mismatch")


def read_outer(path):
    with open(path) as stream:
        document = json.load(stream)
    validate_outer(document)
    return document


def initialise_run(source_run, outer_path, inner_path, checkpoint_path, cache_path,
                   replay_provenance=True):
    source_run = Path(source_run).resolve()
    outer_path = Path(outer_path).resolve()
    inner_path = Path(inner_path).resolve()
    checkpoint_path = Path(checkpoint_path).resolve()
    cache_path = Path(cache_path).resolve()
    source_document = base.read_descriptor(source_run)
    source_checkpoint = Path(source_document["checkpoint_path"])
    source_cache = Path(source_document["cache_path"])
    require(
        len({source_run, source_checkpoint, source_cache,
             outer_path, inner_path, checkpoint_path, cache_path}) == 7,
        "source and timeout-prune artifacts must be pairwise distinct",
    )
    verify_certificate()
    if replay_provenance:
        verify_provenance()
    with base.exclusive_checkpoints((source_run, outer_path)):
        if outer_path.exists():
            raise FileExistsError(outer_path)
        source_bytes = source_run.read_bytes()
        _, migrated = base.initialise_run(
            source_checkpoint, inner_path, checkpoint_path, cache_path,
        )
        require(source_run.read_bytes() == source_bytes,
                "source run descriptor changed during migration")
        inner_bytes = inner_path.read_bytes()
        document = {
            "schema": SCHEMA,
            "driver_sha256": DRIVER_SHA256,
            "base_driver_sha256": BASE_SHA256,
            "manager_sha256": MANAGER_SHA256,
            "certificate_sha256": CERTIFICATE_SHA256,
            "provenance_sha256": PROVENANCE_SHA256,
            "target_denominator": str(certificate.RESIDUAL_DENOMINATOR),
            "maximum_budget": 17,
            "inner_descriptor_path": str(inner_path),
            "inner_descriptor_sha256": sha256(inner_bytes).hexdigest(),
            "source_run_descriptor_path": str(source_run),
            "source_run_descriptor_sha256": sha256(source_bytes).hexdigest(),
        }
        base.atomic_write_document(outer_path, document)
        validate_outer(document)
    return document, migrated


def load_bound_run(outer_path):
    document = read_outer(outer_path)
    require(sha256(BASE_PATH.read_bytes()).hexdigest() == BASE_SHA256,
            "cached base driver changed")
    verify_certificate()
    inner_path = Path(document["inner_descriptor_path"])
    if not inner_path.exists():
        raise FileNotFoundError(f"required inner descriptor missing: {inner_path}")
    require(sha256(inner_path.read_bytes()).hexdigest()
            == document["inner_descriptor_sha256"],
            "inner descriptor content mismatch")
    inner_document, checkpoint, cache = base.load_bound_run(inner_path)
    install_audited_prune()
    return document, inner_document, checkpoint, cache


def print_status(checkpoint, cache):
    print(json.dumps({
        "case": checkpoint["case"],
        "pending": len(checkpoint["pending"]),
        "completed_tasks": checkpoint["completed_tasks"],
        "solutions": checkpoint["solutions"],
        "enumerator_visits": checkpoint["enumerator_visits"],
        "support_prunes": checkpoint["support_prunes"],
        "cache_id": cache.descriptor["cache_id"],
        "cached_factors": len(cache.document["factors"]),
        "cached_classifications": len(cache.document["classifications"]),
        "audited_timeout_prunes_this_process": AuditedTimeoutPruner.certificate_prunes_total,
    }, sort_keys=True))


def selftest(source_run):
    verify_certificate()
    pruner = AuditedTimeoutPruner(verbose=False)
    require(pruner(certificate.RESIDUAL_DENOMINATOR, 17, certificate.PREFIX),
            "certified target was not pruned")
    require(pruner.certificate_prunes == 1 and pruner.prunes == 1,
            "certificate prune counters changed")
    require(not pruner(certificate.RESIDUAL_DENOMINATOR, 18, certificate.PREFIX),
            "certificate was applied above its budget")
    try:
        pruner(certificate.RESIDUAL_DENOMINATOR, -1, certificate.PREFIX)
    except ValueError:
        pass
    else:
        raise AssertionError("negative target budget was accepted")
    with TemporaryDirectory() as temporary:
        root = Path(temporary)
        outer, inner = root / "outer.json", root / "inner.json"
        frontier, cache_path = root / "frontier.json", root / "cache.json"
        _, migrated = initialise_run(
            source_run, outer, inner, frontier, cache_path, replay_provenance=False,
        )
        _, inner_document, loaded, _ = load_bound_run(outer)
        source_document = base.read_descriptor(Path(source_run).resolve())
        source_checkpoint = manager.load_checkpoint(source_document["checkpoint_path"])
        require(
            base.logical_checkpoint(migrated) == base.logical_checkpoint(source_checkpoint)
            == base.logical_checkpoint(loaded),
            "timeout-prune migration changed frontier coverage",
        )
        require(Path(inner_document["checkpoint_path"]) == frontier.resolve(),
                "inner descriptor bound the wrong frontier")
        guarded = manager.ENUMERATE.__globals__["certified_factors"]
        try:
            guarded(certificate.RESIDUAL_DENOMINATOR)
        except ArithmeticError as error:
            require("reserved" in str(error), "wrong target-factor guard failure")
        else:
            raise AssertionError("target denominator reached factorisation")
    print("cached timeout-prune driver self-test passed")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "resume", "refine", "status", "selftest"))
    parser.add_argument("outer", nargs="?")
    parser.add_argument("--source-run")
    parser.add_argument("--inner")
    parser.add_argument("--checkpoint")
    parser.add_argument("--cache")
    parser.add_argument("--depth", type=int, default=1)
    parser.add_argument("--max-tasks", type=int, default=1)
    parser.add_argument("--memory-mib", type=int, default=2048)
    parser.add_argument("--wall-seconds", type=float, default=None)
    arguments = parser.parse_args()
    try:
        if arguments.action == "selftest":
            source = arguments.source_run or (
                DIRECTORY / "checkpoints" / "a55-simple5-cached-v1-run.json"
            )
            selftest(source)
            return
        if arguments.outer is None:
            parser.error("outer descriptor path is required")
        if arguments.action == "init":
            if not all((arguments.source_run, arguments.inner,
                        arguments.checkpoint, arguments.cache)):
                parser.error(
                    "init requires --source-run, --inner, --checkpoint, and --cache"
                )
            initialise_run(
                arguments.source_run, arguments.outer, arguments.inner,
                arguments.checkpoint, arguments.cache,
            )
            _, _, checkpoint, cache = load_bound_run(arguments.outer)
            print_status(checkpoint, cache)
            return
        outer_path = Path(arguments.outer).resolve()
        with base.exclusive_path(outer_path):
            outer_document = read_outer(outer_path)
            inner_document = base.read_descriptor(outer_document["inner_descriptor_path"])
            checkpoint_path = inner_document["checkpoint_path"]
            with manager.exclusive_checkpoint(checkpoint_path):
                _, _, checkpoint, cache = load_bound_run(outer_path)
                if arguments.action == "status":
                    print_status(checkpoint, cache)
                    return
                manager.install_memory_guard(arguments.memory_mib)
                require(arguments.max_tasks >= 1, "--max-tasks must be positive")
                for _ in range(arguments.max_tasks):
                    changed = manager.process_one(
                        checkpoint,
                        refine_extra=arguments.depth if arguments.action == "refine" else None,
                        wall_seconds=arguments.wall_seconds,
                    )
                    if not changed:
                        break
                    manager.atomic_write(checkpoint_path, checkpoint)
                print_status(checkpoint, cache)
    finally:
        manager.support.PARI.close()


if __name__ == "__main__":
    main()
