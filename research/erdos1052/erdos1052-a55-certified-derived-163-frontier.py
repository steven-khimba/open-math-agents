#!/usr/bin/env python3
"""Create a certificate-backed, non-executable 163-item a=55 frontier view."""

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
    raise RuntimeError("certified derived 163 frontier refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
SOURCE_PATH = DIRECTORY / "checkpoints" / \
    "a55-certified-derived-frontier-165-20261206-01.json"
SOURCE_SHA256 = "597f5b21cf762f5f649fcf41a742f8af6002b2787625336829c62b3430cf05bc"
SOURCE_DIGEST = "5fa62487118d6024521c9206d8c576ebf0d3afa4c8112c67fb13a8529fc30773"
SOURCE_WORK_SHA256 = "cfa0267eb4880b2ca6d0bf612a543742bc18a148d17235bd0b05640b2c3c82ba"
DEFAULT_OUTPUT = DIRECTORY / "checkpoints" / \
    "a55-certified-derived-frontier-163-20261206-01.json"
CERTIFICATE_TIMEOUT_SECONDS = 300
EXPECTED_SOURCE_ITEMS = 165
EXPECTED_REMAINING_ITEMS = 163
EXPECTED_SOURCE_KINDS = {"candidate_continuation": 7, "state": 158}
EXPECTED_REMAINING_KINDS = {"candidate_continuation": 7, "state": 156}
PRIOR_SOURCE_177_REMOVALS = (86, 144, 151, 159, 165, 166, 170, 171, 172, 173, 175, 176)

CERTIFICATES = (
    {
        "name": "index123_bounded_dfs_closure",
        "script": DIRECTORY / "erdos1052-a55-index123-bounded-dfs-closure-replay.py",
        "script_sha256": "6b1171123289f954568b8d05e46c7f6c7df73ca06615d04abb7210b80e21ca1b",
        "note": DIRECTORY / "erdos1052-a55-index123-bounded-dfs-closure-new.md",
        "note_sha256": "8da6a2a03d56c43fd2d740e52a98ffd6346d49d3a07dbc3faaeaa01cc5e29f0e",
        "source_177_indices": [123],
        "expected_final_line": (
            "a55 index123 bounded DFS closure: PASS "
            "(19 operations; logical remainder 163; max factor input 75 bits)"
        ),
    },
    {
        "name": "index134_bounded_dfs_closure",
        "script": DIRECTORY / "erdos1052-a55-index134-bounded-dfs-closure-replay.py",
        "script_sha256": "a3c995e3a99e3fa2c0668d14ea2d06b7cd8e5ece629acfe41789fe56d5c12dc9",
        "note": DIRECTORY / "erdos1052-a55-index134-bounded-dfs-closure-new.md",
        "note_sha256": "0ae0a1f7f8286d56f9760ff3c51cf504fa6a5e7ad83e98998b6be1f7aa87aa67",
        "source_177_indices": [134],
        "expected_final_line": (
            "a55 index134 bounded DFS closure: PASS "
            "(11 operations; logical remainder 164; max factor input 63 bits)"
        ),
    },
)

REMOVALS_177 = (
    (123, "0581398996a1d4411cba64f47f1dc46212cad707c5f7bbb307dffac0127d0fb4",
     "e1167a53571b15ed47ef232eb96cb328b1905ccb709b409f196f3ffea3a3ccc4",
     "index123_bounded_dfs_closure"),
    (134, "6ab41b1285351227daea0e8c28e2b4322c41f5c90198c2b2375bb16485ab6d1e",
     "d5be5031a80c8cb54f0749ce035eaee2439d1f17374fbbed0783bf9bf5aee7d4",
     "index134_bounded_dfs_closure"),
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
    require(source["schema"] == "erdos1052-a55-certified-derived-frontier-165-v1",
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
    prior = tuple(record["source_177_index"] for record in source["removed"])
    require(prior == (151, 159), "source 177-to-165 removal lineage changed")
    ancestry = tuple(source["source"]["source_177_removed_indices"])
    require(tuple(sorted(ancestry + prior)) == PRIOR_SOURCE_177_REMOVALS,
            "source complete frozen-177 removal lineage changed")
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


def source_165_index(source_177_index):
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
        expected = source_165_index(source_177_index)
        require(matches[0] == expected,
                f"source ordering map changed: {source_177_index}")
        records.append({
            "source_165_index": expected,
            "source_177_index": source_177_index,
            "kind": "state",
            "state_id": state_id,
            "work_sha256": work_sha256,
            "certificate": certificate,
        })
    require(len({record["source_165_index"] for record in records}) == 2,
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
    removed_165 = {record["source_165_index"] for record in removed}
    remaining = [
        item for index, item in enumerate(source["derived_frontier"]["items"])
        if index not in removed_165
    ]
    require(len(remaining) == EXPECTED_REMAINING_ITEMS,
            "remaining item count changed")
    require(kind_census(remaining) == EXPECTED_REMAINING_KINDS,
            "remaining kind census changed")
    artefact = {
        "schema": "erdos1052-a55-certified-derived-frontier-163-v1",
        "status": "non_executable_research_artefact",
        "scope": {
            "claim": (
                "two stable states in the pinned 165-item source are fully "
                "closed by exact bounded DFS certificate replays"
            ),
            "execution_prohibited": True,
            "not_claimed": [
                "the remaining 163 items are solved",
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
        "a55 certified derived 163 frontier: PASS "
        f"(165 - 2 = {artefact['derived_frontier']['work_items']}; "
        f"digest={artefact['digest']}; file_sha256={output_sha256})"
    )


if __name__ == "__main__":
    main()
