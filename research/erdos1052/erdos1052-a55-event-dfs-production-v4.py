#!/usr/bin/env python3
"""Fixture-only production-v4 semantics for primitive-order saturation prunes.

Version 4 never reinterprets a version-3 operation. It exposes a distinct
manifest, operation schema, exact-event schema and verifier for a future
v3-to-v4 boundary. The self-test writes only temporary fixtures and does not
advance any saved search state.
"""

from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys
import tempfile


DIRECTORY = Path(__file__).resolve().parent
ADAPTER_PATH = Path(__file__).resolve()
V3_PATH = DIRECTORY / "erdos1052-a55-event-dfs-production-v3.py"
SATURATION_PATH = DIRECTORY / "erdos1052-primitive-order-saturation-prune.py"
V3_SHA256 = "fb9158863c101cfc9d0bf54dc6f6812dbfdffbd22d5b468cbb97e437c88eda8f"
SATURATION_SHA256 = "88da5f811aa41ab2f1eaba33211890b70396e2b5cc0788d12e5b19e25fefead4"
CERTIFICATE_SPECS = (
    ("timeout2-primitive-order-saturation",
     "erdos1052-a55-simple5-cached-timeout2-successor-exclusion.py",
     "b39ab6aa92fb2a714b425b1be57164a5897b63b6749b403bc89b7271710ff327",
     "c7570ee871be7f88ef217c8951a87c23ceb428e347bd30228dee9bd9fa6d3ad0",
     331, 48),
    ("timeout3-primitive-order-saturation",
     "erdos1052-a55-simple5-cached-timeout3-successor-exclusion.py",
     "58d9e012f58c90117ab13946c067cd3db6d1233ac9a722543e14c97216e32f60",
     "af62a6568de8ca236224018dfda0e243ad172d8491cabf095892ef4d06f92f51",
     11, 116),
    ("timeout4-primitive-order-saturation",
     "erdos1052-a55-simple5-cached-timeout4-successor-exclusion.py",
     "a25675266a73d6983d6738308ff188304e609852e5f5a7d25c5dd3e064ac1056",
     "b83dd3763a09cf071697180d8d3af61a3732c077bcf074441815f5c69bb6d6a6",
     11, 116),
)

MANIFEST_SCHEMA = "erdos1052-event-dfs-production-manifest-v4"
OPERATION_SCHEMA = "erdos1052-event-dfs-operation-v4"
EVENT_SCHEMA = "erdos1052-exact-saturation-prune-event-v4"
REGISTRY_SCHEMA = "erdos1052-primitive-order-saturation-registry-v4"
CANDIDATE_SCHEMA = "erdos1052-exact-singleton-candidate-v1"
MODE = "production-v4-saturation-registry-fixture-only"
SEMANTIC_UPGRADE = "v3-prefix-replay-then-v4-suffix-no-reinterpretation"
MAX_EVENT_BYTES = 2 * 1024 * 1024
MAX_CANDIDATE_ROW_BITS = 4096
MAX_REGISTRY_ENTRIES = 16
ADAPTER_SHA256 = sha256(ADAPTER_PATH.read_bytes()).hexdigest()


class V4Error(ValueError):
    pass


def require(condition, message, error=V4Error):
    if not condition:
        raise error(message)


def canonical_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")


def digest(value):
    return sha256(canonical_bytes(value)).hexdigest()


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load_module(name, path, expected):
    require(file_sha(path) == expected, f"pinned module changed: {Path(path).name}")
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path}")
    module = module_from_spec(specification)
    # dataclasses resolves annotations through the importing module registry.
    sys.modules[name] = module
    try:
        specification.loader.exec_module(module)
    except Exception:
        sys.modules.pop(name, None)
        raise
    return module


require(sys.flags.optimize == 0, "optimised Python disables audited assertions")
v3 = load_module("erdos1052_event_dfs_production_v4_base", V3_PATH, V3_SHA256)
saturation = load_module("erdos1052_event_dfs_production_v4_saturation",
                         SATURATION_PATH, SATURATION_SHA256)
