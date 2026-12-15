#!/usr/bin/env python3
"""Create a certificate-backed 177-item view of the derived a55 frontier."""

from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, prod
import os
from pathlib import Path
import stat
from subprocess import PIPE, TimeoutExpired, run
import sys
import tempfile

from sympy import factorint


if sys.flags.optimize != 0:
    raise RuntimeError("certified derived 177 frontier refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
SOURCE_PATH = (
    DIRECTORY / "checkpoints" / "a55-certified-derived-frontier-20261206-01.json"
)
SOURCE_SHA256 = "5c46f586405fc0f1dbdc8a7f3682fb9b622b962b97396e9c4a24dfccd8e324cc"
SOURCE_DIGEST = "f5614860eea1ca969d1e65777439503bc646dce6ddf9c1bc838fafc90f1cf6f8"
SOURCE_WORK_SHA256 = "eaee45b783cf05afef9b96175bc77ff84a04dc8fb63405b27cc3b61515ff8595"
SOURCE_PROVENANCE_SHA256 = (
    "0522670c514f51bfc599e2f2aaa28f867180659da133e43a14e811e749beb6e6"
)
SOURCE_CERTIFICATES_SHA256 = (
    "0f571e0aa3bd0b750faf40a0f345bac0296a0706687890efd5ccdd217216dc9b"
)
SOURCE_REMOVED_SHA256 = (
    "4d2b309ba8f1a40041dbe1a832ad4bbf940056f8d56bfcc822c4e79c872da670"
)
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
GENERIC_PATH = DIRECTORY / "erdos1052-fixed-exponent-abundance.py"
GENERIC_SHA256 = "c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3"
CERTIFICATE = {
    "name": "derived_upper_bound_closures",
    "script": DIRECTORY / "erdos1052-a55-derived-upper-bound-closures-replay.py",
    "script_sha256":
        "34548e35e51c62eafb2fd0fcab0708094165f5327ddb115df4a548ee921da501",
    "note": DIRECTORY / "erdos1052-a55-derived-upper-bound-closures-new.md",
    "note_sha256":
        "105733004b25383fb2926f8eead5a7b23dfe558285754157434bcbed445353f7",
    "proof_sha256":
        "378b39f3b9327728bc253dc9228d40f8461677edb25ad3cb0d61c3f93deba028",
    "expected_final_line": (
        "a55 derived upper-bound closures: PASS "
        "(193 - 4 = 189; kinds={'candidate_continuation': 7, 'state': 182}; "
        "exact closures=12; logical remainder=177; "
        "result_sha256=378b39f3b9327728bc253dc9228d40f8461677edb25ad3cb0d61c3f93deba028)"
    ),
}
EXPECTED_SOURCE_ITEMS = 189
EXPECTED_REMAINING_ITEMS = 177
EXPECTED_SOURCE_KINDS = {"candidate_continuation": 7, "state": 182}
EXPECTED_REMAINING_KINDS = {"candidate_continuation": 7, "state": 170}
CERTIFICATE_TIMEOUT_SECONDS = 180
MAX_FACTOR_BITS = 80
MAX_FACTOR_INPUTS = 64

REMOVALS = (
    (60, "4dc98abf2b8ae38c2535e286790ec17df7a108d45993d6d00207693d12410b77",
     "54bbec281b76b4a85098e5908e0229254cbad374df147d2e81b0efc4827f6f01"),
    (62, "e69b1fe508dd14b21aa9ab661e1b8c6182b90d7dea9e1cf65c17743751adb21d",
     "0e830a4af03d2ff4f532fe0ea1e22d40bcefaa5d103186253d962172035921df"),
    (63, "645af20b107a39877d27067c1537a0df2cb2bed8f07fcdf317084fe4da04bcca",
     "412b95c28b3fe86a3f3f419642b01e4e5cb27b0e9969ccbfc412a1057f5ec405"),
    (92, "f9fcf11bba78c51106d0d5d60f13455e33cd8aa36dd2219a771f2596902e4149",
     "a6d3ed507053727d671973e69414512f3339eb4058442a270ba3c1aaa7aab36e"),
    (113, "75498c66b02a2ea71dcb3528634fab5b03fadad4909656784649e232a27f9d9b",
     "4f2aa45507cd41b5247a5133d39e8365569d81181e70501bafdfc7e16ed79de2"),
    (129, "b27ec12236063ef1dbe736d6a5d06f42f3b9e3f0c8aba43997c95fcfb33abc00",
     "a13b6283e5b04eb00f009d32fd4107337e97e9cebf45a3b22d6f27cafb29c92e"),
    (141, "df64309053b561208b95e842cb8db2fd9599ac81fd4d880b6d5b5ffd2ff93512",
     "b32dcb77f87dfa699b8fa54d34d5970b29f0c769ef54b73ecbffcdf1d3be0cbf"),
    (142, "315bab9e7aacd0899b14f213217c6d52f7fc50a3fa0d9309f783323b2f8c0f1a",
     "7bcad4f3f7834b90f91fce8f040959cf6f063d940eff291cbdcd86a818aad455"),
    (160, "8ae7eb4d1c35a937fb4ae18ce794035cbbfeeefcce7b24f5acc491ed2ab4a6d9",
     "8ff13307e24139aa13c8795b7545863fd2a8591687b3333ed02524e9c96df47c"),
    (168, "fe33959272900ab8b2508363203bbac05d4d3b26cc367d43783183c16b7e8645",
     "6ff0770e1ac7ebfc425860e8e72456ced54d2340d8bf74aeb1e2137a47156046"),
    (170, "c4a0ae958ac6777ba01dbf757cd49a7bbfbd98dbf0b348803c202b195eedc26e",
     "7734dd04f18bbaf5614446e6afb1ebd56e61dc193d08927b129666499fecf95e"),
    (187, "fefa3d9fd63f5e2723ef10b68f5ea84b4a81f377b2ce226e8d8e36e05a49d0db",
     "5cf12684f233f2ba1a3c57dfd85cc76e82e24ec819e10b3d6586311267f5141d"),
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical_bytes(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True, allow_nan=False) + "\n").encode("ascii")


def canonical_digest(value):
    return sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
        allow_nan=False,
    ).encode("ascii")).hexdigest()


