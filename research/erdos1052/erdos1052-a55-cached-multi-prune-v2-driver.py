#!/usr/bin/env python3
"""Versioned cached search with three exact, certified denominator prunes."""

from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, prod
from pathlib import Path
import sys
from tempfile import TemporaryDirectory


DIRECTORY = Path(__file__).resolve().parent
DRIVER_PATH = Path(__file__).resolve()
DRIVER_SHA256 = sha256(DRIVER_PATH.read_bytes()).hexdigest()
V1_DRIVER_PATH = DIRECTORY / "erdos1052-a55-cached-multi-prune-driver.py"
V1_DRIVER_SHA256 = "de9fe677ac1e51af79d4a3f5acaf50c1b19c6da90faa25968d04a42eaf65b4b4"
CERT3_PATH = (
    DIRECTORY / "erdos1052-a55-simple5-cached-timeout3-successor-exclusion.py"
)
PROV3_PATH = (
    DIRECTORY / "erdos1052-a55-simple5-cached-timeout3-provenance-discovery.py"
)
CERT3_SHA256 = "58d9e012f58c90117ab13946c067cd3db6d1233ac9a722543e14c97216e32f60"
PROV3_SHA256 = "af62a6568de8ca236224018dfda0e243ad172d8491cabf095892ef4d06f92f51"
SCHEMA = "erdos1052-a55-cached-multi-prune-run-v2"
LEDGER_SCHEMA = "erdos1052-a55-exact-prune-ledger-v2"
AUDITED_SOURCE_OUTER = (
    DIRECTORY / "checkpoints" / "a55-simple5-cached-multi-prune-v1-run.json"
).resolve()


def load_module(name, path):
    specification = spec_from_file_location(name, path)
    if specification is None or specification.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def require(condition, message):
    if not condition:
        raise ValueError(message)


require(sys.flags.optimize == 0, "optimised Python disables audited assertions")
require(sha256(V1_DRIVER_PATH.read_bytes()).hexdigest() == V1_DRIVER_SHA256,
        "audited v1 driver changed")
require(sha256(CERT3_PATH.read_bytes()).hexdigest() == CERT3_SHA256,
        "third certificate changed")
require(sha256(PROV3_PATH.read_bytes()).hexdigest() == PROV3_SHA256,
        "third provenance changed")

# Load the v1 implementation twice.  `runtime` is the isolated active stack
# extended below; `source_driver` remains an unmodified reader for the v1 run.
runtime = load_module("erdos1052_multi_v2_runtime", V1_DRIVER_PATH)
source_driver = load_module("erdos1052_multi_v2_source", V1_DRIVER_PATH)
cert3 = load_module("erdos1052_multi_v2_cert3", CERT3_PATH)
source_driver.manager.support.PARI.close()

base = runtime.base
manager = runtime.manager
OriginalMultiPruner = runtime.MultiPruner
ORIGINAL_VERIFY_CERTIFICATES = runtime.verify_certificates
ORIGINAL_VALIDATE_CHECKPOINT = runtime.validate_checkpoint

PINS = {
    **runtime.PINS,
    V1_DRIVER_PATH: V1_DRIVER_SHA256,
    CERT3_PATH: CERT3_SHA256,
    PROV3_PATH: PROV3_SHA256,
}

CERT3_OUTPUT = (
    "third cached timeout prefix rows=20, budget=18\n"
    "exact denominator support bases=18\n"
    "forced next row=11^116, remaining budget=17\n"
    "new coprime successor block forces at least 18 bases > 17\n"
    "third cached timeout state excluded without factoring its denominator\n"
)

THIRD_ENTRY = {
    "id": "timeout3-forced-11-power",
    "denominator": cert3.RESIDUAL_DENOMINATOR,
    "maximum_budget": 18,
    "required_future_bases": 18,
    "contradiction_budget": 17,
    "proof_kind": "forced_successor",
    "certificate_sha256": CERT3_SHA256,
    "provenance_sha256": PROV3_SHA256,
}
REGISTRY = (*runtime.REGISTRY, THIRD_ENTRY)
REGISTRY_PUBLIC = tuple({
    **entry,
    "denominator": str(entry["denominator"]),
    "target_sha256": runtime.target_sha(entry["denominator"]),
} for entry in REGISTRY)
REGISTRY_SHA256 = sha256(json.dumps(
    REGISTRY_PUBLIC, sort_keys=True, separators=(",", ":"),
).encode()).hexdigest()
BY_DENOMINATOR = {entry["denominator"]: entry for entry in REGISTRY}
BY_ID = {entry["id"]: entry for entry in REGISTRY}
require(len(BY_DENOMINATOR) == len(BY_ID) == len(REGISTRY),
        "duplicate registry entry")
