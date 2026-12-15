#!/usr/bin/env python3
"""Create a certificate-backed, non-executable 167-item a=55 frontier view."""

from argparse import ArgumentParser
from hashlib import sha256
import json
import os
from pathlib import Path
import stat
from subprocess import PIPE, TimeoutExpired, run
import sys
import tempfile


if sys.flags.optimize != 0:
    raise RuntimeError("certified derived 167 frontier refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
SOURCE_PATH = DIRECTORY / "checkpoints" / \
    "a55-certified-derived-frontier-171-20261206-01.json"
SOURCE_SHA256 = "ab5080339e212dc5516c6ec581864516f8177c202362dd6a63c85102a356b3b3"
SOURCE_DIGEST = "d2dc4205d7a7f19742ab25a0cc6f5ab63a5431c88e0d28d87bedeaaf4828e360"
SOURCE_WORK_SHA256 = "6d670bd2921b4e32bb7dc377980feddf1d093c3390ffcfd137cea97d0ed8c712"
DEFAULT_OUTPUT = DIRECTORY / "checkpoints" / \
    "a55-certified-derived-frontier-167-20261206-01.json"
CERTIFICATE_TIMEOUT_SECONDS = 300
EXPECTED_SOURCE_ITEMS = 171
EXPECTED_REMAINING_ITEMS = 167
EXPECTED_SOURCE_KINDS = {"candidate_continuation": 7, "state": 164}
EXPECTED_REMAINING_KINDS = {"candidate_continuation": 7, "state": 160}
PRIOR_SOURCE_177_REMOVALS = (86, 144, 170, 173, 175, 176)

CERTIFICATES = (
    {
        "name": "next_two_bounded_dfs_closures",
        "script": DIRECTORY / "erdos1052-a55-next-two-bounded-dfs-closures-replay.py",
        "script_sha256": "b52b7562a5087835cb27f7fd50c82d48d671251f1cd8bdf000bcbf16cc817d76",
        "note": DIRECTORY / "erdos1052-a55-next-two-bounded-dfs-closures-new.md",
        "note_sha256": "4449c22589db3ac0ad41c6e17d3430fc85fcafd71f441e7914ca6e235c5b9e2b",
        "source_177_indices": [171, 172],
        "expected_final_line": (
            "a55 next two bounded DFS closures: PASS "
            "(frontier indices 171,172; operations 29,22; "
            "logical remainder 169; max factor input 68 bits)"
        ),
    },
    {
        "name": "two_lower_bounded_dfs_closures",
        "script": DIRECTORY / "erdos1052-a55-two-lower-bounded-dfs-closures-replay.py",
        "script_sha256": "ff644c0f118af9c12af6485977dc91d4c3ef0e128475b88729a4480cffac228c",
        "note": DIRECTORY / "erdos1052-a55-two-lower-bounded-dfs-closures-new.md",
        "note_sha256": "0d98ed86c0b03547b1ab0d997f6549885dd27737c5a7324c8c3d1177432def72",
        "source_177_indices": [165, 166],
        "expected_final_line": (
            "a55 two lower bounded DFS closures: PASS "
            "(frontier indices 165,166; operations 14,6; "
            "logical remainder 167; max factor input 67 bits)"
        ),
    },
)

REMOVALS_177 = (
    (165, "3eb3a16f19f0398ebea5faf7adc275df15284ab48318f26e104f7e790399ae5a",
     "a1b85160e7794467afb4b372f156c26984e3301c5300dd25219ce6385aaecbc1",
     "two_lower_bounded_dfs_closures"),
    (166, "c2e60856ed19a2d51e9ee13d5c1b45d119932b4d88d0e1f4092598e96526778e",
     "bfbb4f0edbfe28918933626d11d5904ccb13401271e3707bbcb3d5a47750a8f2",
     "two_lower_bounded_dfs_closures"),
    (171, "46d4ac2f7dd498e9a5575e277c39efe0cc6794a8ca6bba7dff7f88e87c638cb6",
     "2407634b83e4f50080bec336e2b9c5c1be90c5a8633dcc7c2ce50e98dda9005d",
     "next_two_bounded_dfs_closures"),
    (172, "97efad9ddfb1ed4e918d7e7f5b9aeed40c9bd642d0c3b41aec2ad6d58748d10e",
     "de71f9e4a14919bb43a3e0c94d6643d9af20e3f5b4fbfc09bf8cc5e900f61908",
     "next_two_bounded_dfs_closures"),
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


def kind_census(items):
    result = {}
    for item in items:
        result[item["kind"]] = result.get(item["kind"], 0) + 1
    return result


def load_source():
    require(SOURCE_PATH.is_file() and not SOURCE_PATH.is_symlink(),
            "source artefact is absent or symlinked")
    require(file_sha(SOURCE_PATH) == SOURCE_SHA256, "source artefact changed")
    source = json.loads(SOURCE_PATH.read_text(encoding="ascii"))
    require(source["schema"] == "erdos1052-a55-certified-derived-frontier-171-v1",
            "source schema changed")
    require(source["status"] == "non_executable_research_artefact" and
            source["scope"]["execution_prohibited"] is True,
            "source non-executable status changed")
    require(source["digest"] == SOURCE_DIGEST, "source digest changed")
    require(canonical_digest({
        key: value for key, value in source.items() if key != "digest"
    }) == SOURCE_DIGEST, "source digest is invalid")
    derived = source["derived_frontier"]
    require(derived["work_items"] == len(derived["items"]) == EXPECTED_SOURCE_ITEMS,
            "source item count changed")
    require(derived["work_sha256"] == SOURCE_WORK_SHA256 ==
            canonical_digest(derived["items"]), "source work digest changed")
    require(kind_census(derived["items"]) == EXPECTED_SOURCE_KINDS,
            "source kind census changed")
    prior = tuple(record["source_index"] for record in source["removed"])
    require(prior == PRIOR_SOURCE_177_REMOVALS,
            "source 177-to-171 removal lineage changed")
    return source


def run_certificate(specification):
    require(file_sha(specification["script"]) == specification["script_sha256"],
            f"certificate script changed: {specification['script'].name}")
    require(file_sha(specification["note"]) == specification["note_sha256"],
            f"certificate note changed: {specification['note'].name}")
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
        "source_177_indices": specification["source_177_indices"],
        "exit_status": result.returncode,
        "stdout_sha256": sha256(result.stdout.encode("utf-8")).hexdigest(),
        "final_line": lines[-1],
    }


def source_171_index(source_177_index):
    return source_177_index - sum(
        prior < source_177_index for prior in PRIOR_SOURCE_177_REMOVALS)


def identify_removals(source):
    items = source["derived_frontier"]["items"]
    records = []
    for source_177_index, state_id, work_sha256, certificate in REMOVALS_177:
        matches = [
            index for index, item in enumerate(items)
            if item["kind"] == "state" and item["state"]["id"] == state_id and
            canonical_digest(item) == work_sha256
        ]
        require(len(matches) == 1,
                f"source identity has {len(matches)} matches: {source_177_index}")
        expected = source_171_index(source_177_index)
        require(matches[0] == expected,
                f"source ordering map changed: {source_177_index}")
        records.append({
            "source_171_index": expected,
            "source_177_index": source_177_index,
            "kind": "state",
            "state_id": state_id,
            "work_sha256": work_sha256,
            "certificate": certificate,
        })
    require(len({record["source_171_index"] for record in records}) == 4,
            "mapped source indices are not distinct")
    return records


def build_artefact(source, certificates):
    certified = {
        index for specification in CERTIFICATES
        for index in specification["source_177_indices"]
    }
    require(certified == {record[0] for record in REMOVALS_177},
            "certificate and removal identity sets differ")
    removed = identify_removals(source)
    removed_171 = {record["source_171_index"] for record in removed}
    remaining = [
        item for index, item in enumerate(source["derived_frontier"]["items"])
        if index not in removed_171
    ]
    require(len(remaining) == EXPECTED_REMAINING_ITEMS,
            "remaining item count changed")
    require(kind_census(remaining) == EXPECTED_REMAINING_KINDS,
            "remaining kind census changed")
    artefact = {
        "schema": "erdos1052-a55-certified-derived-frontier-167-v1",
        "status": "non_executable_research_artefact",
        "scope": {
            "claim": (
                "four stable states in the pinned 171-item source are fully "
                "closed by two exact bounded DFS certificate replays"
            ),
            "execution_prohibited": True,
            "not_claimed": [
                "the remaining 167 items are solved",
                "this document is a production-runner checkpoint",
                "removing work items is a verified persisted runner transition",
                "the a=55 case or Erdos 1052 is solved",
            ],
        },
        "source": {
            "artefact": str(SOURCE_PATH.relative_to(DIRECTORY)),
            "artefact_schema": source["schema"],
            "artefact_sha256": SOURCE_SHA256,
            "artefact_digest": SOURCE_DIGEST,
            "work_items": EXPECTED_SOURCE_ITEMS,
            "work_sha256": SOURCE_WORK_SHA256,
            "generator": Path(__file__).name,
            "source_177_removed_indices": list(PRIOR_SOURCE_177_REMOVALS),
        },
        "certificates": certificates,
        "removed": removed,
        "derived_frontier": {
            "work_items": len(remaining),
            "work_sha256": canonical_digest(remaining),
            "items": remaining,
        },
    }
    artefact["digest"] = canonical_digest(artefact)
    return artefact


def write_new_immutable(path, artefact):
    path = Path(path).absolute()
    require(not path.exists() and not path.is_symlink(), "refusing to overwrite output")
    requested_parent = path.parent
    require(requested_parent.is_dir() and not requested_parent.is_symlink(),
            "output parent is absent or symlinked")
    parent = requested_parent.resolve(strict=True)
    path = parent / path.name
    require(path.resolve(strict=False) != SOURCE_PATH.resolve(strict=True),
            "output aliases the source artefact")
    require(not path.exists() and not path.is_symlink(), "refusing to overwrite output")
    payload = canonical_bytes(artefact)
    staged = None
    try:
        descriptor, name = tempfile.mkstemp(
            prefix=f".{path.name}.", suffix=".staged", dir=parent)
        staged = Path(name)
        with os.fdopen(descriptor, "wb") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(staged, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
        os.link(staged, path)
        directory_descriptor = os.open(parent, os.O_RDONLY)
        try:
            os.fsync(directory_descriptor)
        finally:
            os.close(directory_descriptor)
    finally:
        if staged is not None and staged.exists():
            staged.unlink()
    require(path.read_bytes() == payload, "published output bytes changed")
    require(path.stat().st_mode & 0o222 == 0, "published output is writable")
    return sha256(payload).hexdigest()


def generate(path=DEFAULT_OUTPUT, certificate_runner=run_certificate):
    source_before = SOURCE_PATH.read_bytes()
    protected = {
        specification["script"]: file_sha(specification["script"])
        for specification in CERTIFICATES
    } | {
        specification["note"]: file_sha(specification["note"])
        for specification in CERTIFICATES
    }
    source = load_source()
    certificates = [certificate_runner(specification) for specification in CERTIFICATES]
    require(SOURCE_PATH.read_bytes() == source_before,
            "certificate replay changed source artefact")
    require(all(file_sha(path_) == digest for path_, digest in protected.items()),
            "certificate replay changed a pinned certificate input")
    artefact = build_artefact(source, certificates)
    output_sha256 = write_new_immutable(path, artefact)
    require(SOURCE_PATH.read_bytes() == source_before,
            "generation changed source artefact")
    return artefact, output_sha256


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    arguments = parser.parse_args()
    artefact, output_sha256 = generate(arguments.output)
    print(
        "a55 certified derived 167 frontier: PASS "
        f"(171 - 4 = {artefact['derived_frontier']['work_items']}; "
        f"digest={artefact['digest']}; file_sha256={output_sha256})"
    )


if __name__ == "__main__":
    main()
