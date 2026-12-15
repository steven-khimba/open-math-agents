#!/usr/bin/env python3
"""Versioned cached search with two exact, certified denominator prunes."""

from argparse import ArgumentParser
from contextlib import ExitStack
from copy import deepcopy
from fractions import Fraction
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
SCHEMA = "erdos1052-a55-cached-multi-prune-run-v1"
LEDGER_SCHEMA = "erdos1052-a55-exact-prune-ledger-v1"
BASE_PATH = DIRECTORY / "erdos1052-a55-cached-checkpoint-driver.py"
SOURCE_PATH = DIRECTORY / "erdos1052-a55-cached-timeout-prune-driver.py"
CERT1_PATH = DIRECTORY / "erdos1052-a55-simple5-timeout-support-exclusion.py"
PROV1_PATH = DIRECTORY / "erdos1052-a55-simple5-timeout-provenance-replay.py"
CERT2_PATH = DIRECTORY / "erdos1052-a55-simple5-cached-timeout2-successor-exclusion.py"
PROV2_PATH = DIRECTORY / "erdos1052-a55-simple5-cached-timeout2-provenance-discovery.py"
PINS = {
    BASE_PATH: "44cbbcda23e4c93db9bb8c255c8ed676d4216b3934cb031a0e37eda44e274d3c",
    SOURCE_PATH: "5d418ec94a0b4eec67e0eb799a056b762c5057fc14e7f9fbc81ba70fd7c55903",
    CERT1_PATH: "b9259ad400ccb6b195881bda63480d0ca3c7c31dd85e0b2c914e1c144410f9de",
    PROV1_PATH: "afdcc55148c527687d2f4ef6db4ee24c503cbf704969c14bcfde9d05db11af75",
    CERT2_PATH: "b39ab6aa92fb2a714b425b1be57164a5897b63b6749b403bc89b7271710ff327",
    PROV2_PATH: "c7570ee871be7f88ef217c8951a87c23ceb428e347bd30228dee9bd9fa6d3ad0",
}
MANAGER_SHA256 = "88c7b6bbc9f785f888b7c2964f7df9fe703232db89240d3dec620bb48262a507"
AUDITED_SOURCE_OUTER = (
    DIRECTORY / "checkpoints" / "a55-simple5-cached-timeout-prune-v1-run.json"
).resolve()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load_module(name, path):
    specification = spec_from_file_location(name, path)
    if specification is None or specification.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


for _path, _digest in PINS.items():
    require(file_sha(_path) == _digest, f"audited dependency changed: {_path.name}")
base = load_module("erdos1052_multi_base", BASE_PATH)
source_driver = load_module("erdos1052_multi_source", SOURCE_PATH)
cert1 = load_module("erdos1052_multi_cert1", CERT1_PATH)
cert2 = load_module("erdos1052_multi_cert2", CERT2_PATH)
manager = base.manager
require(manager.MANAGER_SHA256 == MANAGER_SHA256, "checkpoint manager changed")
BASE_PRUNER = manager.support.SupportPruner
# The source driver has a separate imported manager stack.  Its read-only
# descriptor/cache validation does not need that stack's eager GP child, so
# reap it immediately; the active base manager owns the only runtime GP.
source_driver.manager.support.PARI.close()

CERT1_OUTPUT = (
    "timed state prefix rows=21, budget=17\n"
    "pairwise-coprime blocks=17\n"
    "certified future-base lower bound=19 > 17\n"
    "timed simple-5 state excluded without factoring its denominator\n"
)
CERT2_OUTPUT = (
    "second cached timeout prefix rows=20, budget=18\n"
    "exact denominator support bases=18\n"
    "forced next row=331^48, remaining budget=17\n"
    "new coprime successor block forces at least 18 bases > 17\n"
    "second cached timeout state excluded without factoring its denominator\n"
)
PROV1_OUTPUT = "timed-denominator provenance replay passed before target factorisation\n"


def target_sha(value):
    return sha256(str(value).encode()).hexdigest()


REGISTRY = (
    {"id": "timeout-support-19-over-17", "denominator": cert1.RESIDUAL_DENOMINATOR,
     "maximum_budget": 17, "required_future_bases": 19,
     "contradiction_budget": 17, "proof_kind": "direct_support",
     "certificate_sha256": PINS[CERT1_PATH], "provenance_sha256": PINS[PROV1_PATH]},
    {"id": "timeout2-forced-331-power", "denominator": cert2.RESIDUAL_DENOMINATOR,
     "maximum_budget": 18, "required_future_bases": 18,
     "contradiction_budget": 17, "proof_kind": "forced_successor",
     "certificate_sha256": PINS[CERT2_PATH], "provenance_sha256": PINS[PROV2_PATH]},
)
REGISTRY_PUBLIC = tuple({**entry, "denominator": str(entry["denominator"]),
                         "target_sha256": target_sha(entry["denominator"])}
                        for entry in REGISTRY)