core = v3.core

CERTIFICATES = []
for index, (_identifier, filename, certificate_sha, _provenance_sha,
           _base, _exponent) in enumerate(CERTIFICATE_SPECS):
    CERTIFICATES.append(load_module(
        f"erdos1052_event_dfs_production_v4_certificate_{index}",
        DIRECTORY / filename, certificate_sha))

PRUNE_LIMITS = saturation.Limits(
    max_integer_bits=4096, max_primes=128,
    max_exponent_bits=64, gp_timeout_seconds=20)
LIMITS_DOCUMENT = {
    "max_integer_bits": PRUNE_LIMITS.max_integer_bits,
    "max_primes": PRUNE_LIMITS.max_primes,
    "max_exponent_bits": PRUNE_LIMITS.max_exponent_bits,
    "gp_timeout_seconds": PRUNE_LIMITS.gp_timeout_seconds,
    "max_event_bytes": MAX_EVENT_BYTES,
    "max_candidate_row_bits": MAX_CANDIDATE_ROW_BITS,
    "max_registry_entries": MAX_REGISTRY_ENTRIES,
}


def rows_digest(rows):
    return sha256(json.dumps(list(rows), separators=(",", ":")).encode()).hexdigest()


def support_digest(factors):
    return digest([[int(prime), int(exponent)] for prime, exponent in sorted(factors)])


def prefixes_digest(prefix):
    return digest(sorted(map(int, prefix)))


RULES = []
for spec, certificate in zip(CERTIFICATE_SPECS, CERTIFICATES):
    identifier, filename, certificate_sha, provenance_sha, base, exponent = spec
    require(certificate.FORCED_ROW == base**exponent,
            f"candidate power changed: {identifier}")
    require(certificate.FORCED_ROW.bit_length() <= MAX_CANDIDATE_ROW_BITS,
            f"candidate exceeds row bit limit: {identifier}")
    RULES.append({
        "id": identifier, "certificate": certificate,
        "certificate_filename": filename,
        "certificate_sha256": certificate_sha,
        "provenance_sha256": provenance_sha,
        "denominator": certificate.RESIDUAL_DENOMINATOR,
        "candidate_base": base, "candidate_exponent": exponent,
    })

require(len(RULES) <= MAX_REGISTRY_ENTRIES, "v4 registry exceeds its entry limit")
require(len({rule["id"] for rule in RULES}) == len(RULES),
        "v4 registry identifiers collide")
require(len({rule["denominator"] for rule in RULES}) == len(RULES),
        "v4 registry denominators collide")
RULE_BY_ID = {rule["id"]: rule for rule in RULES}
RULE_BY_DENOMINATOR = {rule["denominator"]: rule for rule in RULES}


def public_rule(rule):
    certificate = rule["certificate"]
    row = certificate.FORCED_ROW
    return {
        "id": rule["id"], "proof_kind": "primitive_order_saturation",
        "denominator": str(rule["denominator"]),
        "target_sha256": v3.multi.runtime.target_sha(rule["denominator"]),
        "maximum_budget": 18,
        "candidate_base": rule["candidate_base"],
        "candidate_exponent": rule["candidate_exponent"],
        "candidate_row_sha256": sha256(str(row).encode("ascii")).hexdigest(),
        "certificate_filename": rule["certificate_filename"],
        "certificate_sha256": rule["certificate_sha256"],
        "provenance_sha256": rule["provenance_sha256"],
        "saturation_module_sha256": SATURATION_SHA256,
        "decision_schema": saturation.SCHEMA, "theorem": saturation.THEOREM,
        "support_sha256": support_digest(certificate.SUPPORT_FACTORS),
        "prefix_bases_sha256": prefixes_digest(certificate.PREFIX),
        "limits": deepcopy(LIMITS_DOCUMENT),
    }