def file_sha(path):
    value = sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def load_module(name, path, expected):
    require(file_sha(path) == expected, f"pinned module changed: {path.name}")
    specification = spec_from_file_location(name, path)
    require(specification is not None and specification.loader is not None,
            f"cannot load {path.name}")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def load_source():
    require(file_sha(SOURCE_PATH) == SOURCE_SHA256, "source artefact changed")
    source = json.loads(SOURCE_PATH.read_text(encoding="ascii"))
    require(source["digest"] == SOURCE_DIGEST, "source digest changed")
    require(canonical_digest({
        key: value for key, value in source.items() if key != "digest"
    }) == SOURCE_DIGEST, "source digest is invalid")
    require(source["schema"] == "erdos1052-a55-certified-derived-frontier-v1",
            "source schema changed")
    require(source["status"] == "non_executable_research_artefact",
            "source status changed")
    derived = source["derived_frontier"]
    require(derived["work_items"] == len(derived["items"]) == EXPECTED_SOURCE_ITEMS,
            "source item count changed")
    require(derived["work_sha256"] == SOURCE_WORK_SHA256 ==
            canonical_digest(derived["items"]), "source work digest changed")
    require(canonical_digest(source["source"]) == SOURCE_PROVENANCE_SHA256,
            "source provenance changed")
    require(canonical_digest(source["certificates"]) == SOURCE_CERTIFICATES_SHA256,
            "source certificates changed")
    require(canonical_digest(source["removed"]) == SOURCE_REMOVED_SHA256,
            "source removals changed")
    kinds = {}
    for item in derived["items"]:
        kinds[item["kind"]] = kinds.get(item["kind"], 0) + 1
    require(kinds == EXPECTED_SOURCE_KINDS, "source kind census changed")
    return source


def run_certificate(specification=CERTIFICATE):
    require(file_sha(specification["script"]) == specification["script_sha256"],
            "certificate script changed")
    require(file_sha(specification["note"]) == specification["note_sha256"],
            "certificate note changed")
    environment = dict(os.environ)
    environment["PYTHONHASHSEED"] = "0"
    try:
        result = run(
            [sys.executable, "-I", str(specification["script"])],
            cwd=DIRECTORY, env=environment, stdout=PIPE, stderr=PIPE,
            text=True, timeout=CERTIFICATE_TIMEOUT_SECONDS, check=False,
        )
    except (OSError, TimeoutExpired) as error:
        raise ValueError(f"certificate execution failed: {error}") from error
    require(result.returncode == 0, f"certificate failed: {result.stderr[-1000:]}")
    require(not result.stderr.strip(), "certificate emitted stderr")
    lines = result.stdout.splitlines()
    require(lines and lines[-1] == specification["expected_final_line"],
            "certificate success marker mismatch")
    return {
        "name": specification["name"],
        "script": specification["script"].name,
        "script_sha256": specification["script_sha256"],
        "note": specification["note"].name,
        "note_sha256": specification["note_sha256"],
        "proof_sha256": specification["proof_sha256"],
        "exit_status": result.returncode,
        "stdout_sha256": sha256(result.stdout.encode("utf-8")).hexdigest(),
        "final_line": lines[-1],
    }


