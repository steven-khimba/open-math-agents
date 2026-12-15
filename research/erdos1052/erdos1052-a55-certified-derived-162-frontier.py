#!/usr/bin/env python3
"""Create a certificate-backed, non-executable 162-item a=55 frontier view."""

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
    raise RuntimeError("certified derived 162 frontier refuses optimised Python")


DIRECTORY = Path(__file__).resolve().parent
SOURCE_PATH = DIRECTORY / "checkpoints" / \
    "a55-certified-derived-frontier-163-20261206-01.json"
SOURCE_SHA256 = "d78561f0ff44f898908b537b077c6fc3cf1a7916dd5737f7eb5ee7715fa962d1"
SOURCE_DIGEST = "66b49444c5802c268db6aa25443dc1741d22f3896c9ca8db4436553ec5662e17"
SOURCE_WORK_SHA256 = "4a744b0dd11951de67c5e4c699967551e50306ae9e9f9d251942bcbcd9773bb1"
DEFAULT_OUTPUT = DIRECTORY / "checkpoints" / \
    "a55-certified-derived-frontier-162-20261206-01.json"
CERTIFICATE_TIMEOUT_SECONDS = 300
EXPECTED_SOURCE_ITEMS = 163
EXPECTED_REMAINING_ITEMS = 162
EXPECTED_SOURCE_KINDS = {"candidate_continuation": 7, "state": 156}
EXPECTED_REMAINING_KINDS = {"candidate_continuation": 7, "state": 155}
PRIOR_SOURCE_177_REMOVALS = (
    86, 123, 134, 144, 151, 159, 165, 166, 170, 171, 172, 173, 175, 176,
)

CERTIFICATE = {
    "name": "index108_bounded_dfs_closure",
    "script": DIRECTORY / "erdos1052-a55-index108-bounded-dfs-closure-replay.py",
    "script_sha256": "f4e3d5c268792511d74768c7456bfa9f4db75bcf03635de28c92e9a04c5418f5",
    "note": DIRECTORY / "erdos1052-a55-index108-bounded-dfs-closure-new.md",
    "note_sha256": "c975df6941bb13b36ac883dba44b00fa4413821e7af0827626dac3fdf6649185",
    "source_177_indices": [108],
    "expected_final_line": (
        "a55 index108 bounded DFS closure: PASS "
        "(22 operations; logical remainder 162; max factor input 79 bits)"
    ),
}
REMOVAL_177 = (
    108,
    "0f5d54c1f8a56eeacf6a1c21650a56ce4cfcfaa89710b5d9879ebe4fee0b8c65",
    "602cf69dabc04b333a3defffc44d0b09320df4646d0bf3b79c93ea81a6c3b64d",
    "index108_bounded_dfs_closure",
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
    require(source["schema"] == "erdos1052-a55-certified-derived-frontier-163-v1",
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
    current = tuple(record["source_177_index"] for record in source["removed"])
    require(current == (123, 134), "source 177-to-163 removal lineage changed")
    ancestry = tuple(source["source"]["source_177_removed_indices"])
    require(tuple(sorted(ancestry + current)) == PRIOR_SOURCE_177_REMOVALS,
            "source complete frozen-177 removal lineage changed")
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
    require(result.returncode == 0,
            f"certificate failed: {result.stderr[-1000:]}")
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
        "source_177_indices": specification["source_177_indices"],
        "exit_status": result.returncode,
        "stdout_sha256": sha256(result.stdout.encode("utf-8")).hexdigest(),
        "final_line": lines[-1],
    }


def source_163_index(source_177_index):
    return source_177_index - sum(
        prior < source_177_index for prior in PRIOR_SOURCE_177_REMOVALS)


def identify_removal(source):
    source_177_index, state_id, work_sha256, certificate = REMOVAL_177
    items = source["derived_frontier"]["items"]
    matches = [
        index for index, item in enumerate(items)
        if item["kind"] == "state" and item["state"]["id"] == state_id and
        canonical_digest(item) == work_sha256
    ]
    require(len(matches) == 1,
            f"source identity has {len(matches)} matches: {source_177_index}")
    expected = source_163_index(source_177_index)
    require(matches[0] == expected, "source ordering map changed")
    return {
        "source_163_index": expected,
        "source_177_index": source_177_index,
        "kind": "state",
        "state_id": state_id,
        "work_sha256": work_sha256,
        "certificate": certificate,
    }


def build_artefact(source, certificate):
    require(CERTIFICATE["source_177_indices"] == [REMOVAL_177[0]],
            "certificate and removal identity differ")
    removed = identify_removal(source)
    remaining = [
        item for index, item in enumerate(source["derived_frontier"]["items"])
        if index != removed["source_163_index"]
    ]
    require(len(remaining) == EXPECTED_REMAINING_ITEMS,
            "remaining item count changed")
    require(kind_census(remaining) == EXPECTED_REMAINING_KINDS,
            "remaining kind census changed")
    artefact = {
        "schema": "erdos1052-a55-certified-derived-frontier-162-v1",
        "status": "non_executable_research_artefact",
        "scope": {
            "claim": (
                "one stable state in the pinned 163-item source is fully "
                "closed by an exact bounded DFS certificate replay"
            ),
            "execution_prohibited": True,
            "not_claimed": [
                "the remaining 162 items are solved",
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
        "certificates": [certificate],
        "removed": [removed],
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
        CERTIFICATE["script"]: file_sha(CERTIFICATE["script"]),
        CERTIFICATE["note"]: file_sha(CERTIFICATE["note"]),
    }
    source = load_source()
    certificate = certificate_runner(CERTIFICATE)
    require(SOURCE_PATH.read_bytes() == source_before,
            "certificate replay changed source artefact")
    require(all(file_sha(path_) == digest for path_, digest in protected.items()),
            "certificate replay changed a pinned certificate input")
    artefact = build_artefact(source, certificate)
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
        "a55 certified derived 162 frontier: PASS "
        f"(163 - 1 = {artefact['derived_frontier']['work_items']}; "
        f"digest={artefact['digest']}; file_sha256={output_sha256})"
    )


if __name__ == "__main__":
    main()
