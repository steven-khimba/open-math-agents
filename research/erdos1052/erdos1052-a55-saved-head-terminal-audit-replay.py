#!/usr/bin/env python3
"""Read-only arithmetic audit of the pinned 193-item a=55 branch head."""

from collections import Counter
from copy import deepcopy
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, prod
from pathlib import Path
import stat
from subprocess import PIPE, TimeoutExpired, run
import sys

if sys.flags.optimize != 0:
    raise RuntimeError("saved-head audit refuses optimised Python")

from sympy import factorint


DIRECTORY = Path(__file__).resolve().parent
BRANCH_MODULE = DIRECTORY / "erdos1052-a55-independent-v3-branch.py"
CREATOR_MODULE = DIRECTORY / "erdos1052-a55-full-independent-v3-branch.py"
QUALIFIER_MODULE = DIRECTORY / "erdos1052-a55-full-bridge-qualifier.py"
BRANCH_ROOT = (
    DIRECTORY / "checkpoints" / "a55-independent-v3-branch-20261206-01"
)
LIVE_ROOT = BRANCH_ROOT / "branch"
PINS = {
    BRANCH_MODULE: "ef3f9064767a0e96cc6f0619bd3d8c7b98d99930bf9ae10625ccc1ca8d2f9774",
    CREATOR_MODULE: "cdf0b3407efea2cf31bd767e6532f34ce1ecb2135e07d346a709c3f46a43a1a9",
    QUALIFIER_MODULE: "df3cb37d50712042b943205b5a03837eb31033be364c25975c0254556afda664",
    LIVE_ROOT / "branch.json":
        "c103e2341956b5aa2106e2c9cdd96972e6631a9227fc97b6c8b2b73c4a7b9291",
    LIVE_ROOT / "origin.json":
        "f9c0fc2f5489ea000b230122a5477c8b86cd5961d0ba5b848a10eb803e96d44f",
    LIVE_ROOT / "store" / "manifest.json":
        "2b72023decd7d41abdf5a7c36c7902db901ba11683b9624dbcadcda53acdae47",
    BRANCH_ROOT / "expected-head.json":
        "2254a57689334562d8ca9c56111f6ad8087fe5a2c3b82a2934ed9de69fb948ef",
}
MAX_WORK_ITEMS = 256
MAX_DENOMINATOR_BITS = 512
MAX_CHILD_DENOMINATOR_BITS = 1024
MAX_UNCACHED_DENOMINATOR_BITS = 80
MAX_CERTIFIED_PRIMES = 512
MAX_CERTIFIED_PRIME_BITS = 4096
GP_TIMEOUT_SECONDS = 30
OPTIMISATION_PROBE_TIMEOUT_SECONDS = 5
CURSOR_SCAN_LIMIT = 20_000
SIMPLE_ESCAPE = int(
    "129284446779029990889963112167396830610988512413637152408478735565640839"
    "8105107568654289974056161234220715241603559902637"
)
SIMPLE_ESCAPE_CHILD = (
    "a680ba92b6c536baec935b9342ad0f3da831829db3b4d5a2ecb06f8302d7bfdd"
)
SIMPLE_ESCAPE_DENOMINATOR = int(
    "122096494457947350445155824959340131052052697655013429111898897814207853"
    "292121510351417123853853210822325496515208313108446194284310841081191030"
    "669269645927930206804103570898853506729243291498354241356967276830343140"
    "7696936992599426480090509160935376436862758740101"
)

EXPECTED_OVERLAPS = {
    "7ab30e939d33b3665f549a17c83483226ff99aad1143272652fc681e81649442": {
        "index": 36, "base": 13, "budget": 31,
        "numerator": 34764991286334797643776,
        "denominator": 33803046025523431887087,
        "quotient": 2600234309655648606699,
    },
    "96648dff058189fb6bf02bb3c81ff5a256b8f16e966be5e01ef954e465ecfe32": {
        "index": 59, "base": 17, "budget": 31,
        "numerator": 45517926276627215417344,
        "denominator": 44203983264146026313883,
        "quotient": 2600234309655648606699,
    },
    "953d176b0b4914a748119ce626e3f7e4b2abeb79c428da711980373d9bae266c": {
        "index": 96, "base": 13, "budget": 32,
        "numerator": 1311886463635275382784,
        "denominator": 1251964667611978958781,
        "quotient": 96304974431690689137,
    },
}