require(all(entry["required_future_bases"] > entry["contradiction_budget"]
            for entry in REGISTRY), "non-strict certificate bound")

# The v1 functions intentionally read these module globals at call time.  Set
# every version/registry/source binding explicitly rather than mutating v1.
runtime.DRIVER_PATH = DRIVER_PATH
runtime.DRIVER_SHA256 = DRIVER_SHA256
runtime.SCHEMA = SCHEMA
runtime.LEDGER_SCHEMA = LEDGER_SCHEMA
runtime.AUDITED_SOURCE_OUTER = AUDITED_SOURCE_OUTER
runtime.source_driver = source_driver
runtime.PINS = PINS
runtime.REGISTRY = REGISTRY
runtime.REGISTRY_PUBLIC = REGISTRY_PUBLIC
runtime.REGISTRY_SHA256 = REGISTRY_SHA256
runtime.BY_DENOMINATOR = BY_DENOMINATOR
runtime.BY_ID = BY_ID
runtime.VERIFIED = None


def verify_certificates():
    for path, digest in PINS.items():
        require(runtime.file_sha(path) == digest,
                f"audited dependency changed: {path.name}")
    require(manager.MANAGER_SHA256 == runtime.MANAGER_SHA256, "manager changed")

    # This replays both v1 certificates against the expanded registry, then
    # checks the third rule independently.
    ORIGINAL_VERIFY_CERTIFICATES()
    runtime.isolated(CERT3_PATH, CERT3_OUTPUT, 30)
    support_bases = tuple(base_value for base_value, _ in cert3.SUPPORT_FACTORS)
    require(prod(base_value**exponent for base_value, exponent
                 in cert3.SUPPORT_FACTORS) == cert3.RESIDUAL_DENOMINATOR,
            "third support does not recompose")
    require(len(support_bases) == len(set(support_bases)) == 18,
            "third support bases changed")
    require(cert3.FORCED_ROW == 11**116
            and cert3.DYADIC_COST(cert3.FORCED_ROW) == 1,
            "third forced successor changed")
    remaining = tuple(base_value for base_value in support_bases if base_value != 11)
    require(len(remaining) + 1 == 18 > 17
            and cert3.NEW_BLOCK > 1
            and gcd(cert3.NEW_BLOCK, prod(remaining)) == 1
            and gcd(cert3.NEW_BLOCK, prod((*cert3.PREFIX, 11))) == 1,
            "third final support bound changed")
    runtime.VERIFIED = REGISTRY_SHA256


runtime.verify_certificates = verify_certificates


def verify_provenance(source_outer):
    outer, inner, checkpoint, _ = source_driver.load_bound_run(source_outer)
    checkpoint_path = Path(inner["checkpoint_path"])
    cache_path = Path(inner["cache_path"])
    expected = (
        "RLIMIT_AS unavailable; Python RSS watchdog cap=512 MiB\n"
        "state_id=a05c3e26ca04e5c86fc8429e16d95753438c0785a3526174fc759c41183d8ba4\n"
        "budget=18\n"
        f"rows={cert3.PREFIX!r}\n"
        f"residual_numerator={cert3.RESIDUAL_NUMERATOR}\n"
        f"residual_denominator={cert3.RESIDUAL_DENOMINATOR}\n"
        f"checkpoint_sha256={runtime.file_sha(checkpoint_path)}\n"
        f"cache_sha256={runtime.file_sha(cache_path)}\n"
        "third-timeout provenance replay matched before factorisation\n"
    )
    runtime.isolated(PROV3_PATH, expected, 75)
    return outer, inner, checkpoint


runtime.verify_provenance = verify_provenance


def accepted_rows_digest(rows):
    return sha256(json.dumps(
        list(rows), separators=(",", ":"),
    ).encode()).hexdigest()


