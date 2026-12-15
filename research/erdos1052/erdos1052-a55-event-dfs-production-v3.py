#!/usr/bin/env python3
"""Isolated production-v3 qualification of the fourth exact a=55 prune.

This module extends the hash-pinned production-v2 adapter in process.  It does
not migrate or resume a saved event log.  ``selftest`` uses a temporary clone
of the audited v2 source frontier and leaves all source artefacts unchanged.
"""

from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, prod
from pathlib import Path
from subprocess import PIPE, run
import sys
import tempfile


DIRECTORY = Path(__file__).resolve().parent
ADAPTER_PATH = Path(__file__).resolve()
V2_ADAPTER_PATH = DIRECTORY / "erdos1052-a55-event-dfs-production-v2.py"
V2_ADAPTER_SHA256 = "4ad0d7b5c165459623703db62156a2cc6ee7295767a64b5a976c7033af6d7cff"
CERT4_PATH = DIRECTORY / "erdos1052-a55-simple5-cached-timeout4-successor-exclusion.py"
PROV4_PATH = DIRECTORY / "erdos1052-a55-simple5-cached-timeout4-provenance-discovery.py"
CERT4_SHA256 = "a25675266a73d6983d6738308ff188304e609852e5f5a7d25c5dd3e064ac1056"
PROV4_SHA256 = "b83dd3763a09cf071697180d8d3af61a3732c077bcf074441815f5c69bb6d6a6"
SCHEMA = "erdos1052-event-dfs-production-manifest-v3"
MODE = "production-v3-four-exact-prunes"
ADAPTER_SHA256 = sha256(ADAPTER_PATH.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load_module(name, path, expected):
    require(file_sha(path) == expected, f"pinned module changed: {Path(path).name}")
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


require(sys.flags.optimize == 0, "optimised Python disables audited assertions")
v2 = load_module("erdos1052_event_dfs_production_v3_base", V2_ADAPTER_PATH,
                 V2_ADAPTER_SHA256)
cert4 = load_module("erdos1052_event_dfs_production_v3_cert4", CERT4_PATH,
                    CERT4_SHA256)
multi, core, base, manager = v2.multi, v2.core, v2.base, v2.manager

OriginalPruner = multi.MultiPruner
ORIGINAL_REGISTRY = multi.REGISTRY
ORIGINAL_REGISTRY_PUBLIC = multi.REGISTRY_PUBLIC
ORIGINAL_REGISTRY_SHA256 = multi.REGISTRY_SHA256
ORIGINAL_BY_DENOMINATOR = multi.BY_DENOMINATOR
ORIGINAL_BY_ID = multi.BY_ID
ORIGINAL_VALIDATE_EVENT_ROW_DIGEST = multi.validate_event_row_digest
ORIGINAL_MANIFEST_DOCUMENT = v2.manifest_document
ORIGINAL_VALIDATE_MANIFEST = v2.validate_manifest
ORIGINAL_SOURCE_SNAPSHOT = v2.source_snapshot


FOURTH_ENTRY = {
    "id": "timeout4-forced-11-power",
    "denominator": cert4.RESIDUAL_DENOMINATOR,
    "maximum_budget": 18,
    "required_future_bases": 18,
    "contradiction_budget": 17,
    "proof_kind": "forced_successor",
    "certificate_sha256": CERT4_SHA256,
    "provenance_sha256": PROV4_SHA256,
}
REGISTRY = (*ORIGINAL_REGISTRY, FOURTH_ENTRY)
REGISTRY_PUBLIC = tuple({
    **entry,
    "denominator": str(entry["denominator"]),
    "target_sha256": multi.runtime.target_sha(entry["denominator"]),
} for entry in REGISTRY)
REGISTRY_SHA256 = sha256(json.dumps(
    REGISTRY_PUBLIC, sort_keys=True, separators=(",", ":"),
).encode()).hexdigest()
BY_DENOMINATOR = {entry["denominator"]: entry for entry in REGISTRY}
BY_ID = {entry["id"]: entry for entry in REGISTRY}
require(len(BY_DENOMINATOR) == len(BY_ID) == len(REGISTRY) == 4,
        "four-rule registry is not injective")
require(all(entry["required_future_bases"] > entry["contradiction_budget"]
            for entry in REGISTRY), "non-strict exact-prune certificate")


def accepted_rows_digest(rows):
    return sha256(json.dumps(list(rows), separators=(",", ":")).encode()).hexdigest()


FOURTH_PREFIX_SHA256 = accepted_rows_digest(cert4.PREFIX)


class FourPruner(OriginalPruner):
    """Add the audited fourth target without weakening any v2 rule."""

    pending_events = []

    def __call__(self, denominator, budget, accepted_rows):
        if denominator != cert4.RESIDUAL_DENOMINATOR or budget > 18:
            return super().__call__(denominator, budget, accepted_rows)
        require(type(budget) is int and 0 <= budget <= 18,
                "invalid fourth exact-prune budget")
        support_product = prod(base_value for base_value, _ in cert4.SUPPORT_FACTORS)
        require(all(type(row) is int and row > 1
                    and gcd(row, support_product) == 1 for row in accepted_rows),
                "fourth target support overlaps an accepted row")
        if budget == 18:
            require(tuple(accepted_rows) == cert4.PREFIX,
                    "fourth forced-successor target prefix changed")
            residual = Fraction(2 * 2**55, 2**55 + 1)
            for row in accepted_rows:
                residual /= cert4.ABUNDANCE(row)
            require(residual == Fraction(
                cert4.RESIDUAL_NUMERATOR, cert4.RESIDUAL_DENOMINATOR,
            ), "fourth forced-successor residual changed")

        type(self).pending_events.append({
            "certificate_id": FOURTH_ENTRY["id"],
            "target_sha256": multi.runtime.target_sha(denominator),
            "budget": budget,
            "accepted_rows_sha256": accepted_rows_digest(accepted_rows),
        })
        self.calls += 1
        self.prunes += 1
        print("audited exact prune timeout4-forced-11-power: "
              "18 bases > contradiction budget 17", flush=True)
        return True


def validate_event_row_digest(event):
    ORIGINAL_VALIDATE_EVENT_ROW_DIGEST(event)
    if event.get("certificate_id") == FOURTH_ENTRY["id"] \
            and event.get("budget") == 18:
        require(event.get("accepted_rows_sha256") == FOURTH_PREFIX_SHA256,
                "fourth forced-successor event row digest mismatch")


def install_four_registry():
    """Install the extension only in this process's private module object."""
    multi.MultiPruner = FourPruner
    multi.REGISTRY = REGISTRY
    multi.REGISTRY_PUBLIC = REGISTRY_PUBLIC
    multi.REGISTRY_SHA256 = REGISTRY_SHA256
    multi.BY_DENOMINATOR = BY_DENOMINATOR
    multi.BY_ID = BY_ID
    multi.validate_event_row_digest = validate_event_row_digest


def verify_inherited_registry():
    """Replay v2 pins under their original registry, then reinstall v3."""
    multi.REGISTRY = ORIGINAL_REGISTRY
    multi.REGISTRY_PUBLIC = ORIGINAL_REGISTRY_PUBLIC
    multi.REGISTRY_SHA256 = ORIGINAL_REGISTRY_SHA256
    multi.BY_DENOMINATOR = ORIGINAL_BY_DENOMINATOR
    multi.BY_ID = ORIGINAL_BY_ID
    try:
        multi.verify_certificates()
        # The v2 source reader is a deliberately separate v1 module instance.
        multi.source_driver.verify_certificates()
    finally:
        install_four_registry()


def source_snapshot():
    """Read the immutable v2 frontier under exactly its three-rule registry."""
    multi.REGISTRY = ORIGINAL_REGISTRY
    multi.REGISTRY_PUBLIC = ORIGINAL_REGISTRY_PUBLIC
    multi.REGISTRY_SHA256 = ORIGINAL_REGISTRY_SHA256
    multi.BY_DENOMINATOR = ORIGINAL_BY_DENOMINATOR
    multi.BY_ID = ORIGINAL_BY_ID
    try:
        return ORIGINAL_SOURCE_SNAPSHOT()
    finally:
        install_four_registry()


# The v2 adapter consistently resolves these attributes through its private,
# hash-pinned module object.  Extending that object cannot affect another
# process or the saved v2 driver/frontier.
install_four_registry()
v2.source_snapshot = source_snapshot


def manifest_document(snapshot, target_cache_path, target_cache):
    document = ORIGINAL_MANIFEST_DOCUMENT(snapshot, target_cache_path, target_cache)
    document.update({
        "schema": SCHEMA,
        "adapter_sha256": ADAPTER_SHA256,
        "mode": MODE,
        "v3_certificate_sha256": CERT4_SHA256,
        "v3_provenance_sha256": PROV4_SHA256,
    })
    document["digest"] = v2.digest({key: value for key, value in document.items()
                                    if key != "digest"})
    return document


def validate_manifest(document, *, refresh_source=True):
    v2.exact_keys(document, {
        "schema", "adapter_sha256", "core_sha256", "v2_driver_sha256",
        "mode", "case", "roots", "baseline", "registry_sha256", "registry",
        "source", "cache", "v3_certificate_sha256", "v3_provenance_sha256",
        "digest",
    }, "production-v3 manifest keys mismatch")
    require(document["schema"] == SCHEMA, "production-v3 schema mismatch")
    require(document["adapter_sha256"] == ADAPTER_SHA256,
            "production-v3 adapter changed")
    require(document["mode"] == MODE, "production-v3 mode mismatch")
    require(document["v3_certificate_sha256"] == CERT4_SHA256
            and document["v3_provenance_sha256"] == PROV4_SHA256,
            "fourth certificate binding changed")
    require(document["registry_sha256"] == REGISTRY_SHA256
            and document["registry"] == list(REGISTRY_PUBLIC),
            "four-rule registry changed")
    require(document["digest"] == v2.digest({
        key: value for key, value in document.items() if key != "digest"
    }), "production-v3 manifest digest mismatch")

    translated = deepcopy(document)
    translated.pop("v3_certificate_sha256")
    translated.pop("v3_provenance_sha256")
    translated["schema"] = v2.SCHEMA
    translated["adapter_sha256"] = v2.ADAPTER_SHA256
    translated["mode"] = "production-v2"
    translated["digest"] = v2.digest({key: value for key, value in translated.items()
                                      if key != "digest"})
    ORIGINAL_VALIDATE_MANIFEST(translated, refresh_source=refresh_source)


v2.manifest_document = manifest_document
v2.validate_manifest = validate_manifest


CERT4_OUTPUT = (
    "fourth cached target prefix rows=20, budget=18\n"
    "exact denominator support bases=18\n"
    "forced next row=11^116, remaining budget=17\n"
    "new coprime successor block forces at least 18 bases > 17\n"
    "fourth cached target state excluded without new factorisation\n"
)


def isolated(path, timeout):
    result = run([sys.executable, str(path)], cwd=DIRECTORY, text=True,
                 stdout=PIPE, stderr=PIPE, timeout=timeout, check=False)
    require(result.returncode == 0, f"{path.name} failed: {result.stderr.strip()}")
    return result.stdout


def verify_fourth_artifacts(snapshot):
    require(file_sha(CERT4_PATH) == CERT4_SHA256, "fourth certificate changed")
    require(file_sha(PROV4_PATH) == PROV4_SHA256, "fourth provenance changed")
    require(isolated(CERT4_PATH, 30) == CERT4_OUTPUT,
            "fourth certificate output changed")
    provenance = isolated(PROV4_PATH, 75)
    expected_lines = {
        "RLIMIT_AS unavailable; Python RSS watchdog cap=512 MiB",
        "state_id=a05c3e26ca04e5c86fc8429e16d95753438c0785a3526174fc759c41183d8ba4",
        "budget=18",
        f"rows={cert4.PREFIX!r}",
        f"residual_numerator={cert4.RESIDUAL_NUMERATOR}",
        f"residual_denominator={cert4.RESIDUAL_DENOMINATOR}",
        f"checkpoint_sha256={file_sha(snapshot['frontier_path'])}",
        f"cache_sha256={file_sha(snapshot['cache_path'])}",
        "fourth target provenance replay matched before factorisation",
    }
    require(set(provenance.splitlines()) == expected_lines
            and len(provenance.splitlines()) == len(expected_lines),
            "fourth provenance output changed")


def selftest():
    # The source reader deliberately refuses to install its factor dispatcher
    # until all three inherited certificate pins have been replayed.
    verify_inherited_registry()
    snapshot = v2.source_snapshot()
    source_paths = (v2.SOURCE_OUTER, snapshot["inner_path"],
                    snapshot["frontier_path"], snapshot["cache_path"])
    before = {path: path.read_bytes() for path in source_paths}
    verify_fourth_artifacts(snapshot)

    exact_rows = {
        ORIGINAL_REGISTRY[0]["id"]: (),
        ORIGINAL_REGISTRY[1]["id"]: multi.runtime.cert2.PREFIX,
        ORIGINAL_REGISTRY[2]["id"]: multi.cert3.PREFIX,
        FOURTH_ENTRY["id"]: cert4.PREFIX,
    }
    for entry in REGISTRY:
        FourPruner.pending_events = []
        pruner = FourPruner(verbose=False)
        rows = exact_rows[entry["id"]]
        require(pruner(entry["denominator"], entry["maximum_budget"], rows),
                f"registered target was not pruned: {entry['id']}")
        require(not pruner(entry["denominator"], entry["maximum_budget"] + 1, rows),
                f"registered target pruned above its budget: {entry['id']}")
    for bad_rows in ((), cert4.PREFIX[:-1]):
        try:
            FourPruner(verbose=False)(cert4.RESIDUAL_DENOMINATOR, 18, bad_rows)
        except ValueError:
            pass
        else:
            raise AssertionError("fourth target accepted a non-certified prefix")
    require(FourPruner(verbose=False)(cert4.RESIDUAL_DENOMINATOR, 17, ()),
            "fourth direct-support contradiction failed below budget 18")
    try:
        FourPruner(verbose=False)(cert4.RESIDUAL_DENOMINATOR, 17, (11,))
    except ValueError:
        pass
    else:
        raise AssertionError("fourth target accepted used support")

    with tempfile.TemporaryDirectory() as temporary_name:
        root = Path(temporary_name)
        state = v2.initialise(root / "events", root / "cache.json")
        require(state["manifest"]["schema"] == SCHEMA
                and state["manifest"]["mode"] == MODE
                and len(state["manifest"]["registry"]) == 4,
                "temporary production-v3 manifest mismatch")
        report = v2.status(state)
        require(report["pending_work_items"] == 186 and report["operations"] == 0
                and report["visits"] == 197 and report["prunes"] == 0,
                "temporary production-v3 clone status mismatch")

        rows = tuple(cert4.PREFIX[1:])
        synthetic = core.encode_state(
            Fraction(cert4.RESIDUAL_NUMERATOR, cert4.RESIDUAL_DENOMINATOR),
            FOURTH_ENTRY["maximum_budget"], rows[-1], {5}, rows, False)
        work = core.state_work(synthetic)
        result = v2.derive_at(work, state["runtime"], 73)
        require(result["outcome"]["kind"] == "pruned"
                and result["prune_delta"] == 1
                and len(result["exact_events"]) == 1
                and result["exact_events"][0]["certificate_id"]
                == FOURTH_ENTRY["id"],
                "fourth target did not derive a linked exact prune")
        document = core.operation_document(73, "0" * 64, work, result)
        v2.validate_operation(document, 73, "0" * 64, work, state["runtime"])

        tampered = deepcopy(document)
        tampered["exact_events"][0]["accepted_rows_sha256"] = "0" * 64
        tampered["digest"] = v2.digest({key: value for key, value in tampered.items()
                                        if key != "digest"})
        try:
            v2.validate_operation(tampered, 73, "0" * 64, work,
                                  state["runtime"])
        except ValueError:
            pass
        else:
            raise AssertionError("tampered fourth exact-prune event was accepted")

        try:
            state["runtime"].factors(cert4.RESIDUAL_DENOMINATOR)
        except ArithmeticError:
            pass
        else:
            raise AssertionError("fourth target reached factorisation")

    require(all(path.read_bytes() == value for path, value in before.items()),
            "production-v3 self-test changed a source artefact")
    print("production v3 four-exact-prune qualification passed")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "status", "run", "selftest"))
    parser.add_argument("event_log", nargs="?")
    parser.add_argument("--cache")
    parser.add_argument("--max-operations", type=int)
    parser.add_argument("--memory-mib", type=int, default=2048)
    parser.add_argument("--wall-seconds", type=float)
    arguments = parser.parse_args()
    try:
        if arguments.action == "selftest":
            selftest()
            return
        if arguments.event_log is None:
            parser.error("event-log path is required")
        if arguments.action == "init":
            if arguments.cache is None:
                parser.error("init requires --cache")
            state = v2.initialise(arguments.event_log, arguments.cache)
        elif arguments.action == "status":
            state = v2.load(arguments.event_log)
        else:
            if arguments.max_operations is None:
                parser.error("run requires an explicit --max-operations")
            state = v2.run(arguments.event_log, arguments.max_operations,
                           arguments.memory_mib, arguments.wall_seconds)
        print(json.dumps(v2.status(state), sort_keys=True))
    finally:
        manager.support.PARI.close()


if __name__ == "__main__":
    main()