def file_sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def canonical_digest(value):
    return sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
        allow_nan=False,
    ).encode("ascii")).hexdigest()


def snapshot_bundle(root):
    """Hash every regular bundle input and reject symlinks or special files."""
    root = Path(root)
    root_info = root.lstat()
    assert stat.S_ISDIR(root_info.st_mode) and not root.is_symlink()
    result = {}
    for path in sorted(root.rglob("*")):
        info = path.lstat()
        assert not stat.S_ISLNK(info.st_mode), f"bundle symlink: {path}"
        if stat.S_ISDIR(info.st_mode):
            continue
        assert stat.S_ISREG(info.st_mode), f"unsafe bundle entry: {path}"
        result[str(path.relative_to(root))] = {
            "size": info.st_size, "sha256": file_sha(path),
        }
    assert result and "expected-head.json" in result
    return result


def gp_certify_primes(values):
    """Proof-grade, bounded batch primality verification with PARI/GP."""
    values = tuple(sorted(set(values)))
    assert values and len(values) <= MAX_CERTIFIED_PRIMES
    assert all(type(value) is int and value >= 2
               and value.bit_length() <= MAX_CERTIFIED_PRIME_BITS
               for value in values)
    program = (
        f"v=[{','.join(map(str, values))}];"
        "for(i=1,#v,print(isprime(v[i])))\n"
    )
    try:
        result = run(
            ["gp", "-q", "-f", "-s", "256M"], input=program, text=True,
            stdout=PIPE, stderr=PIPE, timeout=GP_TIMEOUT_SECONDS, check=False,
        )
    except (OSError, TimeoutExpired) as error:
        raise RuntimeError(f"bounded GP primality verification failed: {error}") from error
    assert result.returncode == 0 and not result.stderr.strip()
    answers = tuple(line.strip() for line in result.stdout.splitlines())
    assert len(answers) == len(values) and all(answer == "1" for answer in answers)
    return values


def verify_optimisation_refusal():
    probe = run(
        [sys.executable, "-O", str(Path(__file__).resolve())],
        stdout=PIPE, stderr=PIPE, text=True,
        timeout=OPTIMISATION_PROBE_TIMEOUT_SECONDS, check=False,
    )
    assert probe.returncode != 0
    assert "saved-head audit refuses optimised Python" in probe.stderr
    assert "PASS" not in probe.stdout