REGISTRY_SHA256 = sha256(json.dumps(
    REGISTRY_PUBLIC, sort_keys=True, separators=(",", ":"),
).encode()).hexdigest()
BY_DENOMINATOR = {entry["denominator"]: entry for entry in REGISTRY}
BY_ID = {entry["id"]: entry for entry in REGISTRY}
require(len(BY_DENOMINATOR) == len(BY_ID) == len(REGISTRY), "duplicate registry entry")
require(all(entry["required_future_bases"] > entry["contradiction_budget"]
            for entry in REGISTRY), "non-strict certificate bound")
VERIFIED = None


def isolated(path, expected, timeout):
    result = run([sys.executable, "-I", str(path)], text=True,
                 stdout=PIPE, stderr=PIPE, timeout=timeout)
    require(result.returncode == 0, f"replay failed: {path.name}: {result.stderr.strip()}")
    require(not result.stderr.strip(), f"replay stderr: {path.name}")
    require(result.stdout == expected, f"replay output changed: {path.name}")


def verify_certificates():
    global VERIFIED
    for path, digest in PINS.items():
        require(file_sha(path) == digest, f"audited dependency changed: {path.name}")
    require(manager.MANAGER_SHA256 == MANAGER_SHA256, "manager changed")
    isolated(CERT1_PATH, CERT1_OUTPUT, 30)
    isolated(CERT2_PATH, CERT2_OUTPUT, 30)
    require(prod(cert1.SUPPORT_BLOCKS) == cert1.RESIDUAL_DENOMINATOR,
            "first support does not recompose")
    require(len(cert1.SUPPORT_BLOCKS) + len(cert1.COMPOSITE_NONPOWERS) == 19,
            "first support bound changed")
    require(all(gcd(a, b) == 1 for i, a in enumerate(cert1.SUPPORT_BLOCKS)
                for b in cert1.SUPPORT_BLOCKS[i + 1:]), "first support overlaps")
    require(prod(p**e for p, e in cert2.SUPPORT_FACTORS) == cert2.RESIDUAL_DENOMINATOR,
            "second support does not recompose")
    bases = tuple(p for p, _ in cert2.SUPPORT_FACTORS)
    require(len(bases) == len(set(bases)) == 18, "second support bases changed")
    require(cert2.FORCED_ROW == 331**48 and cert2.DYADIC_COST(cert2.FORCED_ROW) == 1,
            "forced successor changed")
    remaining = tuple(p for p in bases if p != 331)
    require(len(remaining) + 1 == 18 > 17
            and gcd(cert2.NEW_BLOCK, prod(remaining)) == 1,
            "second final support bound changed")
    VERIFIED = REGISTRY_SHA256


def verify_provenance(source_outer):
    isolated(PROV1_PATH, PROV1_OUTPUT, 60)
    outer, inner, checkpoint, _ = source_driver.load_bound_run(source_outer)
    checkpoint_path, cache_path = Path(inner["checkpoint_path"]), Path(inner["cache_path"])
    expected = (
        "RLIMIT_AS unavailable; Python RSS watchdog cap=512 MiB\n"
        "state_id=a05c3e26ca04e5c86fc8429e16d95753438c0785a3526174fc759c41183d8ba4\n"
        "budget=18\n" + f"rows={cert2.PREFIX!r}\n"
        f"checkpoint_sha256={file_sha(checkpoint_path)}\n"
        f"cache_sha256={file_sha(cache_path)}\n"
        "second-timeout provenance replay matched certificate before factorisation\n"
    )
    isolated(PROV2_PATH, expected, 75)
    return outer, inner, checkpoint