REGISTRY = {
    "schema": REGISTRY_SCHEMA, "semantic_upgrade": SEMANTIC_UPGRADE,
    "inherited_v3_adapter_sha256": V3_SHA256,
    "inherited_v3_registry_sha256": v3.REGISTRY_SHA256,
    "rules": [public_rule(rule) for rule in RULES],
}
REGISTRY_SHA256 = digest(REGISTRY)
VERIFIED = None


def exact_candidate(rule):
    """Recompute the pinned singleton candidate without factoring residual D."""
    certificate = rule["certificate"]
    residual = Fraction(certificate.RESIDUAL_NUMERATOR,
                        certificate.RESIDUAL_DENOMINATOR)
    minimum, maximum, forbidden = certificate.exact_next_row_interval(
        residual, set(certificate.PREFIX))
    eligible = certificate.eligible_cost_one_rows(minimum, maximum, forbidden)
    expected = ((certificate.FORCED_ROW, rule["candidate_base"]),)
    require(eligible == expected, "candidate is no longer the exact singleton")
    require(minimum == certificate.MINIMUM and maximum == certificate.MAXIMUM,
            "candidate interval changed")
    row = certificate.FORCED_ROW
    require(row == rule["candidate_base"] ** rule["candidate_exponent"],
            "candidate base/exponent no longer recompose the row")
    require(row.bit_length() <= MAX_CANDIDATE_ROW_BITS,
            "candidate row exceeds the v4 bit limit")
    document = {
        "schema": CANDIDATE_SCHEMA,
        "source_certificate_sha256": rule["certificate_sha256"],
        "minimum": minimum, "maximum": maximum,
        "forbidden_sha256": sha256(str(forbidden).encode("ascii")).hexdigest(),
        "eligible_count": 1, "row": row,
        "row_sha256": sha256(str(row).encode("ascii")).hexdigest(),
        "base": rule["candidate_base"], "exponent": rule["candidate_exponent"],
    }
    document["digest"] = digest(document)
    return document


def verify_registry():
    """Replay every immutable dependency before constructing a v4 runtime."""
    global VERIFIED
    require(file_sha(V3_PATH) == V3_SHA256, "pinned v3 adapter changed")
    require(file_sha(SATURATION_PATH) == SATURATION_SHA256,
            "pinned saturation module changed")
    v3.verify_inherited_registry()
    for spec, rule in zip(CERTIFICATE_SPECS, RULES):
        require(file_sha(DIRECTORY / spec[1]) == spec[2],
                f"pinned certificate changed: {spec[1]}")
        provenance_name = spec[1].replace(
            "successor-exclusion.py", "provenance-discovery.py")
        require(file_sha(DIRECTORY / provenance_name) == spec[3],
                f"pinned provenance changed: {provenance_name}")
        require(public_rule(rule) in REGISTRY["rules"],
                f"public v4 rule changed: {rule['id']}")
        exact_candidate(rule)
    require(digest(REGISTRY) == REGISTRY_SHA256, "v4 registry digest changed")
    VERIFIED = REGISTRY_SHA256
    return VERIFIED


def proof_inputs(rule):
    certificate = rule["certificate"]
    return {
        "residual_numerator": certificate.RESIDUAL_NUMERATOR,
        "residual_denominator": certificate.RESIDUAL_DENOMINATOR,
        "support_factors": [list(pair) for pair in certificate.SUPPORT_FACTORS],
        "prefix_bases": list(certificate.PREFIX), "budget": 18,
        "candidate_base": rule["candidate_base"],
        "candidate_exponent": rule["candidate_exponent"],
        "limits": {
            "max_integer_bits": PRUNE_LIMITS.max_integer_bits,
            "max_primes": PRUNE_LIMITS.max_primes,
            "max_exponent_bits": PRUNE_LIMITS.max_exponent_bits,
            "gp_timeout_seconds": PRUNE_LIMITS.gp_timeout_seconds,
        },
    }