def exact_proof_records(source, audit, branch_module):
    branch, origin, store_manifest, _source_state = audit.replay_head(branch_module)
    audit.validate_expected_head(
        branch_module, branch, origin, store_manifest,
        file_sha(audit.LIVE_ROOT / "cache.json"),
    )
    require(origin["case"] == {
        "absent": [], "binary_exponent": 55, "fixed": [5],
        "minima": [[3, 3], [11, 2]], "ordered_fixed": False,
        "repeated_only": False,
    }, "pinned case changed")
    source_provenance = source["source"]
    require(source_provenance["branch_id"] == branch["branch_id"],
            "source branch identity changed")
    require(source_provenance["semantic_state_sha256"] ==
            branch["semantic_state_sha256"], "source semantic state changed")
    require(source_provenance["origin_operation_count"] == origin["operation_count"] and
            source_provenance["origin_operation_head"] == origin["operation_head"],
            "source operation head changed")

    cache = branch_module.semantic.read_canonical(
        audit.LIVE_ROOT / "cache.json", "branch cache")
    factor_inputs = {}

    def exact_factors(value):
        if value in factor_inputs:
            return factor_inputs[value]
        saved = cache["factors"].get(str(value))
        if saved is not None:
            factors = tuple(tuple(pair) for pair in saved)
        else:
            require(value.bit_length() <= MAX_FACTOR_BITS,
                    "uncached factor input exceeds bit limit")
            factors = tuple(sorted(
                (int(prime), int(exponent))
                for prime, exponent in factorint(value).items()
            ))
        require(prod(prime**exponent for prime, exponent in factors) == value,
                "incomplete factorisation")
        factor_inputs[value] = factors
        require(len(factor_inputs) <= MAX_FACTOR_INPUTS,
                "factor input count exceeds limit")
        return factors

    functions = dict(branch_module.v3.core.GENERIC)
    functions["certified_factors"] = exact_factors
    helper_globals = functions["upper_bound"].__globals__
    supplier = getattr(functions["supplier_congruence"], "__wrapped__",
                       functions["supplier_congruence"])
    require(helper_globals is supplier.__globals__, "generic globals differ")
    old_callback = helper_globals.get("certified_factors")
    helper_globals["certified_factors"] = exact_factors
    runtime = branch_module.v3.core.Runtime(origin["case"], functions=functions)
    records = []
    try:
        for source_index, state_id, work_sha256 in REMOVALS:
            work = source["derived_frontier"]["items"][source_index]
            require(work["kind"] == "state", "removal is not a stable state")
            require(work["state"]["id"] == state_id, "removal state changed")
            require(canonical_digest(work) == work_sha256, "removal work changed")
            state = work["state"]
            residual = Fraction(*state["residual"])
            require(residual > 1 and
                    gcd(residual.numerator, residual.denominator) == 1,
                    "invalid residual")
            bases = set(state["bases"])
            exponents = dict(exact_factors(residual.denominator))
            for base, minimum_exponent in runtime.case["minima"].items():
                if base not in bases:
                    exponents[base] = max(
                        exponents.get(base, 0), minimum_exponent)
            required = tuple(sorted(exponents.items()))
            require(len(required) <= state["budget"], "required budget closes first")
            minimum = max(
                state["previous"] + 2,
                (residual.numerator - 1) //
                (residual.numerator - residual.denominator),
            ) | 1
            saturated = tuple(sorted(
                base for base in bases if residual.numerator % base))
            forbidden = prod(saturated)
            unavailable = prod(bases) * prod(exponents)
            small_saturated = tuple(base for base in saturated if base <= 13)
            parity = (
                int(residual.numerator % 3 != residual.denominator % 3)
                if 3 in saturated else None
            )
            unpaid = max(
                (base for base in bases if residual.numerator % base == 0),
                default=0,
            )
            if 2 * unpaid - 1 <= minimum:
                unpaid = 0
            bound = functions["upper_bound"](
                required, state["budget"], minimum, small_saturated,
                unavailable, forbidden, unpaid, parity,
                runtime.case["repeated_only"],
            )
            gap = residual - bound
            require(gap > 0, "upper-bound inequality failed")
            prepared = branch_module.v3.core.prepare_state(work, runtime)
            require(prepared["outcome"] == {
                "kind": "closed", "reason": "upper_bound"
            } and not prepared["replacement"], "prepare-state certificate failed")
            records.append({
                "source_index": source_index,
                "kind": "state",
                "state_id": state_id,
                "work_sha256": work_sha256,
                "certificate": CERTIFICATE["name"],
                "proof": {
                    "residual": [residual.numerator, residual.denominator],
                    "bound": [bound.numerator, bound.denominator],
                    "gap": [gap.numerator, gap.denominator],
                    "minimum": minimum,
                    "budget": state["budget"],
                    "required": [list(pair) for pair in required],
                },
                "reason": "exact remaining-abundance upper bound is below residual",
            })
    finally:
        if old_callback is None:
            helper_globals.pop("certified_factors", None)
        else:
            helper_globals["certified_factors"] = old_callback
    proof_records = [
        {
            "derived_index": record["source_index"],
            "state_id": record["state_id"],
            **record["proof"],
        }
        for record in records
    ]
    require(canonical_digest(proof_records) == CERTIFICATE["proof_sha256"],
            "ordered exact proof digest changed")
    return records


