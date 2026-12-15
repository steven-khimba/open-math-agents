#!/usr/bin/env python3
"""Create a certificate-backed, non-executable view of the pinned a=55 frontier.

This module never updates the published branch. It replays that branch, runs
the two pinned proof replays, removes exactly four disjoint certified items,
and writes a new canonical JSON document with create-only semantics. The
result is an audit/research artefact, not a production-runner checkpoint.
"""

from argparse import ArgumentParser
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import stat
from subprocess import PIPE, TimeoutExpired, run
import sys
import tempfile


if sys.flags.optimize != 0:
    raise RuntimeError("certified derived frontier refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
AUDIT_PATH = DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-replay.py"
AUDIT_SHA256 = "ebcaa6dc95f1ab4dd84da30b8204dc209d75d94ad055da34b1020904e228b4ec"
BRANCH_ROOT = DIRECTORY / "checkpoints" / "a55-independent-v3-branch-20261206-01"
EXPECTED_HEAD_PATH = BRANCH_ROOT / "expected-head.json"
EXPECTED_HEAD_FILE_SHA256 = "2254a57689334562d8ca9c56111f6ad8087fe5a2c3b82a2934ed9de69fb948ef"
EXPECTED_HEAD_DIGEST = "51e84a234100bd78be7ed04f5daebb6a083029f3ab59d728624fb8c9f9c72dbd"
EXPECTED_SEMANTIC_STATE_SHA256 = "8be11b7d6f2524616836441435ee872f18ceec9d267f751116e872596813ce92"
EXPECTED_SOURCE_WORK_SHA256 = "9a663680e49a65f8028c56299540d02dcc23308730e9e1b9d24aa39759b4e1f5"
EXPECTED_SOURCE_ITEMS = 193
EXPECTED_DERIVED_ITEMS = 189
CERTIFICATE_TIMEOUT_SECONDS = 600

CERTIFICATES = (
    {
        "name": "saved_head_base_overlap",
        "script": AUDIT_PATH,
        "script_sha256": AUDIT_SHA256,
        "note": DIRECTORY / "erdos1052-a55-saved-head-terminal-audit-new.md",
        "note_sha256": "0d9955c9820c30e7b13188536c7161764b0ee8e7cbd2e64da813b31464aee2b9",
        "expected_final_line":
            "a55 saved-head terminal audit: PASS (0 saturated, 3 base-overlap)",
    },
    {
        "name": "primitive_cofactor_rigidity",
        "script": DIRECTORY / "erdos1052-a55-primitive-cofactor-rigidity-replay.py",
        "script_sha256": "e112afa982bd7e8fed4526413243f2574a8f51067b953ec6e2050fe43eab3473",
        "note": DIRECTORY / "erdos1052-a55-primitive-cofactor-rigidity-new.md",
        "note_sha256": "b50d6cc734aabbaf9aa99c78b74996bfd64b4e42c4b4d6b8eca610a40f2e9d03",
        "expected_final_line": (
            "a55 primitive cofactor rigidity replay: non_prime_power=180, "
            "witness_types={'gcd': 0, 'strong': 180}, max_base=2"
        ),
    },
)

REMOVALS = (
    {
        "source_index": 0, "kind": "candidate_continuation",
        "state_id": "b721430ba19a0990c80f2a4fa610047dea66254ea2b1df7327f02ac49a9aea53",
        "work_sha256": "52a2c5c601eaa7943df0b1a6684b53f9e705f1915fa338fda1115f63d182f1a0",
        "certificate": "primitive_cofactor_rigidity",
        "cursor_digest": "e4416f7070ddfe69463fa8e1a222d9324762f8c502b3259fb879d367fd215843",
        "reason": "all 180 surviving primitive cofactors fail the necessary prime-power condition",
    },
    {
        "source_index": 36, "kind": "state",
        "state_id": "7ab30e939d33b3665f549a17c83483226ff99aad1143272652fc681e81649442",
        "work_sha256": "f1014ae490fa88f5f15a85f74fa4c4dce4e0e7e2136afa54dd57587a2e598be9",
        "certificate": "saved_head_base_overlap", "overlap_base": 13,
        "residual_denominator": 33803046025523431887087,
        "reason": "reduced residual denominator requires an already-used physical base",
    },
    {
        "source_index": 59, "kind": "state",
        "state_id": "96648dff058189fb6bf02bb3c81ff5a256b8f16e966be5e01ef954e465ecfe32",
        "work_sha256": "c274a30093b5a86906af308ddabd8a0665e48505df2b8fca4260594dd72e759f",
        "certificate": "saved_head_base_overlap", "overlap_base": 17,
        "residual_denominator": 44203983264146026313883,
        "reason": "reduced residual denominator requires an already-used physical base",
    },
    {
        "source_index": 96, "kind": "state",
        "state_id": "953d176b0b4914a748119ce626e3f7e4b2abeb79c428da711980373d9bae266c",
        "work_sha256": "86319a2cd2303b188fd0c572f592d2e891ce090bd5acb5b2ffada88dddb6247e",
        "certificate": "saved_head_base_overlap", "overlap_base": 13,
        "residual_denominator": 1251964667611978958781,
        "reason": "reduced residual denominator requires an already-used physical base",
    },
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical_bytes(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True, allow_nan=False) + "\n").encode("ascii")


def canonical_digest(value):
    data = json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")
    return sha256(data).hexdigest()


def file_sha(path):
    value = sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def load_audit():
    require(file_sha(AUDIT_PATH) == AUDIT_SHA256, "pinned saved-head audit changed")
    specification = spec_from_file_location("a55_certified_frontier_audit", AUDIT_PATH)
    require(specification is not None and specification.loader is not None,
            "cannot load pinned saved-head audit")
    module = module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def run_certificate(specification):
    require(file_sha(specification["script"]) == specification["script_sha256"],
            f"pinned certificate changed: {specification['name']}")
    require(file_sha(specification["note"]) == specification["note_sha256"],
            f"pinned certificate note changed: {specification['name']}")
    environment = dict(os.environ)
    environment["PYTHONHASHSEED"] = "0"
    try:
        result = run(
            [sys.executable, "-I", str(specification["script"])],
            cwd=DIRECTORY, env=environment, stdout=PIPE, stderr=PIPE,
            text=True, timeout=CERTIFICATE_TIMEOUT_SECONDS, check=False,
        )
    except (OSError, TimeoutExpired) as error:
        raise ValueError(
            f"certificate execution failed: {specification['name']}: {error}"
        ) from error
    require(result.returncode == 0,
            f"certificate failed: {specification['name']}: {result.stderr[-1000:]}")
    require(not result.stderr.strip(),
            f"certificate emitted stderr: {specification['name']}")
    lines = result.stdout.splitlines()
    require(lines and lines[-1] == specification["expected_final_line"],
            f"certificate success marker mismatch: {specification['name']}")
    return {
        "name": specification["name"],
        "script": specification["script"].name,
        "script_sha256": specification["script_sha256"],
        "note": specification["note"].name,
        "note_sha256": specification["note_sha256"],
        "exit_status": result.returncode,
        "stdout_sha256": sha256(result.stdout.encode("utf-8")).hexdigest(),
        "final_line": lines[-1],
    }


def replay_source(audit):
    require(file_sha(EXPECTED_HEAD_PATH) == EXPECTED_HEAD_FILE_SHA256,
            "published expected-head file changed")
    module = audit.load_branch_module()
    branch, origin, store_manifest, state = audit.replay_head(module)
    expected_head = audit.validate_expected_head(
        module, branch, origin, store_manifest,
        file_sha(audit.LIVE_ROOT / "cache.json"),
    )
    require(expected_head["digest"] == EXPECTED_HEAD_DIGEST,
            "published expected-head digest changed")
    require(branch["semantic_state_sha256"] == EXPECTED_SEMANTIC_STATE_SHA256,
            "published semantic state changed")
    require(len(state["work"]) == EXPECTED_SOURCE_ITEMS,
            "published work-item count changed")
    state_ids = [item["state"]["id"] for item in state["work"]]
    require(len(set(state_ids)) == len(state_ids),
            "published work-item state ids are not unique")
    for item in state["work"]:
        module.v3.core.validate_work(item)
    require(canonical_digest(state["work"]) == EXPECTED_SOURCE_WORK_SHA256,
            "published work-list digest changed")
    return branch, origin, state, expected_head


def physical_row_bases(item):
    """Independently recover the unique prime-power base of every fixed row."""
    extracted = []
    for row in item["rows"]:
        matches = []
        for base in item["bases"]:
            value = row
            exponent = 0
            while value % base == 0:
                value //= base
                exponent += 1
            if value == 1 and exponent > 0:
                matches.append((base, exponent))
        require(len(matches) == 1,
                f"row does not have one physical base: {item['id']}")
        extracted.append(matches[0])
    bases = [base for base, _exponent in extracted]
    require(len(set(bases)) == len(bases),
            f"physical row bases are not unique: {item['id']}")
    require(set(item["bases"]) == {5} | set(bases),
            f"state base set does not equal physical row bases: {item['id']}")
    return tuple(extracted)


def build_artifact(branch, origin, state, expected_head, bundle, certificates):
    work = state["work"]
    remove_indices = {item["source_index"] for item in REMOVALS}
    require(len(remove_indices) == len(REMOVALS) == 4,
            "removal indices are not disjoint")
    require(remove_indices == {0, 36, 59, 96}, "unexpected removal index set")
    certificate_names = {item.get("name") for item in certificates}
    require(len(certificates) == len(CERTIFICATES) and
            certificate_names == {item["name"] for item in CERTIFICATES},
            "certificate result set is incomplete")
    results_by_name = {item["name"]: item for item in certificates}
    expected_result_keys = {
        "name", "script", "script_sha256", "note", "note_sha256",
        "exit_status", "stdout_sha256", "final_line",
    }
    for certificate in CERTIFICATES:
        result = results_by_name[certificate["name"]]
        require(set(result) == expected_result_keys,
                f"certificate result shape changed: {certificate['name']}")
        require(result["script"] == certificate["script"].name and
                result["script_sha256"] == certificate["script_sha256"] and
                result["note"] == certificate["note"].name and
                result["note_sha256"] == certificate["note_sha256"] and
                result["exit_status"] == 0 and
                result["final_line"] == certificate["expected_final_line"],
                f"certificate result binding failed: {certificate['name']}")
        require(type(result["stdout_sha256"]) is str and
                len(result["stdout_sha256"]) == 64 and
                all(character in "0123456789abcdef"
                    for character in result["stdout_sha256"]),
                f"certificate output digest invalid: {certificate['name']}")

    removed = []
    for specification in REMOVALS:
        item = work[specification["source_index"]]
        require(item["kind"] == specification["kind"],
                f"removed work kind changed at {specification['source_index']}")
        require(item["state"]["id"] == specification["state_id"],
                f"removed state id changed at {specification['source_index']}")
        require(canonical_digest(item) == specification["work_sha256"],
                f"removed work digest changed at {specification['source_index']}")
        if specification["certificate"] == "primitive_cofactor_rigidity":
            require(item["cursor"]["digest"] == specification["cursor_digest"],
                    "rigidity cursor changed")
        else:
            denominator = item["state"]["residual"][1]
            row_bases = {base for base, _exponent in physical_row_bases(item["state"])}
            require(denominator == specification["residual_denominator"],
                    f"overlap denominator changed at {specification['source_index']}")
            require(denominator % specification["overlap_base"] == 0,
                    f"overlap divisibility failed at {specification['source_index']}")
            require(specification["overlap_base"] in row_bases,
                    f"overlap is not a physical row base at {specification['source_index']}")
        removed.append(dict(specification))

    remaining = [item for index, item in enumerate(work) if index not in remove_indices]
    require(len(remaining) == EXPECTED_DERIVED_ITEMS,
            "derived work-item count is not 189")
    require({item["state"]["id"] for item in remaining}.isdisjoint(
                {item["state_id"] for item in REMOVALS}),
            "a certified removal survived in the derived frontier")

    body = {
        "schema": "erdos1052-a55-certified-derived-frontier-v1",
        "status": "non_executable_research_artefact",
        "scope": {
            "claim": "exactly four pinned saved work items are closed by the named certificates",
            "not_claimed": [
                "the remaining 189 items are solved",
                "this document is a production-runner checkpoint",
                "removing work items is a verified persisted runner transition",
            ],
            "execution_prohibited": True,
        },
        "source": {
            "generator": Path(__file__).name,
            "generator_sha256": file_sha(Path(__file__).resolve()),
            "checkpoint": str(BRANCH_ROOT.relative_to(DIRECTORY)),
            "branch_id": branch["branch_id"],
            "expected_head_file_sha256": EXPECTED_HEAD_FILE_SHA256,
            "expected_head_digest": expected_head["digest"],
            "origin_operation_count": origin["operation_count"],
            "origin_operation_head": origin["operation_head"],
            "semantic_state_sha256": branch["semantic_state_sha256"],
            "work_items": len(work),
            "work_sha256": canonical_digest(work),
            "bundle_files": len(bundle),
            "bundle_sha256": canonical_digest(bundle),
        },
        "certificates": sorted(certificates, key=lambda item: item["name"]),
        "removed": removed,
        "derived_frontier": {
            "work_items": len(remaining),
            "work_sha256": canonical_digest(remaining),
            "items": remaining,
        },
    }
    body["digest"] = canonical_digest(body)
    return body


def write_new_immutable(path, value):
    path = Path(path).absolute()
    require(path.suffix == ".json", "derived artefact must use a .json filename")
    parent = path.parent
    parent_info = parent.lstat()
    require(stat.S_ISDIR(parent_info.st_mode) and not parent.is_symlink(),
            "output parent must be a real directory")
    real_parent = parent.resolve(strict=True)
    resolved_output = real_parent / path.name
    resolved_branch = BRANCH_ROOT.resolve(strict=True)
    try:
        resolved_output.relative_to(resolved_branch)
    except ValueError:
        pass
    else:
        raise ValueError("output must be outside the published branch bundle")
    require(not os.path.lexists(path), "refusing to overwrite an existing output")
    data = canonical_bytes(value)
    descriptor, temporary_name = tempfile.mkstemp(
        dir=parent, prefix=f".{path.name}.", suffix=".staged"
    )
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
    audit = load_audit()
    before_bundle = audit.snapshot_bundle(BRANCH_ROOT)
    branch, origin, state, expected_head = replay_source(audit)
    certificate_results = [certificate_runner(item) for item in CERTIFICATES]
    require(audit.snapshot_bundle(BRANCH_ROOT) == before_bundle,
            "certificate execution changed the published branch bundle")
    artefact = build_artifact(
        branch, origin, state, expected_head, before_bundle, certificate_results
    )
    output_sha256 = write_new_immutable(output, artefact)
    require(audit.snapshot_bundle(BRANCH_ROOT) == before_bundle,
            "artefact creation changed the published branch bundle")
    return artefact, output_sha256


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    arguments = parser.parse_args()
    artefact, output_sha256 = generate(arguments.output)
    print(
        "a55 certified derived frontier: PASS "
        f"(source={artefact['source']['work_items']}, "
        f"removed={len(artefact['removed'])}, "
        f"remaining={artefact['derived_frontier']['work_items']}, "
        f"file_sha256={output_sha256}, digest={artefact['digest']})"
    )


if __name__ == "__main__":
    main()