def validate_cursor_for_rule(rule, work, accepted_rows, budget):
    certificate = rule["certificate"]
    core.validate_work(work)
    require(work["kind"] == "state", "saturation prune requires a stable state cursor")
    state = work["state"]
    require(state["id"] == core.state_id(state), "saturation cursor digest changed")
    require(state["residual"] == [certificate.RESIDUAL_NUMERATOR,
                                  certificate.RESIDUAL_DENOMINATOR],
            "saturation cursor residual changed")
    require(state["budget"] == budget == 18, "saturation cursor budget changed")
    require(tuple(accepted_rows) == certificate.PREFIX,
            "saturation cursor accepted rows changed")
    require(state["rows"] == list(certificate.PREFIX[1:])
            and state["previous"] == certificate.PREFIX[-1],
            "saturation cursor row stack changed")
    require(state["bases"] == list(certificate.PREFIX),
            "saturation cursor physical bases are incomplete")
    return state


def saturation_event(rule, work, sequence, accepted_rows, budget):
    state = validate_cursor_for_rule(rule, work, accepted_rows, budget)
    inputs = proof_inputs(rule)
    decision = saturation.decide(
        residual_numerator=inputs["residual_numerator"],
        residual_denominator=inputs["residual_denominator"],
        support_factors=inputs["support_factors"],
        prefix_bases=inputs["prefix_bases"], budget=inputs["budget"],
        candidate_base=inputs["candidate_base"],
        candidate_exponent=inputs["candidate_exponent"], limits=PRUNE_LIMITS)
    require(decision["applies"] and decision["pruned"],
            "registered saturation decision did not prune")
    candidate = exact_candidate(rule)
    event = {
        "schema": EVENT_SCHEMA, "certificate_id": rule["id"],
        "target_sha256": v3.multi.runtime.target_sha(rule["denominator"]),
        "budget": budget, "accepted_rows_sha256": rows_digest(accepted_rows),
        "operation_sequence": sequence, "before_state_id": state["id"],
        "proof_inputs": inputs, "proof_inputs_sha256": digest(inputs),
        "decision": decision, "decision_sha256": decision["digest"],
        "candidate": candidate, "candidate_base": rule["candidate_base"],
        "candidate_exponent": rule["candidate_exponent"],
        "support_sha256": support_digest(rule["certificate"].SUPPORT_FACTORS),
        "prefix_bases_sha256": prefixes_digest(rule["certificate"].PREFIX),
        "module_sha256": SATURATION_SHA256, "theorem": saturation.THEOREM,
        "certificate_sha256": rule["certificate_sha256"],
        "provenance_sha256": rule["provenance_sha256"],
        "registry_sha256": REGISTRY_SHA256, "limits": deepcopy(LIMITS_DOCUMENT),
        "factorisation_avoided": True,
        "factorisation_guard": "registered-residual-denominator-pre-factor-prune-v1",
    }
    require(len(canonical_bytes(event)) <= MAX_EVENT_BYTES,
            "saturation event exceeds its byte limit")
    return event


class OperationPruner:
    """Prefer the v4 theorem at its exact cursors, then retain v3 behaviour."""

    def __init__(self):
        self.legacy = v3.multi.MultiPruner(verbose=False)
        self.sequence = None
        self.work = None

    def set_operation(self, sequence, work):
        require(type(sequence) is int and sequence >= 0, "invalid operation sequence")
        core.validate_work(work)
        self.sequence, self.work = sequence, work

    def __call__(self, denominator, budget, accepted_rows):
        require(self.sequence is not None and self.work is not None,
                "operation cursor was not installed")
        rule = RULE_BY_DENOMINATOR.get(denominator)
        if rule is not None and budget == 18:
            event = saturation_event(
                rule, self.work, self.sequence, tuple(accepted_rows), budget)
            return True, event

        v3.multi.MultiPruner.pending_events = []
        pruned = self.legacy(denominator, budget, accepted_rows)
        pending = list(v3.multi.MultiPruner.pending_events)
        v3.multi.MultiPruner.pending_events = []
        require(len(pending) <= 1, "legacy state emitted multiple exact events")
        event = None
        if pending:
            require(pruned, "legacy event emitted without a prune")
            event = {**pending[0], "operation_sequence": self.sequence,
                     "before_state_id": self.work["state"]["id"]}
        return pruned, event