def load_branch_module():
    assert file_sha(BRANCH_MODULE) == PINS[BRANCH_MODULE]
    specification = spec_from_file_location("a55_saved_head_audit_branch", BRANCH_MODULE)
    assert specification is not None and specification.loader is not None
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def validate_expected_head(module, branch, origin, store_manifest, cache_sha256):
    head = module.semantic.read_canonical(
        BRANCH_ROOT / "expected-head.json", "expected head")
    assert set(head) == {
        "schema", "branch_id", "branch_descriptor_digest", "origin_digest",
        "origin_operation_count", "origin_operation_head",
        "store_manifest_digest", "store_head", "cache_id", "cache_sha256",
        "source_fingerprint", "base_module_sha256", "qualifier_module_sha256",
        "creator_module_sha256", "retention", "digest",
    }
    assert head["schema"] == "erdos1052-a55-independent-v3-expected-head-v1"
    assert head["digest"] == canonical_digest({
        key: value for key, value in head.items() if key != "digest"
    })
    assert branch["digest"] == canonical_digest({
        key: value for key, value in branch.items() if key != "digest"
    })
    assert origin["digest"] == canonical_digest({
        key: value for key, value in origin.items() if key != "digest"
    })
    assert store_manifest["digest"] == canonical_digest({
        key: value for key, value in store_manifest.items() if key != "digest"
    })
    assert store_manifest["genesis"]["predecessor"] == origin
    assert head["branch_id"] == branch["branch_id"] == origin["branch_id"]
    assert head["branch_descriptor_digest"] == branch["digest"]
    assert head["origin_digest"] == branch["origin_digest"] == origin["digest"]
    assert head["origin_operation_count"] == origin["operation_count"]
    assert head["origin_operation_head"] == origin["operation_head"]
    assert head["store_manifest_digest"] == branch["store_manifest_digest"] \
        == store_manifest["digest"]
    assert head["store_head"] == branch["store_head"]
    assert head["cache_id"] == branch["cache_id"]
    assert head["cache_sha256"] == branch["cache_sha256"] == cache_sha256
    assert head["base_module_sha256"] == PINS[BRANCH_MODULE]
    assert head["qualifier_module_sha256"] == PINS[QUALIFIER_MODULE]
    assert head["creator_module_sha256"] == PINS[CREATOR_MODULE]
    assert head["retention"] == "copy-outside-bundle-before-continuation"
    source = head["source_fingerprint"]
    assert source["operation_count"] == origin["operation_count"]
    assert source["head_digest"] == origin["operation_head"]
    assert source["manifest_sha256"] == origin["legacy_manifest_sha256"]
    assert head["store_head"]["operation_count"] == origin["operation_count"]
    assert head["store_head"]["next_sequence"] == origin["operation_count"]
    assert head["store_head"]["last_operation_digest"] == origin["operation_head"]
    return head


def physical_row_bases(item):
    """Reconstruct one unique prime-power base per row from arithmetic."""
    candidates = tuple(item["bases"])
    extracted = []
    for row in item["rows"]:
        matches = []
        for base in candidates:
            value, exponent = row, 0
            while value % base == 0:
                value //= base
                exponent += 1
            if value == 1 and exponent > 0:
                matches.append((base, exponent))
        assert len(matches) == 1, (item["id"], row, matches)
        extracted.append(matches[0])
    row_bases = tuple(base for base, _ in extracted)
    assert len(row_bases) == len(set(row_bases)), item["id"]
    assert 5 not in row_bases
    assert set(item["bases"]) == {5} | set(row_bases)
    assert all(base**exponent == row
               for row, (base, exponent) in zip(item["rows"], extracted))
    return extracted


def replay_head(module):
    branch = module.semantic.read_canonical(LIVE_ROOT / "branch.json", "branch")
    origin = module.semantic.read_canonical(LIVE_ROOT / "origin.json", "origin")
    store_manifest = module.semantic.read_canonical(
        LIVE_ROOT / "store" / "manifest.json", "store manifest")
    state = {
        "work": deepcopy(origin["roots"]),
        "totals": deepcopy(origin["baseline"]),
        "events": [],
        "head": origin["legacy_manifest_digest"],
        "operation_count": 0,
    }

    def apply(current, operation):
        expected_keys = {
            "schema", "sequence", "previous_digest", "before", "replacement",
            "outcome", "visit_delta", "prune_delta", "solutions", "exact_events",
            "digest",
        }
        assert set(operation) == expected_keys
        assert operation["schema"] == module.v3.core.OP_SCHEMA
        assert operation["sequence"] == current["operation_count"]
        assert operation["previous_digest"] == current["head"]
        assert current["work"] and operation["before"] == current["work"][0]
        assert operation["digest"] == module.v3.v2.digest({
            key: value for key, value in operation.items() if key != "digest"
        })
        for item in operation["replacement"]:
            module.v3.core.validate_work(item)
        current["work"] = module.v3.core.apply_result(current["work"], operation)
        current["totals"]["visits"] += operation["visit_delta"]
        current["totals"]["prunes"] += operation["prune_delta"]
        current["totals"]["solutions"] = sorted(
            set(current["totals"]["solutions"]) | set(operation["solutions"])
        )
        current["events"].extend(deepcopy(operation["exact_events"]))
        current["head"] = operation["digest"]
        current["operation_count"] += 1
        return current

    state, metadata = module.segment.replay_store(
        LIVE_ROOT / "store", state, apply, expected_head=branch["store_head"]
    )
    assert metadata["anchor_lag"] == 0
    assert module.digest(state) == branch["semantic_state_sha256"]
    assert len(state["work"]) == branch["pending_work_items"] == 193
    assert state["totals"] == branch["totals"] == {
        "prunes": 2, "solutions": [], "visits": 210,
    }
    assert state["operation_count"] == 21_273
    assert Counter(item["kind"] for item in state["work"]) == {
        "state": 185, "candidate_continuation": 8,
    }
    return branch, origin, store_manifest, state