class MultiPruner(BASE_PRUNER):
    pending_events = []

    def __init__(self, *args, **kwargs):
        require(VERIFIED == REGISTRY_SHA256, "registry not replayed")
        super().__init__(*args, **kwargs)

    def __call__(self, denominator, budget, accepted_rows):
        entry = BY_DENOMINATOR.get(denominator)
        if entry is None or budget > entry["maximum_budget"]:
            return super().__call__(denominator, budget, accepted_rows)
        require(type(budget) is int and 0 <= budget <= entry["maximum_budget"],
                "invalid exact-prune budget")
        if entry["id"] == "timeout2-forced-331-power" and budget == 18:
            require(tuple(accepted_rows) == cert2.PREFIX,
                    "forced-successor target prefix changed")
            residual = Fraction(2 * 2**55, 2**55 + 1)
            for row in accepted_rows:
                residual /= cert2.ABUNDANCE(row)
            require(
                residual == Fraction(cert2.RESIDUAL_NUMERATOR, cert2.RESIDUAL_DENOMINATOR),
                "forced-successor residual numerator changed",
            )
        type(self).pending_events.append({
            "certificate_id": entry["id"], "target_sha256": target_sha(denominator),
            "budget": budget, "accepted_rows_sha256": sha256(json.dumps(
                list(accepted_rows), separators=(",", ":"),
            ).encode()).hexdigest(),
        })
        self.calls += 1
        self.prunes += 1
        print(f"audited exact prune {entry['id']}: "
              f"{entry['required_future_bases']} bases > contradiction budget "
              f"{entry['contradiction_budget']}", flush=True)
        return True


def install_dispatcher():
    require(VERIFIED == REGISTRY_SHA256, "registry not verified")
    manager.support.SupportPruner = MultiPruner
    factors = manager.ENUMERATE.__globals__["certified_factors"]
    if getattr(factors, "_multi_registry", None) == REGISTRY_SHA256:
        return

    def guarded(value):
        if value in BY_DENOMINATOR:
            raise ArithmeticError("attempted to factor an exact certified denominator")
        return factors(value)

    guarded._multi_registry = REGISTRY_SHA256
    manager.ENUMERATE.__globals__["certified_factors"] = guarded
    manager.support.MODULE["certified_factors"] = guarded
    base.GENERIC_GLOBALS["certified_factors"] = guarded


def canonical_digest(document):
    payload = {key: value for key, value in document.items() if key != "digest"}
    return sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def validate_outer(document):
    require(document.get("schema") == SCHEMA, "outer schema mismatch")
    require(document.get("driver_sha256") == DRIVER_SHA256, "driver mismatch")
    require(document.get("manager_sha256") == MANAGER_SHA256, "manager mismatch")
    require(document.get("registry_sha256") == REGISTRY_SHA256, "registry mismatch")
    require(document.get("registry") == list(REGISTRY_PUBLIC), "registry content mismatch")
    require(isinstance(document.get("inner_descriptor_path"), str)
            and Path(document["inner_descriptor_path"]).is_absolute(),
            "inner path must be absolute")
    require(document.get("digest") == canonical_digest(document), "outer digest mismatch")


def read_outer(path):
    with open(path) as stream:
        document = json.load(stream)
    validate_outer(document)
    return document


def validate_checkpoint(checkpoint, verify_digest=True):
    manager.validate_checkpoint(checkpoint, verify_digest=verify_digest)
    require(checkpoint.get("exact_prune_schema") == LEDGER_SCHEMA, "ledger schema mismatch")
    require(checkpoint.get("exact_prune_registry_sha256") == REGISTRY_SHA256,
            "ledger registry mismatch")
    events = checkpoint.get("exact_prune_events")
    require(isinstance(events, list), "events must be a list")
    seen = set()
    previous_operation = -1
    counts_by_operation = {}
    refinements = {entry["parent"]: entry for entry in checkpoint["refinements"]}
    completions = {entry["parent"]: entry for entry in checkpoint["completions"]}
    for index, event in enumerate(events):
        require(event.get("event_index") == index, "event order changed")
        op = event.get("operation_index")
        require(type(op) is int and 0 <= op < len(checkpoint["operations"]),
                "event operation invalid")
        require(op >= previous_operation, "event operations are not canonical")
        previous_operation = op
        require(event.get("parent") == checkpoint["operations"][op]["parent"],
                "event parent mismatch")
        entry = BY_ID.get(event.get("certificate_id"))
        require(entry is not None, "unknown event certificate")
        require(event.get("target_sha256") == target_sha(entry["denominator"]),
                "event target mismatch")
        require(type(event.get("budget")) is int
                and 0 <= event["budget"] <= entry["maximum_budget"],
                "event budget invalid")
        require(isinstance(event.get("accepted_rows_sha256"), str)
                and len(event["accepted_rows_sha256"]) == 64, "row digest invalid")
        key = (op, event["certificate_id"], event["accepted_rows_sha256"])
        require(key not in seen, "duplicate exact-prune event")
        seen.add(key)
        counts_by_operation[op] = counts_by_operation.get(op, 0) + 1
    require(len(events) <= checkpoint["support_prunes"],
            "exact events exceed total prunes")
    for op, count in counts_by_operation.items():
        operation = checkpoint["operations"][op]
        results = refinements if operation["kind"] == "refine" else completions
        require(count <= results[operation["parent"]]["support_prunes"],
                "exact events exceed operation support prunes")