class ProductionRuntime(v3.v2.ProductionRuntime):
    def __init__(self, case, cache):
        require(VERIFIED == REGISTRY_SHA256, "v4 registry not replayed")
        super().__init__(case, cache)
        inherited_factors = self.functions["certified_factors"]

        def guarded_v4_factors(value):
            if value in RULE_BY_DENOMINATOR:
                raise ArithmeticError(
                    "attempted to factor a registered v4 saturation denominator")
            return inherited_factors(value)

        self.functions["certified_factors"] = guarded_v4_factors
        self.operation_pruner = OperationPruner()
        self.pruner = self.operation_pruner


LEGACY_EVENT_KEYS = {
    "certificate_id", "target_sha256", "budget", "accepted_rows_sha256",
    "operation_sequence", "before_state_id",
}
V4_EVENT_KEYS = {
    "schema", "certificate_id", "target_sha256", "budget",
    "accepted_rows_sha256", "operation_sequence", "before_state_id",
    "proof_inputs", "proof_inputs_sha256", "decision", "decision_sha256",
    "candidate", "candidate_base", "candidate_exponent", "support_sha256",
    "prefix_bases_sha256", "module_sha256", "theorem",
    "certificate_sha256", "provenance_sha256", "registry_sha256", "limits",
    "factorisation_avoided", "factorisation_guard",
}


def validate_legacy_event(event, work, sequence):
    require(set(event) == LEGACY_EVENT_KEYS, "legacy exact-event keys changed")
    require(event["operation_sequence"] == sequence
            and event["before_state_id"] == work["state"]["id"],
            "legacy exact-event cursor link changed")
    entry = v3.multi.BY_ID.get(event["certificate_id"])
    require(entry is not None, "unknown inherited v3 certificate")
    require(event["target_sha256"] == v3.multi.runtime.target_sha(entry["denominator"]),
            "legacy exact-event target changed")
    require(type(event["budget"]) is int
            and 0 <= event["budget"] <= entry["maximum_budget"],
            "legacy exact-event budget changed")
    v3.multi.validate_event_row_digest(event)


def validate_saturation_event(event, work, sequence):
    require(isinstance(event, dict) and set(event) == V4_EVENT_KEYS,
            "v4 saturation event keys changed")
    require(event["schema"] == EVENT_SCHEMA, "v4 saturation event schema changed")
    require(len(canonical_bytes(event)) <= MAX_EVENT_BYTES,
            "v4 saturation event exceeds its byte limit")
    rule = RULE_BY_ID.get(event["certificate_id"])
    require(rule is not None, "unknown v4 saturation certificate")
    expected = saturation_event(
        rule, work, sequence, tuple(event["proof_inputs"].get("prefix_bases", ())),
        event["budget"])
    require(event == expected, "v4 saturation event differs from verified replay")


def validate_emitted_saturation_event(event, work, sequence):
    """Cheap producer-side framing; replay validation is authoritative."""
    require(isinstance(event, dict) and set(event) == V4_EVENT_KEYS,
            "v4 saturation event keys changed")
    require(event["schema"] == EVENT_SCHEMA, "v4 saturation event schema changed")
    require(event["operation_sequence"] == sequence
            and event["before_state_id"] == work["state"]["id"],
            "v4 saturation event cursor link changed")
    require(event["module_sha256"] == SATURATION_SHA256
            and event["registry_sha256"] == REGISTRY_SHA256,
            "v4 saturation event provenance changed")
    require(len(canonical_bytes(event)) <= MAX_EVENT_BYTES,
            "v4 saturation event exceeds its byte limit")