FORCED_EVENT_ROW_DIGESTS = {
    "timeout2-forced-331-power": accepted_rows_digest(runtime.cert2.PREFIX),
    "timeout3-forced-11-power": accepted_rows_digest(cert3.PREFIX),
}


def validate_event_row_digest(event):
    digest = event.get("accepted_rows_sha256")
    require(isinstance(digest, str) and len(digest) == 64
            and all(character in "0123456789abcdef" for character in digest),
            "row digest must be lowercase SHA-256 hex")
    if event.get("budget") == 18 and event.get("certificate_id") \
            in FORCED_EVENT_ROW_DIGESTS:
        require(digest == FORCED_EVENT_ROW_DIGESTS[event["certificate_id"]],
                "forced-successor event row digest mismatch")


def validate_checkpoint(checkpoint, verify_digest=True):
    ORIGINAL_VALIDATE_CHECKPOINT(checkpoint, verify_digest=verify_digest)
    for event in checkpoint["exact_prune_events"]:
        validate_event_row_digest(event)


runtime.validate_checkpoint = validate_checkpoint


class MultiPruner(OriginalMultiPruner):
    pending_events = []

    def __call__(self, denominator, budget, accepted_rows):
        if denominator != cert3.RESIDUAL_DENOMINATOR or budget > 18:
            return super().__call__(denominator, budget, accepted_rows)
        require(type(budget) is int and 0 <= budget <= 18,
                "invalid third exact-prune budget")

        # A reduced denominator base must still be unused.  Make this premise
        # explicit for the prefix-independent budget-at-most-17 rule.
        support_product = prod(base_value for base_value, _ in cert3.SUPPORT_FACTORS)
        require(all(type(row) is int and row > 1
                    and gcd(row, support_product) == 1 for row in accepted_rows),
                "third target support overlaps an accepted row")
        if budget == 18:
            require(tuple(accepted_rows) == cert3.PREFIX,
                    "third forced-successor target prefix changed")
            residual = Fraction(2 * 2**55, 2**55 + 1)
            for row in accepted_rows:
                residual /= cert3.ABUNDANCE(row)
            require(residual == Fraction(
                cert3.RESIDUAL_NUMERATOR, cert3.RESIDUAL_DENOMINATOR,
            ), "third forced-successor residual changed")

        entry = BY_ID["timeout3-forced-11-power"]
        type(self).pending_events.append({
            "certificate_id": entry["id"],
            "target_sha256": runtime.target_sha(denominator),
            "budget": budget,
            "accepted_rows_sha256": accepted_rows_digest(accepted_rows),
        })
        self.calls += 1
        self.prunes += 1
        print("audited exact prune timeout3-forced-11-power: "
              "18 bases > contradiction budget 17", flush=True)
        return True


runtime.MultiPruner = MultiPruner