def without_multi(checkpoint):
    return {key: value for key, value in base.logical_checkpoint(checkpoint).items()
            if key not in {"exact_prune_schema", "exact_prune_registry_sha256",
                           "exact_prune_events"}}


def clone_cache(source, target):
    paths = sorted((source.path, target.path), key=lambda path: str(path.resolve()))
    with ExitStack() as stack:
        for path in paths:
            stack.enter_context(base.cache_module.locked(path))
        source_document = source._load()
        target_document = target._load()
        target_document["factors"] = deepcopy(source_document["factors"])
        target_document["classifications"] = deepcopy(source_document["classifications"])
        base.cache_module.atomic_write(target.path, target_document)
    cloned = base.make_cache(target.path, target.document["cache_id"])
    require(cloned.document["factors"] == source_document["factors"]
            and cloned.document["classifications"] == source_document["classifications"],
            "cache maps changed during clone")
    return cloned


def initialise_run(source_outer, outer_path, inner_path, checkpoint_path, cache_path,
                   replay_provenance=True):
    paths = tuple(Path(path).resolve() for path in (
        source_outer, outer_path, inner_path, checkpoint_path, cache_path,
    ))
    source_outer, outer_path, inner_path, checkpoint_path, cache_path = paths
    require(source_outer == AUDITED_SOURCE_OUTER,
            "source outer is not the independently replayed run")
    verify_certificates()
    if replay_provenance:
        source_document, source_inner, source_checkpoint = verify_provenance(source_outer)
    else:
        source_document, source_inner, source_checkpoint, _ = \
            source_driver.load_bound_run(source_outer)
    source_checkpoint_path = Path(source_inner["checkpoint_path"])
    source_cache_path = Path(source_inner["cache_path"])
    source_inner_path = Path(source_document["inner_descriptor_path"])
    require(len({*paths, source_inner_path, source_checkpoint_path, source_cache_path}) == 8,
            "artifacts must be pairwise distinct")
    with base.exclusive_checkpoints((source_outer, source_inner_path, outer_path)):
        if outer_path.exists():
            raise FileExistsError(outer_path)
        source_bytes = {path: path.read_bytes() for path in (
            source_outer, source_checkpoint_path, source_cache_path,
        )}
        source_cache = base.make_cache(source_cache_path, source_inner["cache_id"])
        base.initialise_run(source_checkpoint_path, inner_path, checkpoint_path, cache_path)
        inner = base.read_descriptor(inner_path)
        target_cache = clone_cache(source_cache, base.make_cache(cache_path, inner["cache_id"]))
        target = manager.load_checkpoint(checkpoint_path)
        require(without_multi(target) == without_multi(source_checkpoint),
                "frontier coverage changed")
        target.update(
            exact_prune_schema=LEDGER_SCHEMA,
            exact_prune_registry_sha256=REGISTRY_SHA256,
            exact_prune_events=[],
        )
        manager.atomic_write(checkpoint_path, target)
        validate_checkpoint(target)
        require(all(path.read_bytes() == source_bytes[path] for path in source_bytes),
                "source artifact changed")
        document = {
            "schema": SCHEMA, "driver_sha256": DRIVER_SHA256,
            "manager_sha256": MANAGER_SHA256, "registry_sha256": REGISTRY_SHA256,
            "registry": list(REGISTRY_PUBLIC),
            "inner_descriptor_path": str(inner_path),
            "inner_descriptor_sha256": file_sha(inner_path),
            "source_outer_path": str(source_outer),
            "source_outer_sha256": file_sha(source_outer),
            "source_checkpoint_sha256": file_sha(source_checkpoint_path),
            "source_cache_sha256": file_sha(source_cache_path),
        }
        base.atomic_write_document(outer_path, document)
        validate_outer(document)
    return document, target, target_cache


def load_bound_run(outer_path):
    document = read_outer(outer_path)
    verify_certificates()
    inner_path = Path(document["inner_descriptor_path"])
    require(file_sha(inner_path) == document["inner_descriptor_sha256"],
            "inner descriptor changed")
    inner, checkpoint, cache = base.load_bound_run(inner_path)
    validate_checkpoint(checkpoint)
    install_dispatcher()
    return document, inner, checkpoint, cache