def derive_at(work, runtime, sequence):
    require(isinstance(runtime, ProductionRuntime), "v4 runtime required")
    runtime.operation_pruner.set_operation(sequence, work)
    result = core.derive(work, runtime)
    require(len(result["exact_events"]) <= 1,
            "one v4 operation emitted multiple exact events")
    for event in result["exact_events"]:
        if event.get("schema") == EVENT_SCHEMA:
            validate_emitted_saturation_event(event, work, sequence)
        else:
            validate_legacy_event(event, work, sequence)
    return result


OPERATION_KEYS = {
    "schema", "sequence", "previous_digest", "before", "replacement",
    "outcome", "visit_delta", "prune_delta", "solutions", "exact_events",
    "digest",
}


def operation_document(sequence, previous, before, result):
    document = {
        "schema": OPERATION_SCHEMA, "sequence": sequence,
        "previous_digest": previous, "before": deepcopy(before),
        **deepcopy(result),
    }
    document["digest"] = digest(document)
    return document


def validate_operation(document, sequence, previous, before, runtime):
    require(isinstance(document, dict) and set(document) == OPERATION_KEYS,
            "v4 operation keys changed")
    require(document["schema"] == OPERATION_SCHEMA
            and document["sequence"] == sequence,
            "v4 operation sequence/schema changed")
    require(document["previous_digest"] == previous,
            "v4 operation chain predecessor changed")
    require(document["before"] == before, "v4 operation stable cursor changed")
    require(isinstance(document["exact_events"], list)
            and len(document["exact_events"]) <= 1,
            "v4 operation exact-event count changed")
    for event in document["exact_events"]:
        if event.get("schema") == EVENT_SCHEMA:
            validate_emitted_saturation_event(event, before, sequence)
        else:
            validate_legacy_event(event, before, sequence)
    expected = derive_at(before, runtime, sequence)
    for key, value in expected.items():
        require(document[key] == value, f"v4 operation replay mismatch: {key}")
    unsigned = {key: value for key, value in document.items() if key != "digest"}
    require(document["digest"] == digest(unsigned), "v4 operation digest changed")
    return document


def apply_operation(state, document, runtime):
    require(state["work"], "v4 operation follows exhausted search")
    sequence = state["operation_count"]
    validate_operation(document, sequence, state["head"], state["work"][0], runtime)
    state["work"] = core.apply_result(state["work"], document)
    state["totals"]["visits"] += document["visit_delta"]
    state["totals"]["prunes"] += document["prune_delta"]
    state["totals"]["solutions"] = sorted(
        set(state["totals"]["solutions"]) | set(document["solutions"]))
    state["events"].extend(deepcopy(document["exact_events"]))
    state["head"] = document["digest"]
    state["operation_count"] += 1
    return state


def manifest_document(snapshot, target_cache_path, target_cache):
    document = v3.manifest_document(snapshot, target_cache_path, target_cache)
    document.update({
        "schema": MANIFEST_SCHEMA, "adapter_sha256": ADAPTER_SHA256,
        "mode": MODE, "v3_adapter_sha256": V3_SHA256,
        "v3_registry_sha256": v3.REGISTRY_SHA256,
        "saturation_module_sha256": SATURATION_SHA256,
        "v4_registry": deepcopy(REGISTRY),
        "v4_registry_sha256": REGISTRY_SHA256,
        "v4_operation_schema": OPERATION_SCHEMA,
        "semantic_upgrade": SEMANTIC_UPGRADE,
        "resource_limits": deepcopy(LIMITS_DOCUMENT),
    })
    document["digest"] = v3.v2.digest({
        key: value for key, value in document.items() if key != "digest"})
    return document