def selftest(source_outer):
    verify_certificates()
    exact_rows = {
        "timeout-support-19-over-17": (),
        "timeout2-forced-331-power": runtime.cert2.PREFIX,
        "timeout3-forced-11-power": cert3.PREFIX,
    }
    for entry in REGISTRY:
        MultiPruner.pending_events = []
        pruner = MultiPruner(verbose=False)
        rows = exact_rows[entry["id"]]
        require(pruner(entry["denominator"], entry["maximum_budget"], rows),
                f"target not pruned: {entry['id']}")
        require(not pruner(entry["denominator"], entry["maximum_budget"] + 1, rows),
                f"target pruned above budget: {entry['id']}")

    for certificate in (runtime.cert2, cert3):
        try:
            MultiPruner(verbose=False)(certificate.RESIDUAL_DENOMINATOR, 18, ())
        except ValueError:
            pass
        else:
            raise AssertionError("forced-successor prefix mismatch accepted")
        require(MultiPruner(verbose=False)(certificate.RESIDUAL_DENOMINATOR, 17, ()),
                "direct 18-support contradiction failed below budget 18")
    for invalid in (-1, True):
        try:
            MultiPruner(verbose=False)(REGISTRY[0]["denominator"], invalid, ())
        except ValueError:
            pass
        else:
            raise AssertionError("invalid target budget accepted")
    try:
        MultiPruner(verbose=False)(cert3.RESIDUAL_DENOMINATOR, 17, (11,))
    except ValueError:
        pass
    else:
        raise AssertionError("third target accepted an overlapping used base")
    for event in (
        {"certificate_id": "timeout3-forced-11-power", "budget": 18,
         "accepted_rows_sha256": "0" * 64},
        {"certificate_id": "timeout2-forced-331-power", "budget": 18,
         "accepted_rows_sha256": "A" * 64},
    ):
        try:
            validate_event_row_digest(event)
        except ValueError:
            pass
        else:
            raise AssertionError("tampered forced-successor row digest accepted")
    for certificate_id, expected_digest in FORCED_EVENT_ROW_DIGESTS.items():
        validate_event_row_digest({
            "certificate_id": certificate_id,
            "budget": 18,
            "accepted_rows_sha256": expected_digest,
        })

    with TemporaryDirectory() as temporary:
        root = Path(temporary)
        _, target, cloned = runtime.initialise_run(
            source_outer, root / "outer.json", root / "inner.json",
            root / "frontier.json", root / "cache.json", replay_provenance=False,
        )
        _, _, loaded, loaded_cache = runtime.load_bound_run(root / "outer.json")
        require(runtime.without_multi(target) == runtime.without_multi(loaded),
                "frontier reload changed")
        _, _, _, source_cache = source_driver.load_bound_run(source_outer)
        require(cloned.document["cache_id"] != source_cache.document["cache_id"],
                "cache identity was reused")
        require(cloned.document["factors"] == source_cache.document["factors"]
                and cloned.document["classifications"]
                == source_cache.document["classifications"],
                "cache map clone mismatch")
        require(loaded_cache.descriptor == cloned.descriptor, "cache reload changed")
        runtime.install_dispatcher()
        guard = manager.ENUMERATE.__globals__["certified_factors"]
        require(guard is manager.support.MODULE["certified_factors"]
                and guard is base.GENERIC_GLOBALS["certified_factors"],
                "factor guard mappings diverged")
        for entry in REGISTRY:
            try:
                guard(entry["denominator"])
            except ArithmeticError:
                pass
            else:
                raise AssertionError("registered target reached factorisation")
    print("cached three-exact-prune v2 driver self-test passed")


runtime.selftest = selftest


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "resume", "refine", "status", "selftest"))
    parser.add_argument("outer", nargs="?")
    parser.add_argument("--source-outer")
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
            selftest(arguments.source_outer or AUDITED_SOURCE_OUTER)
            return
        if arguments.outer is None:
            parser.error("outer descriptor path required")
        if arguments.action == "init":
            if not all((arguments.source_outer, arguments.inner,
                        arguments.checkpoint, arguments.cache)):
                parser.error("init requires source, inner, checkpoint and cache paths")
            _, checkpoint, cache = runtime.initialise_run(
                arguments.source_outer, arguments.outer, arguments.inner,
                arguments.checkpoint, arguments.cache,
            )
            runtime.print_status(checkpoint, cache)
            return

        outer_path = Path(arguments.outer).resolve()
        with base.exclusive_path(outer_path):
            outer = runtime.read_outer(outer_path)
            inner = base.read_descriptor(outer["inner_descriptor_path"])
            checkpoint_path = inner["checkpoint_path"]
            with manager.exclusive_checkpoint(checkpoint_path):
                _, _, checkpoint, cache = runtime.load_bound_run(outer_path)
                if arguments.action == "status":
                    runtime.print_status(checkpoint, cache)
                    return
                require(arguments.max_tasks >= 1, "max tasks must be positive")
                manager.install_memory_guard(arguments.memory_mib)
                for _ in range(arguments.max_tasks):
                    if not checkpoint["pending"]:
                        break
                    MultiPruner.pending_events = []
                    parent = checkpoint["pending"][0]["id"]
                    operation = len(checkpoint["operations"])
                    changed = manager.process_one(
                        checkpoint,
                        refine_extra=arguments.depth if arguments.action == "refine" else None,
                        wall_seconds=arguments.wall_seconds,
                    )
                    if not changed:
                        require(not MultiPruner.pending_events, "event without operation")
                        break
                    require(len(checkpoint["operations"]) == operation + 1,
                            "unexpected operation count")
                    runtime.attach_events(checkpoint, operation, parent)
                    manager.atomic_write(checkpoint_path, checkpoint)
                runtime.print_status(checkpoint, cache)
    finally:
        manager.support.PARI.close()


if __name__ == "__main__":
    main()