def build_artifact(source, certificate_result, records):
    expected_result_keys = {
        "name", "script", "script_sha256", "note", "note_sha256",
        "proof_sha256", "exit_status", "stdout_sha256", "final_line",
    }
    require(set(certificate_result) == expected_result_keys,
            "certificate result shape changed")
    require(certificate_result["name"] == CERTIFICATE["name"] and
            certificate_result["script"] == CERTIFICATE["script"].name and
            certificate_result["script_sha256"] == CERTIFICATE["script_sha256"] and
            certificate_result["note"] == CERTIFICATE["note"].name and
            certificate_result["note_sha256"] == CERTIFICATE["note_sha256"] and
            certificate_result["proof_sha256"] == CERTIFICATE["proof_sha256"] and
            certificate_result["exit_status"] == 0 and
            certificate_result["final_line"] == CERTIFICATE["expected_final_line"],
            "certificate result binding failed")
    require(len(records) == len(REMOVALS) == 12, "removal count changed")
    remove_indices = {record["source_index"] for record in records}
    require(len(remove_indices) == 12, "removal indices are not unique")
    work = source["derived_frontier"]["items"]
    remaining = [
        deepcopy(item) for index, item in enumerate(work)
        if index not in remove_indices
    ]
    require(len(remaining) == EXPECTED_REMAINING_ITEMS,
            "remaining item count changed")
    kinds = {}
    for item in remaining:
        kinds[item["kind"]] = kinds.get(item["kind"], 0) + 1
    require(kinds == EXPECTED_REMAINING_KINDS, "remaining kind census changed")
    require({item["state"]["id"] for item in remaining}.isdisjoint(
        {record["state_id"] for record in records}), "removed state survived")
    body = {
        "schema": "erdos1052-a55-certified-derived-frontier-177-v1",
        "status": "non_executable_research_artefact",
        "scope": {
            "claim": (
                "exactly twelve stable states in the pinned 189-item source are "
                "closed by exact rational remaining-abundance bounds"
            ),
            "not_claimed": [
                "the remaining 177 items are solved",
                "this document is a production-runner checkpoint",
                "removing work items is a verified persisted runner transition",
                "the a=55 case or Erdos 1052 is solved",
            ],
            "execution_prohibited": True,
        },
        "source": {
            "generator": Path(__file__).name,
            "generator_sha256": file_sha(Path(__file__).resolve()),
            "artefact": str(SOURCE_PATH.relative_to(DIRECTORY)),
            "artefact_sha256": SOURCE_SHA256,
            "artefact_digest": SOURCE_DIGEST,
            "artefact_schema": source["schema"],
            "work_items": EXPECTED_SOURCE_ITEMS,
            "work_sha256": SOURCE_WORK_SHA256,
            "provenance_sha256": SOURCE_PROVENANCE_SHA256,
            "certificates_sha256": SOURCE_CERTIFICATES_SHA256,
            "removed_sha256": SOURCE_REMOVED_SHA256,
            "original_source": deepcopy(source["source"]),
        },
        "certificate": certificate_result,
        "removed": records,
        "derived_frontier": {
            "work_items": len(remaining),
            "work_sha256": canonical_digest(remaining),
            "items": remaining,
        },
    }
    body["digest"] = canonical_digest(body)
    return body