V4_MANIFEST_EXTRA_KEYS = {
    "v3_adapter_sha256", "v3_registry_sha256", "saturation_module_sha256",
    "v4_registry", "v4_registry_sha256", "v4_operation_schema",
    "semantic_upgrade", "resource_limits",
}


def validate_manifest(document, *, refresh_source=True):
    require(isinstance(document, dict), "v4 manifest is not an object")
    inherited_keys = {
        "schema", "adapter_sha256", "core_sha256", "v2_driver_sha256",
        "mode", "case", "roots", "baseline", "registry_sha256", "registry",
        "source", "cache", "v3_certificate_sha256", "v3_provenance_sha256",
        "digest",
    }
    require(set(document) == inherited_keys | V4_MANIFEST_EXTRA_KEYS,
            "v4 manifest keys changed")
    require(document["schema"] == MANIFEST_SCHEMA, "v4 manifest schema changed")
    require(document["adapter_sha256"] == ADAPTER_SHA256,
            "v4 adapter hash changed")
    require(document["mode"] == MODE, "v4 manifest mode changed")
    require(document["v3_adapter_sha256"] == V3_SHA256
            and document["v3_registry_sha256"] == v3.REGISTRY_SHA256,
            "v4 inherited v3 binding changed")
    require(document["saturation_module_sha256"] == SATURATION_SHA256,
            "v4 saturation module binding changed")
    require(document["v4_registry"] == REGISTRY
            and document["v4_registry_sha256"] == REGISTRY_SHA256,
            "v4 saturation registry changed")
    require(document["v4_operation_schema"] == OPERATION_SCHEMA
            and document["semantic_upgrade"] == SEMANTIC_UPGRADE,
            "v4 semantic boundary contract changed")
    require(document["resource_limits"] == LIMITS_DOCUMENT,
            "v4 resource limits changed")
    unsigned = {key: value for key, value in document.items() if key != "digest"}
    require(document["digest"] == v3.v2.digest(unsigned),
            "v4 manifest digest changed")

    translated = deepcopy(document)
    for key in V4_MANIFEST_EXTRA_KEYS:
        translated.pop(key)
    translated["schema"] = v3.SCHEMA
    translated["adapter_sha256"] = v3.ADAPTER_SHA256
    translated["mode"] = v3.MODE
    translated["digest"] = v3.v2.digest({
        key: value for key, value in translated.items() if key != "digest"})
    v3.validate_manifest(translated, refresh_source=refresh_source)
    return document


def synthetic_work(rule):
    certificate = rule["certificate"]
    state = core.encode_state(
        Fraction(certificate.RESIDUAL_NUMERATOR,
                 certificate.RESIDUAL_DENOMINATOR),
        18, certificate.PREFIX[-1], set(certificate.PREFIX),
        tuple(certificate.PREFIX[1:]), False)
    return core.state_work(state)


def clone_cache(source, destination):
    target = v3.v2.base.make_cache(destination)
    target._validate(source)
    document = deepcopy(source)
    document["cache_id"] = target.document["cache_id"]
    v3.v2.base.cache_module.atomic_write(target.path, document)
    return v3.v2.base.make_cache(target.path, document["cache_id"])


def expect_error(function, fragment):
    try:
        function()
    except (V4Error, ValueError) as error:
        require(fragment in str(error), f"wrong rejection: {error}", AssertionError)
    else:
        raise AssertionError(f"expected rejection containing {fragment!r}")