def attach_events(checkpoint, operation_index, parent):
    for pending in MultiPruner.pending_events:
        checkpoint["exact_prune_events"].append({
            "event_index": len(checkpoint["exact_prune_events"]),
            "operation_index": operation_index, "parent": parent, **pending,
        })
    MultiPruner.pending_events = []
    validate_checkpoint(checkpoint, verify_digest=False)


def print_status(checkpoint, cache):
    print(json.dumps({
        "pending": len(checkpoint["pending"]), "completed_tasks": checkpoint["completed_tasks"],
        "solutions": checkpoint["solutions"], "enumerator_visits": checkpoint["enumerator_visits"],
        "support_prunes": checkpoint["support_prunes"],
        "exact_prune_events": len(checkpoint["exact_prune_events"]),
        "cache_id": cache.descriptor["cache_id"],
        "cached_factors": len(cache.document["factors"]),
        "cached_classifications": len(cache.document["classifications"]),
    }, sort_keys=True))


def selftest(source_outer):
    verify_certificates()
    for entry in REGISTRY:
        MultiPruner.pending_events = []
        pruner = MultiPruner(verbose=False)
        rows = cert2.PREFIX if entry["id"] == "timeout2-forced-331-power" else ()
        require(pruner(entry["denominator"], entry["maximum_budget"], rows),
                "target not pruned")
        require(not pruner(entry["denominator"], entry["maximum_budget"] + 1, rows),
                "target pruned above budget")
    try:
        MultiPruner(verbose=False)(cert2.RESIDUAL_DENOMINATOR, 18, ())
    except ValueError:
        pass
    else:
        raise AssertionError("forced-successor prefix mismatch accepted")
    require(MultiPruner(verbose=False)(cert2.RESIDUAL_DENOMINATOR, 17, ()),
            "direct 18-support contradiction failed below budget 18")
    for invalid in (-1, True):
        try:
            MultiPruner(verbose=False)(REGISTRY[0]["denominator"], invalid, ())
        except ValueError:
            pass
        else:
            raise AssertionError("invalid target budget accepted")
    with TemporaryDirectory() as temporary:
        root = Path(temporary)
        _, target, cloned = initialise_run(
            source_outer, root / "outer.json", root / "inner.json",
            root / "frontier.json", root / "cache.json", replay_provenance=False,
        )
        _, _, loaded, loaded_cache = load_bound_run(root / "outer.json")
        require(without_multi(target) == without_multi(loaded), "frontier reload changed")
        _, _, _, source_cache = source_driver.load_bound_run(source_outer)
        require(cloned.document["cache_id"] != source_cache.document["cache_id"],
                "cache identity was reused")
        require(cloned.document["factors"] == source_cache.document["factors"]
                and cloned.document["classifications"] == source_cache.document["classifications"],
                "cache map clone mismatch")
        require(loaded_cache.descriptor == cloned.descriptor, "cache reload changed")
        install_dispatcher()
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
                raise AssertionError("target reached factorisation")
    print("cached multi-exact-prune driver self-test passed")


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
            source = arguments.source_outer or (
                DIRECTORY / "checkpoints" / "a55-simple5-cached-timeout-prune-v1-run.json"
            )
            selftest(source)
            return
        if arguments.outer is None:
            parser.error("outer descriptor path required")
        if arguments.action == "init":
            if not all((arguments.source_outer, arguments.inner,
                        arguments.checkpoint, arguments.cache)):
                parser.error("init requires source, inner, checkpoint and cache paths")
            _, checkpoint, cache = initialise_run(
                arguments.source_outer, arguments.outer, arguments.inner,
                arguments.checkpoint, arguments.cache,
            )
            print_status(checkpoint, cache)
            return
        outer_path = Path(arguments.outer).resolve()
        with base.exclusive_path(outer_path):
            outer = read_outer(outer_path)
            inner = base.read_descriptor(outer["inner_descriptor_path"])
            checkpoint_path = inner["checkpoint_path"]
            with manager.exclusive_checkpoint(checkpoint_path):
                _, _, checkpoint, cache = load_bound_run(outer_path)
                if arguments.action == "status":
                    print_status(checkpoint, cache)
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
                    attach_events(checkpoint, operation, parent)
                    manager.atomic_write(checkpoint_path, checkpoint)
                print_status(checkpoint, cache)
    finally:
        manager.support.PARI.close()


if __name__ == "__main__":
    main()