def certified_support(denominator, cached, *, max_bits=MAX_DENOMINATOR_BITS):
    assert 0 < denominator.bit_length() <= max_bits
    saved = cached.get(str(denominator))
    if saved is not None:
        assert all(isinstance(pair, list) and len(pair) == 2
                   and type(pair[0]) is int and type(pair[1]) is int
                   for pair in saved)
        factors = tuple((prime, exponent) for prime, exponent in saved)
    else:
        # Every larger pending denominator is already present in the pinned
        # branch cache.  This makes the independent factor work explicitly
        # bounded to 80-bit inputs.
        assert denominator.bit_length() <= MAX_UNCACHED_DENOMINATOR_BITS
        factors = tuple(sorted(factorint(denominator).items()))
    assert factors == tuple(sorted(factors))
    assert len({prime for prime, _ in factors}) == len(factors)
    assert all(type(prime) is int and prime >= 2
               and type(exponent) is int and exponent > 0
               for prime, exponent in factors)
    assert prod(prime**exponent for prime, exponent in factors) == denominator
    return factors


def main():
    verify_optimisation_refusal()
    before_pins = {path: file_sha(path) for path in PINS}
    assert before_pins == PINS
    before_bundle = snapshot_bundle(BRANCH_ROOT)
    module = load_branch_module()
    branch, origin, store_manifest, state = replay_head(module)
    assert len(state["work"]) <= MAX_WORK_ITEMS

    cache_path = LIVE_ROOT / "cache.json"
    assert file_sha(cache_path) == branch["cache_sha256"]
    cache = module.semantic.read_canonical(cache_path, "branch cache")
    assert cache["cache_id"] == branch["cache_id"]
    expected_head = validate_expected_head(
        module, branch, origin, store_manifest, file_sha(cache_path))
    segment_inputs = tuple(
        name for name in before_bundle if name.startswith("branch/store/segments/"))
    assert len(segment_inputs) == expected_head["store_head"]["segment_count"] == 42
    assert "branch/store/anchor.json" in before_bundle
    assert "branch/store/manifest.json" in before_bundle
    assert origin["case"]["fixed"] == [5]
    assert origin["case"]["absent"] == []

    overlaps = {}
    support_deficits = []
    factor_memo = {}
    certified_primes = {5}
    for index, work in enumerate(state["work"]):
        assert work["kind"] in {"state", "candidate_continuation"}
        item = work["state"]
        module.v3.core.validate_work(work)
        extracted = physical_row_bases(item)
        used_bases = {5} | {base for base, _ in extracted}
        certified_primes.update(used_bases)
        residual = module.v3.core.decode_fraction(item["residual"])
        assert residual > 1 and gcd(residual.numerator, residual.denominator) == 1
        if residual.denominator not in factor_memo:
            factor_memo[residual.denominator] = certified_support(
                residual.denominator, cache["factors"])
        factors = factor_memo[residual.denominator]
        certified_primes.update(prime for prime, _ in factors)
        support_deficits.append(item["budget"] - len(factors))
        common = tuple(base for base in sorted(used_bases)
                       if residual.denominator % base == 0)
        if common:
            assert work["kind"] == "state" and len(common) == 1
            base = common[0]
            overlaps[item["id"]] = {
                "index": index, "base": base, "budget": item["budget"],
                "numerator": residual.numerator,
                "denominator": residual.denominator,
                "quotient": residual.denominator // base,
            }

    # The audited saturation theorem needs equality.  Even the closest saved
    # item has one spare dyadic unit, so it directly prunes no current item.
    assert min(support_deficits) == 1
    assert all(deficit > 0 for deficit in support_deficits)

    # These are complete stable-state work items, not partial cursors.  Their
    # reduced residual denominators require a future base which was already
    # used by the prefix, contradicting uniqueness of a physical prime base.
    assert overlaps == EXPECTED_OVERLAPS

    # The unique closest item is not merely a formal one-unit gap.  Its
    # remaining smooth cursor contains a genuine exponent-one prime escape.
    closest = [index for index, deficit in enumerate(support_deficits)
               if deficit == 1]
    assert closest == [0]
    work = state["work"][0]
    assert work["kind"] == "candidate_continuation"
    parent_denominator = work["state"]["residual"][1]
    assert work["state"]["budget"] == 19
    assert len(factor_memo[parent_denominator]) == 18
    assert work["cursor"]["position"]["phase"] == "smooth1"
    arguments = module.v3.core.decode_spec(work)
    cursor = work["cursor"]
    yielded = 0
    for transition in range(CURSOR_SCAN_LIMIT):
        before_cursor = cursor
        item, cursor = module.v3.core.cursor.next_candidate(cursor, **arguments)
        if item is not None:
            yielded += 1
            if item == (SIMPLE_ESCAPE, None):
                break
        assert cursor is not None
    else:
        raise AssertionError("bounded cursor scan missed the simple escape")
    assert transition == 18_955 and yielded == 87
    assert arguments["minimum"] <= SIMPLE_ESCAPE <= arguments["maximum"]
    assert SIMPLE_ESCAPE + 1 == 2 * 3**128 * 11**55 * 29
    certified_primes.update((SIMPLE_ESCAPE, 2, 3, 11, 29))
    assert gcd(SIMPLE_ESCAPE + 1, work["acceptance"]["forbidden"]) == 1
    assert SIMPLE_ESCAPE not in set(work["state"]["bases"])
    required_bases = set(dict(work["acceptance"]["required"]))
    assert {3, 11, 29} <= required_bases
    assert SIMPLE_ESCAPE not in required_bases

    # Exercise the pinned acceptance path without touching the live cache.
    candidate_work = deepcopy(work)
    candidate_work["cursor"] = before_cursor
    functions = dict(module.v3.core.GENERIC)

    def escape_factorisation(value):
        assert value == SIMPLE_ESCAPE
        return ((SIMPLE_ESCAPE, 1),)

    functions["certified_factors"] = escape_factorisation
    runtime = module.v3.core.Runtime(origin["case"], functions=functions)
    accepted = module.v3.core.process_candidate(candidate_work, runtime)
    assert accepted["outcome"] == {
        "kind": "candidate_child", "row": SIMPLE_ESCAPE,
        "base": SIMPLE_ESCAPE, "child": SIMPLE_ESCAPE_CHILD,
    }
    child = accepted["replacement"][0]["state"]
    child_residual = module.v3.core.decode_fraction(child["residual"])
    assert child["budget"] == 18
    assert child_residual.denominator == SIMPLE_ESCAPE_DENOMINATOR
    child_support = certified_support(
        child_residual.denominator, cache["factors"],
        max_bits=MAX_CHILD_DENOMINATOR_BITS,
    )
    assert len(child_support) == child["budget"] == 18
    certified_primes.update(prime for prime, _ in child_support)

    # This one proof-grade batch covers every cached factor, every factorint
    # output, every reconstructed physical row base and the escape witness.
    gp_certify_primes(certified_primes)

    assert {path: file_sha(path) for path in PINS} == before_pins
    assert snapshot_bundle(BRANCH_ROOT) == before_bundle
    assert file_sha(cache_path) == branch["cache_sha256"]
    print("a55 saved-head terminal audit: PASS (0 saturated, 3 base-overlap)")


if __name__ == "__main__":
    main()