def selftest():
    verify_registry()
    snapshot = v3.source_snapshot()
    source_paths = (v3.v2.SOURCE_OUTER, snapshot["inner_path"],
                    snapshot["frontier_path"], snapshot["cache_path"])
    source_before = {path: path.read_bytes() for path in source_paths}

    with tempfile.TemporaryDirectory(prefix=".production-v4-selftest-",
                                     dir=DIRECTORY) as name:
        root = Path(name)
        cache = clone_cache(snapshot["cache"].document, root / "cache.json")
        manifest = manifest_document(snapshot, cache.path, cache)
        validate_manifest(manifest, refresh_source=False)
        require(manifest["v4_operation_schema"] != core.OP_SCHEMA,
                "v4 accidentally reused the v3 operation schema")

        for index, rule in enumerate(RULES):
            work = synthetic_work(rule)
            runtime = ProductionRuntime(manifest["case"], cache)
            original_factors = runtime.functions["certified_factors"]

            def refuse_factorisation(_value):
                raise AssertionError("factorisation was reached before the v4 prune")

            runtime.functions["certified_factors"] = refuse_factorisation
            sequence = 100 + index
            result = derive_at(work, runtime, sequence)
            runtime.functions["certified_factors"] = original_factors
            require(result["outcome"] == {"kind": "pruned"}
                    and result["prune_delta"] == 1
                    and len(result["exact_events"]) == 1,
                    "v4 saturation target did not prune")
            event = result["exact_events"][0]
            require(event["factorisation_avoided"] is True
                    and event["candidate_base"] == rule["candidate_base"]
                    and event["candidate_exponent"] == rule["candidate_exponent"],
                    "v4 saturation evidence changed")
            previous = sha256(f"fixture-{index}".encode()).hexdigest()
            operation = operation_document(sequence, previous, work, result)
            runtime = ProductionRuntime(manifest["case"], cache)
            validate_operation(operation, sequence, previous, work, runtime)

            # A v3 validator cannot silently reinterpret a v4 operation.
            expect_error(lambda: v3.v2.validate_operation(
                operation, sequence, previous, work,
                v3.v2.ProductionRuntime(manifest["case"], cache)),
                "operation sequence/schema mismatch")

            changed = deepcopy(operation)
            changed["exact_events"][0]["candidate_exponent"] += 1
            changed["digest"] = digest({
                key: value for key, value in changed.items() if key != "digest"})
            expect_error(lambda changed=changed: validate_operation(
                changed, sequence, previous, work,
                ProductionRuntime(manifest["case"], cache)),
                "operation replay mismatch: exact_events")

            changed = deepcopy(operation)
            decision = changed["exact_events"][0]["decision"]
            decision["pruned"] = False
            decision["digest"] = digest({
                key: value for key, value in decision.items() if key != "digest"})
            changed["exact_events"][0]["decision_sha256"] = decision["digest"]
            changed["digest"] = digest({
                key: value for key, value in changed.items() if key != "digest"})
            expect_error(lambda changed=changed: validate_operation(
                changed, sequence, previous, work,
                ProductionRuntime(manifest["case"], cache)),
                "operation replay mismatch: exact_events")

            wrong_before = deepcopy(work)
            wrong_before["state"]["count_visit"] = not \
                wrong_before["state"]["count_visit"]
            wrong_before["state"]["id"] = core.state_id(wrong_before["state"])
            expect_error(lambda: validate_operation(
                operation, sequence, previous, wrong_before,
                ProductionRuntime(manifest["case"], cache)),
                "stable cursor changed")

            try:
                runtime.factors(rule["denominator"])
            except ArithmeticError:
                pass
            else:
                raise AssertionError("registered v4 denominator reached factorisation")

        changed_manifest = deepcopy(manifest)
        changed_manifest["resource_limits"]["max_event_bytes"] += 1
        changed_manifest["digest"] = v3.v2.digest({
            key: value for key, value in changed_manifest.items() if key != "digest"})
        expect_error(lambda: validate_manifest(changed_manifest, refresh_source=False),
                     "resource limits changed")

    require(all(path.read_bytes() == value for path, value in source_before.items()),
            "production-v4 fixture test changed a source artefact")
    print("production v4 saturation registry fixture self-test: ok")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("selftest",))
    arguments = parser.parse_args()
    try:
        if arguments.action == "selftest":
            selftest()
    finally:
        v3.manager.support.PARI.close()


if __name__ == "__main__":
    main()