def write_new_immutable(path, value, branch_root):
    path = Path(path).absolute()
    require(path.suffix == ".json", "derived artefact must use a .json filename")
    parent = path.parent
    parent_info = parent.lstat()
    require(stat.S_ISDIR(parent_info.st_mode) and not parent.is_symlink(),
            "output parent must be a real directory")
    resolved_output = parent.resolve(strict=True) / path.name
    resolved_branch = Path(branch_root).resolve(strict=True)
    try:
        resolved_output.relative_to(resolved_branch)
    except ValueError:
        pass
    else:
        raise ValueError("output must be outside the published branch bundle")
    require(not os.path.lexists(path), "refusing to overwrite an existing output")
    data = canonical_bytes(value)
    descriptor, temporary_name = tempfile.mkstemp(
        dir=parent, prefix=f".{path.name}.", suffix=".staged")
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "wb", closefd=True) as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temporary, 0o444, follow_symlinks=False)
        os.link(temporary, path, follow_symlinks=False)
        directory_descriptor = os.open(parent, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(directory_descriptor)
        finally:
            os.close(directory_descriptor)
    finally:
        try:
            temporary.unlink()
        except FileNotFoundError:
            pass
    output_info = path.lstat()
    require(stat.S_ISREG(output_info.st_mode) and not path.is_symlink(),
            "created output is not a regular file")
    require(output_info.st_mode & 0o222 == 0, "created output remains writable")
    require(path.read_bytes() == data, "created output bytes changed")
    return sha256(data).hexdigest()


def generate(output, certificate_runner=run_certificate):
    source_before = SOURCE_PATH.read_bytes()
    source = load_source()
    audit = load_module("a55_177_audit", AUDIT_PATH, AUDIT_SHA256)
    branch_before = audit.snapshot_bundle(audit.BRANCH_ROOT)
    protected = {
        Path(__file__).resolve(): file_sha(Path(__file__).resolve()),
        SOURCE_PATH: file_sha(SOURCE_PATH),
        AUDIT_PATH: file_sha(AUDIT_PATH),
        GENERIC_PATH: file_sha(GENERIC_PATH),
        CERTIFICATE["script"]: file_sha(CERTIFICATE["script"]),
        CERTIFICATE["note"]: file_sha(CERTIFICATE["note"]),
    }
    require(protected[SOURCE_PATH] == SOURCE_SHA256 and
            protected[AUDIT_PATH] == AUDIT_SHA256 and
            protected[GENERIC_PATH] == GENERIC_SHA256 and
            protected[CERTIFICATE["script"]] == CERTIFICATE["script_sha256"] and
            protected[CERTIFICATE["note"]] == CERTIFICATE["note_sha256"],
            "pinned provenance input changed")
    branch_module = audit.load_branch_module()
    records = exact_proof_records(source, audit, branch_module)
    certificate_result = certificate_runner(CERTIFICATE)
    require(audit.snapshot_bundle(audit.BRANCH_ROOT) == branch_before,
            "proof execution changed the published branch bundle")
    require(SOURCE_PATH.read_bytes() == source_before,
            "proof execution changed the source artefact")
    require({path: file_sha(path) for path in protected} == protected,
            "proof execution changed a pinned provenance input")
    artefact = build_artifact(source, certificate_result, records)
    output_sha256 = write_new_immutable(output, artefact, audit.BRANCH_ROOT)
    require(audit.snapshot_bundle(audit.BRANCH_ROOT) == branch_before,
            "artefact creation changed the published branch bundle")
    require(SOURCE_PATH.read_bytes() == source_before,
            "artefact creation changed the source artefact")
    require({path: file_sha(path) for path in protected} == protected,
            "artefact creation changed a pinned provenance input")
    return artefact, output_sha256


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    artefact, output_sha256 = generate(arguments.output)
    print(
        "a55 certified derived 177 frontier: PASS "
        f"(source={artefact['source']['work_items']}, "
        f"removed={len(artefact['removed'])}, "
        f"remaining={artefact['derived_frontier']['work_items']}, "
        f"file_sha256={output_sha256}, digest={artefact['digest']})"
    )


if __name__ == "__main__":
    main()
